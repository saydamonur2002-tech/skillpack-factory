def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("interval_days", "grade"))
    interval = _integer(request["interval_days"], 0, 3650)
    grade = _integer(request["grade"], 0, 5)
    following = 1 if grade <= 2 else min(3650, max(1, interval * (grade - 2)))
    return {"next_interval_days": following}
