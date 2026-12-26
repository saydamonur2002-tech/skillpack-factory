def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("zoom", "x", "y"))
    zoom = _integer(request["zoom"], 0, 22)
    limit = (1 << zoom) - 1
    x = _integer(request["x"], 0, limit)
    y = _integer(request["y"], 0, limit)
    digits = []
    for bit in range(zoom - 1, -1, -1):
        digits.append(str(((x >> bit) & 1) + 2 * ((y >> bit) & 1)))
    return {"quadkey": "".join(digits)}
