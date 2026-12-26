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
    _fields(request, ("intervals",))
    intervals = []
    for interval in _array(request["intervals"], 100):
        _fields(interval, ("start", "end"))
        start = _integer(interval["start"], 0, 4102444800)
        end = _integer(interval["end"], 0, 4102444800)
        if start > end:
            raise ValueError("end precedes start")
        if start < end:
            intervals.append((start, end))
    total = 0
    end = 0
    for start, stop in sorted(intervals):
        if stop > end:
            total += stop - max(start, end)
            end = stop
    return {"seconds": total}
