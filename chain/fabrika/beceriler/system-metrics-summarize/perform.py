from decimal import Decimal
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


def _number(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high):
        raise ValueError("invalid number")
    return Fraction(Decimal(str(value)))


def _fixed(value, places):
    scale = 10 ** places
    rounded = round(value * scale)
    sign = "-" if rounded < 0 else ""
    whole, fraction = divmod(abs(rounded), scale)
    return f"{sign}{whole}.{fraction:0{places}d}"


def perform(request):
    _fields(request, ("samples",))
    cpu, memory = [], []
    for sample in _array(request["samples"], 1000, 1):
        _fields(sample, ("cpu_percent", "memory_bytes"))
        cpu.append(_number(sample["cpu_percent"], 0, 100))
        memory.append(_integer(sample["memory_bytes"], 0, 9007199254740991))
    return {"cpu_mean": _fixed(sum(cpu) / len(cpu), 3), "cpu_max": _fixed(max(cpu), 3),
            "memory_peak_bytes": max(memory)}
