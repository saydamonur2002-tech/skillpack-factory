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


def _events(value):
    events = []
    for note in _array(value, 100):
        _fields(note, ("pitch", "start", "duration", "velocity"))
        pitch = _integer(note["pitch"], 0, 127)
        start = _integer(note["start"], 0, 1000000)
        duration = _integer(note["duration"], 1, 1000000)
        velocity = _integer(note["velocity"], 1, 127)
        events.append((start, 1, pitch, velocity))
        events.append((start + duration, 0, pitch, 0))
    return sorted(events)


def _vlq(value):
    result = [value & 0x7f]
    value >>= 7
    while value:
        result.append((value & 0x7f) | 0x80)
        value >>= 7
    return bytes(reversed(result))


def perform(request):
    _fields(request, ("notes", "ticks_per_quarter"))
    events = _events(request["notes"])
    ppq = _integer(request["ticks_per_quarter"], 1, 32767)
    previous = 0
    track = bytearray()
    for tick, on, pitch, velocity in events:
        track.extend(_vlq(tick - previous))
        track.extend((0x90 if on else 0x80, pitch, velocity))
        previous = tick
    track.extend(b"\x00\xff\x2f\x00")
    header = struct.pack(">4sIHHH4sI", b"MThd", 6, 0, 1, ppq, b"MTrk", len(track))
    return {"midi_hex": (header + track).hex()}
