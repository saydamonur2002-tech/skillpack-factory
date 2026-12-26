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


def _dimensions(request):
    return (_integer(request["width"], 1, 8), _integer(request["height"], 1, 8),
            _integer(request["fps"], 1, 60))


def _frame(value, pixels):
    if (not isinstance(value, str) or len(value) != pixels * 6
            or re.fullmatch(r"[0-9a-f]+", value) is None):
        raise ValueError("invalid RGB frame")
    return bytes.fromhex(value)


def _frames(value, pixels, minimum=0):
    return [_frame(frame, pixels) for frame in _array(value, 20, minimum)]


def _clamp(value):
    return min(255, max(0, value))


def perform(request):
    _fields(request, ("width", "height", "fps", "frames"))
    width, height, fps = _dimensions(request)
    frames = _frames(request["frames"], width * height, 1)
    result = bytearray(f"YUV4MPEG2 W{width} H{height} F{fps}:1 Ip A1:1 C444\n".encode("ascii"))
    for frame in frames:
        y, u, v = bytearray(), bytearray(), bytearray()
        for index in range(0, len(frame), 3):
            r, g, b = frame[index:index + 3]
            y.append(_clamp((77 * r + 150 * g + 29 * b + 128) // 256))
            u.append(_clamp(128 + (-43 * r - 85 * g + 128 * b + 128) // 256))
            v.append(_clamp(128 + (128 * r - 107 * g - 21 * b + 128) // 256))
        result.extend(b"FRAME\n" + y + u + v)
    return {"y4m_hex": result.hex()}
