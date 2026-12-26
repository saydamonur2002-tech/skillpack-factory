import string

def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected object fields")


def _integer(value, minimum, maximum):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not minimum <= value <= maximum or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("password", "min_length"))
    password = _string(request["password"], 128)
    min_length = _integer(request["min_length"], 1, 128)
    checks = [
        ("length", len(password) >= min_length),
        ("uppercase", any(char in string.ascii_uppercase for char in password)),
        ("lowercase", any(char in string.ascii_lowercase for char in password)),
        ("digit", any(char in string.digits for char in password)),
        ("symbol", any(char in string.punctuation for char in password)),
    ]
    missing = [name for name, satisfied in checks if not satisfied]
    return {"valid": not missing, "missing": missing}
