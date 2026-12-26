from fractions import Fraction


def _integer(value):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not -100 <= value <= 100 or value != int(value)):
        raise ValueError("invalid integer")
    return int(value)


def _array(value, minimum, maximum):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array length")
    return value


def _pivot(rows, basis, row_index, column):
    divisor = rows[row_index][column]
    pivot = [value / divisor for value in rows[row_index]]
    rows[row_index] = pivot
    for index, row in enumerate(rows):
        if index != row_index and row[column]:
            factor = row[column]
            rows[index] = [value - factor * other for value, other in zip(row, pivot)]
    basis[row_index] = column
    return pivot


def _simplex(rows, basis, objectives):
    """Minimize a list of objectives in lexicographic priority.

    Each reduced-cost column has the same lexicographic comparison as
    the corresponding objective change. Bland's smallest-index rule
    selects entering and tied leaving variables, including at zero steps.
    """
    columns = len(objectives[0])
    reduced = [[Fraction(value) for value in objective] for objective in objectives]
    for objective, costs in zip(objectives, reduced):
        for row, basic in zip(rows, basis):
            factor = objective[basic]
            if factor:
                costs[:] = [cost - factor * value for cost, value in zip(costs, row)]
    zero = (0,) * len(reduced)

    while True:
        basic_columns = set(basis)
        entering = next((column for column in range(columns)
                         if column not in basic_columns
                         and tuple(costs[column] for costs in reduced) < zero), None)
        if entering is None:
            return True
        candidates = [(row[-1] / row[entering], basis[index], index)
                      for index, row in enumerate(rows) if row[entering] > 0]
        if not candidates:
            return False
        _, _, leaving = min(candidates)
        pivot = _pivot(rows, basis, leaving, entering)
        for costs in reduced:
            factor = costs[entering]
            if factor:
                costs[:] = [cost - factor * value for cost, value in zip(costs, pivot)]


def _feasible_tableau(matrix, bounds, variables):
    """Construct slack/surplus variables and minimize artificial variables."""
    ordinary = variables + len(bounds)
    artificial_count = sum(bound < 0 for bound in bounds)
    columns = ordinary + artificial_count
    rows, basis = [], []
    artificial = ordinary
    for index, (coefficients, bound) in enumerate(zip(matrix, bounds)):
        sign = -1 if bound < 0 else 1
        row = [Fraction(sign * value) for value in coefficients]
        row.extend(Fraction(0) for _ in range(columns - variables))
        row[variables + index] = Fraction(sign)
        if sign < 0:
            row[artificial] = Fraction(1)
            basis.append(artificial)
            artificial += 1
        else:
            basis.append(variables + index)
        row.append(Fraction(abs(bound)))
        rows.append(row)

    if artificial_count:
        objective = [0] * ordinary + [1] * artificial_count
        if not _simplex(rows, basis, [objective]):
            raise ArithmeticError("artificial objective cannot be unbounded")
        if any(row[-1] for row, basic in zip(rows, basis) if basic >= ordinary):
            return None

        # Every remaining basic artificial variable has value zero.
        # Replace it with an ordinary column, or remove its redundant row.
        index = 0
        while index < len(rows):
            if basis[index] < ordinary:
                index += 1
                continue
            basic_columns = set(basis)
            column = next((candidate for candidate in range(ordinary)
                           if candidate not in basic_columns and rows[index][candidate]), None)
            if column is None:
                del rows[index]
                del basis[index]
            else:
                _pivot(rows, basis, index, column)
                index += 1
        rows = [row[:ordinary] + [row[-1]] for row in rows]
    return rows, basis


def perform(request):
    if not isinstance(request, dict) or set(request) != {"c", "A", "b"}:
        raise ValueError("unexpected fields")
    c = [_integer(value) for value in _array(request["c"], 1, 8)]
    variables = len(c)
    matrix = [[_integer(value) for value in _array(row, variables, variables)]
              for row in _array(request["A"], 1, 16)]
    bounds = [_integer(value) for value in _array(request["b"], len(matrix), len(matrix))]
    feasible = _feasible_tableau(matrix, bounds, variables)
    if feasible is None:
        return {"status": "infeasible", "objective": None, "solution": []}

    rows, basis = feasible
    slacks = len(matrix)
    # Minimize the original objective first, then x[0], x[1], ... .
    # Lexicographic reduced costs do all these priorities in one tableau.
    objectives = [c + [0] * slacks]
    objectives.extend([int(index == coordinate) for index in range(variables)] + [0] * slacks
                      for coordinate in range(variables))
    if not _simplex(rows, basis, objectives):
        return {"status": "unbounded", "objective": None, "solution": []}

    solution = [Fraction(0) for _ in range(variables)]
    for row, basic in zip(rows, basis):
        if basic < variables:
            solution[basic] = row[-1]
    objective = sum(coefficient * value for coefficient, value in zip(c, solution))
    return {"status": "optimal", "objective": str(objective), "solution": [str(value) for value in solution]}
