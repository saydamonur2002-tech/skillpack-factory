import re

from zeyrek import MorphAnalyzer


def perform(request):
    if not isinstance(request, dict) or set(request) != {"language", "word"}:
        raise ValueError("unexpected fields")
    word = request["word"]
    letters = "A-Za-zÇĞİÖŞÜçğıöşü"
    if (request["language"] != "tr" or not isinstance(word, str) or not 1 <= len(word) <= 64
            or re.fullmatch(rf"[{letters}]+(?:'[{letters}]+)?", word) is None):
        raise ValueError("invalid Turkish word")
    parses = MorphAnalyzer().analyze_word(word)
    unique = {(parse.lemma, parse.pos, tuple(parse.morphemes), parse.formatted)
              for parse in parses}
    return {"analyses": [{"lemma": lemma, "pos": pos, "morphemes": list(morphemes),
                          "formatted": formatted}
                         for lemma, pos, morphemes, formatted in sorted(unique)]}
