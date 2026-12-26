def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def perform(request):
    _fields(request, ("intervals",))
    total = 0
    for item in _array(request["intervals"], 1000):
        _fields(item, ("watts", "seconds"))
        watts = _integer(item["watts"], 0, 1000000)
        seconds = _integer(item["seconds"], 0, 86400)
        total += watts * seconds
    return {"watt_seconds": total}
