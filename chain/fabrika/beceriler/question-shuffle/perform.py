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


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _unique(values):
    if len(set(values)) != len(values):
        raise ValueError("duplicate values")
    return values


def perform(request):
    _fields(request, ("items", "seed"))
    items = _unique([_string(value, 128) for value in _array(request["items"], 100)])
    state = _integer(request["seed"], 0, 4294967295)
    for index in range(len(items) - 1, 0, -1):
        state = (1664525 * state + 1013904223) % 4294967296
        target = state % (index + 1)
        items[index], items[target] = items[target], items[index]
    return {"items": items}
