from fractions import Fraction


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _fixed(value, places):
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    integer, fraction = divmod(abs(rounded), scale)
    return f"{sign}{integer}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("vx_mm_s", "vy_mm_s", "time_ms"))
    vx = _integer(request["vx_mm_s"], -100000, 100000)
    vy = _integer(request["vy_mm_s"], -100000, 100000)
    time = Fraction(_integer(request["time_ms"], 0, 10000), 1000)
    x = vx * time
    y = vy * time - 4905 * time ** 2
    return {"x_mm": _fixed(x, 3), "y_mm": _fixed(y, 3)}
