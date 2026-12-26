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


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("nodes", "columns", "spacing"))
    nodes = [_string(node, 64, 1) for node in _array(request["nodes"], 100)]
    if len(set(nodes)) != len(nodes):
        raise ValueError("duplicate nodes")
    columns = _integer(request["columns"], 1, 20)
    spacing = _integer(request["spacing"], 1, 1000)
    return {"positions": [{"id": node, "x": index % columns * spacing, "y": index // columns * spacing}
                          for index, node in enumerate(nodes)]}
