def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("start", "step", "count", "slope", "intercept"))
    start = _integer(request["start"], -1000, 1000)
    step = _integer(request["step"], -100, 100)
    count = _integer(request["count"], 0, 1000)
    slope = _integer(request["slope"], -1000, 1000)
    intercept = _integer(request["intercept"], -1000, 1000)
    if step == 0:
        raise ValueError("zero step")
    points = []
    for index in range(count):
        x = start + index * step
        points.append({"x": x, "y": slope * x + intercept})
    return {"points": points}
