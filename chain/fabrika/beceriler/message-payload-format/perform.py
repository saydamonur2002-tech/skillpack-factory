def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("sender", "recipient", "message"))
    sender = _string(request["sender"], 128, 1)
    recipient = _string(request["recipient"], 128, 1)
    message = _string(request["message"], 2048)
    return {"payload": {"from": sender, "to": recipient, "text": message}}
