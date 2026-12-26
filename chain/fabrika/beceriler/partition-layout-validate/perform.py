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
    _fields(request, ("disk_sectors", "partitions"))
    disk = _integer(request["disk_sectors"], 1, 1000000000)
    partitions = []
    for partition in _array(request["partitions"], 100):
        _fields(partition, ("start", "length"))
        start = _integer(partition["start"], 0, disk - 1)
        length = _integer(partition["length"], 1, disk - start)
        partitions.append((start, start + length))
    previous, used = 0, 0
    for start, end in sorted(partitions):
        if start < previous:
            raise ValueError("overlapping partitions")
        used += end - start
        previous = end
    return {"used_sectors": used, "free_sectors": disk - used}
