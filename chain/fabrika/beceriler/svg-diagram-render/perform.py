import re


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


def _identity(value):
    if not isinstance(value, str) or re.fullmatch(r"[A-Za-z0-9_-]{1,32}", value) is None:
        raise ValueError("invalid node id")
    return value


def perform(request):
    _fields(request, ("nodes", "edges"))
    nodes = {}
    for node in _array(request["nodes"], 50):
        _fields(node, ("id", "x", "y"))
        identity = _identity(node["id"])
        if identity in nodes:
            raise ValueError("duplicate node")
        nodes[identity] = (_integer(node["x"], -10000, 10000), _integer(node["y"], -10000, 10000))
    chunks = ['<svg xmlns="http://www.w3.org/2000/svg">']
    for edge in _array(request["edges"], 100):
        _fields(edge, ("from", "to"))
        source, target = _identity(edge["from"]), _identity(edge["to"])
        if source not in nodes or target not in nodes:
            raise ValueError("unknown edge endpoint")
        x1, y1 = nodes[source]
        x2, y2 = nodes[target]
        chunks.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    for identity, (x, y) in nodes.items():
        chunks.append(f'<circle id="{identity}" cx="{x}" cy="{y}" r="5"/>')
    chunks.append("</svg>")
    return {"svg": "".join(chunks)}
