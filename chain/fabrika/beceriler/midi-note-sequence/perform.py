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


def _events(value):
    events = []
    for note in _array(value, 100):
        _fields(note, ("pitch", "start", "duration", "velocity"))
        pitch = _integer(note["pitch"], 0, 127)
        start = _integer(note["start"], 0, 1000000)
        duration = _integer(note["duration"], 1, 1000000)
        velocity = _integer(note["velocity"], 1, 127)
        events.append((start, 1, pitch, velocity))
        events.append((start + duration, 0, pitch, 0))
    return sorted(events)


def perform(request):
    _fields(request, ("notes",))
    return {"events": [{"tick": tick, "type": "note_on" if on else "note_off",
                        "pitch": pitch, "velocity": velocity}
                       for tick, on, pitch, velocity in _events(request["notes"])]}
