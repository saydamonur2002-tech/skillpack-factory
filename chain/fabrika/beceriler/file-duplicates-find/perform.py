import re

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


def perform(request):
    _fields(request, ("files",))
    groups = {}
    seen_paths = set()
    for item in _array(request["files"], 1000):
        _fields(item, ("path", "sha256"))
        path = _string(item["path"], 128, 1)
        digest = _string(item["sha256"], 64, 64)
        if path in seen_paths or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise ValueError("duplicate path or invalid digest")
        seen_paths.add(path)
        groups.setdefault(digest, []).append(path)
    return {"groups": [{"sha256": digest, "paths": sorted(groups[digest])}
                       for digest in sorted(groups) if len(groups[digest]) >= 2]}
