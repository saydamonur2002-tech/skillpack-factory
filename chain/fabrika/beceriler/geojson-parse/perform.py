def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid coordinate")
    return value


def _point(point):
    longitude, latitude = _array(point, 2, 2)
    return [_number(longitude, -180, 180), _number(latitude, -90, 90)]


def _geometry(value):
    _fields(value, ("type", "coordinates"))
    kind = value["type"]
    if kind == "Point":
        points = [_point(value["coordinates"])]
    elif kind == "LineString":
        points = [_point(point) for point in _array(value["coordinates"], 100, 2)]
    else:
        raise ValueError("unsupported geometry")
    return kind, points


def perform(request):
    _fields(request, ("geojson",))
    kind, points = _geometry(request["geojson"])
    return {"geometry_type": kind, "coordinates": points}
