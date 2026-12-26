import datetime
import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _time(value):
    if not isinstance(value, str) or re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", value) is None:
        raise ValueError("invalid UTC date")
    return datetime.datetime.fromisoformat(value[:-1])


def perform(request):
    _fields(request, ("not_before", "not_after", "as_of"))
    start = _time(request["not_before"])
    end = _time(request["not_after"])
    as_of = _time(request["as_of"])
    if start > end:
        raise ValueError("invalid validity interval")
    status = "not-yet-valid" if as_of < start else "expired" if as_of > end else "valid"
    return {"status": status}
