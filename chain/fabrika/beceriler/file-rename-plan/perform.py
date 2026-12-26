def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _unique(values):
    if len(set(values)) != len(values):
        raise ValueError("duplicate values")
    return values


def perform(request):
    _fields(request, ("names", "prefix"))
    names = _unique([_string(value, 100, 1) for value in _array(request["names"], 100)])
    prefix = _string(request["prefix"], 20)
    forbidden = ("/", "\\", "\x00")
    if any(char in prefix for char in forbidden):
        raise ValueError("invalid prefix")
    originals = set(names)
    renames = []
    for name in names:
        if name in (".", "..") or any(char in name for char in forbidden):
            raise ValueError("invalid filename")
        target = prefix + name
        if target != name and target in originals:
            raise ValueError("destination conflicts with original name")
        renames.append({"from": name, "to": target})
    return {"renames": renames}
