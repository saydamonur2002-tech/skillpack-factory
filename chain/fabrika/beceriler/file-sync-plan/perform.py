import re
import unicodedata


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


def _manifest(value):
    result = {}
    for record in _array(value, 200):
        _fields(record, ("path", "sha256"))
        path = _path(record["path"])
        if path in result:
            raise ValueError("duplicate path")
        result[path] = _digest(record["sha256"])
    return result


def perform(request):
    _fields(request, ("source", "target"))
    source = _manifest(request["source"])
    target = _manifest(request["target"])
    return {"copy": sorted(path for path in source if source[path] != target.get(path)),
            "unchanged": sorted(path for path in source if source[path] == target.get(path)),
            "target_only": sorted(path for path in target if path not in source)}
