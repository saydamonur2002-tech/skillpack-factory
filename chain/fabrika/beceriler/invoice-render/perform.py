import html


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("number", "customer", "lines"))
    number = html.escape(_string(request["number"], 128, 1), quote=True)
    customer = html.escape(_string(request["customer"], 128, 1), quote=True)
    chunks = [f"<article><h1>Invoice {number}</h1><p>{customer}</p><table>"]
    total = 0
    for line in _array(request["lines"], 100):
        _fields(line, ("description", "quantity", "unit_cents"))
        description = html.escape(_string(line["description"], 128, 1), quote=True)
        quantity = _integer(line["quantity"], 0, 10000)
        unit = _integer(line["unit_cents"], 0, 1000000)
        cost = quantity * unit
        total += cost
        chunks.append(f"<tr><td>{description}</td><td>{quantity}</td><td>{unit}</td><td>{cost}</td></tr>")
    chunks.append(f"</table><p>Total: {total}</p></article>")
    return {"html": "".join(chunks)}
