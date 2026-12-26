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
    _fields(request, ("events",))
    counts = dict.fromkeys(("debug", "info", "warning", "error", "critical"), 0)
    for event in _array(request["events"], 1000):
        _fields(event, ("level", "message"))
        level = event["level"]
        if not isinstance(level, str) or level not in counts:
            raise ValueError("invalid level")
        _string(event["message"], 512)
        counts[level] += 1
    return {"counts": counts}
