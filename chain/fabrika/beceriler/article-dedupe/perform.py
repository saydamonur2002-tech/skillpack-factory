def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, limit):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError("invalid array")
    return value


def _string(value, limit, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= limit:
        raise ValueError("invalid string")
    return value


def perform(request):
    _fields(request, ("articles",))
    seen_ids, seen_text = set(), set()
    articles, removed = [], []
    for record in _array(request["articles"], 100):
        _fields(record, ("id", "text"))
        identity = _string(record["id"], 64, 1)
        text = _string(record["text"], 2048)
        if identity in seen_ids:
            raise ValueError("duplicate id")
        seen_ids.add(identity)
        if text in seen_text:
            removed.append(identity)
        else:
            seen_text.add(text)
            articles.append({"id": identity, "text": text})
    return {"articles": articles, "removed_ids": removed}
