import re


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _name(value):
    if not isinstance(value, str) or re.fullmatch(r"[a-z0-9-]{1,64}", value) is None:
        raise ValueError("invalid package name")
    return value


def _names(value):
    names = [_name(name) for name in _array(value, 100)]
    if len(set(names)) != len(names):
        raise ValueError("duplicate names")
    return names


def perform(request):
    _fields(request, ("packages", "roots"))
    packages = {}
    for package in _array(request["packages"], 100):
        _fields(package, ("name", "requires"))
        name = _name(package["name"])
        if name in packages:
            raise ValueError("duplicate package")
        packages[name] = sorted(_names(package["requires"]))
    roots = sorted(_names(request["roots"]))
    order, active, finished = [], set(), set()

    def visit(name):
        if name in active or name not in packages:
            raise ValueError("dependency cycle or missing package")
        if name in finished:
            return
        active.add(name)
        for dependency in packages[name]:
            visit(dependency)
        active.remove(name)
        finished.add(name)
        order.append(name)

    for root in roots:
        visit(root)
    return {"install_order": order}
