from decimal import Decimal, localcontext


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


def _translate(value, offset, limit):
    with localcontext() as context:
        context.prec = 400
        result = Decimal(str(value)) + Decimal(str(offset))
    if not -limit <= result <= limit:
        raise ValueError("translated coordinate out of bounds")
    return int(result) if result == result.to_integral_value() else float(result)


def perform(request):
    _fields(request, ("geometry", "dx", "dy"))
    kind, points = _geometry(request["geometry"])
    dx = _number(request["dx"], -180, 180)
    dy = _number(request["dy"], -90, 90)
    moved = [[_translate(x, dx, 180), _translate(y, dy, 90)] for x, y in points]
    return {"geometry": {"type": kind, "coordinates": moved[0] if kind == "Point" else moved}}
