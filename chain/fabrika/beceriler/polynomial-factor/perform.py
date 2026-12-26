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


def _bounded(value):
    if abs(value) > 9007199254740991:
        raise ValueError("coefficient overflow")
    return value


def perform(request):
    _fields(request, ("coefficients", "root"))
    coefficients = [_integer(value, -1000, 1000) for value in _array(request["coefficients"], 20, 2)]
    root = _integer(request["root"], -100, 100)
    if coefficients[-1] == 0:
        raise ValueError("zero highest coefficient")
    quotient = [coefficients[-1]]
    for coefficient in reversed(coefficients[1:-1]):
        quotient.append(_bounded(coefficient + root * quotient[-1]))
    remainder = _bounded(coefficients[0] + root * quotient[-1])
    return {"quotient": list(reversed(quotient)), "remainder": remainder}
