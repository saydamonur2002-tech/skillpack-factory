def _fields(value, fields):
    if not isinstance(value, dict) or set(value) != set(fields):
        raise ValueError("unexpected fields")


def _epoch(value):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not 1 <= value <= 4102444800 or value != int(value)):
        raise ValueError("invalid epoch seconds")
    return int(value)


def _interval(start, stop):
    start, stop = _epoch(start), _epoch(stop)
    if stop < start:
        raise ValueError("stop precedes start")
    return start, stop


def _seconds(frame):
    # UTC arithmetic is independent of the local DST offset.
    return frame.stop.to("utc").int_timestamp - frame.start.to("utc").int_timestamp


def perform(request):
    _fields(request, ("start", "stop"))
    start, stop = _interval(request["start"], request["stop"])
    frame = Frame(start, stop, "duration", "duration", tags=[], updated_at=stop)
    return {"seconds": _seconds(frame)}
