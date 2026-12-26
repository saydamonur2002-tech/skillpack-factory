import struct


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


def _samples(value, maximum=2000):
    return [_integer(sample, -32768, 32767) for sample in _array(value, maximum)]


def perform(request):
    _fields(request, ("samples", "sample_rate"))
    samples = _samples(request["samples"], 1000)
    rate = _integer(request["sample_rate"], 8000, 48000)
    size = len(samples) * 2
    header = (struct.pack("<4sI4s", b"RIFF", 36 + size, b"WAVE")
              + struct.pack("<4sIHHIIHH", b"fmt ", 16, 1, 1, rate, 2 * rate, 2, 16)
              + struct.pack("<4sI", b"data", size))
    data = struct.pack(f"<{len(samples)}h", *samples)
    return {"wav_hex": (header + data).hex()}
