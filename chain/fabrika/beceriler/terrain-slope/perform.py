from decimal import Decimal
from fractions import Fraction


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid number")
    return Fraction(Decimal(str(value)))


def perform(request):
    _fields(request, ("rise", "run"))
    rise = _number(request["rise"], -10000, 10000)
    run = _number(request["run"], 0.001, 10000)
    rounded = round(rise / run * 100000)
    integer, fraction = divmod(abs(rounded), 1000)
    sign = "-" if rounded < 0 else ""
    return {"slope_percent": f"{sign}{integer}.{fraction:03d}"}
