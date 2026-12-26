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


def _fixed(value, places):
    # Round the exact rational decimal with ties to the even integer.
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    integer, fraction = divmod(abs(rounded), scale)
    return f"{sign}{integer}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("density", "velocity", "length", "viscosity"))
    density = _number(request["density"], 0.001, 10000)
    velocity = _number(request["velocity"], 0, 10000)
    length = _number(request["length"], 0.001, 10000)
    viscosity = _number(request["viscosity"], 0.001, 10000)
    return {"reynolds": _fixed(density * velocity * length / viscosity, 3)}
