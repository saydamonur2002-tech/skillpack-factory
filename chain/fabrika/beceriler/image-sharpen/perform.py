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
    data = request["rgb_hex"]
    if (not isinstance(data, str) or len(data) != width * height * 6
            or re.fullmatch(r"[0-9a-f]+", data) is None):
        raise ValueError("invalid RGB hex")
    return width, height, bytes.fromhex(data)


def perform(request):
    _fields(request, ("width", "height", "rgb_hex"))
    width, height, rgb = _image(request)
    result = bytearray()
    for y in range(height):
        for x in range(width):
            center = 3 * (y * width + x)
            neighbors = [3 * (y * width + max(0, x - 1)),
                         3 * (y * width + min(width - 1, x + 1)),
                         3 * (max(0, y - 1) * width + x),
                         3 * (min(height - 1, y + 1) * width + x)]
            for channel in range(3):
                value = 5 * rgb[center + channel] - sum(rgb[index + channel] for index in neighbors)
                result.append(max(0, min(255, value)))
    return {"width": width, "height": height, "rgb_hex": result.hex()}
