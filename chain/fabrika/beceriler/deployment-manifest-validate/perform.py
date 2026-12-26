import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _image(value):
    value = _string(value, 128, 1)
    if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/:@-]*", value) is None:
        raise ValueError("invalid image")
    return value


def perform(request):
    _fields(request, ("name", "replicas", "image"))
    name = _string(request["name"], 63, 1)
    if re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?", name) is None:
        raise ValueError("invalid deployment name")
    return {"name": name, "replicas": _integer(request["replicas"], 0, 1000),
            "image": _image(request["image"])}
