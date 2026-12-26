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


def perform(request):
    _fields(request, ("title", "version", "routes"))
    title = _string(request["title"], 128, 1)
    version = _string(request["version"], 128, 1)
    paths, ids = {}, set()
    for route in _array(request["routes"], 100):
        _fields(route, ("path", "method", "operation_id"))
        path = _string(route["path"], 128, 1)
        method = route["method"]
        identity = _string(route["operation_id"], 128, 1)
        if (not path.startswith("/") or any(char.isspace() for char in path)
                or method not in ("get", "post", "put", "patch", "delete")
                or identity in ids or method in paths.get(path, {})):
            raise ValueError("invalid or duplicate route")
        ids.add(identity)
        paths.setdefault(path, {})[method] = {"operationId": identity,
                                             "responses": {"200": {"description": "OK"}}}
    return {"openapi": {"openapi": "3.1.0", "info": {"title": title, "version": version}, "paths": paths}}
