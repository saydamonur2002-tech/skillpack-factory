import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _clamp(value):
    return min(255, max(0, value))


def perform(request):
    _fields(request, ("y4m_hex",))
    text = _string(request["y4m_hex"], 8192)
    if len(text) % 2 or re.fullmatch(r"[0-9a-f]*", text) is None:
        raise ValueError("invalid Y4M hex")
    raw = bytes.fromhex(text)
    match = re.match(rb"YUV4MPEG2 W([1-8]) H([1-8]) F([1-9]|[1-5][0-9]|60):1 Ip A1:1 C444\n", raw)
    if match is None:
        raise ValueError("invalid Y4M header")
    width, height, fps = map(int, match.groups())
    pixels = width * height
    offset, frames = match.end(), []
    while offset < len(raw):
        if len(frames) == 20 or raw[offset:offset + 6] != b"FRAME\n":
            raise ValueError("invalid frame marker or count")
        offset += 6
        if offset + 3 * pixels > len(raw):
            raise ValueError("truncated frame")
        y = raw[offset:offset + pixels]
        u = raw[offset + pixels:offset + 2 * pixels]
        v = raw[offset + 2 * pixels:offset + 3 * pixels]
        rgb = bytearray()
        for luma, cb, cr in zip(y, u, v):
            r = _clamp(luma + (359 * (cr - 128) + 128) // 256)
            g = _clamp(luma - (88 * (cb - 128) + 183 * (cr - 128) + 128) // 256)
            b = _clamp(luma + (454 * (cb - 128) + 128) // 256)
            rgb.extend((r, g, b))
        frames.append(rgb.hex())
        offset += 3 * pixels
    if not frames:
        raise ValueError("missing frames")
    return {"width": width, "height": height, "fps": fps, "rgb_frames": frames}
