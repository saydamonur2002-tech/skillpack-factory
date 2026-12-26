import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("descriptor",))
    descriptor = _string(request["descriptor"], 256)
    match = re.fullmatch(r"([0-9A-Fa-f]{4}):([0-9A-Fa-f]{4}):([A-Za-z0-9_-]{1,64})", descriptor)
    if match is None:
        raise ValueError("invalid peripheral descriptor")
    vendor, product, serial = match.groups()
    return {"vendor_id": vendor.lower(), "product_id": product.lower(), "serial": serial}
