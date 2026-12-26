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
    text = _string(request["text"], 8192)
    frames = []
    for line in text.split("\n"):
        match = re.fullmatch(r'[ \t]*File "([^"]{1,256})", line ([0-9]+), in (.{1,128})',
                             line.removesuffix("\r"))
        if match is None:
            continue
        path, raw, function = match.groups()
        digits = raw.lstrip("0") or "0"
        if len(digits) > 7:
            continue
        number = int(digits)
        if 1 <= number <= 1000000:
            frames.append({"path": path, "line": number, "function": function})
    return {"frames": frames}
