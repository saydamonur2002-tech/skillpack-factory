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
    _fields(request, ("points", "closed"))
    if not isinstance(request["closed"], bool):
        raise ValueError("closed must be boolean")
    points = [[_integer(value, -10000, 10000) for value in _array(point, 2, 2)]
              for point in _array(request["points"], 100, 1)]
    x, y = points[0]
    commands = [f"M {x} {y}"]
    commands.extend(f"L {px} {py}" for px, py in points[1:])
    if request["closed"]:
        commands.append("Z")
    return {"d": " ".join(commands)}
