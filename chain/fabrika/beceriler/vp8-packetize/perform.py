import base64
from struct import pack


def _decode(text):
    raw = base64.b64decode(text, validate=True)
    if base64.b64encode(raw).decode("ascii") != text:
        raise ValueError("non-canonical base64")
    return raw


def perform(request):
    frame = _decode(request["frame_base64"])
    if not 1 <= len(frame) <= 30000:
        raise ValueError("frame size out of range")
    picture_id, limit = int(request["picture_id"]), int(request["max_payload_size"])
    payloads, pos, start = [], 0, 1
    while pos < len(frame):
        # X biti, S biti, PID 0; I biti; M biti ile 15 bit PictureID (RFC 7741 §4.2)
        descriptor = pack("!BBH", (1 << 7) | (start << 4), 1 << 7, (1 << 15) | picture_id)
        size = min(len(frame) - pos, limit - len(descriptor))
        payloads.append(base64.b64encode(descriptor + frame[pos:pos + size]).decode("ascii"))
        pos, start = pos + size, 0
    keyframe = len(frame) >= 6 and not frame[0] & 1 and frame[3:6] == b"\x9d\x01\x2a"
    return {"payloads_base64": payloads, "keyframe": keyframe, "next_picture_id": (picture_id + 1) % (1 << 15),
            "marker": "last", "timestamp_step": 0}
