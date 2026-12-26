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


def _packages(value):
    result = {}
    for package in _array(value, 100):
        _fields(package, ("name", "version"))
        name = _name(package["name"])
        if name in result:
            raise ValueError("duplicate package")
        result[name] = _version(package["version"])
    return result


def _numeric(version):
    return tuple(map(int, version.split(".")))


def perform(request):
    _fields(request, ("installed", "available"))
    installed, available = _packages(request["installed"]), _packages(request["available"])
    return {"updates": [{"name": name, "from": installed[name], "to": available[name]}
                         for name in sorted(installed.keys() & available.keys())
                         if _numeric(available[name]) > _numeric(installed[name])]}
