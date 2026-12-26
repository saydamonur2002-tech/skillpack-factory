import ast


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("source",))
    source = _string(request["source"], 8192)
    if "\x00" in source:
        raise ValueError("NUL in source")
    try:
        ast.parse(source, mode="exec")
    except SyntaxError as error:
        return {"valid": False, "line": error.lineno or 0, "message": "syntax-error"}
    return {"valid": True, "line": 0, "message": ""}
