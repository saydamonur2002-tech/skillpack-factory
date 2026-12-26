def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("x", "y", "scale", "dx", "dy"))
    x, y = [_integer(request[key], -10000, 10000) for key in ("x", "y")]
    scale = _integer(request["scale"], -100, 100)
    dx, dy = [_integer(request[key], -10000, 10000) for key in ("dx", "dy")]
    return {"x": x * scale + dx, "y": y * scale + dy}
