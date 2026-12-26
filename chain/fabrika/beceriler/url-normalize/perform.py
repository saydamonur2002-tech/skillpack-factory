import re


def perform(request):
    if not isinstance(request, dict) or set(request) != {"url"}:
        raise ValueError("expected url")
    url = request["url"]
    if not isinstance(url, str) or len(url) > 2048:
        raise ValueError("invalid URL")
    if any(ord(char) < 33 or ord(char) > 126 for char in url):
        raise ValueError("URL must contain printable ASCII without whitespace")
    if re.search(r"%(?![0-9A-Fa-f]{2})", url):
        raise ValueError("malformed percent escape")

    match = re.fullmatch(r"(https?)://([^/?#]+)([^#]*)(?:#.*)?", url, re.IGNORECASE)
    if match is None:
        raise ValueError("expected absolute HTTP or HTTPS URL")
    scheme, authority, remainder = match.groups()
    scheme = scheme.lower()
    host_port = re.fullmatch(r"([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)(?::([0-9]+))?", authority)
    if host_port is None:
        raise ValueError("invalid hostname or port")
    host, port = host_port.groups()
    host = host.lower()
    if port is not None:
        number = int(port)
        if not 1 <= number <= 65535:
            raise ValueError("port outside valid range")
        default = 80 if scheme == "http" else 443
        if number != default:
            host += ":" + port
    if not remainder or remainder.startswith("?"):
        remainder = "/" + remainder
    return {"url": scheme + "://" + host + remainder}
