from fractions import Fraction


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


def _fixed(value, places):
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    integer, fraction = divmod(abs(rounded), scale)
    return f"{sign}{integer}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("keyframes", "time_ms"))
    query = _integer(request["time_ms"], 0, 1000000)
    frames = []
    for keyframe in _array(request["keyframes"], 100, 1):
        _fields(keyframe, ("time_ms", "value"))
        time = _integer(keyframe["time_ms"], 0, 1000000)
        value = _integer(keyframe["value"], -1000000, 1000000)
        if frames and time <= frames[-1][0]:
            raise ValueError("keyframe times must increase")
        frames.append((time, value))
    if query <= frames[0][0]:
        result = Fraction(frames[0][1])
    elif query >= frames[-1][0]:
        result = Fraction(frames[-1][1])
    else:
        for (start, left), (stop, right) in zip(frames, frames[1:]):
            if start <= query <= stop:
                result = left + Fraction((query - start) * (right - left), stop - start)
                break
    return {"value": _fixed(result, 3)}
