import re
import unicodedata


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError("invalid array")
    return value


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def _path(value):
    path = _string(value, 128, 1)
    if ("\\" in path or ":" in path or any(part in ("", ".", "..") for part in path.split("/"))
            or any(unicodedata.category(char) == "Cc" for char in path)):
        raise ValueError("invalid path")
    return path


def _digest(value):
    digest = _string(value, 64, 64)
    if re.fullmatch(r"[0-9a-f]{64}", digest) is None:
        raise ValueError("invalid digest")
    return digest


def perform(request):
    _fields(request, ("files",))
    records = {}
    for record in _array(request["files"], 200):
        _fields(record, ("path", "bytes", "sha256"))
        path = _path(record["path"])
        if path in records:
            raise ValueError("duplicate path")
        records[path] = {"path": path, "bytes": _integer(record["bytes"], 0, 1000000000),
                         "sha256": _digest(record["sha256"])}
    files = [records[path] for path in sorted(records)]
    return {"files": files, "total_bytes": sum(file["bytes"] for file in files)}
