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
    _fields(request, ("force_n", "area_mm2", "extension_mm", "length_mm"))
    force = _number(request["force_n"], -10000, 10000)
    area = _number(request["area_mm2"], 0.001, 10000)
    extension = _number(request["extension_mm"], -10000, 10000)
    length = _number(request["length_mm"], 0.001, 10000)
    return {"stress_mpa": _fixed(force / area, 6), "strain": _fixed(extension / length, 6)}
