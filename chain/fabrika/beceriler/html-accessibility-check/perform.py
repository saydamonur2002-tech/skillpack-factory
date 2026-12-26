from html.parser import HTMLParser


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


class _Images(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.images = 0
        self.missing = 0

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.images += 1
            if not any(name == "alt" and value is not None for name, value in attrs):
                self.missing += 1

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def perform(request):
    _fields(request, ("html",))
    text = _string(request["html"], 8192)
    parser = _Images()
    parser.feed(text)
    parser.close()
    return {"images": parser.images, "missing_alt": parser.missing}
