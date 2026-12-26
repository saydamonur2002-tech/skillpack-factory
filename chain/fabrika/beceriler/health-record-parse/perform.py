import datetime
import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 2048)
    match = re.fullmatch(r"id=([A-Za-z0-9_-]{1,64});date=([0-9]{4}-[0-9]{2}-[0-9]{2});type=([A-Za-z0-9_-]{1,64})", text)
    if match is None:
        raise ValueError("invalid record")
    identity, date, record_type = match.groups()
    datetime.date.fromisoformat(date)
    return {"id": identity, "date": date, "type": record_type}
