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


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _xml_text(value, maximum):
    text = _string(value, maximum)
    if not all(code in (9, 10, 13) or 32 <= code <= 0xD7FF
               or 0xE000 <= code <= 0xFFFD or 0x10000 <= code <= 0x10FFFF
               for code in map(ord, text)):
        raise ValueError("invalid XML characters")
    return text


_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def _p(tag):
    return "{" + _P + "}" + tag


def _a(tag):
    return "{" + _A + "}" + tag


def _slide(request):
    value = _string(request["slide_xml"], 8192)
    if re.search(r"<!DOCTYPE|<!ENTITY", value, re.IGNORECASE):
        raise ValueError("forbidden XML declaration")
    try:
        root = ET.fromstring(value)
    except (ET.ParseError, LookupError) as error:
        raise ValueError("invalid slide XML") from error
    common = root.findall(_p("cSld"))
    if root.tag != _p("sld") or len(common) != 1:
        raise ValueError("invalid slide")
    trees = common[0].findall(_p("spTree"))
    if len(trees) != 1:
        raise ValueError("invalid shape tree")
    shape_id = _integer(request["shape_id"], 2, 65535)
    for entry in root.iter(_p("cNvPr")):
        identity = entry.get("id", "")
        if re.fullmatch(r"\+?[0-9]+", identity) and (identity.lstrip("+0") or "0") == str(shape_id):
            raise ValueError("duplicate shape id")
    return root, trees[0], str(shape_id)


def _geometry(parent, request):
    x, y = [_integer(request[key], 0, 10000000) for key in ("x", "y")]
    width, height = [_integer(request[key], 1, 10000000) for key in ("width", "height")]
    properties = ET.SubElement(parent, _p("spPr"))
    transform = ET.SubElement(properties, _a("xfrm"))
    ET.SubElement(transform, _a("off"), {"x": str(x), "y": str(y)})
    ET.SubElement(transform, _a("ext"), {"cx": str(width), "cy": str(height)})
    geometry = ET.SubElement(properties, _a("prstGeom"), {"prst": "rect"})
    ET.SubElement(geometry, _a("avLst"))


def _serialize(root):
    for prefix, namespace in (("p", _P), ("a", _A), ("r", _R)):
        ET.register_namespace(prefix, namespace)
    return ET.tostring(root, encoding="unicode", short_empty_elements=True)


def perform(request):
    _fields(request, ("slide_xml", "text", "x", "y", "width", "height", "shape_id"))
    root, tree, identity = _slide(request)
    text = _xml_text(request["text"], 256)
    shape = ET.SubElement(tree, _p("sp"))
    properties = ET.SubElement(shape, _p("nvSpPr"))
    ET.SubElement(properties, _p("cNvPr"), {"id": identity, "name": "Text " + identity})
    ET.SubElement(properties, _p("cNvSpPr"), {"txBox": "1"})
    ET.SubElement(properties, _p("nvPr"))
    _geometry(shape, request)
    body = ET.SubElement(shape, _p("txBody"))
    ET.SubElement(body, _a("bodyPr"))
    ET.SubElement(body, _a("lstStyle"))
    paragraph = ET.SubElement(body, _a("p"))
    run = ET.SubElement(paragraph, _a("r"))
    ET.SubElement(run, _a("t")).text = text
    return {"slide_xml": _serialize(root)}
