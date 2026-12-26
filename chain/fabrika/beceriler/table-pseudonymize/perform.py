import hashlib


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


def _utf8(value, maximum, minimum=0):
    text = _string(value, maximum, minimum)
    if "\x00" in text:
        raise ValueError("NUL is not allowed")
    return text.encode("utf-8")


def perform(request):
    _fields(request, ("values", "salt"))
    salt = _utf8(request["salt"], 64, 1)
    values = [_utf8(value, 256) for value in _array(request["values"], 100)]
    return {"pseudonyms": [hashlib.sha256(salt + b"\x00" + value).hexdigest() for value in values]}
