"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'sentence-dependency-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'sozlesme'

ACIKLAMA = 'Sentence dependency parse.'

GOVDE = ('# sentence-dependency-parse 0.1.0 — Turkish dependency parsing, Zeyrek\n'
 'Input exactly {"language":"tr","sentence":string}; 1..120 Unicode codepoints, contains at least one '
 'alphabetic character, no Unicode control (category C*), no leading/trailing whitespace. Run pinned Zeyrek '
 '1.1.0.post20261226 DependencyParser().parse(sentence) with exact bundled zeyrek-dependency-model 0.21.0. '
 'Return '
 '{"tokens":[{"index":integer,"text":string,"lemma":string,"pos":string,"head":integer,"relation":string},...]}; '
 'iterate DependencyTree nodes in natural order, index=node.id-1, head=node.head-1 (root -1), '
 'text=node.form, lemma=node.lemma, pos=node.upos, relation=node.deprel. Model is Turkish UD dependency '
 'parser from Zemberek 0.21.0; source package includes full Apache-2.0 model license and source/training '
 'data attribution. Exact locks.json. Pure Python profile of Zeyrek documented upstream (no Rust '
 'accelerator); code/data identical to pinned original wheel; local version and removal of accelerator '
 'requirement recorded in wheel provenance and MIT AND Apache-2.0 texts, upstream '
 'https://github.com/obulat/zeyrek commit d973c0044d90be8a3e918f4f703ef778ed8187ee. Invalid input '
 'ValueError; no network. KUDUS directly runs pinned model independent of BABIL.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['sentence', 'language'],
 'additionalProperties': False,
 'properties': {'sentence': {'type': 'string', 'minLength': 1, 'maxLength': 120},
                'language': {'const': 'tr'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['tokens'],
 'additionalProperties': False,
 'properties': {'tokens': {'type': 'array',
                           'items': {'type': 'object',
                                     'required': ['index', 'text', 'lemma', 'pos', 'head', 'relation'],
                                     'additionalProperties': False,
                                     'properties': {'index': {'type': 'integer', 'minimum': 0},
                                                    'text': {'type': 'string'},
                                                    'lemma': {'type': 'string'},
                                                    'pos': {'type': 'string'},
                                                    'head': {'type': 'integer', 'minimum': -1},
                                                    'relation': {'type': 'string'}}}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'simple'

ORNEK_GECERSIZ = 'empty'

OGRETI = ('Direct pinned Zeyrek 1.1.0.post20261226 DependencyParser.parse and actual bundled zeyrek-dependency-model '
 '0.21.0, isolated pure-oracle-v2 installation. Natural node order and root/index conversion, independent '
 'output validation.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Direct pinned Zeyrek 1.1.0.post20261226 '
 'DependencyParser.parse and actual bundled zeyrek-dependency-model 0.21.0, isolated pure-oracle-v2 '
 'installation. Natural node order and root/index conversion, independent output validation. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Direct pinned Zeyrek 1.1.0.post20261226 '
 'DependencyParser.parse and actual bundled zeyrek-dependency-model 0.21.0, isolated pure-oracle-v2 '
 'installation. Natural node order and root/index conversion, independent output validation. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## simple\n'
 '\n'
 'Direct actual Turkish dependency nodes, root mapped from 0 to -1.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Ali","lemma":"Ali","pos":"PROPN","head":1,"relation":"nmod:poss"},{"index":1,"text":"kitabı","lemma":"kitap","pos":"NOUN","head":2,"relation":"obj"},{"index":2,"text":"okudu","lemma":"oku","pos":"VERB","head":-1,"relation":"root"},{"index":3,"text":".","lemma":".","pos":"PUNCT","head":2,"relation":"punct"}]}\n'
 '\n'
 '## subject-verb\n'
 '\n'
 'Actual plural noun, locative, progressive predicate.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Çocuklar","lemma":"çocuk","pos":"NOUN","head":2,"relation":"nsubj"},{"index":1,"text":"bahçede","lemma":"bahçe","pos":"NOUN","head":2,"relation":"obl"},{"index":2,"text":"oynuyor","lemma":"oyna","pos":"VERB","head":-1,"relation":"root"},{"index":3,"text":".","lemma":".","pos":"PUNCT","head":2,"relation":"punct"}]}\n'
 '\n'
 '## question\n'
 '\n'
 'Actual Turkish question including punctuation and question particle.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Bugün","lemma":"bugün","pos":"ADV","head":2,"relation":"obl"},{"index":1,"text":"okula","lemma":"okul","pos":"NOUN","head":2,"relation":"obl"},{"index":2,"text":"gidecek","lemma":"git","pos":"VERB","head":-1,"relation":"root"},{"index":3,"text":"misin","lemma":"mi","pos":"AUX","head":2,"relation":"discourse:q"},{"index":4,"text":"?","lemma":"?","pos":"PUNCT","head":2,"relation":"punct"}]}\n'
 '\n'
 '## min\n'
 '\n'
 'One alphabetic codepoint.\n'
 '\n'
 'Beklenen: {"tokens":[{"index":0,"text":"O","lemma":"o","pos":"DET","head":-1,"relation":"root"}]}\n'
 '\n'
 '## max\n'
 '\n'
 'Exactly 120 Unicode codepoints; natural Turkish sentence with punctuation and Unicode.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Bugün","lemma":"bugün","pos":"ADV","head":7,"relation":"obl"},{"index":1,"text":"İstanbul\'da","lemma":"İstanbul","pos":"PROPN","head":3,"relation":"obl"},{"index":2,"text":"güneş","lemma":"güneş","pos":"NOUN","head":3,"relation":"nsubj"},{"index":3,"text":"doğarken","lemma":"doğ","pos":"VERB","head":7,"relation":"advcl"},{"index":4,"text":"çocuklar","lemma":"çocuk","pos":"NOUN","head":7,"relation":"nsubj"},{"index":5,"text":"parkta","lemma":"park","pos":"NOUN","head":7,"relation":"obl"},{"index":6,"text":"neşeyle","lemma":"neşe","pos":"NOUN","head":7,"relation":"obl"},{"index":7,"text":"oynadı","lemma":"oyna","pos":"VERB","head":-1,"relation":"root"},{"index":8,"text":",","lemma":",","pos":"PUNCT","head":14,"relation":"punct"},{"index":9,"text":"aileler","lemma":"aile","pos":"NOUN","head":14,"relation":"nsubj"},{"index":10,"text":"banklarda","lemma":"bank","pos":"NOUN","head":11,"relation":"obl"},{"index":11,"text":"oturup","lemma":"otur","pos":"VERB","head":14,"relation":"advcl"},{"index":12,"text":"onların","lemma":"o","pos":"PRON","head":13,"relation":"nmod:poss"},{"index":13,"text":"kahkahalarını","lemma":"kahkaha","pos":"NOUN","head":14,"relation":"obj"},{"index":14,"text":"dinledi","lemma":"dinle","pos":"VERB","head":7,"relation":"conj"},{"index":15,"text":".","lemma":".","pos":"PUNCT","head":14,"relation":"punct"}]}\n'
 '\n'
 '## apostrophe\n'
 '\n'
 'ASCII apostrophe in proper noun and case-bearing form.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Ankara\'da","lemma":"Ankara","pos":"PROPN","head":2,"relation":"obl"},{"index":1,"text":"hava","lemma":"hava","pos":"NOUN","head":2,"relation":"nsubj"},{"index":2,"text":"güzel","lemma":"güzel","pos":"ADJ","head":-1,"relation":"root"},{"index":3,"text":".","lemma":".","pos":"PUNCT","head":2,"relation":"punct"}]}\n'
 '\n'
 '## unicode\n'
 '\n'
 'Turkish diacritics and typographic apostrophe.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Şule","lemma":"Şule","pos":"PROPN","head":3,"relation":"obl"},{"index":1,"text":"İstanbul\'da","lemma":"İstanbul","pos":"PROPN","head":0,"relation":"flat"},{"index":2,"text":"çiçek","lemma":"çiçek","pos":"NOUN","head":-1,"relation":"root"},{"index":3,"text":"aldı","lemma":"al","pos":"VERB","head":2,"relation":"compound"},{"index":4,"text":".","lemma":".","pos":"PUNCT","head":2,"relation":"punct"}]}\n'
 '\n'
 '## numbers-punctuation\n'
 '\n'
 'Numbers and punctuation legitimate inside sentence.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Ali","lemma":"ali","pos":"ADJ","head":3,"relation":"nsubj"},{"index":1,"text":"3","lemma":"3","pos":"NUM","head":0,"relation":"flat"},{"index":2,"text":"kitap","lemma":"kitap","pos":"NOUN","head":3,"relation":"obj"},{"index":3,"text":"aldı","lemma":"al","pos":"VERB","head":-1,"relation":"root"},{"index":4,"text":",","lemma":",","pos":"PUNCT","head":7,"relation":"punct"},{"index":5,"text":"sonra","lemma":"sonra","pos":"ADV","head":7,"relation":"advmod"},{"index":6,"text":"eve","lemma":"ev","pos":"NOUN","head":7,"relation":"obl"},{"index":7,"text":"gitti","lemma":"git","pos":"VERB","head":3,"relation":"conj"},{"index":8,"text":".","lemma":".","pos":"PUNCT","head":7,"relation":"punct"}]}\n'
 '\n'
 '## single-word-root\n'
 '\n'
 'Greeting plus exclamation, root mapping.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Merhaba","lemma":"merhaba","pos":"INTJ","head":-1,"relation":"root"},{"index":1,"text":"!","lemma":"!","pos":"PUNCT","head":0,"relation":"punct"}]}\n'
 '\n'
 '## multiple-sentences\n'
 '\n'
 'Two Turkish sentences in same input; direct bundled model result.\n'
 '\n'
 'Beklenen: '
 '{"tokens":[{"index":0,"text":"Günaydın","lemma":"Günaydın","pos":"PROPN","head":-1,"relation":"root"},{"index":1,"text":".","lemma":".","pos":"PUNCT","head":2,"relation":"punct"},{"index":2,"text":"Nasıl","lemma":"nasıl","pos":"ADJ","head":0,"relation":"conj"},{"index":3,"text":"sın","lemma":"i","pos":"AUX","head":2,"relation":"cop"},{"index":4,"text":"?","lemma":"?","pos":"PUNCT","head":2,"relation":"punct"}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## too-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## wrong-language\n'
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
 '## leading-space\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## trailing-space\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## no-alphabetic\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## tab\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## newline\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## null\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## zero-width\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-sentence\n'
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

VEKTORLER = [{'id': 'simple',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'sentence': 'Ali kitabı okudu.', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Ali',
                           'lemma': 'Ali',
                           'pos': 'PROPN',
                           'head': 1,
                           'relation': 'nmod:poss'},
                          {'index': 1,
                           'text': 'kitabı',
                           'lemma': 'kitap',
                           'pos': 'NOUN',
                           'head': 2,
                           'relation': 'obj'},
                          {'index': 2,
                           'text': 'okudu',
                           'lemma': 'oku',
                           'pos': 'VERB',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 3,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'}]},
  'oracle': 'simple'},
 {'id': 'subject-verb',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'sentence': 'Çocuklar bahçede oynuyor.', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Çocuklar',
                           'lemma': 'çocuk',
                           'pos': 'NOUN',
                           'head': 2,
                           'relation': 'nsubj'},
                          {'index': 1,
                           'text': 'bahçede',
                           'lemma': 'bahçe',
                           'pos': 'NOUN',
                           'head': 2,
                           'relation': 'obl'},
                          {'index': 2,
                           'text': 'oynuyor',
                           'lemma': 'oyna',
                           'pos': 'VERB',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 3,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'}]},
  'oracle': 'subject-verb'},
 {'id': 'question',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'sentence': 'Bugün okula gidecek misin?', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Bugün',
                           'lemma': 'bugün',
                           'pos': 'ADV',
                           'head': 2,
                           'relation': 'obl'},
                          {'index': 1,
                           'text': 'okula',
                           'lemma': 'okul',
                           'pos': 'NOUN',
                           'head': 2,
                           'relation': 'obl'},
                          {'index': 2,
                           'text': 'gidecek',
                           'lemma': 'git',
                           'pos': 'VERB',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 3,
                           'text': 'misin',
                           'lemma': 'mi',
                           'pos': 'AUX',
                           'head': 2,
                           'relation': 'discourse:q'},
                          {'index': 4,
                           'text': '?',
                           'lemma': '?',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'}]},
  'oracle': 'question'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'sentence': 'O', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'O',
                           'lemma': 'o',
                           'pos': 'DET',
                           'head': -1,
                           'relation': 'root'}]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'sentence': 'Bugün İstanbul’da güneş doğarken çocuklar parkta neşeyle oynadı, aileler banklarda '
                        'oturup onların kahkahalarını dinledi.',
            'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Bugün',
                           'lemma': 'bugün',
                           'pos': 'ADV',
                           'head': 7,
                           'relation': 'obl'},
                          {'index': 1,
                           'text': "İstanbul'da",
                           'lemma': 'İstanbul',
                           'pos': 'PROPN',
                           'head': 3,
                           'relation': 'obl'},
                          {'index': 2,
                           'text': 'güneş',
                           'lemma': 'güneş',
                           'pos': 'NOUN',
                           'head': 3,
                           'relation': 'nsubj'},
                          {'index': 3,
                           'text': 'doğarken',
                           'lemma': 'doğ',
                           'pos': 'VERB',
                           'head': 7,
                           'relation': 'advcl'},
                          {'index': 4,
                           'text': 'çocuklar',
                           'lemma': 'çocuk',
                           'pos': 'NOUN',
                           'head': 7,
                           'relation': 'nsubj'},
                          {'index': 5,
                           'text': 'parkta',
                           'lemma': 'park',
                           'pos': 'NOUN',
                           'head': 7,
                           'relation': 'obl'},
                          {'index': 6,
                           'text': 'neşeyle',
                           'lemma': 'neşe',
                           'pos': 'NOUN',
                           'head': 7,
                           'relation': 'obl'},
                          {'index': 7,
                           'text': 'oynadı',
                           'lemma': 'oyna',
                           'pos': 'VERB',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 8,
                           'text': ',',
                           'lemma': ',',
                           'pos': 'PUNCT',
                           'head': 14,
                           'relation': 'punct'},
                          {'index': 9,
                           'text': 'aileler',
                           'lemma': 'aile',
                           'pos': 'NOUN',
                           'head': 14,
                           'relation': 'nsubj'},
                          {'index': 10,
                           'text': 'banklarda',
                           'lemma': 'bank',
                           'pos': 'NOUN',
                           'head': 11,
                           'relation': 'obl'},
                          {'index': 11,
                           'text': 'oturup',
                           'lemma': 'otur',
                           'pos': 'VERB',
                           'head': 14,
                           'relation': 'advcl'},
                          {'index': 12,
                           'text': 'onların',
                           'lemma': 'o',
                           'pos': 'PRON',
                           'head': 13,
                           'relation': 'nmod:poss'},
                          {'index': 13,
                           'text': 'kahkahalarını',
                           'lemma': 'kahkaha',
                           'pos': 'NOUN',
                           'head': 14,
                           'relation': 'obj'},
                          {'index': 14,
                           'text': 'dinledi',
                           'lemma': 'dinle',
                           'pos': 'VERB',
                           'head': 7,
                           'relation': 'conj'},
                          {'index': 15,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 14,
                           'relation': 'punct'}]},
  'oracle': 'max'},
 {'id': 'apostrophe',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'sentence': "Ankara'da hava güzel.", 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': "Ankara'da",
                           'lemma': 'Ankara',
                           'pos': 'PROPN',
                           'head': 2,
                           'relation': 'obl'},
                          {'index': 1,
                           'text': 'hava',
                           'lemma': 'hava',
                           'pos': 'NOUN',
                           'head': 2,
                           'relation': 'nsubj'},
                          {'index': 2,
                           'text': 'güzel',
                           'lemma': 'güzel',
                           'pos': 'ADJ',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 3,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'}]},
  'oracle': 'apostrophe'},
 {'id': 'unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'sentence': 'Şule İstanbul’da çiçek aldı.', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Şule',
                           'lemma': 'Şule',
                           'pos': 'PROPN',
                           'head': 3,
                           'relation': 'obl'},
                          {'index': 1,
                           'text': "İstanbul'da",
                           'lemma': 'İstanbul',
                           'pos': 'PROPN',
                           'head': 0,
                           'relation': 'flat'},
                          {'index': 2,
                           'text': 'çiçek',
                           'lemma': 'çiçek',
                           'pos': 'NOUN',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 3,
                           'text': 'aldı',
                           'lemma': 'al',
                           'pos': 'VERB',
                           'head': 2,
                           'relation': 'compound'},
                          {'index': 4,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'}]},
  'oracle': 'unicode'},
 {'id': 'numbers-punctuation',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'sentence': 'Ali 3 kitap aldı, sonra eve gitti.', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Ali',
                           'lemma': 'ali',
                           'pos': 'ADJ',
                           'head': 3,
                           'relation': 'nsubj'},
                          {'index': 1,
                           'text': '3',
                           'lemma': '3',
                           'pos': 'NUM',
                           'head': 0,
                           'relation': 'flat'},
                          {'index': 2,
                           'text': 'kitap',
                           'lemma': 'kitap',
                           'pos': 'NOUN',
                           'head': 3,
                           'relation': 'obj'},
                          {'index': 3,
                           'text': 'aldı',
                           'lemma': 'al',
                           'pos': 'VERB',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 4,
                           'text': ',',
                           'lemma': ',',
                           'pos': 'PUNCT',
                           'head': 7,
                           'relation': 'punct'},
                          {'index': 5,
                           'text': 'sonra',
                           'lemma': 'sonra',
                           'pos': 'ADV',
                           'head': 7,
                           'relation': 'advmod'},
                          {'index': 6,
                           'text': 'eve',
                           'lemma': 'ev',
                           'pos': 'NOUN',
                           'head': 7,
                           'relation': 'obl'},
                          {'index': 7,
                           'text': 'gitti',
                           'lemma': 'git',
                           'pos': 'VERB',
                           'head': 3,
                           'relation': 'conj'},
                          {'index': 8,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 7,
                           'relation': 'punct'}]},
  'oracle': 'numbers-punctuation'},
 {'id': 'single-word-root',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'sentence': 'Merhaba!', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Merhaba',
                           'lemma': 'merhaba',
                           'pos': 'INTJ',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 1,
                           'text': '!',
                           'lemma': '!',
                           'pos': 'PUNCT',
                           'head': 0,
                           'relation': 'punct'}]},
  'oracle': 'single-word-root'},
 {'id': 'multiple-sentences',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'sentence': 'Günaydın. Nasılsın?', 'language': 'tr'},
  'expected': {'tokens': [{'index': 0,
                           'text': 'Günaydın',
                           'lemma': 'Günaydın',
                           'pos': 'PROPN',
                           'head': -1,
                           'relation': 'root'},
                          {'index': 1,
                           'text': '.',
                           'lemma': '.',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'},
                          {'index': 2,
                           'text': 'Nasıl',
                           'lemma': 'nasıl',
                           'pos': 'ADJ',
                           'head': 0,
                           'relation': 'conj'},
                          {'index': 3,
                           'text': 'sın',
                           'lemma': 'i',
                           'pos': 'AUX',
                           'head': 2,
                           'relation': 'cop'},
                          {'index': 4,
                           'text': '?',
                           'lemma': '?',
                           'pos': 'PUNCT',
                           'head': 2,
                           'relation': 'punct'}]},
  'oracle': 'multiple-sentences'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': '', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'too-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Bugün İstanbul’da güneş doğarken çocuklar parkta neşeyle oynadı, aileler banklarda '
                        'oturup onların kahkahalarını dinledi.!',
            'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'wrong-language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Merhaba', 'language': 'en'},
  'oracle': 'sozlesme'},
 {'id': 'language-case',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Merhaba', 'language': 'TR'},
  'oracle': 'sozlesme'},
 {'id': 'leading-space',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': ' Merhaba', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'trailing-space',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Merhaba ', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'no-alphabetic',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': '123!?', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'tab',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Ali\tokur', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'newline',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Ali\nokur', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'null',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Ali\x00okur', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'zero-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Ali\u200bokur', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 1, 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'missing-sentence',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'missing-language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Ali kitabı okudu.'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sentence': 'Ali kitabı okudu.', 'language': 'tr', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'

EK_BAGIMLILIK = [{'ad': 'zeyrek',
  'surum': '1.1.0.post20261226',
  'dagitim': 'zeyrek-1.1.0.post20261226-py3-none-any.whl',
  'sha256': '59f270376a7882a8818128f59ba617d88400c5cc88aaa6a289a9c226a970a616',
  'spdx': 'Apache-2.0',
  'effective_spdx': ['Apache-2.0', 'MIT'],
  'declared_expression': 'MIT AND Apache-2.0',
  'hak_sahibi': 'Olga Bulat',
  'lisans_dosyalari': ['zeyrek-1.1.0.post20261226-0-LICENSE',
                       'zeyrek-1.1.0.post20261226-1-LICENSE-zemberek']},
 {'ad': 'zeyrek-dependency-model',
  'surum': '0.21.0',
  'dagitim': 'zeyrek_dependency_model-0.21.0-py3-none-any.whl',
  'sha256': '5f9f65ba2176a7dd228106b05fad6a9dd3521b47d14308fd9ac690796ea4134e',
  'spdx': 'Apache-2.0',
  'effective_spdx': ['Apache-2.0'],
  'declared_expression': 'Apache-2.0',
  'hak_sahibi': 'Olga Bulat',
  'lisans_dosyalari': ['zeyrek-dependency-model-0.21.0-0-LICENSE']}]
