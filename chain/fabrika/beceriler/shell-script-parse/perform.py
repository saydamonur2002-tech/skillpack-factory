import shlex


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
    if any(char in text for char in ("\n", "\r", "\x00")):
        raise ValueError("invalid command line")
    return {"tokens": shlex.split(text, comments=False, posix=True)}
