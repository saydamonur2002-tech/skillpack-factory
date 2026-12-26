def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError("invalid array")
    return value


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("bindings",))
    seen, duplicates = set(), set()
    for binding in _array(request["bindings"], 100):
        _fields(binding, ("key", "action"))
        key = _string(binding["key"], 64, 1)
        _string(binding["action"], 64, 1)
        if key in seen:
            duplicates.add(key)
        seen.add(key)
    return {"valid": not duplicates, "duplicate_keys": sorted(duplicates)}
