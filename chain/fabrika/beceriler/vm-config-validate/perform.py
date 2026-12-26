import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("name", "memory_mib", "vcpus", "disk_gib"))
    name = request["name"]
    if not isinstance(name, str) or re.fullmatch(r"[A-Za-z0-9_-]{1,64}", name) is None:
        raise ValueError("invalid VM name")
    return {"name": name, "memory_mib": _integer(request["memory_mib"], 128, 1048576),
            "vcpus": _integer(request["vcpus"], 1, 256), "disk_gib": _integer(request["disk_gib"], 1, 10000)}
