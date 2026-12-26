import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _time(value):
    match = re.fullmatch(r"([0-9]{2}):([0-5][0-9]):([0-5][0-9]),([0-9]{3})", value)
    if match is None:
        raise ValueError("invalid timestamp")
    hours, minutes, seconds, millis = (int(part) for part in match.groups())
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + millis


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 8192).replace("\r\n", "\n")
    if "\r" in text:
        raise ValueError("invalid line separator")
    if not text:
        return {"cues": []}
    blocks = re.split(r"\n\n+", text.rstrip("\n"))
    result, ids = [], set()
    for block in blocks:
        lines = block.split("\n")
        if len(lines) < 3 or re.fullmatch(r"[0-9]+", lines[0]) is None:
            raise ValueError("invalid cue")
        digits = lines[0].lstrip("0") or "0"
        if len(digits) > 7:
            raise ValueError("invalid index")
        index = int(digits)
        if not 1 <= index <= 1000000 or index in ids:
            raise ValueError("invalid or duplicate index")
        times = lines[1].split(" --> ")
        if len(times) != 2:
            raise ValueError("invalid time line")
        start, end = (_time(value) for value in times)
        if end < start or not all(lines[2:]):
            raise ValueError("invalid cue")
        ids.add(index)
        result.append({"index": index, "start_ms": start, "end_ms": end,
                       "text": "\n".join(lines[2:])})
    return {"cues": result}
