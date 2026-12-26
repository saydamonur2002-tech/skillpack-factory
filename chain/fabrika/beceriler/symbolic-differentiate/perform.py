def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def perform(request):
    _fields(request, ("coefficients",))
    coefficients = [_integer(value, -100000, 100000) for value in _array(request["coefficients"], 20, 1)]
    return {"coefficients": [index * coefficient for index, coefficient in enumerate(coefficients) if index] or [0]}
