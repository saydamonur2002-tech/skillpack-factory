"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'word-morphology'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'sozlesme'

ACIKLAMA = 'Word morphology.'

GOVDE = ('# word-morphology 0.1.0 — Turkish morphology, Zeyrek\n'
 'Input exactly {"language":"tr","word":string}; word 1..64 codepoints, ASCII A-Z/a-z and Turkish letters '
 'ÇĞİÖŞÜçğıöşü, optional single internal ASCII apostrophe between letters. No whitespace, no other '
 'character. Analyze using pinned Zeyrek 1.1.0.post20261226 MorphAnalyzer().analyze_word(word). Return '
 '{"analyses":[{"lemma":string,"pos":string,"morphemes":[string,...],"formatted":string},...]}; convert '
 'results to these four fields, sorted lexicographically by tuple (lemma,pos,tuple(morphemes),formatted) and '
 'deduplicate exact records. Unknown word is actual Zeyrek result e.g. Unk, not a guessed lemma. Invalid '
 'input ValueError. Exact locks.json. Derived Zeyrek Python-only wheel 1.1.0.post20261226 is upstream '
 'documented fallback (pip install --no-deps zeyrek); code/data identical to original 1.1.0, '
 'native-accelerator dependency metadata omitted, provenance embedded in wheel dist-info. Upstream source '
 'https://github.com/obulat/zeyrek at d973c0044d90be8a3e918f4f703ef778ed8187ee. MIT AND Apache-2.0, Zemberek '
 'data provenance in LICENSE-zemberek. KUDUS oracle directly pinned MorphAnalyzer with pure-oracle path. No '
 'external model download.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['word', 'language'],
 'additionalProperties': False,
 'properties': {'word': {'type': 'string',
                         'pattern': "^[A-Za-zÇĞİÖŞÜçğıöşü]+(?:'[A-Za-zÇĞİÖŞÜçğıöşü]+)?$",
                         'minLength': 1,
                         'maxLength': 64},
                'language': {'const': 'tr'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['analyses'],
 'additionalProperties': False,
 'properties': {'analyses': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['lemma', 'pos', 'morphemes', 'formatted'],
                                       'additionalProperties': False,
                                       'properties': {'lemma': {'type': 'string'},
                                                      'pos': {'type': 'string'},
                                                      'morphemes': {'type': 'array',
                                                                    'items': {'type': 'string'}},
                                                      'formatted': {'type': 'string'}}}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'plural'

ORNEK_GECERSIZ = 'empty'

OGRETI = ('Direct upstream pinned Zeyrek 1.1.0.post20261226 pure Python MorphAnalyzer.analyze_word outputs. '
 'Independent canonical tuple sorting/deduplication, actual analyzer unknown readings retained.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Direct upstream pinned Zeyrek 1.1.0.post20261226 pure '
 'Python MorphAnalyzer.analyze_word outputs. Independent canonical tuple sorting/deduplication, actual '
 'analyzer unknown readings retained. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Direct upstream pinned Zeyrek 1.1.0.post20261226 pure '
 'Python MorphAnalyzer.analyze_word outputs. Independent canonical tuple sorting/deduplication, actual '
 'analyzer unknown readings retained. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## plural\n'
 '\n'
 'Direct analyzer on plural Turkish noun, including lexical/derivational ambiguity.\n'
 '\n'
 'Beklenen: '
 '{"analyses":[{"lemma":"Kitap","pos":"Noun","morphemes":["Noun","A3pl"],"formatted":"[Kitap:Noun,Prop] '
 'kitap:Noun+lar:A3pl"},{"lemma":"Kitap","pos":"Verb","morphemes":["Noun","A3sg","Zero","Verb","Pres","A3pl"],"formatted":"[Kitap:Noun,Prop] '
 'kitap:Noun+A3sg|Zero→Verb+Pres+lar:A3pl"},{"lemma":"kitap","pos":"Noun","morphemes":["Noun","A3pl"],"formatted":"[kitap:Noun] '
 'kitap:Noun+lar:A3pl"},{"lemma":"kitap","pos":"Verb","morphemes":["Noun","A3sg","Zero","Verb","Pres","A3pl"],"formatted":"[kitap:Noun] '
 'kitap:Noun+A3sg|Zero→Verb+Pres+lar:A3pl"}]}\n'
 '\n'
 '## agglutination\n'
 '\n'
 'Direct analyzer on plural/possessive/ablative suffix sequence.\n'
 '\n'
 'Beklenen: '
 '{"analyses":[{"lemma":"ev","pos":"Noun","morphemes":["Noun","A3pl","P1pl","Abl"],"formatted":"[ev:Noun] '
 'ev:Noun+ler:A3pl+imiz:P1pl+den:Abl"}]}\n'
 '\n'
 '## verb\n'
 '\n'
 'Direct analyzer on progressive verb with person suffix.\n'
 '\n'
 'Beklenen: '
 '{"analyses":[{"lemma":"gelmek","pos":"Verb","morphemes":["Verb","Prog1","A1sg"],"formatted":"[gelmek:Verb] '
 'gel:Verb+iyor:Prog1+um:A1sg"}]}\n'
 '\n'
 '## adjective\n'
 '\n'
 'Direct analyzer on ambiguous lexical class.\n'
 '\n'
 'Beklenen: {"analyses":[{"lemma":"güzel","pos":"Adj","morphemes":["Adj"],"formatted":"[güzel:Adj] '
 'güzel:Adj"},{"lemma":"güzel","pos":"Adv","morphemes":["Adv"],"formatted":"[güzel:Adv] '
 'güzel:Adv"},{"lemma":"güzel","pos":"Noun","morphemes":["Noun","A3sg"],"formatted":"[güzel:Noun] '
 'güzel:Noun+A3sg"}]}\n'
 '\n'
 '## min\n'
 '\n'
 'One codepoint at lower boundary.\n'
 '\n'
 'Beklenen: {"analyses":[{"lemma":"A","pos":"Noun","morphemes":["Noun","A3sg"],"formatted":"[A:Noun,Abbrv] '
 'a:Noun+A3sg"},{"lemma":"a","pos":"Interj","morphemes":["Interj"],"formatted":"[a:Interj] a:Interj"}]}\n'
 '\n'
 '## max\n'
 '\n'
 '64 ASCII letters, independent unknown-word result frozen.\n'
 '\n'
 'Beklenen: {"analyses":[{"lemma":"Unk","pos":"Unk","morphemes":["Unk"],"formatted":"Unk"}]}\n'
 '\n'
 '## turkish-diacritics\n'
 '\n'
 'Actual Turkish Unicode morphology.\n'
 '\n'
 'Beklenen: '
 '{"analyses":[{"lemma":"öğrenci","pos":"Noun","morphemes":["Noun","A3pl"],"formatted":"[öğrenci:Noun] '
 'öğrenci:Noun+ler:A3pl"},{"lemma":"öğrenci","pos":"Verb","morphemes":["Noun","A3sg","Zero","Verb","Pres","A3pl"],"formatted":"[öğrenci:Noun] '
 'öğrenci:Noun+A3sg|Zero→Verb+Pres+ler:A3pl"}]}\n'
 '\n'
 '## proper-apostrophe\n'
 '\n'
 'ASCII apostrophe in Turkish proper name.\n'
 '\n'
 'Beklenen: '
 '{"analyses":[{"lemma":"Ankara","pos":"Noun","morphemes":["Noun","A3sg","Loc"],"formatted":"[Ankara:Noun,Prop] '
 'ankara:Noun+A3sg+da:Loc"}]}\n'
 '\n'
 '## dotted-uppercase\n'
 '\n'
 'Dotted capital I and uppercase input.\n'
 '\n'
 'Beklenen: '
 '{"analyses":[{"lemma":"İstanbul","pos":"Noun","morphemes":["Noun","A3sg"],"formatted":"[İstanbul:Noun,Prop] '
 'istanbul:Noun+A3sg"}]}\n'
 '\n'
 '## unknown\n'
 '\n'
 'Synthetic nonexistent token; preserve analyzer Unk exactly.\n'
 '\n'
 'Beklenen: {"analyses":[{"lemma":"Unk","pos":"Unk","morphemes":["Unk"],"formatted":"Unk"}]}\n'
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
 '## lang-case\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## space\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## digit\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## punctuation\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## leading-apostrophe\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## trailing-apostrophe\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## multiple-apostrophes\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## curly-apostrophe\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## non-turkish-letter\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## decomposed-letter\n'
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
 '## missing-word\n'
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

VEKTORLER = [{'id': 'plural',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'word': 'kitaplar', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'Kitap',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3pl'],
                             'formatted': '[Kitap:Noun,Prop] kitap:Noun+lar:A3pl'},
                            {'lemma': 'Kitap',
                             'pos': 'Verb',
                             'morphemes': ['Noun', 'A3sg', 'Zero', 'Verb', 'Pres', 'A3pl'],
                             'formatted': '[Kitap:Noun,Prop] kitap:Noun+A3sg|Zero→Verb+Pres+lar:A3pl'},
                            {'lemma': 'kitap',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3pl'],
                             'formatted': '[kitap:Noun] kitap:Noun+lar:A3pl'},
                            {'lemma': 'kitap',
                             'pos': 'Verb',
                             'morphemes': ['Noun', 'A3sg', 'Zero', 'Verb', 'Pres', 'A3pl'],
                             'formatted': '[kitap:Noun] kitap:Noun+A3sg|Zero→Verb+Pres+lar:A3pl'}]},
  'oracle': 'plural'},
 {'id': 'agglutination',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'word': 'evlerimizden', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'ev',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3pl', 'P1pl', 'Abl'],
                             'formatted': '[ev:Noun] ev:Noun+ler:A3pl+imiz:P1pl+den:Abl'}]},
  'oracle': 'agglutination'},
 {'id': 'verb',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'word': 'geliyorum', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'gelmek',
                             'pos': 'Verb',
                             'morphemes': ['Verb', 'Prog1', 'A1sg'],
                             'formatted': '[gelmek:Verb] gel:Verb+iyor:Prog1+um:A1sg'}]},
  'oracle': 'verb'},
 {'id': 'adjective',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'word': 'güzel', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'güzel',
                             'pos': 'Adj',
                             'morphemes': ['Adj'],
                             'formatted': '[güzel:Adj] güzel:Adj'},
                            {'lemma': 'güzel',
                             'pos': 'Adv',
                             'morphemes': ['Adv'],
                             'formatted': '[güzel:Adv] güzel:Adv'},
                            {'lemma': 'güzel',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3sg'],
                             'formatted': '[güzel:Noun] güzel:Noun+A3sg'}]},
  'oracle': 'adjective'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'word': 'a', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'A',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3sg'],
                             'formatted': '[A:Noun,Abbrv] a:Noun+A3sg'},
                            {'lemma': 'a',
                             'pos': 'Interj',
                             'morphemes': ['Interj'],
                             'formatted': '[a:Interj] a:Interj'}]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'word': 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'Unk', 'pos': 'Unk', 'morphemes': ['Unk'], 'formatted': 'Unk'}]},
  'oracle': 'max'},
 {'id': 'turkish-diacritics',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'word': 'öğrenciler', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'öğrenci',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3pl'],
                             'formatted': '[öğrenci:Noun] öğrenci:Noun+ler:A3pl'},
                            {'lemma': 'öğrenci',
                             'pos': 'Verb',
                             'morphemes': ['Noun', 'A3sg', 'Zero', 'Verb', 'Pres', 'A3pl'],
                             'formatted': '[öğrenci:Noun] öğrenci:Noun+A3sg|Zero→Verb+Pres+ler:A3pl'}]},
  'oracle': 'turkish-diacritics'},
 {'id': 'proper-apostrophe',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'word': "Ankara'da", 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'Ankara',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3sg', 'Loc'],
                             'formatted': '[Ankara:Noun,Prop] ankara:Noun+A3sg+da:Loc'}]},
  'oracle': 'proper-apostrophe'},
 {'id': 'dotted-uppercase',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'word': 'İSTANBUL', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'İstanbul',
                             'pos': 'Noun',
                             'morphemes': ['Noun', 'A3sg'],
                             'formatted': '[İstanbul:Noun,Prop] istanbul:Noun+A3sg'}]},
  'oracle': 'dotted-uppercase'},
 {'id': 'unknown',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'word': 'zzzxq', 'language': 'tr'},
  'expected': {'analyses': [{'lemma': 'Unk', 'pos': 'Unk', 'morphemes': ['Unk'], 'formatted': 'Unk'}]},
  'oracle': 'unknown'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': '', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'too-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'wrong-language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'kitap', 'language': 'en'},
  'oracle': 'sozlesme'},
 {'id': 'lang-case',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'kitap', 'language': 'TR'},
  'oracle': 'sozlesme'},
 {'id': 'space',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'iki kelime', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'digit',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'kitap2', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'punctuation',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'kitap!', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'leading-apostrophe',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': "'Ankara", 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'trailing-apostrophe',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': "Ankara'", 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'multiple-apostrophes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': "a'b'c", 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'curly-apostrophe',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'Ankara’da', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'non-turkish-letter',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'café', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'decomposed-letter',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'ö', 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 123, 'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'missing-word',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'language': 'tr'},
  'oracle': 'sozlesme'},
 {'id': 'missing-language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'kitaplar'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'kitaplar', 'language': 'tr', 'extra': 1},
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
                       'zeyrek-1.1.0.post20261226-1-LICENSE-zemberek']}]
