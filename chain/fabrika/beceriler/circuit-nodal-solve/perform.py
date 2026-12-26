from fractions import Fraction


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


def _endpoint(value, indices, ground):
    node = _string(value, 16, 1)
    if node == "0" and ground:
        return None
    if node not in indices:
        raise ValueError("unknown node")
    return indices[node]


def perform(request):
    _fields(request, ("nodes", "resistors", "currents"))
    nodes = [_string(value, 16, 1) for value in _array(request["nodes"], 6, 1)]
    if len(set(nodes)) != len(nodes) or "0" in nodes:
        raise ValueError("invalid nodes")
    indices = {node: index for index, node in enumerate(nodes)}
    size = len(nodes)
    matrix = [[Fraction(0) for _ in range(size + 1)] for _ in nodes]
    for resistor in _array(request["resistors"], 20):
        _fields(resistor, ("from", "to", "ohms"))
        source = _endpoint(resistor["from"], indices, True)
        target = _endpoint(resistor["to"], indices, True)
        if source == target:
            raise ValueError("identical resistor endpoints")
        conductance = Fraction(1, _integer(resistor["ohms"], 1, 1000))
        for index in (source, target):
            if index is not None:
                matrix[index][index] += conductance
        if source is not None and target is not None:
            matrix[source][target] -= conductance
            matrix[target][source] -= conductance
    for current in _array(request["currents"], 20):
        _fields(current, ("node", "amps"))
        node = _endpoint(current["node"], indices, False)
        matrix[node][-1] += _integer(current["amps"], -100, 100)
    for column in range(size):
        pivot = next((index for index in range(column, size) if matrix[index][column]), None)
        if pivot is None:
            raise ValueError("singular conductance matrix")
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        divisor = matrix[column][column]
        matrix[column] = [value / divisor for value in matrix[column]]
        for row in range(size):
            if row != column:
                multiplier = matrix[row][column]
                matrix[row] = [value - multiplier * other for value, other in zip(matrix[row], matrix[column])]
    return {"voltages": [{"node": node, "volts": str(matrix[index][-1])}
                         for index, node in enumerate(nodes)]}
