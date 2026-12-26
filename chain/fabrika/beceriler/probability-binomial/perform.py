from fractions import Fraction
from math import comb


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
    _fields(request, ("n", "k", "p_basis_points"))
    n = _integer(request["n"], 0, 100)
    k = _integer(request["k"], 0, n)
    points = _integer(request["p_basis_points"], 0, 10000)
    probability = Fraction(points, 10000)
    result = comb(n, k) * probability ** k * (1 - probability) ** (n - k)
    return {"probability": _fixed(result, 8)}
