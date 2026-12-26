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
    _fields(request, ("document_xml", "width_twips", "height_twips"))
    root, body = _document(request["document_xml"])
    width = _integer(request["width_twips"], 1, 31680)
    height = _integer(request["height_twips"], 1, 31680)
    sections = body.findall(_w("sectPr"))
    if len(sections) > 1:
        raise ValueError("duplicate section")
    if sections:
        section = sections[0]
        if list(body)[-1] is not section:
            body.remove(section)
            body.append(section)
    else:
        section = ET.SubElement(body, _w("sectPr"))
    sizes = section.findall(_w("pgSz"))
    if len(sizes) > 1:
        raise ValueError("duplicate page size")
    if sizes:
        size = sizes[0]
    else:
        size = ET.Element(_w("pgSz"))
        section.insert(0, size)
    size.set(_w("w"), str(width))
    size.set(_w("h"), str(height))
    return {"document_xml": _serialize(root)}
