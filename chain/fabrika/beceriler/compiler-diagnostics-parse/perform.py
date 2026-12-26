import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def _bounded_decimal(value):
    digits = value.lstrip("0") or "0"
    if len(digits) > 7:
        return None
    number = int(digits)
    return number if 1 <= number <= 1000000 else None


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 8192)
    diagnostics = []
    for line in text.split("\n"):
        match = re.fullmatch(r"([A-Za-z0-9_./-]+):([0-9]+):([0-9]+): (error|warning|note): (.+)",
                             line.removesuffix("\r"))
        if match is None:
            continue
        path, line_number, column_number, severity, message = match.groups()
        line_number = _bounded_decimal(line_number)
        column_number = _bounded_decimal(column_number)
        if line_number is not None and column_number is not None:
            diagnostics.append({"path": path, "line": line_number, "column": column_number,
                                "severity": severity, "message": message})
    return {"diagnostics": diagnostics}
