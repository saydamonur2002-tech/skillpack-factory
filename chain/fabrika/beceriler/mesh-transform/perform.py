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


def _vector(value):
    return [_integer(coord, -10000, 10000) for coord in _array(value, 3, 3)]


def perform(request):
    _fields(request, ("vertices", "offset"))
    offset = _vector(request["offset"])
    vertices = [_vector(value) for value in _array(request["vertices"], 100)]
    return {"vertices": [[coord + delta for coord, delta in zip(vertex, offset)]
                         for vertex in vertices]}
