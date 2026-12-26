from fractions import Fraction


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _fixed(value, places):
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    integer, fraction = divmod(abs(rounded), scale)
    return f"{sign}{integer}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("a", "b"))
    a = _integer(request["a"], -100000, 100000)
    b = _integer(request["b"], -100000, 100000)
    if a == 0:
        raise ValueError("zero a coefficient")
    return {"root": _fixed(Fraction(-b, a), 6)}
