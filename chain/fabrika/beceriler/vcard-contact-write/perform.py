def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _escape(value):
    text = _string(value, 256, 1)
    if any(char in text for char in ("\r", "\n", "\x00")):
        raise ValueError("invalid vCard value")
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")


def perform(request):
    _fields(request, ("name", "email"))
    name = _escape(request["name"])
    email = _escape(request["email"])
    return {"vcard": f"BEGIN:VCARD\r\nVERSION:3.0\r\nFN:{name}\r\nEMAIL:{email}\r\nEND:VCARD\r\n"}
