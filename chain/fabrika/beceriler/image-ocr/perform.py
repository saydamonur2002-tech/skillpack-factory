import base64
import binascii
import re
import struct
import zlib

from skillpack_tesseract import recognize


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid dimensions")
    return int(value)


def _decode(value):
    if not isinstance(value, str) or len(value) > 64000:
        raise ValueError("invalid Base64")
    try:
        decoded = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64") from error
    if not 1 <= len(decoded) <= 48000 or base64.b64encode(decoded).decode("ascii") != value:
        raise ValueError("noncanonical Base64 or invalid length")
    return decoded


def _paeth(left, above, upper_left):
    estimate = left + above - upper_left
    distances = (abs(estimate - left), abs(estimate - above), abs(estimate - upper_left))
    return (left, above, upper_left)[distances.index(min(distances))]


def _unfilter(raw, width, height, channels):
    stride = width * channels
    previous = bytearray(stride)
    pixels = bytearray()
    offset = 0
    for _ in range(height):
        filter_type = raw[offset]
        if filter_type > 4:
            raise ValueError("unknown PNG filter")
        row = bytearray(raw[offset + 1:offset + 1 + stride])
        offset += stride + 1
        for index in range(stride):
            left = row[index - channels] if index >= channels else 0
            above = previous[index]
            upper_left = previous[index - channels] if index >= channels else 0
            if filter_type == 1:
                predictor = left
            elif filter_type == 2:
                predictor = above
            elif filter_type == 3:
                predictor = (left + above) // 2
            elif filter_type == 4:
                predictor = _paeth(left, above, upper_left)
            else:
                predictor = 0
            row[index] = (row[index] + predictor) & 255
        pixels.extend(row)
        previous = row
    return pixels


def _grayscale(pixels, channels):
    if channels == 1:
        return bytes(pixels)
    gray = bytearray()
    for index in range(0, len(pixels), channels):
        r, g, b = pixels[index:index + 3]
        if channels == 4:
            alpha = pixels[index + 3]
            r, g, b = [(value * alpha + 255 * (255 - alpha) + 127) // 255 for value in (r, g, b)]
        gray.append((77 * r + 150 * g + 29 * b + 128) // 256)
    return bytes(gray)


def _png(data, width, height):
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("invalid PNG signature")
    offset = 8
    channels = None
    color_type = None
    palette_seen = False
    idat_started = False
    idat_finished = False
    ended = False
    compressed = bytearray()
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError("truncated PNG chunk")
        length, chunk = struct.unpack_from(">I4s", data, offset)
        start = offset + 8
        end = start + length
        if end + 4 > len(data):
            raise ValueError("truncated PNG chunk data")
        payload = data[start:end]
        crc = struct.unpack_from(">I", data, end)[0]
        if (re.fullmatch(rb"[A-Za-z]{4}", chunk) is None or not 65 <= chunk[2] <= 90
                or zlib.crc32(chunk + payload) != crc):
            raise ValueError("invalid PNG chunk or CRC")
        if offset == 8 and chunk != b"IHDR":
            raise ValueError("PNG IHDR must be first")
        if idat_started and chunk != b"IDAT":
            idat_finished = True
        if chunk == b"IHDR":
            if channels is not None or length != 13:
                raise ValueError("invalid or duplicate PNG IHDR")
            w, h, depth, color_type, compression, filtering, interlace = struct.unpack(">IIBBBBB", payload)
            if (w != width or h != height or depth != 8 or color_type not in (0, 2, 6)
                    or compression != 0 or filtering != 0 or interlace != 0):
                raise ValueError("unsupported PNG format")
            channels = {0: 1, 2: 3, 6: 4}[color_type]
        elif chunk == b"IDAT":
            if channels is None or idat_finished:
                raise ValueError("nonconsecutive PNG IDAT chunks")
            idat_started = True
            compressed.extend(payload)
        elif chunk == b"PLTE":
            if (palette_seen or idat_started or color_type == 0
                    or not 3 <= length <= 768 or length % 3):
                raise ValueError("invalid PNG palette")
            palette_seen = True
        elif chunk == b"IEND":
            if length != 0 or end + 4 != len(data) or not idat_started:
                raise ValueError("invalid PNG IEND")
            ended = True
        elif 65 <= chunk[0] <= 90:
            raise ValueError("unknown critical PNG chunk")
        offset = end + 4
        if ended:
            break

    if not ended:
        raise ValueError("missing PNG IEND")
    expected = height * (1 + width * channels)
    try:
        decoder = zlib.decompressobj()
        raw = decoder.decompress(compressed, expected + 1)
    except zlib.error as error:
        raise ValueError("invalid PNG compressed data") from error
    if len(raw) != expected or not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
        raise ValueError("invalid decompressed PNG size or trailing data")
    return _grayscale(_unfilter(raw, width, height, channels), channels)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"language", "layout", "format", "width", "height", "image_base64"}:
        raise ValueError("unexpected fields")
    language, layout, image_format = request["language"], request["layout"], request["format"]
    if (language not in ("en", "tr") or layout not in ("block", "line", "sparse")
            or image_format not in ("gray8", "png")):
        raise ValueError("unsupported recognition option")
    width = _integer(request["width"], 1, 512)
    height = _integer(request["height"], 1, 512)
    data = _decode(request["image_base64"])
    if image_format == "gray8":
        if len(data) != width * height:
            raise ValueError("incorrect grayscale image length")
        pixels = data
    else:
        pixels = _png(data, width, height)
    try:
        result = recognize({"en": "eng", "tr": "tur"}[language], pixels, width, height,
                           {"block": 6, "line": 7, "sparse": 11}[layout])
        return {"text": result["text"].rstrip("\n"), "boxes": result["boxes"]}
    except Exception as error:
        raise ValueError("OCR recognition failed") from error
