def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _integer(value, low, high):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not low <= value <= high or int(value) != value):
        raise ValueError("invalid integer")
    return int(value)


def perform(request):
    _fields(request, ("width", "height", "columns", "rows", "gap"))
    width = _integer(request["width"], 1, 10000)
    height = _integer(request["height"], 1, 10000)
    columns = _integer(request["columns"], 1, 20)
    rows = _integer(request["rows"], 1, 20)
    gap = _integer(request["gap"], 0, 1000)
    usable_width = width - (columns - 1) * gap
    usable_height = height - (rows - 1) * gap
    if usable_width < columns or usable_height < rows:
        raise ValueError("insufficient usable dimensions")
    cell_width, cell_height = usable_width // columns, usable_height // rows
    return {"cells": [{"x": col * (cell_width + gap), "y": row * (cell_height + gap),
                       "width": cell_width, "height": cell_height}
                      for row in range(rows) for col in range(columns)]}
