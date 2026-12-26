import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _rgb(value, pixels):
    if (not isinstance(value, str) or len(value) != 6 * pixels
            or re.fullmatch(r"[0-9a-f]+", value) is None):
        raise ValueError("invalid RGB hex")
    return bytes.fromhex(value)


def perform(request):
    _fields(request, ("width", "height", "base_hex", "overlay_hex", "alpha"))
    width = _integer(request["width"], 1, 32)
    height = _integer(request["height"], 1, 32)
    base = _rgb(request["base_hex"], width * height)
    overlay = _rgb(request["overlay_hex"], width * height)
    alpha = _integer(request["alpha"], 0, 255)
    result = bytes((a * (255 - alpha) + b * alpha + 127) // 255 for a, b in zip(base, overlay))
    return {"width": width, "height": height, "rgb_hex": result.hex()}
