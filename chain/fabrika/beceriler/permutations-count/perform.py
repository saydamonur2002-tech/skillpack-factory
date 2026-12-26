import math


def perform(request):
    if not isinstance(request, dict) or set(request) != {"n", "k"}:
        raise ValueError("expected n and k")
    n, k = request["n"], request["k"]
    for value in (n, k):
        if (isinstance(value, bool) or not isinstance(value, (int, float))
                or not 0 <= value <= 100 or int(value) != value):
            raise ValueError("expected integer in range 0..100")
    if k > n:
        raise ValueError("k exceeds n")
    return {"count": str(math.perm(int(n), int(k)))}
