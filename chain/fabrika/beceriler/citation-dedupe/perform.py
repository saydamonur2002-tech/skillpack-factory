def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError("invalid array")
    return value


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("citations",))
    seen = set()
    citations, duplicates = [], []
    for record in _array(request["citations"], 100):
        _fields(record, ("id", "title"))
        identity = _string(record["id"], 64, 1)
        title = _string(record["title"], 256, 1)
        if identity in seen:
            duplicates.append(identity)
        else:
            citations.append({"id": identity, "title": title})
            seen.add(identity)
    return {"citations": citations, "duplicates": duplicates}
