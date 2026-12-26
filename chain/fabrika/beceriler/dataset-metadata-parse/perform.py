def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("metadata",))
    metadata = request["metadata"]
    _fields(metadata, ("title", "license", "rows", "columns"))
    title = _string(metadata["title"], 256, 1)
    license_name = _string(metadata["license"], 128, 1)
    rows = _integer(metadata["rows"], 0, 1000000000)
    columns = [_string(value, 64, 1) for value in _array(metadata["columns"], 100)]
    if len(set(columns)) != len(columns):
        raise ValueError("duplicate columns")
    return {"column_count": len(columns), "title": title, "license": license_name, "rows": rows}
