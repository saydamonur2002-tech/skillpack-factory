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
    _fields(request, ("width", "height", "rgb_hex", "new_width", "new_height"))
    width, height, rgb = _image(request)
    new_width = _integer(request["new_width"], 1, 32)
    new_height = _integer(request["new_height"], 1, 32)
    resized = bytearray()
    for y in range(new_height):
        sy = y * height // new_height
        for x in range(new_width):
            sx = x * width // new_width
            index = 3 * (sy * width + sx)
            resized.extend(rgb[index:index + 3])
    return {"width": new_width, "height": new_height, "rgb_hex": resized.hex()}
