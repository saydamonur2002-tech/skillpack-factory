import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("field", "value"))
    field = _string(request["field"], 64, 1)
    value = _string(request["value"], 1024)
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,63}", field) is None:
        raise ValueError("invalid field name")
    return {"sql": "SELECT * FROM records WHERE " + field + " = ?", "parameters": [value]}
