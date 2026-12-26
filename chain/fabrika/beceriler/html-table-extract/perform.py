from html.parser import HTMLParser


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


class _Table(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.table_count = 0
        self.in_table = False
        self.row = None
        self.cell = None
        self.cell_tag = None
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            if self.in_table:
                raise ValueError("nested table")
            self.in_table = True
            self.table_count += 1
        elif tag == "tr":
            if not self.in_table or self.row is not None:
                raise ValueError("unbalanced row")
            self.row = []
        elif tag in ("td", "th"):
            if self.row is None or self.cell is not None:
                raise ValueError("unbalanced cell")
            self.cell = []
            self.cell_tag = tag

    def handle_endtag(self, tag):
        if tag == "table":
            if not self.in_table or self.row is not None:
                raise ValueError("unbalanced table")
            self.in_table = False
        elif tag == "tr":
            if self.row is None or self.cell is not None:
                raise ValueError("unbalanced row")
            if self.table_count == 1:
                self.rows.append(self.row)
            self.row = None
        elif tag in ("td", "th"):
            if self.cell is None or self.cell_tag != tag:
                raise ValueError("unbalanced cell")
            self.row.append("".join(self.cell))
            self.cell = None
            self.cell_tag = None

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


def perform(request):
    _fields(request, ("html",))
    parser = _Table()
    parser.feed(_string(request["html"], 8192))
    parser.close()
    if parser.in_table or parser.row is not None or parser.cell is not None:
        raise ValueError("unbalanced table markup")
    return {"rows": parser.rows}
