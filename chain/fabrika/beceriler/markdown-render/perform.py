from markdown_it import MarkdownIt


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("markdown",))
    markdown = _string(request["markdown"], 8192)
    parser = MarkdownIt("commonmark", {"html": False, "linkify": False, "typographer": False})
    return {"html": parser.render(markdown)}
