def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _number(value):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not -1000000000 <= value <= 1000000000):
        raise ValueError("invalid number")
    return value


def perform(request):
    _fields(request, ("value", "min", "max"))
    value = _number(request["value"])
    minimum = _number(request["min"])
    maximum = _number(request["max"])
    if minimum > maximum:
        raise ValueError("reversed range")
    return {"within": minimum <= value <= maximum}
