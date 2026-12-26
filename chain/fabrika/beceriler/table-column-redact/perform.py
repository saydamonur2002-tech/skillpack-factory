def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _unique(values):
    if len(set(values)) != len(values):
        raise ValueError("duplicate values")
    return values


def perform(request):
    _fields(request, ("columns", "rows", "redact"))
    columns = _unique([_string(value, 64, 1) for value in _array(request["columns"], 32, 1)])
    redact = _unique([_string(value, 64, 1) for value in _array(request["redact"], 32)])
    selected = set(redact)
    if not selected <= set(columns):
        raise ValueError("unknown columns")
    rows = []
    width = len(columns)
    for row in _array(request["rows"], 100):
        cells = [_string(value, 256) for value in _array(row, width, width)]
        rows.append(["[REDACTED]" if name in selected else cell
                     for name, cell in zip(columns, cells)])
    return {"columns": columns, "rows": rows}
