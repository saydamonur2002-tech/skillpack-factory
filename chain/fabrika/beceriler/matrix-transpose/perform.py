def perform(request):
    if not isinstance(request, dict) or set(request) != {"matrix"}:
        raise ValueError("expected matrix")
    matrix = request["matrix"]
    if not isinstance(matrix, list) or not 1 <= len(matrix) <= 32:
        raise ValueError("invalid matrix row count")
    width = None
    rows = []
    for row in matrix:
        if not isinstance(row, list) or not 1 <= len(row) <= 32:
            raise ValueError("invalid matrix column count")
        if width is None:
            width = len(row)
        if len(row) != width:
            raise ValueError("matrix rows must have equal length")
        for value in row:
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not -1000000 <= value <= 1000000 or int(value) != value):
                raise ValueError("invalid matrix element")
        rows.append([int(value) for value in row])
    return {"matrix": [list(column) for column in zip(*rows)]}
