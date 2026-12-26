def _fields(value, names):
    if not isinstance(value, dict) or set(value) != set(names):
        raise ValueError("unexpected fields")


def _rows(value, maximum):
    if not isinstance(value, list) or not 1 <= len(value) <= maximum:
        raise ValueError("invalid image height")
    width = None
    for row in value:
        if not isinstance(row, str) or not 1 <= len(row) <= maximum or any(char not in "01" for char in row):
            raise ValueError("invalid binary row")
        if width is None:
            width = len(row)
        elif len(row) != width:
            raise ValueError("nonrectangular image")
    return value


def _bbox(rows):
    foreground = [(x, y) for y, row in enumerate(rows) for x, char in enumerate(row) if char == "1"]
    if not foreground:
        return None
    left = min(x for x, _ in foreground)
    right = max(x for x, _ in foreground) + 1
    top = min(y for _, y in foreground)
    bottom = max(y for _, y in foreground) + 1
    return left, top, right, bottom


def _crop(rows, bounds):
    left, top, right, bottom = bounds
    return tuple(row[left:right] for row in rows[top:bottom])


def _runs(nonempty):
    start = None
    for index, occupied in enumerate(nonempty):
        if occupied and start is None:
            start = index
        elif not occupied and start is not None:
            yield start, index
            start = None
    if start is not None:
        yield start, len(nonempty)


def perform(request):
    _fields(request, ("rows", "templates", "word_gap"))
    rows = _rows(request["rows"], 128)
    gap = request["word_gap"]
    if (isinstance(gap, bool) or not isinstance(gap, (int, float))
            or not 1 <= gap <= 8 or gap != int(gap)):
        raise ValueError("invalid word gap")
    templates = request["templates"]
    if not isinstance(templates, list) or not 1 <= len(templates) <= 32:
        raise ValueError("invalid templates")
    texts = set()
    glyphs = {}
    for template in templates:
        _fields(template, ("text", "rows"))
        text = template["text"]
        if (not isinstance(text, str) or len(text) != 1 or not text.isprintable()
                or text.isspace() or text == "?" or text in texts):
            raise ValueError("invalid or duplicate template text")
        bitmap = _rows(template["rows"], 16)
        bounds = _bbox(bitmap)
        if bounds is None:
            raise ValueError("empty template")
        cropped = _crop(bitmap, bounds)
        if cropped in glyphs:
            raise ValueError("duplicate cropped template")
        glyphs[cropped] = text
        texts.add(text)

    lines, boxes = [], []
    for band_top, band_bottom in _runs(["1" in row for row in rows]):
        band = rows[band_top:band_bottom]
        columns = [any(row[x] == "1" for row in band) for x in range(len(rows[0]))]
        line = []
        previous_right = None
        for run_left, run_right in _runs(columns):
            run = [row[run_left:run_right] for row in band]
            bounds = _bbox(run)
            left, top, right, bottom = bounds
            text = glyphs.get(_crop(run, bounds), "?")
            x, y = run_left + left, band_top + top
            if previous_right is not None and x - previous_right >= gap:
                line.append(" ")
            line.append(text)
            boxes.append({"text": text, "x": x, "y": y, "width": right - left, "height": bottom - top})
            previous_right = run_left + right
        lines.append("".join(line))
    return {"text": "\n".join(lines), "boxes": boxes}
