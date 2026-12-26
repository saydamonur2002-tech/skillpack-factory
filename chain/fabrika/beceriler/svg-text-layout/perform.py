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


def _valid_xml(text):
    return all(code in (9, 10, 13) or 32 <= code <= 0xD7FF
               or 0xE000 <= code <= 0xFFFD or 0x10000 <= code <= 0x10FFFF
               for code in map(ord, text))


def perform(request):
    _fields(request, ("x", "y", "text"))
    x = _integer(request["x"], -10000, 10000)
    y = _integer(request["y"], -10000, 10000)
    text = _string(request["text"], 512)
    if not _valid_xml(text):
        raise ValueError("invalid XML characters")
    escaped = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return {"svg": f'<text x="{x}" y="{y}">{escaped}</text>'}
