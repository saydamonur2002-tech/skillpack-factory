import re


_VOWEL_WORDS = {"apple", "egg", "idea", "orange", "umbrella", "hour", "honest", "honor"}
_CONSONANT_WORDS = {"book", "car", "dog", "house", "university", "uniform", "user", "one"}
_VERBS = {
    "he": {"are": "is", "have": "has", "do": "does"},
    "she": {"are": "is", "have": "has", "do": "does"},
    "it": {"are": "is", "have": "has", "do": "does"},
    "they": {"is": "are", "has": "have", "does": "do"},
    "we": {"is": "are", "has": "have", "does": "do"},
    "you": {"is": "are", "has": "have", "does": "do"},
    "i": {"is": "am", "are": "am", "has": "have", "does": "do"},
}


def _case(value, original):
    if original.isupper():
        return value.upper()
    if original[0].isupper():
        return value.capitalize()
    return value


def perform(request):
    if not isinstance(request, dict) or set(request) != {"text", "language"}:
        raise ValueError("unexpected fields")
    text = request["text"]
    if request["language"] != "en" or not isinstance(text, str) or len(text) > 4096:
        raise ValueError("invalid text or language")
    if any(0xD800 <= ord(char) <= 0xDFFF for char in text):
        raise ValueError("invalid Unicode surrogate")

    tokens = list(re.finditer(r"(?<!\w)[A-Za-z]+(?!\w)", text))
    issues = []

    def add(token, rule, replacement):
        issues.append((token.start(), token.end(), rule, replacement))

    for first, second in zip(tokens, tokens[1:]):
        gap = text[first.end():second.start()]
        if not gap or any(char not in " \t" for char in gap):
            continue
        left, right = first.group(), second.group()
        left_lower, right_lower = left.lower(), right.lower()

        if left_lower == right_lower:
            add(second, "repeated-word", "")
        if left in ("a", "A") and right_lower in _VOWEL_WORDS:
            add(first, "article-vowel", "An" if left == "A" else "an")
        if left in ("an", "An", "AN") and right_lower in _CONSONANT_WORDS:
            add(first, "article-consonant", "A" if left.startswith("A") else "a")

        correction = _VERBS.get(left_lower, {}).get(right_lower)
        if correction is not None:
            add(second, "subject-verb", _case(correction, right))

    return {"issues": [{"start": start, "end": end, "rule": rule, "replacement": replacement}
                       for start, end, rule, replacement in sorted(set(issues))]}
