def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("command", "allowed"))
    command = _string(request["command"], 64, 1)
    allowed = [_string(value, 64, 1) for value in _array(request["allowed"], 100)]
    if len(set(allowed)) != len(allowed):
        raise ValueError("duplicate allowed commands")
    return {"allowed": command in allowed}
