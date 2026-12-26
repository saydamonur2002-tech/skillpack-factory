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


def _filter_names(values):
    return None if values is None else _names(values)


def _seconds(frame):
    # UTC arithmetic is independent of the local DST offset.
    return frame.stop.to("utc").int_timestamp - frame.start.to("utc").int_timestamp


def perform(request):
    _fields(request, ("frames", "from_day", "to_day", "projects", "tags"))
    frames = _frames(request["frames"])
    from_day, to_day = _interval(request["from_day"], request["to_day"])
    if from_day % 86400 or to_day % 86400:
        raise ValueError("day bounds must be UTC midnight")
    projects = _filter_names(request["projects"])
    tags = _filter_names(request["tags"])
    # Watson.report treats empty filters as unrestricted. Evaluate full
    # day-span containment on UTC epochs to avoid local time zone effects.
    by_project = {}
    end = to_day + 86400
    for frame in frames.filter(projects=projects or None, tags=tags or None):
        start = frame.start.to("utc").int_timestamp
        stop = frame.stop.to("utc").int_timestamp
        if start >= from_day and stop < end:
            by_project.setdefault(frame.project, []).append(frame)

    project_reports = []
    total = 0
    for project in sorted(by_project):
        project_frames = by_project[project]
        seconds = sum(_seconds(frame) for frame in project_frames)
        total += seconds
        tags_to_print = sorted({tag for frame in project_frames for tag in frame.tags
                                if not tags or tag in tags})
        tag_reports = []
        for tag in tags_to_print:
            tag_seconds = sum(_seconds(frame) for frame in project_frames if tag in frame.tags)
            tag_reports.append({"tag": tag, "seconds": tag_seconds})
        project_reports.append({"project": project, "seconds": seconds, "tags": tag_reports})

    return {"from_day": from_day, "to_day": to_day, "total_seconds": total,
            "projects": project_reports}
