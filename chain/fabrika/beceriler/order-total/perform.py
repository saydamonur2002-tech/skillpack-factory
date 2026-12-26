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
    _fields(request, ("lines",))
    total = 0
    for line in _array(request["lines"], 1000):
        _fields(line, ("unit_cents", "quantity"))
        unit = _integer(line["unit_cents"], 0, 1000000)
        quantity = _integer(line["quantity"], 0, 10000)
        total += unit * quantity
    return {"total_cents": total}
