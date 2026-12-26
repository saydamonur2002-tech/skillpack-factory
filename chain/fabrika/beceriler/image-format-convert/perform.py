import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("width", "height", "rgb_hex", "format"))
    width = _integer(request["width"], 1, 32)
    height = _integer(request["height"], 1, 32)
    data = request["rgb_hex"]
    if (not isinstance(data, str) or len(data) != width * height * 6
            or re.fullmatch(r"[0-9a-f]+", data) is None):
        raise ValueError("invalid RGB")
    rgb = bytes.fromhex(data)
    kind = request["format"]
    if kind == "ppm":
        header, result = "P6", rgb
    elif kind == "pgm":
        header = "P5"
        result = bytes((77 * rgb[i] + 150 * rgb[i + 1] + 29 * rgb[i + 2] + 128) // 256
                       for i in range(0, len(rgb), 3))
    else:
        raise ValueError("unsupported image format")
    return {"image_hex": (f"{header}\n{width} {height}\n255\n".encode("ascii") + result).hex()}
