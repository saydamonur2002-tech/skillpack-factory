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


def _cues(value):
    result, ids = [], set()
    for cue in _array(value, 100):
        _fields(cue, ("index", "start_ms", "end_ms", "text"))
        index = _integer(cue["index"], 1, 1000000)
        start = _integer(cue["start_ms"], 0, 359999999)
        end = _integer(cue["end_ms"], start, 359999999)
        text = _string(cue["text"], 2048, 1)
        if index in ids:
            raise ValueError("duplicate cue index")
        ids.add(index)
        result.append({"index": index, "start_ms": start, "end_ms": end, "text": text})
    return result


def _time(value):
    seconds, millis = divmod(value, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"


def perform(request):
    _fields(request, ("cues",))
    chunks = []
    for cue in _cues(request["cues"]):
        text = cue["text"]
        if "\r" in text or not all(text.split("\n")):
            raise ValueError("invalid cue text")
        chunks.append(f"{cue['index']}\n{_time(cue['start_ms'])} --> {_time(cue['end_ms'])}\n{text}\n\n")
    return {"text": "".join(chunks)}
