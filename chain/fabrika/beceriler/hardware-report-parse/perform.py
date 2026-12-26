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
    text = _string(request["text"], 4096)
    fields = {}
    for line in text.split("\n"):
        match = re.fullmatch(r"([A-Za-z0-9_]{1,64})=(.{0,256})", line.removesuffix("\r"))
        if match is not None:
            key, value = match.groups()
            fields[key] = value
    return {"fields": fields}
