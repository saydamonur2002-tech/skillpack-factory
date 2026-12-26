import math


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid number")
    return value


def _fixed(value):
    result = format(value, ".6f")
    return "0.000000" if result == "-0.000000" else result


def perform(request):
    _fields(request, ("length1", "length2", "angle1_deg", "angle2_deg"))
    length1 = _number(request["length1"], 0.001, 1000)
    length2 = _number(request["length2"], 0.001, 1000)
    angle1 = _number(request["angle1_deg"], -360, 360)
    angle2 = _number(request["angle2_deg"], -360, 360)
    first = math.radians(angle1)
    both = math.radians(angle1 + angle2)
    x = length1 * math.cos(first) + length2 * math.cos(both)
    y = length1 * math.sin(first) + length2 * math.sin(both)
    return {"x": _fixed(x), "y": _fixed(y)}
