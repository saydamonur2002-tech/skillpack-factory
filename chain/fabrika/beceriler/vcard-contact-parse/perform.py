def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _decode(value):
    output = []
    index = 0
    while index < len(value):
        char = value[index]
        if char == "\\":
            index += 1
            if index >= len(value) or value[index] not in ("\\", ";", ","):
                raise ValueError("invalid vCard escape")
            char = value[index]
        output.append(char)
        index += 1
    return _string("".join(output), 256, 1)


def perform(request):
    _fields(request, ("vcard",))
    text = _string(request["vcard"], 4096).replace("\r\n", "\n")
    if "\r" in text:
        raise ValueError("invalid line separator")
    lines = text.removesuffix("\n").split("\n")
    if (len(lines) != 5 or lines[0] != "BEGIN:VCARD" or lines[1] != "VERSION:3.0"
            or not lines[2].startswith("FN:") or not lines[3].startswith("EMAIL:")
            or lines[4] != "END:VCARD"):
        raise ValueError("invalid vCard structure")
    return {"name": _decode(lines[2][3:]), "email": _decode(lines[3][6:])}
