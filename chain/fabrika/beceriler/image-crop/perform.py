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


def _rectangle(request, width, height):
    x = _integer(request["x"], 0, width - 1)
    y = _integer(request["y"], 0, height - 1)
    crop_width = _integer(request["crop_width"], 1, width - x)
    crop_height = _integer(request["crop_height"], 1, height - y)
    return x, y, crop_width, crop_height


def perform(request):
    _fields(request, ("width", "height", "rgb_hex", "x", "y", "crop_width", "crop_height"))
    width, height, rgb = _image(request)
    x, y, crop_width, crop_height = _rectangle(request, width, height)
    cropped = b"".join(rgb[3 * (row * width + x):3 * (row * width + x + crop_width)]
                       for row in range(y, y + crop_height))
    return {"width": crop_width, "height": crop_height, "rgb_hex": cropped.hex()}
