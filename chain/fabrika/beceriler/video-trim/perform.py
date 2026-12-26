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


def perform(request):
    _fields(request, ("width", "height", "fps", "frames", "start", "end"))
    width, height, fps = _dimensions(request)
    frames = _frames(request["frames"], width * height)
    start = _integer(request["start"], 0, len(frames))
    end = _integer(request["end"], start, len(frames))
    return {"width": width, "height": height, "fps": fps, "frames": [frame.hex() for frame in frames[start:end]]}
