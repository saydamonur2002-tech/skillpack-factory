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
    _fields(request, ("width", "height", "values", "x", "y", "crop_width", "crop_height"))
    width = _integer(request["width"], 1, 32)
    height = _integer(request["height"], 1, 32)
    values = [_integer(value, -10000, 10000)
              for value in _array(request["values"], width * height, width * height)]
    x = _integer(request["x"], 0, width - 1)
    y = _integer(request["y"], 0, height - 1)
    crop_width = _integer(request["crop_width"], 1, width - x)
    crop_height = _integer(request["crop_height"], 1, height - y)
    result = []
    for row in range(y, y + crop_height):
        result.extend(values[row * width + x:row * width + x + crop_width])
    return {"width": crop_width, "height": crop_height, "values": result}
