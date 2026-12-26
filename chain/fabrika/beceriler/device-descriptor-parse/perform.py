import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("descriptor",))
    descriptor = _string(request["descriptor"], 2048)
    match = re.fullmatch(r"id=([A-Za-z0-9_-]{1,64});type=([A-Za-z0-9_-]{1,64});version=([0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3})", descriptor)
    if match is None:
        raise ValueError("invalid descriptor")
    identity, device_type, version = match.groups()
    return {"id": identity, "type": device_type, "version": version}
