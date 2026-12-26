import base64
import binascii
import datetime
import hashlib
import re
from io import BytesIO

from asn1crypto import cms, keys, x509
from pypdf import PdfReader
from pypdf.errors import PyPdfError
from pypdf.generic import ArrayObject, ByteStringObject, DictionaryObject, NumberObject, TextStringObject
from skillpack_rsa import sign_sha256


def _decode(value, maximum):
    if not isinstance(value, str) or len(value) > 4 * ((maximum + 2) // 3):
        raise ValueError("invalid Base64")
    try:
        decoded = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64") from error
    if not 1 <= len(decoded) <= maximum or base64.b64encode(decoded).decode("ascii") != value:
        raise ValueError("invalid decoded length or Base64")
    return decoded


def _date(value):
    if not isinstance(value, str) or re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", value) is None:
        raise ValueError("invalid UTC time")
    timestamp = datetime.datetime.fromisoformat(value[:-1]).replace(tzinfo=datetime.timezone.utc)
    pdf_date = "D:" + value.replace("-", "").replace(":", "").replace("T", "")
    return timestamp, pdf_date


def _signature_field(reader):
    form = reader.trailer["/Root"]["/AcroForm"]
    if not isinstance(form, DictionaryObject) or not isinstance(form["/Fields"], ArrayObject):
        raise ValueError("invalid AcroForm")
    pending = [(entry, None) for entry in form["/Fields"]]
    visited = set()
    signatures = []
    while pending:
        entry, inherited_type = pending.pop()
        field = entry.get_object()
        if not isinstance(field, DictionaryObject) or id(field) in visited:
            raise ValueError("invalid field tree")
        visited.add(id(field))
        field_type = field.get("/FT", inherited_type)
        children = field["/Kids"] if "/Kids" in field else ArrayObject()
        if not isinstance(children, ArrayObject):
            raise ValueError("invalid field children")
        subfields = []
        for child_entry in children:
            child = child_entry.get_object()
            if not isinstance(child, DictionaryObject):
                raise ValueError("invalid child field")
            widget_only = child.get("/Subtype") == "/Widget" and "/T" not in child and "/FT" not in child
            if not widget_only:
                subfields.append(child_entry)
        if subfields:
            if field_type == "/Sig" and "/V" in field:
                raise ValueError("ambiguous signature field")
            pending.extend((child, field_type) for child in subfields)
        elif field_type == "/Sig":
            signatures.append(field)
    if len(signatures) != 1 or signatures[0].get("/T") != "SkillPackSignature":
        raise ValueError("expected one prepared signature field")
    signature = signatures[0]["/V"]
    if not isinstance(signature, DictionaryObject) or signature.get("/SubFilter") != "/adbe.pkcs7.detached":
        raise ValueError("unsupported signature dictionary")
    return signature


def _prepared_pdf(pdf, reference):
    if not pdf.startswith(b"%PDF-"):
        raise ValueError("invalid PDF header")
    reader = PdfReader(BytesIO(pdf), strict=True)
    if reader.is_encrypted:
        raise ValueError("encrypted PDF")
    signature = _signature_field(reader)
    if signature.get("/M") != reference:
        raise ValueError("signature date differs from reference")
    ranges = signature["/ByteRange"]
    if (not isinstance(ranges, ArrayObject) or len(ranges) != 4
            or any(not isinstance(value, NumberObject) or value < 0 for value in ranges)):
        raise ValueError("invalid byte range")
    zero, a, b, c = ranges
    if zero != 0 or not a < b or b + c != len(pdf):
        raise ValueError("invalid byte range")
    if pdf[a:b] != b"<" + b"0" * 16384 + b">":
        raise ValueError("expected empty signature placeholder")
    contents = signature["/Contents"]
    if isinstance(contents, ByteStringObject):
        original = bytes(contents)
    elif isinstance(contents, TextStringObject):
        original = contents.original_bytes
    else:
        raise ValueError("invalid signature contents")
    if original != bytes(8192):
        raise ValueError("expected empty signature field")
    return a, b, hashlib.sha256(pdf[:a] + pdf[b:]).digest()


def _certificate(data, timestamp):
    certificate = x509.Certificate.load(data, strict=True)
    if certificate.dump() != data:
        raise ValueError("invalid certificate encoding")
    validity = certificate["tbs_certificate"]["validity"]
    start, end = (validity[key].native for key in ("not_before", "not_after"))
    if (not isinstance(start, datetime.datetime) or not isinstance(end, datetime.datetime)
            or start.utcoffset() is None or end.utcoffset() is None or not start <= timestamp <= end):
        raise ValueError("certificate expired or not yet valid")
    return certificate


def _signed_data(certificate, certificate_data, key_data, digest):
    private_key = keys.PrivateKeyInfo.load(key_data, strict=True)
    if private_key.dump() != key_data or private_key["private_key_algorithm"]["algorithm"].native != "rsa":
        raise ValueError("unsupported private key")
    attributes = cms.CMSAttributes([
        cms.CMSAttribute({"type": "content_type", "values": ["data"]}),
        cms.CMSAttribute({"type": "message_digest", "values": [digest]}),
    ])
    signature = sign_sha256(key_data, certificate_data, attributes.dump())
    signer = cms.SignerInfo({
        "version": "v1",
        "sid": {"issuer_and_serial_number": {"issuer": certificate.issuer, "serial_number": certificate.serial_number}},
        "digest_algorithm": {"algorithm": "sha256"},
        "signed_attrs": attributes,
        "signature_algorithm": {"algorithm": "sha256_rsa"},
        "signature": signature,
    })
    signed = cms.SignedData({
        "version": "v1",
        "digest_algorithms": [{"algorithm": "sha256"}],
        "encap_content_info": {"content_type": "data"},
        "certificates": [certificate],
        "signer_infos": [signer],
    })
    return cms.ContentInfo({"content_type": "signed_data", "content": signed}).dump()


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "certificate_base64", "pkcs8_der_base64", "reference_time"}:
        raise ValueError("unexpected fields")
    pdf = _decode(request["pdf_base64"], 38000)
    certificate_data = _decode(request["certificate_base64"], 4096)
    key_data = _decode(request["pkcs8_der_base64"], 4096)
    timestamp, reference = _date(request["reference_time"])
    try:
        certificate = _certificate(certificate_data, timestamp)
        a, b, digest = _prepared_pdf(pdf, reference)
        encoded = _signed_data(certificate, certificate_data, key_data, digest)
        if len(encoded) > 8192:
            raise ValueError("CMS exceeds placeholder")
        gap = b"<" + encoded.ljust(8192, b"\x00").hex().encode("ascii") + b">"
        result = pdf[:a] + gap + pdf[b:]
    except (PyPdfError, ValueError, TypeError, AttributeError, KeyError, IndexError,
            OverflowError, RecursionError, OSError, NotImplementedError, RuntimeError) as error:
        raise ValueError("malformed or unsupported signing request") from error
    return {"pdf_base64": base64.b64encode(result).decode("ascii")}
