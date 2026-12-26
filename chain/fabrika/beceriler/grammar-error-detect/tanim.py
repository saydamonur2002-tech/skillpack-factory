"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'grammar-error-detect'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Detect specified bounded English grammar rules.'

GOVDE = ('# grammar-error-detect 0.1.0 — deterministic bounded English rule set\n'
 'Original English rule-based grammar checker, no external model. Input exactly '
 '{"text":string,"language":"en"}, text 0..4096 Unicode codepoints, no surrogate. Return '
 '{"issues":[{"start":integer,"end":integer,"rule":string,"replacement":string},...]}; half-open Unicode '
 'codepoint offsets, sorted by (start,end,rule), no duplicate. Scope only these four explicit rules:\n'
 '1 repeated-word: ASCII alphabetic tokens ([A-Za-z]+) separated by horizontal whitespace (space/tab) and '
 'case-insensitively identical, report second token span with replacement "" (every adjacent repeated token, '
 'including 3 in row).\n'
 '2 article-vowel: word a/A followed by spaces/tabs and a case-insensitive next ASCII token exactly one of '
 'apple, egg, idea, orange, umbrella, hour, honest, honor. Report article span replacement an or An. '
 'article-consonant: an/An/AN followed by spaces/tabs and next ASCII token exactly one of book, car, dog, '
 'house, university, uniform, user, one. Report article span replacement a (case matches leading capital A, '
 'else a). Match whole ASCII token; treat adjoining Unicode alphanumeric/underscore as word continuation, so '
 "don't match within non-ASCII words or identifiers.\n"
 '3 subject-verb: case-insensitive pronoun and verb pair with horizontal whitespace exactly he/she/it + '
 'are/have/do or they/we/you + is/has/does or i + is/are/has/does. Report verb span, replacements '
 'is/has/does for he/she/it; are/have/do for they/we/you; am/have/do for i. Preserve uppercase if all caps '
 'verb, titlecase if initial uppercase, otherwise lower.\n'
 'No other grammar corrections, no context claims. Invalid input ValueError. KUDUS independent direct hand '
 'examples including Unicode offsets and rule boundaries; BABIL original implementation.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['text', 'language'],
 'additionalProperties': False,
 'properties': {'text': {'type': 'string', 'minLength': 0, 'maxLength': 4096}, 'language': {'const': 'en'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['issues'],
 'additionalProperties': False,
 'properties': {'issues': {'type': 'array',
                           'items': {'type': 'object',
                                     'required': ['start', 'end', 'rule', 'replacement'],
                                     'additionalProperties': False,
                                     'properties': {'start': {'type': 'integer',
                                                              'minimum': 0,
                                                              'maximum': 4096},
                                                    'end': {'type': 'integer', 'minimum': 0, 'maximum': 4096},
                                                    'rule': {'enum': ['repeated-word',
                                                                      'article-vowel',
                                                                      'article-consonant',
                                                                      'subject-verb']},
                                                    'replacement': {'type': 'string'}}},
                           'minItems': 0,
                           'maxItems': 4096}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'repeat'

ORNEK_GECERSIZ = 'language'

OGRETI = ('Hand-calculated Unicode spans for exact repeated words and finite article/pronoun rules; no other language '
 'claims. No external model.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Hand-calculated Unicode spans for exact repeated words '
 'and finite article/pronoun rules; no other language claims. No external model. Beklenen vektörler üretim '
 'koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Hand-calculated Unicode spans for exact repeated words '
 'and finite article/pronoun rules; no other language claims. No external model. Beklenen vektörler üretim '
 'koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## repeat\n'
 '\n'
 'Case-insensitive repeated ASCII token, every adjacent repetition.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":3,"end":5,"rule":"repeated-word","replacement":""},{"start":6,"end":8,"rule":"repeated-word","replacement":""}]}\n'
 '\n'
 '## vowel\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":0,"end":1,"rule":"article-vowel","replacement":"an"},{"start":8,"end":9,"rule":"article-vowel","replacement":"An"},{"start":15,"end":16,"rule":"article-vowel","replacement":"an"}]}\n'
 '\n'
 '## consonant\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":0,"end":2,"rule":"article-consonant","replacement":"a"},{"start":8,"end":10,"rule":"article-consonant","replacement":"A"},{"start":22,"end":24,"rule":"article-consonant","replacement":"A"}]}\n'
 '\n'
 '## subject-he\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":3,"end":6,"rule":"subject-verb","replacement":"is"},{"start":11,"end":15,"rule":"subject-verb","replacement":"Has"},{"start":19,"end":21,"rule":"subject-verb","replacement":"DOES"}]}\n'
 '\n'
 '## subject-they\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":5,"end":7,"rule":"subject-verb","replacement":"are"},{"start":11,"end":14,"rule":"subject-verb","replacement":"HAVE"},{"start":19,"end":23,"rule":"subject-verb","replacement":"Do"}]}\n'
 '\n'
 '## subject-i\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":2,"end":4,"rule":"subject-verb","replacement":"am"},{"start":7,"end":10,"rule":"subject-verb","replacement":"AM"},{"start":13,"end":16,"rule":"subject-verb","replacement":"Have"},{"start":19,"end":23,"rule":"subject-verb","replacement":"do"}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"issues":[]}\n'
 '\n'
 '## max-length\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"issues":[]}\n'
 '\n'
 '## unicode-offset\n'
 '\n'
 'Emoji is one Unicode codepoint, not a UTF-16 surrogate pair.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":8,"end":9,"rule":"article-vowel","replacement":"an"},{"start":18,"end":21,"rule":"subject-verb","replacement":"is"}]}\n'
 '\n'
 '## horizontal-only\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":0,"end":1,"rule":"article-vowel","replacement":"an"},{"start":10,"end":13,"rule":"subject-verb","replacement":"is"},{"start":17,"end":18,"rule":"repeated-word","replacement":""}]}\n'
 '\n'
 '## article-boundaries\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"issues":[]}\n'
 '\n'
 '## scope-none\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"issues":[]}\n'
 '\n'
 '## punctuation\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"issues":[]}\n'
 '\n'
 '## ordering\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"issues":[{"start":0,"end":1,"rule":"article-vowel","replacement":"an"},{"start":6,"end":9,"rule":"repeated-word","replacement":""},{"start":13,"end":16,"rule":"subject-verb","replacement":"is"},{"start":17,"end":20,"rule":"repeated-word","replacement":""}]}\n'
 '\n'
 '## language\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## language-case\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## text-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## language-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-text\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-language\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'repeat',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'Go go GO', 'language': 'en'},
  'expected': {'issues': [{'start': 3, 'end': 5, 'rule': 'repeated-word', 'replacement': ''},
                          {'start': 6, 'end': 8, 'rule': 'repeated-word', 'replacement': ''}]},
  'oracle': 'repeat'},
 {'id': 'vowel',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'a apple A hour a honest', 'language': 'en'},
  'expected': {'issues': [{'start': 0, 'end': 1, 'rule': 'article-vowel', 'replacement': 'an'},
                          {'start': 8, 'end': 9, 'rule': 'article-vowel', 'replacement': 'An'},
                          {'start': 15, 'end': 16, 'rule': 'article-vowel', 'replacement': 'an'}]},
  'oracle': 'vowel'},
 {'id': 'consonant',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'an book An university AN one', 'language': 'en'},
  'expected': {'issues': [{'start': 0, 'end': 2, 'rule': 'article-consonant', 'replacement': 'a'},
                          {'start': 8, 'end': 10, 'rule': 'article-consonant', 'replacement': 'A'},
                          {'start': 22, 'end': 24, 'rule': 'article-consonant', 'replacement': 'A'}]},
  'oracle': 'consonant'},
 {'id': 'subject-he',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'he are She Have IT DO', 'language': 'en'},
  'expected': {'issues': [{'start': 3, 'end': 6, 'rule': 'subject-verb', 'replacement': 'is'},
                          {'start': 11, 'end': 15, 'rule': 'subject-verb', 'replacement': 'Has'},
                          {'start': 19, 'end': 21, 'rule': 'subject-verb', 'replacement': 'DOES'}]},
  'oracle': 'subject-he'},
 {'id': 'subject-they',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'they is we HAS you Does', 'language': 'en'},
  'expected': {'issues': [{'start': 5, 'end': 7, 'rule': 'subject-verb', 'replacement': 'are'},
                          {'start': 11, 'end': 14, 'rule': 'subject-verb', 'replacement': 'HAVE'},
                          {'start': 19, 'end': 23, 'rule': 'subject-verb', 'replacement': 'Do'}]},
  'oracle': 'subject-they'},
 {'id': 'subject-i',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'I is i ARE i Has I does', 'language': 'en'},
  'expected': {'issues': [{'start': 2, 'end': 4, 'rule': 'subject-verb', 'replacement': 'am'},
                          {'start': 7, 'end': 10, 'rule': 'subject-verb', 'replacement': 'AM'},
                          {'start': 13, 'end': 16, 'rule': 'subject-verb', 'replacement': 'Have'},
                          {'start': 19, 'end': 23, 'rule': 'subject-verb', 'replacement': 'do'}]},
  'oracle': 'subject-i'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'text': '', 'language': 'en'},
  'expected': {'issues': []},
  'oracle': 'empty'},
 {'id': 'max-length',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'language': 'en'},
  'expected': {'issues': []},
  'oracle': 'max-length'},
 {'id': 'unicode-offset',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': '😀 café: a egg; he are', 'language': 'en'},
  'expected': {'issues': [{'start': 8, 'end': 9, 'rule': 'article-vowel', 'replacement': 'an'},
                          {'start': 18, 'end': 21, 'rule': 'subject-verb', 'replacement': 'is'}]},
  'oracle': 'unicode-offset'},
 {'id': 'horizontal-only',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'a\tegg, he\tare; x\tx\nx; a\nidea', 'language': 'en'},
  'expected': {'issues': [{'start': 0, 'end': 1, 'rule': 'article-vowel', 'replacement': 'an'},
                          {'start': 10, 'end': 13, 'rule': 'subject-verb', 'replacement': 'is'},
                          {'start': 17, 'end': 18, 'rule': 'repeated-word', 'replacement': ''}]},
  'oracle': 'horizontal-only'},
 {'id': 'article-boundaries',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'xa egg a egg2 a egg_ a eggé éa egg a eggplant an books', 'language': 'en'},
  'expected': {'issues': []},
  'oracle': 'article-boundaries'},
 {'id': 'scope-none',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'An apple. A book. A heir; an elephant; he is. They are.', 'language': 'en'},
  'expected': {'issues': []},
  'oracle': 'scope-none'},
 {'id': 'punctuation',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'go, go; he, are; a, egg', 'language': 'en'},
  'expected': {'issues': []},
  'oracle': 'punctuation'},
 {'id': 'ordering',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'a egg egg he are are', 'language': 'en'},
  'expected': {'issues': [{'start': 0, 'end': 1, 'rule': 'article-vowel', 'replacement': 'an'},
                          {'start': 6, 'end': 9, 'rule': 'repeated-word', 'replacement': ''},
                          {'start': 13, 'end': 16, 'rule': 'subject-verb', 'replacement': 'is'},
                          {'start': 17, 'end': 20, 'rule': 'repeated-word', 'replacement': ''}]},
  'oracle': 'ordering'},
 {'id': 'language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x', 'language': 'fr'},
  'oracle': 'sozlesme'},
 {'id': 'language-case',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x', 'language': 'EN'},
  'oracle': 'sozlesme'},
 {'id': 'text-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 1, 'language': 'en'},
  'oracle': 'sozlesme'},
 {'id': 'length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'language': 'en'},
  'oracle': 'sozlesme'},
 {'id': 'language-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x', 'language': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'language': 'en'},
  'oracle': 'sozlesme'},
 {'id': 'missing-language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'Go go GO'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'Go go GO', 'language': 'en', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
