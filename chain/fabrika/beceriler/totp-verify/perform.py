import base64
import binascii
import hmac
import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("secret_base32", "timestamp", "code"))
    secret = request["secret_base32"]
    if (not isinstance(secret, str) or not 16 <= len(secret) <= 103
            or re.fullmatch(r"[A-Z2-7]+", secret) is None):
        raise ValueError("invalid base32 secret")
    try:
        decoded = base64.b32decode(secret + "=" * (-len(secret) % 8))
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid base32 secret") from error
    if not 10 <= len(decoded) <= 64 or base64.b32encode(decoded).decode("ascii").rstrip("=") != secret:
        raise ValueError("noncanonical base32 secret")
    timestamp = _integer(request["timestamp"], 0, 4102444800)
    code = request["code"]
    if not isinstance(code, str) or re.fullmatch(r"[0-9]{6}", code) is None:
        raise ValueError("invalid code")
    digest = hmac.digest(decoded, (timestamp // 30).to_bytes(8, "big"), "sha1")
    offset = digest[-1] & 15
    number = int.from_bytes(digest[offset:offset + 4], "big") & 0x7fffffff
    expected = f"{number % 1000000:06d}"
    return {"valid": hmac.compare_digest(code, expected)}
