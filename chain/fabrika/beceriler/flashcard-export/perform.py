def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError("invalid array")
    return value


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def _escape(value):
    text = _string(value, 256)
    return text.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


def perform(request):
    _fields(request, ("cards",))
    lines = []
    for card in _array(request["cards"], 100):
        _fields(card, ("front", "back"))
        lines.append(_escape(card["front"]) + "\t" + _escape(card["back"]) + "\n")
    return {"tsv": "".join(lines)}
