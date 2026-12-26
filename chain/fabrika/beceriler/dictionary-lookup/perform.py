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
    _fields(request, ("entries", "word"))
    query = _string(request["word"], 128)
    entries = {}
    for record in _array(request["entries"], 100):
        _fields(record, ("word", "definitions"))
        word = _string(record["word"], 128, 1)
        if word in entries:
            raise ValueError("duplicate word")
        entries[word] = [_string(value, 512) for value in _array(record["definitions"], 20)]
    return {"found": query in entries, "definitions": entries.get(query, [])}
