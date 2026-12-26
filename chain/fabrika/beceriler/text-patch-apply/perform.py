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
    _fields(request, ("text", "edits"))
    text = _string(request["text"], 4096)
    chunks = []
    previous_start, previous_end = -1, 0
    for edit in _array(request["edits"], 100):
        _fields(edit, ("start", "end", "replacement"))
        start = _integer(edit["start"], 0, len(text))
        end = _integer(edit["end"], start, len(text))
        replacement = _string(edit["replacement"], 1024)
        if start <= previous_start or start < previous_end:
            raise ValueError("unsorted or overlapping edits")
        chunks.extend((text[previous_end:start], replacement))
        previous_start, previous_end = start, end
    chunks.append(text[previous_end:])
    return {"text": "".join(chunks)}
