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
              for point in _array(request["points"], 100, 2)]
    pairs = list(zip(points, points[1:]))
    if request["closed"]:
        pairs.append((points[-1], points[0]))
    chunks = ["0\nSECTION\n2\nENTITIES\n"]
    for (x1, y1), (x2, y2) in pairs:
        chunks.append(f"0\nLINE\n8\n0\n10\n{x1}\n20\n{y1}\n11\n{x2}\n21\n{y2}\n")
    chunks.append("0\nENDSEC\n0\nEOF\n")
    return {"dxf": "".join(chunks)}
