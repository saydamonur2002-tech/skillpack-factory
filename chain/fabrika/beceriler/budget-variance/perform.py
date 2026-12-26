def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("budget", "actual"))
    budget = _integer(request["budget"], -1000000000, 1000000000)
    actual = _integer(request["actual"], -1000000000, 1000000000)
    return {"variance": budget - actual}
