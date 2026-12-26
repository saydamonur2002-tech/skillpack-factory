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


def _notes(value, minimum=0):
    notes = []
    for note in _array(value, 100, minimum):
        _fields(note, ("step", "octave", "duration"))
        step = note["step"]
        if step not in ("A", "B", "C", "D", "E", "F", "G"):
            raise ValueError("invalid pitch step")
        notes.append({"step": step, "octave": _integer(note["octave"], 0, 9),
                      "duration": _integer(note["duration"], 1, 1000)})
    return notes


def perform(request):
    _fields(request, ("notes", "index", "duration"))
    notes = _notes(request["notes"], 1)
    index = _integer(request["index"], 0, len(notes) - 1)
    notes[index]["duration"] = _integer(request["duration"], 1, 1000)
    return {"notes": notes}
