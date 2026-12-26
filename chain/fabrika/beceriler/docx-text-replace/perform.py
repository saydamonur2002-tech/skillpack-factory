import re
import xml.etree.ElementTree as ET


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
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


def perform(request):
    _fields(request, ("document_xml", "old", "new"))
    root, body = _document(request["document_xml"])
    old = _string(request["old"], 128, 1)
    new = _string(request["new"], 256)
    count = 0
    for node in body.iter(_w("t")):
        if node.text is not None:
            count += node.text.count(old)
            node.text = node.text.replace(old, new)
    return {"document_xml": _serialize(root), "replacements": count}
