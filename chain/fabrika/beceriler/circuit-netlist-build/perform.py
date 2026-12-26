import re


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


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("resistors",))
    lines, ids = [], set()
    for resistor in _array(request["resistors"], 100):
        _fields(resistor, ("id", "from", "to", "ohms"))
        identity = _string(resistor["id"], 6, 2)
        source = _string(resistor["from"], 16, 1)
        target = _string(resistor["to"], 16, 1)
        ohms = _integer(resistor["ohms"], 1, 1000000000)
        if re.fullmatch(r"R[0-9]{1,5}", identity) is None or identity in ids:
            raise ValueError("invalid or duplicate resistor ID")
        if (re.fullmatch(r"[A-Za-z0-9_]{1,16}", source) is None
                or re.fullmatch(r"[A-Za-z0-9_]{1,16}", target) is None or source == target):
            raise ValueError("invalid resistor endpoints")
        ids.add(identity)
        lines.append(f"{identity} {source} {target} {ohms}\n")
    return {"netlist": "".join(lines)}
