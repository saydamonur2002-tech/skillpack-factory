import re
import unicodedata


def _fields(value, names):
    if not isinstance(value, dict) or set(value) != set(names):
        raise ValueError("unexpected fields")


def _language(value):
    if not isinstance(value, str) or re.fullmatch(r"[a-z]{2,3}(?:-[A-Z]{2})?", value) is None:
        raise ValueError("invalid language code")
    return value


def _words(value, max_length, max_words, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= max_length:
        raise ValueError("invalid text length")
    if any(unicodedata.category(char).startswith("C") and char not in "\t\n\r" for char in value):
        raise ValueError("invalid control character")
    words = tuple(value.split())
    if not minimum <= len(words) <= max_words:
        raise ValueError("invalid token count")
    return words


def perform(request):
    _fields(request, ("source_language", "target_language", "text", "phrases"))
    source = _language(request["source_language"])
    target = _language(request["target_language"])
    if source == target:
        raise ValueError("source and target languages must differ")
    words = _words(request["text"], 1024, 128)
    phrases = request["phrases"]
    if not isinstance(phrases, list) or not 1 <= len(phrases) <= 64:
        raise ValueError("invalid phrase table")
    table = {}
    for phrase in phrases:
        _fields(phrase, ("source", "target"))
        key = _words(phrase["source"], 128, 8, 1)
        value = _words(phrase["target"], 128, 16, 1)
        if key in table:
            raise ValueError("duplicate phrase")
        table[key] = value

    translated, untranslated = [], []
    position = 0
    while position < len(words):
        for length in range(min(8, len(words) - position), 0, -1):
            match = table.get(words[position:position + length])
            if match is not None:
                translated.extend(match)
                position += length
                break
        else:
            translated.append(words[position])
            untranslated.append(position)
            position += 1
    return {"text": " ".join(translated), "untranslated": untranslated}
