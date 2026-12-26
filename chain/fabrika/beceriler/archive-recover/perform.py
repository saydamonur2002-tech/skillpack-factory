import re
import struct
import unicodedata
import zlib


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _name(raw, flags):
    try:
        name = raw.decode("utf-8" if flags else "ascii")
    except UnicodeDecodeError as error:
        raise ValueError("invalid ZIP name encoding") from error
    if ("\\" in name or ":" in name or any(segment in ("", ".", "..") for segment in name.split("/"))
            or any(unicodedata.category(char) == "Cc" for char in name)):
        raise ValueError("unsafe ZIP name")
    return name


def perform(request):
    _fields(request, ("zip_hex",))
    text = _string(request["zip_hex"], 8192)
    if len(text) % 2 or re.fullmatch(r"[0-9a-f]*", text) is None:
        raise ValueError("invalid ZIP hex")
    raw = bytes.fromhex(text)
    offset, files, names = 0, [], set()
    while offset + 30 <= len(raw) and raw[offset:offset + 4] == b"PK\x03\x04":
        _, flags, method, _, _, crc, compressed, uncompressed, name_size, extra_size = struct.unpack_from(
            "<HHHHHIIIHH", raw, offset + 4)
        if flags not in (0, 0x800) or method != 0 or compressed != uncompressed:
            raise ValueError("unsupported ZIP record")
        name_start = offset + 30
        data_start = name_start + name_size + extra_size
        end = data_start + compressed
        if end > len(raw):
            break
        name = _name(raw[name_start:name_start + name_size], flags)
        data = raw[data_start:end]
        if zlib.crc32(data) == crc:
            if name in names:
                raise ValueError("duplicate valid ZIP member")
            names.add(name)
            files.append({"name": name, "data_hex": data.hex()})
        offset = end
    return {"files": files}
