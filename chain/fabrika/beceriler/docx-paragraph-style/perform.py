import re
import xml.etree.ElementTree as ET


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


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


def _ensure(parent, tag, index):
    existing = parent.findall(_w(tag))
    if len(existing) > 1:
        raise ValueError("duplicate property")
    if existing:
        child = existing[0]
        if list(parent).index(child) != index:
            parent.remove(child)
            parent.insert(index, child)
    else:
        child = ET.Element(_w(tag))
        parent.insert(index, child)
    return child


def perform(request):
    _fields(request, ("document_xml", "index", "style"))
    root, body = _document(request["document_xml"])
    paragraphs = list(body.iter(_w("p")))
    index = _integer(request["index"], 0, len(paragraphs) - 1)
    style = request["style"]
    if not isinstance(style, str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", style) is None:
        raise ValueError("invalid paragraph style")
    properties = _ensure(paragraphs[index], "pPr", 0)
    tag = _ensure(properties, "pStyle", 0)
    tag.set(_w("val"), style)
    return {"document_xml": _serialize(root)}
