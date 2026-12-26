import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _parse(request):
    _fields(request, ("status", "headers", "body"))
    status = request["status"]
    if (isinstance(status, bool) or not isinstance(status, (int, float))
            or not 100 <= status <= 599 or status != int(status)):
        raise ValueError("invalid HTTP status")
    body = request["body"]
    if not isinstance(body, str) or len(body) > 4096:
        raise ValueError("invalid body")
    body_bytes = body.encode("utf-8")
    headers = request["headers"]
    if not isinstance(headers, list) or len(headers) > 100:
        raise ValueError("invalid headers")
    normalized = {}
    for header in headers:
        _fields(header, ("name", "value"))
        name, value = header["name"], header["value"]
        if (not isinstance(name, str) or not 1 <= len(name) <= 64
                or re.fullmatch(r"[A-Za-z0-9-]+", name) is None):
            raise ValueError("invalid header name")
        name = name.lower()
        if name in normalized:
            raise ValueError("duplicate header name")
        if (not isinstance(value, str) or len(value) > 512
                or any(not 32 <= ord(char) <= 126 for char in value)):
            raise ValueError("invalid header value")
        normalized[name] = value
    return int(status), normalized, body, len(body_bytes)


def perform(request):
    status, headers, body, body_length = _parse(request)
    issues = []
    if "content-length" in headers:
        length = headers["content-length"]
        if re.fullmatch(r"[0-9]{1,10}", length) is None or int(length) != body_length:
            issues.append("content-length")
    if status in (204, 304) and body:
        issues.append("body-forbidden")
    return {"valid": not issues, "issues": issues}
