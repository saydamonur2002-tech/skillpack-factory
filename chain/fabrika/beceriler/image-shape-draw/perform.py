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


def _image(request):
    width = _integer(request["width"], 1, 32)
    height = _integer(request["height"], 1, 32)
    data = request["rgb_hex"]
    if (not isinstance(data, str) or len(data) != width * height * 6
            or re.fullmatch(r"[0-9a-f]+", data) is None):
        raise ValueError("invalid RGB hex")
    return width, height, bytes.fromhex(data)


def perform(request):
    _fields(request, ("width", "height", "rgb_hex", "x", "y", "rect_width", "rect_height", "color"))
    width, height, rgb = _image(request)
    x = _integer(request["x"], 0, width - 1)
    y = _integer(request["y"], 0, height - 1)
    rect_width = _integer(request["rect_width"], 1, width - x)
    rect_height = _integer(request["rect_height"], 1, height - y)
    color = bytes(_integer(value, 0, 255) for value in _array(request["color"], 3, 3))
    result = bytearray(rgb)
    for row in range(y, y + rect_height):
        index = 3 * (row * width + x)
        result[index:index + rect_width * 3] = color * rect_width
    return {"width": width, "height": height, "rgb_hex": result.hex()}
