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


def _name(value):
    if not isinstance(value, str) or not 1 <= len(value) <= 100:
        raise ValueError("invalid name")
    return value


def _names(values):
    if not isinstance(values, list) or len(values) > 100:
        raise ValueError("invalid names")
    names = [_name(value) for value in values]
    if len(set(names)) != len(names):
        raise ValueError("duplicate name")
    return names


def _frames(values):
    if not isinstance(values, list) or len(values) > 100:
        raise ValueError("invalid frames")
    rows = []
    ids = set()
    for value in values:
        _fields(value, ("id", "project", "tags", "start", "stop"))
        frame_id = _name(value["id"])
        if frame_id in ids:
            raise ValueError("duplicate frame ID")
        ids.add(frame_id)
        project = _name(value["project"])
        tags = _names(value["tags"])
        start, stop = _interval(value["start"], value["stop"])
        rows.append((start, stop, project, frame_id, tags, stop))
    return Frames(rows)


def _seconds(frame):
    # UTC arithmetic is independent of the local DST offset.
    return frame.stop.to("utc").int_timestamp - frame.start.to("utc").int_timestamp


def perform(request):
    _fields(request, ("frames",))
    frames = _frames(request["frames"])
    # Watson.report credits the entire frame duration to each tag.
    # Global tag totals sum those credits across projects.
    totals = {}
    for frame in frames:
        seconds = _seconds(frame)
        for tag in frame.tags:
            totals[tag] = totals.get(tag, 0) + seconds
    return {"tags": [{"tag": tag, "seconds": totals[tag]} for tag in sorted(totals)]}
