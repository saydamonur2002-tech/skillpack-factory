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
    _fields(request, ("opening", "flows"))
    opening = _integer(request["opening"], -1000000000, 1000000000)
    flows = _array(request["flows"], 1000)
    return {"closing": opening + sum(_integer(flow, -1000000000, 1000000000) for flow in flows)}
