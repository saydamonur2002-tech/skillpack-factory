import base64
import binascii
from nacl.bindings import crypto_aead_xchacha20poly1305_ietf_decrypt
from nacl.exceptions import CryptoError


def _decode(value, minimum, maximum):
    if not isinstance(value, str) or len(value) > 4 * ((maximum + 2) // 3):
        raise ValueError("invalid Base64")
    try:
        raw = base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError("invalid Base64") from error
    if not minimum <= len(raw) <= maximum or base64.b64encode(raw).decode("ascii") != value:
        raise ValueError("noncanonical Base64 or invalid byte count")
    return raw


def perform(request):
    if not isinstance(request, dict) or set(request) != {"key_base64", "nonce_base64", "ciphertext_base64", "aad_base64"}:
        raise ValueError("unexpected fields")
    key = _decode(request["key_base64"], 32, 32)
    nonce = _decode(request["nonce_base64"], 24, 24)
    ciphertext = _decode(request["ciphertext_base64"], 16, 8208)
    aad = _decode(request["aad_base64"], 0, 1024)
    try:
        plaintext = crypto_aead_xchacha20poly1305_ietf_decrypt(ciphertext, aad, nonce, key)
    except CryptoError as error:
        raise ValueError("authentication failed") from error
    return {"data_base64": base64.b64encode(plaintext).decode("ascii")}
