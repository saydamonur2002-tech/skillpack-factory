import datetime
import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _timestamp(value):
    if re.fullmatch(r"[0-9]{8}T[0-9]{6}Z", value) is None:
        raise ValueError("invalid UTC date")
    parts = [value[:4], value[4:6], value[6:8], value[9:11], value[11:13], value[13:15]]
    return datetime.datetime(*(int(part) for part in parts))


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 4096).replace("\r\n", "\n")
    if "\r" in text:
        raise ValueError("invalid line separators")
    lines = text.removesuffix("\n").split("\n")
    if (len(lines) != 6 or lines[0] != "BEGIN:VEVENT" or lines[-1] != "END:VEVENT"
            or not all(line.startswith(prefix) for line, prefix in zip(
                lines[1:5], ("UID:", "DTSTART:", "DTEND:", "SUMMARY:")))):
        raise ValueError("invalid event")
    uid = _string(lines[1][4:], 128, 1)
    start, end = lines[2][8:], lines[3][6:]
    if _timestamp(end) < _timestamp(start):
        raise ValueError("end precedes start")
    summary = _string(lines[4][8:], 256, 1)
    return {"uid": uid, "start": start, "end": end, "summary": summary}
