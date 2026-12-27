import re

_PREFIX = re.compile(r"([0-9]{1,5})\.")
_MAX_LENGTH, _MAX_ELEMENTS = 8192, 128


def perform(request):
    message = request["message"]
    if len(message.encode("utf-16-le")) // 2 > _MAX_LENGTH:
        raise ValueError("instruction too long")
    elements, pos = [], 0
    while True:
        prefix = _PREFIX.match(message, pos)
        if prefix is None or len(elements) == _MAX_ELEMENTS:
            raise ValueError("invalid element")
        start = prefix.end()
        end = start + int(prefix.group(1))
        if end >= len(message):
            raise ValueError("incomplete instruction")
        elements.append(message[start:end])
        pos = end + 1
        if message[end] == ";":
            break
        if message[end] != ",":
            raise ValueError("invalid terminator")
    if pos != len(message):
        raise ValueError("trailing data")
    return {"opcode": elements[0], "args": elements[1:]}
