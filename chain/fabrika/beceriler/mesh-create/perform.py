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
    _fields(request, ("vertices", "faces"))
    vertices = [_vector(value) for value in _array(request["vertices"], 100, 3)]
    lines = [f"v {x} {y} {z}\n" for x, y, z in vertices]
    for face in _array(request["faces"], 200):
        indices = [_integer(value, 0, len(vertices) - 1) for value in _array(face, 3, 3)]
        if len(set(indices)) != 3:
            raise ValueError("duplicate face vertex")
        i, j, k = indices
        lines.append(f"f {i + 1} {j + 1} {k + 1}\n")
    return {"obj": "".join(lines)}
