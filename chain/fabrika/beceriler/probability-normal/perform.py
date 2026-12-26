import math


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid number")
    return value


def perform(request):
    _fields(request, ("x", "mean", "stddev"))
    x = _number(request["x"], -1000, 1000)
    mean = _number(request["mean"], -1000, 1000)
    stddev = _number(request["stddev"], 0.01, 1000)
    result = 0.5 * (1 + math.erf((x - mean) / (stddev * math.sqrt(2))))
    return {"cdf": format(result, ".6f")}
