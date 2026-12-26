import re
from decimal import Decimal


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("xyz",))
    text = _string(request["xyz"], 4096).replace("\r\n", "\n")
    if "\r" in text:
        raise ValueError("invalid line separators")
    lines = text.removesuffix("\n").split("\n")
    if len(lines) < 2 or re.fullmatch(r"[0-9]+", lines[0]) is None:
        raise ValueError("invalid XYZ header")
    digits = lines[0].lstrip("0") or "0"
    if len(digits) > 2:
        raise ValueError("invalid atom count")
    count = int(digits)
    if not 1 <= count <= 50 or len(lines) != count + 2:
        raise ValueError("invalid atom count")
    _string(lines[1], 256)
    decimal_pattern = r"[+-]?[0-9]+(?:\.[0-9]{1,6})?"
    atom_pattern = r"([A-Z][a-z]?)[ \t]+(" + decimal_pattern + r")[ \t]+(" + decimal_pattern + r")[ \t]+(" + decimal_pattern + r")"
    atoms = []
    for line in lines[2:]:
        match = re.fullmatch(atom_pattern, line)
        if match is None:
            raise ValueError("invalid atom line")
        element, x, y, z = match.groups()
        if any(abs(Decimal(value)) > 10000 for value in (x, y, z)):
            raise ValueError("coordinate out of range")
        atoms.append({"element": element, "x": x, "y": y, "z": z})
    return {"atoms": atoms}
