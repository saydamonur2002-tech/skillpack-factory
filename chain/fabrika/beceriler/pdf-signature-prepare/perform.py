import base64
import binascii
import datetime
import re
from io import BytesIO

from pypdf import PdfReader, PdfWriter
from pypdf.errors import PyPdfError
from pypdf.generic import (ArrayObject, ByteStringObject, DictionaryObject, NameObject,
                           NumberObject, RectangleObject, TextStringObject)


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
    datetime.datetime.fromisoformat(value[:-1])
    return "D:" + value.replace("-", "").replace(":", "").replace("T", "")


def _check_form(root):
    if "/AcroForm" not in root:
        return
    form = root["/AcroForm"]
    if not isinstance(form, DictionaryObject):
        raise ValueError("invalid AcroForm")
    fields = form["/Fields"] if "/Fields" in form else ArrayObject()
    if not isinstance(fields, ArrayObject):
        raise ValueError("invalid form fields")
    pending = list(fields)
    visited = set()
    while pending:
        field = pending.pop().get_object()
        if not isinstance(field, DictionaryObject) or id(field) in visited:
            raise ValueError("malformed form field tree")
        visited.add(id(field))
        if field.get("/FT") == "/Sig" or field.get("/T") == "SkillPackSignature":
            raise ValueError("existing signature or reserved field name")
        if "/Kids" in field:
            children = field["/Kids"]
            if not isinstance(children, ArrayObject):
                raise ValueError("invalid field children")
            pending.extend(children)


def _prepare(pdf, reference):
    if not pdf.startswith(b"%PDF-"):
        raise ValueError("invalid PDF header")
    reader = PdfReader(BytesIO(pdf), strict=True)
    if reader.is_encrypted or not 1 <= len(reader.pages) <= 64:
        raise ValueError("encrypted PDF or invalid page count")
    _check_form(reader.trailer["/Root"])
    writer = PdfWriter(clone_from=reader)
    signature = writer._add_object(DictionaryObject({
        NameObject("/Type"): NameObject("/Sig"),
        NameObject("/Filter"): NameObject("/Adobe.PPKLite"),
        NameObject("/SubFilter"): NameObject("/adbe.pkcs7.detached"),
        NameObject("/ByteRange"): ArrayObject([NumberObject(value) for value in (0, 1111111111, 2222222222, 3333333333)]),
        NameObject("/Contents"): ByteStringObject(bytes(8192)),
        NameObject("/M"): TextStringObject(reference),
    }))
    page = writer.pages[0]
    widget = writer._add_object(DictionaryObject({
        NameObject("/Type"): NameObject("/Annot"),
        NameObject("/Subtype"): NameObject("/Widget"),
        NameObject("/FT"): NameObject("/Sig"),
        NameObject("/T"): TextStringObject("SkillPackSignature"),
        NameObject("/Rect"): RectangleObject([0, 0, 0, 0]),
        NameObject("/F"): NumberObject(132),
        NameObject("/V"): signature,
        NameObject("/P"): page.indirect_reference,
    }))
    if "/Annots" not in page:
        page[NameObject("/Annots")] = ArrayObject()
    annotations = page["/Annots"]
    if not isinstance(annotations, ArrayObject):
        raise ValueError("invalid page annotations")
    annotations.append(widget)

    root = writer.root_object
    if "/AcroForm" not in root:
        form = DictionaryObject({
            NameObject("/Fields"): ArrayObject([widget]),
            NameObject("/SigFlags"): NumberObject(3),
        })
        root[NameObject("/AcroForm")] = writer._add_object(form)
    else:
        form = root["/AcroForm"]
        if "/Fields" not in form:
            form[NameObject("/Fields")] = ArrayObject()
        form["/Fields"].append(widget)
        form[NameObject("/SigFlags")] = NumberObject(3)

    stream = BytesIO()
    writer.write(stream)
    prepared = stream.getvalue()
    marker = b"/ByteRange [ 0 1111111111 2222222222 3333333333 ]"
    gap = b"<" + b"0" * 16384 + b">"
    if len(prepared) > 38000 or prepared.count(marker) != 1 or prepared.count(gap) != 1:
        raise ValueError("invalid or ambiguous serialized signature placeholder")
    a = prepared.index(gap)
    b = a + len(gap)
    c = len(prepared) - b
    replacement = f"/ByteRange [ 0 {a:10d} {b:10d} {c:10d} ]".encode("ascii")
    return prepared.replace(marker, replacement, 1)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "reference_time"}:
        raise ValueError("unexpected fields")
    pdf = _decode(request["pdf_base64"], 20000)
    reference = _date(request["reference_time"])
    try:
        prepared = _prepare(pdf, reference)
    except (PyPdfError, ValueError, TypeError, AttributeError, KeyError, IndexError,
            OverflowError, RecursionError, OSError, NotImplementedError) as error:
        raise ValueError("malformed or unsupported PDF") from error
    return {"pdf_base64": base64.b64encode(prepared).decode("ascii")}
