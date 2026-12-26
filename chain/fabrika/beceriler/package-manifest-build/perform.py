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


def perform(request):
    _fields(request, ("name", "version", "dependencies"))
    name = _name(request["name"])
    version = _version(request["version"])
    dependencies = {}
    for dependency in _array(request["dependencies"], 100):
        _fields(dependency, ("name", "version"))
        key = _name(dependency["name"])
        if key == name or key in dependencies:
            raise ValueError("self dependency or duplicate")
        dependencies[key] = _version(dependency["version"])
    return {"manifest": {"name": name, "version": version, "dependencies": dependencies}}
