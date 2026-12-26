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
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    integer, fraction = divmod(abs(rounded), scale)
    return f"{sign}{integer}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("span_mm", "load_n"))
    span = _number(request["span_mm"], 0.001, 1000000)
    load = _number(request["load_n"], 0, 1000000)
    reaction = _fixed(load / 2, 3)
    return {"reaction_left_n": reaction, "reaction_right_n": reaction,
            "moment_n_mm": _fixed(span * load / 4, 3)}
