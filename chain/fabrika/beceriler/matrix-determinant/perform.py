from itertools import permutations
from math import prod


def perform(request):
    if not isinstance(request, dict) or set(request) != {"matrix"}:
        raise ValueError("expected matrix")
    matrix = request["matrix"]
    if not isinstance(matrix, list) or not 1 <= len(matrix) <= 6:
        raise ValueError("invalid matrix size")
    size = len(matrix)
    rows = []
    for row in matrix:
        if not isinstance(row, list) or len(row) != size:
            raise ValueError("expected square matrix")
        for value in row:
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not -100 <= value <= 100 or value != int(value)):
                raise ValueError("invalid matrix element")
        rows.append([int(value) for value in row])

    determinant = 0
    for columns in permutations(range(size)):
        inversions = sum(columns[i] > columns[j]
                         for i in range(size) for j in range(i + 1, size))
        term = prod(rows[i][column] for i, column in enumerate(columns))
        determinant += -term if inversions % 2 else term
    return {"determinant": determinant}
