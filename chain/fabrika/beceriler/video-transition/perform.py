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
    _fields(request, ("width", "height", "fps", "left", "right", "steps"))
    width, height, fps = _dimensions(request)
    left = _frame(request["left"], width * height)
    right = _frame(request["right"], width * height)
    steps = _integer(request["steps"], 2, 20)
    interval = steps - 1
    frames = [bytes((a * (interval - i) + b * i + interval // 2) // interval
                    for a, b in zip(left, right)).hex() for i in range(steps)]
    return {"width": width, "height": height, "fps": fps, "frames": frames}
