def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("seed", "count"))
    state = _integer(request["seed"], 0, 4294967295)
    count = _integer(request["count"], 0, 1000)
    values = []
    for _ in range(count):
        state = (1664525 * state + 1013904223) % 4294967296
        values.append(state)
    return {"values": values}
