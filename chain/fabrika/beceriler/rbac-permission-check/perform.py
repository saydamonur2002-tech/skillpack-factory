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


def perform(request):
    _fields(request, ("roles", "grants", "permission"))
    roles = {_string(role, 100, 1) for role in _array(request["roles"], 100)}
    permission = _string(request["permission"], 100, 1)
    allowed = False
    for grant in _array(request["grants"], 1000):
        _fields(grant, ("role", "permission"))
        role = _string(grant["role"], 100, 1)
        granted = _string(grant["permission"], 100, 1)
        if role in roles and granted == permission:
            allowed = True
    return {"allowed": allowed}
