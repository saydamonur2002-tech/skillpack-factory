import re

def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("id",))
    value = _string(request["id"], 128)
    return {"valid": re.fullmatch(r"[A-Z]{2}-[0-9]{6}", value) is not None}
