def _matrix(value):
    if not isinstance(value, list) or not 1 <= len(value) <= 16:
        raise ValueError("invalid row count")
    width = None
    rows = []
    for row in value:
        if not isinstance(row, list) or not 1 <= len(row) <= 16:
            raise ValueError("invalid column count")
        if width is None:
            width = len(row)
        if len(row) != width:
            raise ValueError("matrix rows must have equal length")
        for cell in row:
            if (isinstance(cell, bool) or not isinstance(cell, (int, float))
                    or not -1000 <= cell <= 1000 or cell != int(cell)):
                raise ValueError("invalid matrix element")
        rows.append([int(cell) for cell in row])
    return rows


def perform(request):
    if not isinstance(request, dict) or set(request) != {"left", "right"}:
        raise ValueError("expected left and right matrices")
    left, right = _matrix(request["left"]), _matrix(request["right"])
    if len(left[0]) != len(right):
        raise ValueError("incompatible matrix dimensions")
    columns = list(zip(*right))
    result = [[sum(a * b for a, b in zip(row, column)) for column in columns]
              for row in left]
    return {"matrix": result}
