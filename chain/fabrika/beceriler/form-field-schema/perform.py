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


def perform(request):
    _fields(request, ("fields",))
    properties = {}
    required = []
    for field in _array(request["fields"], 100):
        _fields(field, ("name", "type", "required"))
        name = _string(field["name"], 64, 1)
        field_type = field["type"]
        if name in properties or field_type not in ("string", "integer", "boolean"):
            raise ValueError("duplicate or invalid field")
        if not isinstance(field["required"], bool):
            raise ValueError("required flag must be boolean")
        properties[name] = {"type": field_type}
        if field["required"]:
            required.append(name)
    return {"schema": {"type": "object", "properties": properties, "required": required,
                       "additionalProperties": False}}
