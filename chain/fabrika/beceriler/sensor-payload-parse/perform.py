import re
from decimal import Decimal


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 2048)
    match = re.fullmatch(r"([A-Za-z0-9_-]{1,64}),([+-]?[0-9]{1,9}(?:\.[0-9]{1,6})?),([A-Za-z0-9/%_-]{1,16})", text)
    if match is None:
        raise ValueError("invalid sensor payload")
    sensor_id, value, unit = match.groups()
    decimal = Decimal(value)
    if not decimal:
        canonical = "0"
    else:
        canonical = format(decimal, "f")
        if "." in canonical:
            canonical = canonical.rstrip("0").rstrip(".")
    return {"sensor_id": sensor_id, "value": canonical, "unit": unit}
