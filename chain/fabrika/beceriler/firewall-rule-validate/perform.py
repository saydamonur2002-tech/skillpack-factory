def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("direction", "protocol", "port", "action"))
    direction, protocol, action = request["direction"], request["protocol"], request["action"]
    if direction not in ("in", "out") or protocol not in ("tcp", "udp") or action not in ("allow", "deny"):
        raise ValueError("invalid rule")
    port = _integer(request["port"], 1, 65535)
    return {"rule": f"{direction} {protocol} {port} {action}"}
