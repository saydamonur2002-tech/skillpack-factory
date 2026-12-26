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
    _fields(request, ("notes", "divisions"))
    notes = _notes(request["notes"])
    divisions = _integer(request["divisions"], 1, 1000)
    chunks = ['<score-partwise version="4.0"><part-list><score-part id="P1"><part-name>Music</part-name></score-part></part-list><part id="P1"><measure number="1"><attributes>'
              f'<divisions>{divisions}</divisions></attributes>']
    for note in notes:
        chunks.append(f"<note><pitch><step>{note['step']}</step><octave>{note['octave']}</octave></pitch><duration>{note['duration']}</duration></note>")
    chunks.append("</measure></part></score-partwise>")
    return {"xml": "".join(chunks)}
