def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def perform(request):
    _fields(request, ("current", "next"))
    current, following = request["current"], request["next"]
    transitions = {"new": ("paid", "cancelled"),
                   "paid": ("shipped", "cancelled"),
                   "shipped": ("delivered",),
                   "delivered": (), "cancelled": ()}
    if (not isinstance(current, str) or current not in transitions
            or not isinstance(following, str) or following not in transitions):
        raise ValueError("invalid status")
    return {"allowed": current == following or following in transitions[current]}
