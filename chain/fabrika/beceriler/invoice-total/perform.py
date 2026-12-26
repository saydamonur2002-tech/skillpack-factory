def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError("invalid array")
    return value


def perform(request):
    _fields(request, ("lines",))
    net = tax = 0
    for line in _array(request["lines"], 100):
        _fields(line, ("unit_cents", "quantity", "tax_basis_points"))
        unit = _integer(line["unit_cents"], 0, 1000000)
        quantity = _integer(line["quantity"], 0, 10000)
        rate = _integer(line["tax_basis_points"], 0, 10000)
        line_net = unit * quantity
        net += line_net
        tax += (line_net * rate + 5000) // 10000
    return {"net_cents": net, "tax_cents": tax, "total_cents": net + tax}
