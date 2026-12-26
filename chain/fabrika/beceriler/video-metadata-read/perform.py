import re
import struct


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("avi_hex",))
    text = _string(request["avi_hex"], 8192)
    if len(text) % 2 or re.fullmatch(r"[0-9a-f]*", text) is None:
        raise ValueError("invalid AVI hex")
    raw = bytes.fromhex(text)
    if (len(raw) < 12 or raw[:4] != b"RIFF" or raw[8:12] != b"AVI "
            or struct.unpack_from("<I", raw, 4)[0] != len(raw) - 8):
        raise ValueError("invalid RIFF AVI")
    ranges = [(12, len(raw))]
    headers = []
    while ranges:
        offset, limit = ranges.pop()
        while offset < limit:
            if offset + 8 > limit:
                raise ValueError("truncated RIFF chunk")
            tag, size = struct.unpack_from("<4sI", raw, offset)
            start = offset + 8
            end = start + size
            following = end + (size & 1)
            if following > limit:
                raise ValueError("invalid RIFF chunk length")
            if tag == b"LIST":
                if size < 4:
                    raise ValueError("missing list type")
                if raw[start:start + 4] in (b"hdrl", b"strl"):
                    ranges.append((start + 4, end))
            elif tag == b"avih":
                headers.append(raw[start:end])
            offset = following
    if len(headers) != 1 or len(headers[0]) < 56:
        raise ValueError("missing or duplicate AVI main header")
    header = headers[0]
    microseconds, = struct.unpack_from("<I", header, 0)
    frames, = struct.unpack_from("<I", header, 16)
    streams, = struct.unpack_from("<I", header, 24)
    width, height = struct.unpack_from("<II", header, 32)
    if not microseconds or not width or not height:
        raise ValueError("invalid AVI main fields")
    return {"microseconds_per_frame": microseconds, "frames": frames, "streams": streams,
            "width": width, "height": height}
