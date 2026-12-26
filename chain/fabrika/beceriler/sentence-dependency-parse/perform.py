import unicodedata

from zeyrek import DependencyParser


def perform(request):
    if not isinstance(request, dict) or set(request) != {"language", "sentence"}:
        raise ValueError("unexpected fields")
    sentence = request["sentence"]
    if (request["language"] != "tr" or not isinstance(sentence, str)
            or not 1 <= len(sentence) <= 120 or sentence.strip() != sentence
            or not any(char.isalpha() for char in sentence)
            or any(unicodedata.category(char).startswith("C") for char in sentence)):
        raise ValueError("invalid Turkish sentence")
    tree = DependencyParser().parse(sentence)
    return {"tokens": [{"index": node.id - 1, "text": node.form, "lemma": node.lemma,
                        "pos": node.upos, "head": node.head - 1, "relation": node.deprel}
                       for node in tree.nodes]}
