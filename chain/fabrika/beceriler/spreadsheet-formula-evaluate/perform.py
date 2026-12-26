import re
from decimal import Decimal
from fractions import Fraction


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid number")
    return Fraction(Decimal(str(value)))


def _fixed(value, places):
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    whole, fraction = divmod(abs(rounded), scale)
    return f"{sign}{whole}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("formula", "cells"))
    formula = _string(request["formula"], 256)
    pattern = r"[A-Z]{1,3}[1-9][0-9]{0,5}"
    match = re.fullmatch(r"=(" + pattern + r")([+*/-])(" + pattern + r")", formula)
    if match is None:
        raise ValueError("invalid formula")
    cells = request["cells"]
    if not isinstance(cells, dict) or len(cells) > 100:
        raise ValueError("invalid cells")
    values = {}
    for key, value in cells.items():
        if not isinstance(key, str) or re.fullmatch(pattern, key) is None:
            raise ValueError("invalid cell name")
        values[key] = _number(value, -1000000, 1000000)
    left, operator, right = match.groups()
    if left not in values or right not in values:
        raise ValueError("missing cell")
    a, b = values[left], values[right]
    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    else:
        if b == 0:
            raise ValueError("division by zero")
        result = a / b
    return {"value": _fixed(result, 6)}
