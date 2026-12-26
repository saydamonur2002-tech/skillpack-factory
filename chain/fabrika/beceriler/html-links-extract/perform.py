from html.parser import HTMLParser


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


class _Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for name, value in attrs:
                if name == "href":
                    if value is not None:
                        self.links.append(value)
                    break

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def perform(request):
    _fields(request, ("html",))
    text = _string(request["html"], 8192)
    parser = _Links()
    parser.feed(text)
    parser.close()
    return {"links": parser.links}
