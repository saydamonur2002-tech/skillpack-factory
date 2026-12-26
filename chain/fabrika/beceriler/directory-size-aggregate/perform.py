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


def perform(request):
    _fields(request, ("files",))
    totals = {}
    for item in _array(request["files"], 1000):
        _fields(item, ("directory", "bytes"))
        directory = _string(item["directory"], 128, 1)
        size = _integer(item["bytes"], 0, 1000000000)
        totals[directory] = totals.get(directory, 0) + size
    return {"directories": [{"directory": directory, "bytes": totals[directory]}
                            for directory in sorted(totals)]}
