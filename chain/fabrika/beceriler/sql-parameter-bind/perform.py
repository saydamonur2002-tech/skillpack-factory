def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("query", "parameters"))
    query = _string(request["query"], 2048)
    parameters = [_string(value, 256) for value in _array(request["parameters"], 100)]
    if not query.isascii() or "\x00" in query:
        raise ValueError("invalid ASCII query")
    quote = None
    count = 0
    index = 0
    while index < len(query):
        char = query[index]
        if quote is None:
            if char in ("'", '"'):
                quote = char
            elif char == "?":
                count += 1
        elif char == quote:
            if index + 1 < len(query) and query[index + 1] == quote:
                index += 1
            else:
                quote = None
        index += 1
    if quote is not None or count != len(parameters):
        raise ValueError("unclosed quote or parameter count mismatch")
    return {"query": query, "parameters": parameters}
