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
    _fields(request, ("width", "height", "rgb_hex", "degrees"))
    width, height, rgb = _image(request)
    degrees = _integer(request["degrees"], 90, 270)
    if degrees not in (90, 180, 270):
        raise ValueError("invalid rotation")
    new_width, new_height = (width, height) if degrees == 180 else (height, width)
    rotated = bytearray(len(rgb))
    for y in range(height):
        for x in range(width):
            if degrees == 90:
                nx, ny = height - 1 - y, x
            elif degrees == 180:
                nx, ny = width - 1 - x, height - 1 - y
            else:
                nx, ny = y, width - 1 - x
            source = 3 * (y * width + x)
            target = 3 * (ny * new_width + nx)
            rotated[target:target + 3] = rgb[source:source + 3]
    return {"width": new_width, "height": new_height, "rgb_hex": rotated.hex()}
