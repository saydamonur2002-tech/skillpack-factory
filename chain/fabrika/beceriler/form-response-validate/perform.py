def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _unique(values):
    if len(set(values)) != len(values):
        raise ValueError("duplicate values")
    return values


def perform(request):
    _fields(request, ("required", "answers"))
    required = _unique([_string(key, 64, 1) for key in _array(request["required"], 100)])
    answers = request["answers"]
    if not isinstance(answers, dict) or len(answers) > 100:
        raise ValueError("invalid answers")
    for key, value in answers.items():
        _string(key, 1024)
        _string(value, 1024)
    missing = [key for key in required if answers.get(key, "") == ""]
    return {"missing": missing, "valid": not missing}
