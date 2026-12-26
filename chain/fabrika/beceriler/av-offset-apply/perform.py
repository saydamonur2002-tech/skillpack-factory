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
    _fields(request, ("timestamps_ms", "offset_ms"))
    offset = _integer(request["offset_ms"], -1000000000, 1000000000)
    timestamps = [_integer(value, 0, 1000000000) + offset
                  for value in _array(request["timestamps_ms"], 1000)]
    if any(not 0 <= value <= 1000000000 for value in timestamps):
        raise ValueError("shifted timestamps out of bounds")
    return {"timestamps_ms": timestamps}
