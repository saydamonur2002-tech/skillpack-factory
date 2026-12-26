import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid number")
    return value


def perform(request):
    _fields(request, ("atoms",))
    atoms = _array(request["atoms"], 100, 1)
    counts = {}
    for atom in atoms:
        _fields(atom, ("element", "x", "y", "z"))
        element = atom["element"]
        if not isinstance(element, str) or re.fullmatch(r"[A-Z][a-z]?", element) is None:
            raise ValueError("invalid element")
        for key in ("x", "y", "z"):
            _number(atom[key], -10000, 10000)
        counts[element] = counts.get(element, 0) + 1
    return {"atom_count": len(atoms), "element_counts": counts}
