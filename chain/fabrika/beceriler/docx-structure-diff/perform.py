import re
import xml.etree.ElementTree as ET


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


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


def perform(request):
    _fields(request, ("before", "after"))
    _, before = _document(request["before"])
    _, after = _document(request["after"])
    tags = {"paragraph_delta": "p", "table_delta": "tbl", "row_delta": "tr", "cell_delta": "tc"}
    return {name: len(list(after.iter(_w(tag)))) - len(list(before.iter(_w(tag))))
            for name, tag in tags.items()}
