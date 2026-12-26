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


def perform(request):
    _fields(request, ("points", "feed"))
    feed = _integer(request["feed"], 1, 100000)
    points = [[_integer(value, -100000, 100000) for value in _array(point, 3, 3)]
              for point in _array(request["points"], 100, 1)]
    return {"gcode": "G21\nG90\n" + "".join(f"G1 X{x} Y{y} Z{z} F{feed}\n" for x, y, z in points)}
