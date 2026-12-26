import re
import xml.etree.ElementTree as ET


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("xml",))
    xml = _string(request["xml"], 4096)
    if re.search(r"<!DOCTYPE|<!ENTITY", xml, flags=re.IGNORECASE):
        raise ValueError("forbidden XML declaration")
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as error:
        raise ValueError("invalid RSS") from error
    if root.tag != "rss" or len(root.findall("channel")) != 1:
        raise ValueError("invalid RSS structure")
    items = []
    for item in root.find("channel").findall("item"):
        result = {}
        for name in ("title", "link"):
            children = item.findall(name)
            if any(len(child) for child in children):
                raise ValueError("nested title or link")
            result[name] = (children[0].text or "") if children else ""
        items.append(result)
    return {"items": items}
