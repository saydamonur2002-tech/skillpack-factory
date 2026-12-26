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


def perform(request):
    _fields(request, ("text", "advances", "default_advance"))
    text = _string(request["text"], 1024)
    default = _integer(request["default_advance"], 0, 10000)
    advances = request["advances"]
    if not isinstance(advances, dict) or len(advances) > 100:
        raise ValueError("invalid advances")
    widths = {}
    for key, value in advances.items():
        _string(key, 1, 1)
        widths[key] = _integer(value, 0, 10000)
    return {"advance": sum(widths.get(char, default) for char in text)}
