import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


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
    _fields(request, ("image", "ports", "env"))
    image = _image(request["image"])
    ports = [_integer(port, 1, 65535) for port in _array(request["ports"], 100)]
    if len(set(ports)) != len(ports):
        raise ValueError("duplicate ports")
    env = request["env"]
    if not isinstance(env, dict) or len(env) > 100:
        raise ValueError("invalid environment mapping")
    for key, value in env.items():
        if not isinstance(key, str) or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,63}", key) is None:
            raise ValueError("invalid environment key")
        _string(value, 256)
    return {"image": image, "ports": ports, "env_keys": sorted(env)}
