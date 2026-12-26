from collections import Counter
from html.parser import HTMLParser


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


class _Tags(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = Counter()

    def handle_starttag(self, tag, attrs):
        self.tags[tag] += 1

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def _counts(text):
    parser = _Tags()
    parser.feed(text)
    parser.close()
    return parser.tags


def _positive(counts):
    return [{"tag": tag, "count": counts[tag]} for tag in sorted(counts)]


def perform(request):
    _fields(request, ("before", "after"))
    before = _counts(_string(request["before"], 8192))
    after = _counts(_string(request["after"], 8192))
    return {"added": _positive(after - before), "removed": _positive(before - after)}
