import base64
import binascii
import hashlib
import re


def perform(request):
    if not isinstance(request, dict) or set(request) != {"data_base64", "sha256"}:
        raise ValueError("expected data_base64 and sha256")
    data = request["data_base64"]
    digest = request["sha256"]
    if not isinstance(data, str) or len(data) > 8192:
        raise ValueError("invalid base64")
    if not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
        raise ValueError("invalid digest")
    try:
        decoded = base64.b64decode(data, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid base64") from error
    if base64.b64encode(decoded).decode("ascii") != data:
        raise ValueError("noncanonical base64")
    return {"match": hashlib.sha256(decoded).hexdigest() == digest}
