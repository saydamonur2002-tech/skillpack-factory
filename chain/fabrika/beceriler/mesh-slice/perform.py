from fractions import Fraction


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


def _vertex(value):
    return tuple(_integer(coord, -1000, 1000) for coord in _array(value, 3, 3))


def perform(request):
    _fields(request, ("triangles", "z"))
    z = _integer(request["z"], -1000, 1000)
    segments = []
    for triangle in _array(request["triangles"], 100):
        vertices = [_vertex(vertex) for vertex in _array(triangle, 3, 3)]
        if any(vertex[2] == z for vertex in vertices):
            raise ValueError("vertex lies on plane")
        points = []
        for left, right in zip(vertices, vertices[1:] + vertices[:1]):
            if (left[2] < z) != (right[2] < z):
                proportion = Fraction(z - left[2], right[2] - left[2])
                points.append([str(left[index] + proportion * (right[index] - left[index]))
                               for index in (0, 1)])
        if points:
            segments.append(points)
    return {"segments": segments}
