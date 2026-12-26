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
    claims, ids = [], set()
    for line in text.split("\n"):
        match = re.fullmatch(r"CLAIM ([A-Za-z0-9_-]{1,64}): (.{1,1024})", line.removesuffix("\r"))
        if match is None:
            continue
        identity, value = match.groups()
        if identity in ids:
            raise ValueError("duplicate claim")
        ids.add(identity)
        claims.append({"id": identity, "value": value})
    return {"claims": claims}
