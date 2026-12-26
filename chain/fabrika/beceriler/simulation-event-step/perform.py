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


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("time", "events"))
    current = _integer(request["time"], 0, 1000000000)
    ids, events = set(), []
    for event in _array(request["events"], 1000):
        _fields(event, ("time", "id"))
        time = _integer(event["time"], current, 1000000000)
        identity = _string(event["id"], 64, 1)
        if identity in ids:
            raise ValueError("duplicate event ID")
        ids.add(identity)
        events.append({"time": time, "id": identity})
    if not events:
        return {"time": current, "processed": [], "remaining": []}
    first = min(event["time"] for event in events)
    return {"time": first, "processed": [event["id"] for event in events if event["time"] == first],
            "remaining": [event for event in events if event["time"] != first]}
