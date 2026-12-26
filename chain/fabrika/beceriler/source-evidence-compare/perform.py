def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _records(value):
    result = {}
    for record in _array(value, 100):
        _fields(record, ("id", "value"))
        identity = _string(record["id"], 64, 1)
        if identity in result:
            raise ValueError("duplicate ID")
        result[identity] = _string(record["value"], 1024)
    return result


def perform(request):
    _fields(request, ("claims", "evidence"))
    claims, evidence = _records(request["claims"]), _records(request["evidence"])
    output = {"matching": [], "conflicting": [], "missing": []}
    for identity, value in claims.items():
        if identity not in evidence:
            output["missing"].append(identity)
        elif evidence[identity] == value:
            output["matching"].append(identity)
        else:
            output["conflicting"].append(identity)
    return output
