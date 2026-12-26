import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _address(raw):
    return ".".join(str(value) for value in raw)


def perform(request):
    _fields(request, ("header_hex",))
    header = request["header_hex"]
    if not isinstance(header, str) or re.fullmatch(r"[0-9a-f]{40}", header) is None:
        raise ValueError("invalid header hex")
    raw = bytes.fromhex(header)
    if raw[0] != 0x45:
        raise ValueError("unsupported IPv4 header")
    length = int.from_bytes(raw[2:4], "big")
    if length < 20:
        raise ValueError("invalid total length")
    return {"version": 4, "header_bytes": 20, "total_length": length,
            "protocol": raw[9], "source": _address(raw[12:16]), "destination": _address(raw[16:20])}
