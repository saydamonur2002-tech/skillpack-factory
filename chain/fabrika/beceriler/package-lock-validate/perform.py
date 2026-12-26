import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _name(value):
    if not isinstance(value, str) or re.fullmatch(r"[a-z0-9-]{1,64}", value) is None:
        raise ValueError("invalid package name")
    return value


def _version(value):
    if not isinstance(value, str) or re.fullmatch(r"(?:0|[1-9][0-9]{0,5})(?:\.(?:0|[1-9][0-9]{0,5})){2}", value) is None:
        raise ValueError("invalid version")
    return value


def _digest(value):
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise ValueError("invalid sha256")
    return value


def perform(request):
    _fields(request, ("packages",))
    names = set()
    for package in _array(request["packages"], 100):
        _fields(package, ("name", "version", "sha256"))
        name = _name(package["name"])
        if name in names:
            raise ValueError("duplicate package")
        names.add(name)
        _version(package["version"])
        _digest(package["sha256"])
    return {"valid": True, "count": len(names)}
