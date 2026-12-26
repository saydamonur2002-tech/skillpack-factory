def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("width", "height", "components"))
    width = _integer(request["width"], 1, 10000)
    height = _integer(request["height"], 1, 10000)
    components, ids = [], set()
    for component in _array(request["components"], 100):
        _fields(component, ("id", "x", "y", "width", "height"))
        identity = _string(component["id"], 64, 1)
        if identity in ids:
            raise ValueError("duplicate component")
        ids.add(identity)
        x = _integer(component["x"], 0, width - 1)
        y = _integer(component["y"], 0, height - 1)
        w = _integer(component["width"], 1, width - x)
        h = _integer(component["height"], 1, height - y)
        components.append((identity, x, y, x + w, y + h))
    pairs = []
    for index, (first, x1, y1, x2, y2) in enumerate(components):
        for second, sx1, sy1, sx2, sy2 in components[index + 1:]:
            if max(x1, sx1) < min(x2, sx2) and max(y1, sy1) < min(y2, sy2):
                pairs.append([first, second])
    return {"overlaps": pairs}
