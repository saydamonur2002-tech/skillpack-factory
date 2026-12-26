def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("x1", "y1", "x2", "y2"))
    x1, y1, x2, y2 = [_integer(request[key], -10000, 10000) for key in ("x1", "y1", "x2", "y2")]
    return {"svg": f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black"/>'}
