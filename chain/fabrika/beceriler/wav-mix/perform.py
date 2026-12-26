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


def _samples(value, maximum=2000):
    return [_integer(sample, -32768, 32767) for sample in _array(value, maximum)]


def perform(request):
    _fields(request, ("left", "right"))
    left, right = _samples(request["left"]), _samples(request["right"])
    if len(left) != len(right):
        raise ValueError("sample counts differ")
    return {"samples": [max(-32768, min(32767, a + b)) for a, b in zip(left, right)]}
