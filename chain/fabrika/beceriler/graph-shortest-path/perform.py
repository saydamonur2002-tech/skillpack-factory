import heapq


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


def perform(request):
    _fields(request, ("nodes", "edges", "start", "end"))
    nodes = [_string(value, 32, 1) for value in _array(request["nodes"], 50, 1)]
    if len(set(nodes)) != len(nodes):
        raise ValueError("duplicate node")
    adjacent = {node: {} for node in nodes}
    start = _string(request["start"], 32, 1)
    end = _string(request["end"], 32, 1)
    if start not in adjacent or end not in adjacent:
        raise ValueError("unknown endpoint")
    for edge in _array(request["edges"], 200):
        _fields(edge, ("from", "to", "weight"))
        source = _string(edge["from"], 32, 1)
        target = _string(edge["to"], 32, 1)
        weight = _integer(edge["weight"], 1, 10000)
        if (source not in adjacent or target not in adjacent
                or source == target or target in adjacent[source]):
            raise ValueError("invalid or duplicate edge")
        adjacent[source][target] = weight
    best = {start: (0, (start,))}
    heap = [(0, (start,))]
    while heap:
        distance, path = heapq.heappop(heap)
        node = path[-1]
        if best[node] != (distance, path):
            continue
        if node == end:
            return {"distance": distance, "path": list(path)}
        for neighbor, weight in adjacent[node].items():
            candidate = (distance + weight, path + (neighbor,))
            if neighbor not in best or candidate < best[neighbor]:
                best[neighbor] = candidate
                heapq.heappush(heap, candidate)
    return {"distance": None, "path": []}
