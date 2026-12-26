import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def _number(value):
    if value is None:
        return 1
    digits = value.lstrip("0") or "0"
    if len(digits) > 7:
        return None
    number = int(digits)
    return number if number <= 1000000 else None


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 8192)
    hunks = []
    for line in text.split("\n"):
        match = re.fullmatch(r"@@ -([0-9]+)(?:,([0-9]+))? \+([0-9]+)(?:,([0-9]+))? @@(?: .*)?", line)
        if match is None:
            continue
        numbers = [_number(value) for value in match.groups()]
        if None not in numbers:
            hunks.append(dict(zip(("old_start", "old_count", "new_start", "new_count"), numbers)))
    return {"hunks": hunks}
