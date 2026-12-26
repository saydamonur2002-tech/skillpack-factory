import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 8192)
    events = []
    for line in text.split("\n"):
        match = re.fullmatch(r"\[(DEBUG|INFO|WARNING|ERROR|CRITICAL)\] (.+)",
                             line.removesuffix("\r"))
        if match is not None:
            level, message = match.groups()
            events.append({"level": level.lower(), "message": message})
    return {"events": events}
