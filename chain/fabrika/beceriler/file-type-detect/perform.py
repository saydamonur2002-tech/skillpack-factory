import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("header_hex",))
    header = _string(request["header_hex"], 128)
    if len(header) % 2 or re.fullmatch(r"[0-9a-f]*", header) is None:
        raise ValueError("invalid header hex")
    signatures = [
        ("89504e470d0a1a0a", "png"),
        ("ffd8ff", "jpeg"),
        ("255044462d", "pdf"),
        ("504b0304", "zip"),
        ("474946383761", "gif"),
        ("474946383961", "gif"),
        ("1f8b", "gzip"),
    ]
    for prefix, kind in signatures:
        if header.startswith(prefix):
            return {"type": kind}
    return {"type": "unknown"}
