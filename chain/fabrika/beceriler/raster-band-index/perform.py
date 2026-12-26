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


def _fixed(value, places):
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    integer, fraction = divmod(abs(rounded), scale)
    return f"{sign}{integer}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("nir", "red"))
    nir = [_integer(value, 0, 10000) for value in _array(request["nir"], 1000)]
    red = [_integer(value, 0, 10000) for value in _array(request["red"], len(nir), len(nir))]
    result = []
    for first, second in zip(nir, red):
        result.append(_fixed(Fraction(first - second, first + second), 6) if first + second else None)
    return {"ndvi": result}
