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
    seen = set()
    failed = []
    passed = 0
    for line in text.split("\n"):
        match = re.fullmatch(r"(PASS|FAIL) ([A-Za-z0-9_-]{1,64})", line.removesuffix("\r"))
        if match is None:
            continue
        status, identity = match.groups()
        if identity in seen:
            raise ValueError("duplicate report ID")
        seen.add(identity)
        if status == "PASS":
            passed += 1
        else:
            failed.append(identity)
    return {"passed": passed, "failed": len(failed), "failed_ids": failed}
