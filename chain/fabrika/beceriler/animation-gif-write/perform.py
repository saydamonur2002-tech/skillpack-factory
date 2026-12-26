import struct
import re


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


def _lzw(indices):
    accumulator = bits = 0
    result = bytearray()
    codes = [code for index in indices for code in (4, index)] + [5]
    for code in codes:
        accumulator |= code << bits
        bits += 3
        if bits >= 8:
            result.append(accumulator & 255)
            accumulator >>= 8
            bits -= 8
    if bits:
        result.append(accumulator)
    return bytes([2, len(result)]) + result + b"\x00"


def perform(request):
    _fields(request, ("width", "height", "frames", "delay_cs"))
    width = _integer(request["width"], 1, 8)
    height = _integer(request["height"], 1, 8)
    delay = _integer(request["delay_cs"], 0, 65535)
    frames = _array(request["frames"], 8, 1)
    result = bytearray(b"GIF89a" + struct.pack("<HHBBB", width, height, 0x80, 0, 0)
                       + b"\x00\x00\x00\xff\xff\xff")
    for frame in frames:
        if (not isinstance(frame, str) or len(frame) != width * height * 2
                or re.fullmatch(r"(?:00|01)+", frame) is None):
            raise ValueError("invalid palette frame")
        result.extend(b"\x21\xf9\x04\x00" + struct.pack("<H", delay) + b"\x00\x00")
        result.extend(b"\x2c" + struct.pack("<HHHHB", 0, 0, width, height, 0))
        result.extend(_lzw(bytes.fromhex(frame)))
    result.append(0x3b)
    return {"gif_hex": result.hex()}
