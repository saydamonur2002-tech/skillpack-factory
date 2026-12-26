import heapq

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


def _topological(request):
    _fields(request, ("nodes", "edges"))
    nodes = _unique([_string(value, 64, 1) for value in _array(request["nodes"], 100)])
    indegree = {node: 0 for node in nodes}
    adjacency = {node: [] for node in nodes}
    edges = set()
    for edge in _array(request["edges"], 1000):
        source, target = [_string(value, 64, 1) for value in _array(edge, 2, 2)]
        if source not in indegree or target not in indegree or source == target:
            raise ValueError("invalid edge")
        if (source, target) in edges:
            raise ValueError("duplicate edge")
        edges.add((source, target))
        indegree[target] += 1
        adjacency[source].append(target)
    available = [node for node in nodes if indegree[node] == 0]
    heapq.heapify(available)
    order = []
    while available:
        node = heapq.heappop(available)
        order.append(node)
        for target in adjacency[node]:
            indegree[target] -= 1
            if indegree[target] == 0:
                heapq.heappush(available, target)
    return order, len(nodes)


def perform(request):
    order, size = _topological(request)
    if len(order) != size:
        raise ValueError("directed cycle")
    return {"order": order}
