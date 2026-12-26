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
    _fields(request, ("xs", "ys"))
    xs = [_integer(value, -10000, 10000) for value in _array(request["xs"], 100, 2)]
    ys = [_integer(value, -10000, 10000) for value in _array(request["ys"], len(xs), len(xs))]
    if any(left >= right for left, right in zip(xs, xs[1:])):
        raise ValueError("x values must increase")
    twice = sum((xs[i + 1] - xs[i]) * (ys[i] + ys[i + 1]) for i in range(len(xs) - 1))
    return {"integral": _fixed(Fraction(twice, 2), 1)}
