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


def _coordinates(value):
    return tuple(Fraction(_integer(coord, -1000, 1000)) for coord in _array(value, 2, 2))


def _labels(points, centers):
    return [min(range(len(centers)), key=lambda index:
                sum((p - c) ** 2 for p, c in zip(point, centers[index])))
            for point in points]


def perform(request):
    _fields(request, ("points", "centers", "iterations"))
    points = [_coordinates(point) for point in _array(request["points"], 100, 1)]
    centers = [_coordinates(center) for center in _array(request["centers"], 10, 1)]
    iterations = _integer(request["iterations"], 1, 20)
    for _ in range(iterations):
        groups = [[] for _ in centers]
        for point, label in zip(points, _labels(points, centers)):
            groups[label].append(point)
        centers = [tuple(sum(values) / len(group) for values in zip(*group)) if group else centers[index]
                   for index, group in enumerate(groups)]
    return {"centers": [[str(value) for value in center] for center in centers],
            "labels": _labels(points, centers)}
