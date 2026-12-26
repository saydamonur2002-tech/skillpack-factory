import base64
import binascii
import datetime
import hashlib
import hmac
import re
from io import BytesIO

from asn1crypto import cms, x509
from pypdf import PdfReader
from pypdf.errors import PyPdfError
from pypdf.generic import ArrayObject, ByteStringObject, DictionaryObject, NumberObject, TextStringObject


def _decode(value, maximum):
    if not isinstance(value, str) or len(value) > 4 * ((maximum + 2) // 3):
        raise ValueError("invalid Base64")
    try:
        data = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64") from error
    if not 1 <= len(data) <= maximum or base64.b64encode(data).decode("ascii") != value:
        raise ValueError("invalid Base64 or decoded length")
    return data


def _time(value):
    if not isinstance(value, str) or re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", value) is None:
        raise ValueError("invalid reference time")
    return datetime.datetime.fromisoformat(value[:-1]).replace(tzinfo=datetime.timezone.utc)


def _certificate(data):
    certificate = x509.Certificate.load(data, strict=True)
    if certificate.dump() != data:
        raise ValueError("noncanonical certificate")
    # Read required X.509 fields, forcing lazy parsing of those components.
    validity = certificate["tbs_certificate"]["validity"]
    start, end = (validity[key].native for key in ("not_before", "not_after"))
    if not isinstance(start, datetime.datetime) or not isinstance(end, datetime.datetime):
        raise ValueError("invalid certificate validity")
    if start.utcoffset() is None or end.utcoffset() is None or start > end:
        raise ValueError("invalid certificate validity")
    return certificate, start.astimezone(datetime.timezone.utc), end.astimezone(datetime.timezone.utc)


def _signature_field(reader):
    root = reader.trailer["/Root"]
    form = root["/AcroForm"]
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
        children = field.get("/Kids", ArrayObject()).get_object()
        if not isinstance(children, ArrayObject):
            raise ValueError("invalid field children")

        # A terminal field may have separate widget annotations as children.
        # Those annotations are part of the same field, not extra fields.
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
    if len(signatures) != 1:
        raise ValueError("expected exactly one signature field")
    signature = signatures[0]["/V"]
    if not isinstance(signature, DictionaryObject) or signature.get("/SubFilter") != "/adbe.pkcs7.detached":
        raise ValueError("unsupported signature dictionary")
    return signature


def _pdf_contents(pdf):
    if not pdf.startswith(b"%PDF-"):
        raise ValueError("invalid PDF header")
    reader = PdfReader(BytesIO(pdf), strict=True)
    signature = _signature_field(reader)
    byte_range = signature["/ByteRange"]
    if (not isinstance(byte_range, ArrayObject) or len(byte_range) != 4
            or any(not isinstance(value, NumberObject) or value < 0 for value in byte_range)):
        raise ValueError("invalid byte range")
    zero, a, b, c = byte_range
    if zero != 0 or not a < b or b + c != len(pdf):
        raise ValueError("invalid byte range")
    gap = pdf[a:b]
    if re.fullmatch(rb"<(?:[0-9A-Fa-f]{2})+>", gap) is None:
        raise ValueError("invalid signature gap")
    data = bytes.fromhex(gap[1:-1].decode("ascii"))

    contents = signature["/Contents"]
    if isinstance(contents, ByteStringObject):
        field_data = bytes(contents)
    elif isinstance(contents, TextStringObject):
        field_data = contents.original_bytes
    else:
        raise ValueError("invalid signature contents")
    if field_data != data:
        raise ValueError("signature gap differs from field contents")
    return data, hashlib.sha256(pdf[:a] + pdf[b:]).digest()


def _one_attribute(attributes, name):
    matches = [attribute for attribute in attributes if attribute["type"].native == name]
    if len(matches) != 1 or len(matches[0]["values"]) != 1:
        raise ValueError("missing or duplicate signed attribute")
    return matches[0]["values"][0].native


def _cms(data):
    info = cms.ContentInfo.load(data, strict=False)
    encoded = info.dump()
    if not data.startswith(encoded) or any(data[len(encoded):]):
        raise ValueError("invalid CMS padding")
    if info["content_type"].native != "signed_data":
        raise ValueError("expected signed data")
    signed = info["content"]
    content = signed["encap_content_info"]
    if content["content_type"].native != "data" or content["content"].native is not None:
        raise ValueError("expected detached data")
    algorithms = signed["digest_algorithms"]
    signers = signed["signer_infos"]
    if len(algorithms) != 1 or algorithms[0]["algorithm"].native != "sha256" or len(signers) != 1:
        raise ValueError("unsupported digest or signer count")
    signer = signers[0]
    if (signer["sid"].name != "issuer_and_serial_number"
            or signer["digest_algorithm"]["algorithm"].native != "sha256"
            or signer["signature_algorithm"]["algorithm"].native not in ("rsassa_pkcs1v15", "sha256_rsa")):
        raise ValueError("unsupported signer")
    identity = signer["sid"].chosen
    attributes = signer["signed_attrs"]
    if _one_attribute(attributes, "content_type") != "data":
        raise ValueError("invalid content type attribute")
    digest = _one_attribute(attributes, "message_digest")
    if not isinstance(digest, bytes) or len(digest) != 32:
        raise ValueError("invalid message digest attribute")
    attribute_der = attributes.dump()
    if not attribute_der or attribute_der[0] != 0xA0:
        raise ValueError("invalid signed attributes encoding")
    attribute_hash = hashlib.sha256(b"\x31" + attribute_der[1:]).digest()
    signature = signer["signature"].native
    included = [choice.chosen.dump() for choice in signed["certificates"]
                if choice.name == "certificate"]
    return identity, included, digest, attribute_hash, signature


def _rsa_key(certificate):
    public_key = certificate.public_key
    if public_key["algorithm"]["algorithm"].native != "rsa":
        raise ValueError("unsupported public key")
    values = public_key["public_key"].parsed
    modulus = values["modulus"].native
    exponent = values["public_exponent"].native
    if not 2048 <= modulus.bit_length() <= 4096 or exponent < 3 or exponent % 2 == 0:
        raise ValueError("unsupported RSA key")
    return modulus, exponent


def _rsa_verify(modulus, exponent, signature, digest):
    size = (modulus.bit_length() + 7) // 8
    if not isinstance(signature, bytes) or len(signature) != size:
        return False
    number = int.from_bytes(signature, "big")
    if number >= modulus:
        return False
    decoded = pow(number, exponent, modulus).to_bytes(size, "big")
    digest_info = bytes.fromhex("3031300d060960864801650304020105000420") + digest
    padding = b"\xff" * (size - len(digest_info) - 3)
    expected = b"\x00\x01" + padding + b"\x00" + digest_info
    return hmac.compare_digest(decoded, expected)


def _failure(reason):
    return {"valid": False, "reason": reason}


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "trusted_certificate_base64", "reference_time"}:
        raise ValueError("unexpected fields")
    pdf = _decode(request["pdf_base64"], 20000)
    certificate_data = _decode(request["trusted_certificate_base64"], 4096)
    reference = _time(request["reference_time"])
    try:
        certificate, start, end = _certificate(certificate_data)
        modulus, exponent = _rsa_key(certificate)
        contents, document_hash = _pdf_contents(pdf)
        identity, included, digest, attribute_hash, signature = _cms(contents)
        if (certificate_data not in included or identity["issuer"].dump() != certificate.issuer.dump()
                or identity["serial_number"].native != certificate.serial_number):
            return _failure("untrusted_certificate")
        if not start <= reference <= end:
            return _failure("certificate_time")
        if not hmac.compare_digest(document_hash, digest):
            return _failure("document_digest")
        if not _rsa_verify(modulus, exponent, signature, attribute_hash):
            return _failure("signature")
        return {"valid": True, "reason": "valid"}
    except (PyPdfError, ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError,
            RecursionError, OSError, NotImplementedError) as error:
        raise ValueError("malformed or unsupported PDF signature") from error
