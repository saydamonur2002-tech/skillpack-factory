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


def _distance(left, right):
    previous = list(range(len(right) + 1))
    for i, first in enumerate(left, 1):
        current = [i]
        for j, second in enumerate(right, 1):
            current.append(min(current[-1] + 1, previous[j] + 1,
                               previous[j - 1] + (first != second)))
        previous = current
    return previous[-1]


def perform(request):
    _fields(request, ("word", "words", "max_distance"))
    word = _string(request["word"], 64)
    words = {_string(value, 64) for value in _array(request["words"], 200)}
    limit = _integer(request["max_distance"], 0, 10)
    matches = [(distance, candidate) for candidate in words
               if (distance := _distance(word, candidate)) <= limit]
    return {"candidates": [{"word": candidate, "distance": distance} for distance, candidate in sorted(matches)]}
