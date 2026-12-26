import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("template", "values"))
    template = _string(request["template"], 2048)
    values = request["values"]
    if not isinstance(values, dict) or len(values) > 50:
        raise ValueError("invalid values")
    for key, value in values.items():
        if not isinstance(key, str) or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,31}", key) is None:
            raise ValueError("invalid placeholder key")
        _string(value, 256)

    def replace(match):
        key = match.group(1)
        if key not in values:
            raise ValueError("missing placeholder")
        return values[key]

    return {"question": re.sub(r"\{\{([A-Za-z_][A-Za-z0-9_]{0,31})\}\}", replace, template)}
