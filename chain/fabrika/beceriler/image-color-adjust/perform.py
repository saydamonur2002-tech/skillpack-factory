import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _image(request):
    width = _integer(request["width"], 1, 32)
    height = _integer(request["height"], 1, 32)
    hex_string = request["rgb_hex"]
    if (not isinstance(hex_string, str) or len(hex_string) != width * height * 6
            or re.fullmatch(r"[0-9a-f]+", hex_string) is None):
        raise ValueError("invalid RGB hex")
    return width, height, bytes.fromhex(hex_string)


def perform(request):
    _fields(request, ("width", "height", "rgb_hex", "offset"))
    width, height, rgb = _image(request)
    offset = _integer(request["offset"], -255, 255)
    adjusted = bytes(min(255, max(0, value + offset)) for value in rgb)
    return {"width": width, "height": height, "rgb_hex": adjusted.hex()}
