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
    _fields(request, ("samples", "threshold"))
    samples = _samples(request["samples"])
    threshold = _integer(request["threshold"], 0, 32767)
    return {"samples": [0 if abs(sample) < threshold else sample for sample in samples]}
