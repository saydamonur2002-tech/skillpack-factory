import copy
import re
import xml.etree.ElementTree as ET


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
_WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"


def _w(tag):
    return "{" + _W + "}" + tag


def _document(value):
    if not isinstance(value, str) or len(value) > 8192:
        raise ValueError("invalid document XML")
    if re.search(r"<!DOCTYPE|<!ENTITY", value, re.IGNORECASE):
        raise ValueError("forbidden XML declaration")
    try:
        root = ET.fromstring(value)
    except (ET.ParseError, LookupError) as error:
        raise ValueError("malformed XML") from error
    bodies = root.findall(_w("body"))
    if root.tag != _w("document") or len(bodies) != 1:
        raise ValueError("invalid document structure")
    return root, bodies[0]


def _serialize(root):
    ET.register_namespace("w", _W)
    ET.register_namespace("wp", _WP)
    return ET.tostring(root, encoding="unicode", short_empty_elements=True)


def _validate_paragraph(paragraph):
    allowed = {_w(tag) for tag in ("p", "pPr", "pStyle", "r", "rPr", "t")}
    for element in paragraph.iter():
        if element.tag not in allowed:
            raise ValueError("unsupported element")
        attributes = {_w("val")} if element.tag == _w("pStyle") else (
            {"{http://www.w3.org/XML/1998/namespace}space"} if element.tag == _w("t") else set())
        if not set(element.attrib) <= attributes:
            raise ValueError("unsupported attribute")


def perform(request):
    _fields(request, ("documents",))
    documents = _array(request["documents"], 5, 2)
    parsed = [_document(value) for value in documents]
    if sum(map(len, documents)) > 16384:
        raise ValueError("combined document length")
    merged = ET.Element(_w("document"))
    target = ET.SubElement(merged, _w("body"))
    for _, body in parsed:
        sections = 0
        for child in body:
            if child.tag == _w("sectPr"):
                sections += 1
                if sections > 1:
                    raise ValueError("duplicate section properties")
            elif child.tag == _w("p"):
                _validate_paragraph(child)
                target.append(copy.deepcopy(child))
            else:
                raise ValueError("unsupported body child")
    return {"document_xml": _serialize(merged)}
