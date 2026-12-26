def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("frequency_hz", "sample_rate", "samples", "amplitude"))
    frequency = _integer(request["frequency_hz"], 1, 1000)
    rate = _integer(request["sample_rate"], 8000, 48000)
    count = _integer(request["samples"], 0, 512)
    amplitude = _integer(request["amplitude"], 0, 32767)
    return {"pcm": [amplitude if 2 * ((index * frequency) % rate) < rate else -amplitude
                    for index in range(count)]}
