import base64
from struct import pack


def _decode(text):
    raw = base64.b64decode(text, validate=True)
    if base64.b64encode(raw).decode("ascii") != text:
        raise ValueError("non-canonical base64")
    return raw


def perform(request):
    payloads = [_decode(p) for p in request["payloads_base64"]]
    payload_type = int(request["payload_type"])
    if 72 <= payload_type <= 76:  # aiortc FORBIDDEN_PAYLOAD_TYPES: RTCP ile karışır
        raise ValueError("payload type collides with RTCP")
    if any(not 1 <= len(p) <= 1200 for p in payloads):
        raise ValueError("payload size out of range")
    sequence_number, ssrc = int(request["sequence_number"]), int(request["ssrc"])
    timestamp, step = int(request["timestamp"]), int(request["timestamp_step"])
    marked = {"first": 0, "last": len(payloads) - 1, "none": -1}[request["marker"]]
    packets = []
    for i, payload in enumerate(payloads):
        header = pack("!BBHLL", 2 << 6, (int(i == marked) << 7) | payload_type, sequence_number,
                      (timestamp + i * step) & 0xFFFFFFFF, ssrc)
        packets.append(base64.b64encode(header + payload).decode("ascii"))
        sequence_number = (sequence_number + 1) & 0xFFFF
    return {"packets_base64": packets, "packet_count": len(packets), "next_sequence_number": sequence_number}
