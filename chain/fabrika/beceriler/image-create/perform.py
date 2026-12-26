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


def perform(request):
    _fields(request, ("width", "height", "rgb"))
    width = _integer(request["width"], 1, 64)
    height = _integer(request["height"], 1, 64)
    rgb = bytes(_integer(value, 0, 255) for value in _array(request["rgb"], 3, 3))
    return {"width": width, "height": height, "rgb_hex": rgb.hex() * (width * height)}
