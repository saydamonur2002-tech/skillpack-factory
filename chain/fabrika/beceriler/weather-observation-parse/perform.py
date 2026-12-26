import re
from decimal import Decimal


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _canonical(text, low, high):
    value = Decimal(text)
    if not low <= value <= high:
        raise ValueError("measurement outside range")
    if value == 0:
        return "0"
    output = format(value, "f")
    return output.rstrip("0").rstrip(".") if "." in output else output


def perform(request):
    _fields(request, ("text",))
    text = _string(request["text"], 2048)
    match = re.fullmatch(r"station=([A-Za-z0-9_-]{1,64});temperature_c=([+-]?[0-9]+(?:\.[0-9]{1,3})?);humidity_percent=([0-9]+(?:\.[0-9]{1,3})?)", text)
    if match is None:
        raise ValueError("invalid observation")
    station, temperature, humidity = match.groups()
    return {"station": station, "temperature_c": _canonical(temperature, -100, 100),
            "humidity_percent": _canonical(humidity, 0, 100)}
