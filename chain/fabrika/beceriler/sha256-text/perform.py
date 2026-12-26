import hashlib


def perform(request):
    if not isinstance(request, dict) or set(request) != {"text"}:
        raise ValueError("expected text")
    text = request["text"]
    if not isinstance(text, str) or len(text) > 8192:
        raise ValueError("invalid text length or type")
    # Strict UTF-8 encoding rejects non-scalar surrogate code points.
    data = text.encode("utf-8")
    return {"sha256": hashlib.sha256(data).hexdigest()}
