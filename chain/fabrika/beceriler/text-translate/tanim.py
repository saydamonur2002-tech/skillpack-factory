"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'text-translate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Longest exact phrase-table translation with untranslated source indices.'

GOVDE = ('# text-translate 0.1.0 — bounded deterministic phrase-table translation (initial constrained profile)\n'
 'Input exactly '
 '{"source_language":string,"target_language":string,"text":string,"phrases":[{"source":string,"target":string},...]}. '
 'Languages match ASCII lowercase [a-z]{2,3}, optionally hyphen plus uppercase [A-Z]{2}, and must differ. '
 'text 0..1024 codepoints, no Unicode category C* except tab/newline/carriage return; split on Unicode '
 'whitespace, at most 128 tokens. phrases 1..64, source and target each 1..128 codepoints, same control '
 'restriction, split on whitespace; source 1..8 tokens, target 1..16, duplicate normalized source token '
 'tuples invalid. At each source token position choose longest exact case-sensitive matching source phrase, '
 'append its target tokens; if none, copy token unchanged and append its zero-based source token index to '
 'untranslated. Return {"text":string,"untranslated":[integer,...]}; join output words with single ASCII '
 'space. Empty input returns empty text and indices. Punctuation is part of tokens. No claims of open-domain '
 'neural translation; caller explicitly supplies lexicon/phrase model. Invalid input ValueError; no unknown '
 'word guesses. Independent oracle from manually calculated multilingual phrase tables.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['source_language', 'target_language', 'text', 'phrases'],
 'additionalProperties': False,
 'properties': {'source_language': {'type': 'string', 'pattern': '^[a-z]{2,3}(?:-[A-Z]{2})?$'},
                'target_language': {'type': 'string', 'pattern': '^[a-z]{2,3}(?:-[A-Z]{2})?$'},
                'text': {'type': 'string', 'minLength': 0, 'maxLength': 1024},
                'phrases': {'type': 'array',
                            'items': {'type': 'object',
                                      'required': ['source', 'target'],
                                      'additionalProperties': False,
                                      'properties': {'source': {'type': 'string',
                                                                'minLength': 1,
                                                                'maxLength': 128},
                                                     'target': {'type': 'string',
                                                                'minLength': 1,
                                                                'maxLength': 128}}},
                            'minItems': 1,
                            'maxItems': 64,
                            'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['text', 'untranslated'],
 'additionalProperties': False,
 'properties': {'text': {'type': 'string'},
                'untranslated': {'type': 'array',
                                 'items': {'type': 'integer', 'minimum': 0, 'maximum': 127},
                                 'minItems': 0,
                                 'maxItems': 128,
                                 'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'longest'

ORNEK_GECERSIZ = 'language-same'

OGRETI = ('Manual longest-match source-token progression, target-token normalization and untranslated indices; '
 'caller-supplied lexical examples only.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual longest-match source-token progression, '
 'target-token normalization and untranslated indices; caller-supplied lexical examples only. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual longest-match source-token progression, '
 'target-token normalization and untranslated indices; caller-supplied lexical examples only. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## longest\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"text":"günaydın dünya","untranslated":[]}\n'
 '\n'
 '## untranslated\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"text":"günaydın hello world!","untranslated":[2,3]}\n'
 '\n'
 '## multilingual\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"text":"guten Tag Welt","untranslated":[]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"","untranslated":[]}\n'
 '\n'
 '## max-tokens\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y '
 'y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y '
 'y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y","untranslated":[]}\n'
 '\n'
 '## max-text\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"text":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","untranslated":[0]}\n'
 '\n'
 '## max-phrases\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"v63","untranslated":[]}\n'
 '\n'
 '## max-phrase-width\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15","untranslated":[]}\n'
 '\n'
 '## whitespace\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"merhaba dünya world","untranslated":[]}\n'
 '\n'
 '## case-punctuation\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"Good sabah good, iyi","untranslated":[0,2]}\n'
 '\n'
 '## unicode-space\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"x","untranslated":[]}\n'
 '\n'
 '## language-same\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## language-format\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## language-region\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## text-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## token-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## text-control\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## phrases-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## phrase-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate-normalized\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## source-blank\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## target-blank\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## source-many\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## target-many\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## source-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## target-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## phrase-control\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-source_language\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-target_language\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-text\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-phrases\n'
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

VEKTORLER = [{'id': 'longest',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'good morning world',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'expected': {'text': 'günaydın dünya', 'untranslated': []},
  'oracle': 'longest'},
 {'id': 'untranslated',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'good morning hello world!',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'expected': {'text': 'günaydın hello world!', 'untranslated': [2, 3]},
  'oracle': 'untranslated'},
 {'id': 'multilingual',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'source_language': 'tr',
            'target_language': 'de',
            'text': 'iyi günler dünya',
            'phrases': [{'source': 'iyi günler', 'target': 'guten Tag'},
                        {'source': 'dünya', 'target': 'Welt'}]},
  'expected': {'text': 'guten Tag Welt', 'untranslated': []},
  'oracle': 'multilingual'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'expected': {'text': '', 'untranslated': []},
  'oracle': 'empty'},
 {'id': 'max-tokens',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x '
                    'x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x '
                    'x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x',
            'phrases': [{'source': 'x', 'target': 'y'}]},
  'expected': {'text': 'y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y '
                       'y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y '
                       'y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y '
                       'y y',
               'untranslated': []},
  'oracle': 'max-tokens'},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'phrases': [{'source': 'x', 'target': 'y'}]},
  'expected': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
               'untranslated': [0]},
  'oracle': 'max-text'},
 {'id': 'max-phrases',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'source_language': 'en-US',
            'target_language': 'tr-TR',
            'text': 'k63',
            'phrases': [{'source': 'k0', 'target': 'v0'},
                        {'source': 'k1', 'target': 'v1'},
                        {'source': 'k2', 'target': 'v2'},
                        {'source': 'k3', 'target': 'v3'},
                        {'source': 'k4', 'target': 'v4'},
                        {'source': 'k5', 'target': 'v5'},
                        {'source': 'k6', 'target': 'v6'},
                        {'source': 'k7', 'target': 'v7'},
                        {'source': 'k8', 'target': 'v8'},
                        {'source': 'k9', 'target': 'v9'},
                        {'source': 'k10', 'target': 'v10'},
                        {'source': 'k11', 'target': 'v11'},
                        {'source': 'k12', 'target': 'v12'},
                        {'source': 'k13', 'target': 'v13'},
                        {'source': 'k14', 'target': 'v14'},
                        {'source': 'k15', 'target': 'v15'},
                        {'source': 'k16', 'target': 'v16'},
                        {'source': 'k17', 'target': 'v17'},
                        {'source': 'k18', 'target': 'v18'},
                        {'source': 'k19', 'target': 'v19'},
                        {'source': 'k20', 'target': 'v20'},
                        {'source': 'k21', 'target': 'v21'},
                        {'source': 'k22', 'target': 'v22'},
                        {'source': 'k23', 'target': 'v23'},
                        {'source': 'k24', 'target': 'v24'},
                        {'source': 'k25', 'target': 'v25'},
                        {'source': 'k26', 'target': 'v26'},
                        {'source': 'k27', 'target': 'v27'},
                        {'source': 'k28', 'target': 'v28'},
                        {'source': 'k29', 'target': 'v29'},
                        {'source': 'k30', 'target': 'v30'},
                        {'source': 'k31', 'target': 'v31'},
                        {'source': 'k32', 'target': 'v32'},
                        {'source': 'k33', 'target': 'v33'},
                        {'source': 'k34', 'target': 'v34'},
                        {'source': 'k35', 'target': 'v35'},
                        {'source': 'k36', 'target': 'v36'},
                        {'source': 'k37', 'target': 'v37'},
                        {'source': 'k38', 'target': 'v38'},
                        {'source': 'k39', 'target': 'v39'},
                        {'source': 'k40', 'target': 'v40'},
                        {'source': 'k41', 'target': 'v41'},
                        {'source': 'k42', 'target': 'v42'},
                        {'source': 'k43', 'target': 'v43'},
                        {'source': 'k44', 'target': 'v44'},
                        {'source': 'k45', 'target': 'v45'},
                        {'source': 'k46', 'target': 'v46'},
                        {'source': 'k47', 'target': 'v47'},
                        {'source': 'k48', 'target': 'v48'},
                        {'source': 'k49', 'target': 'v49'},
                        {'source': 'k50', 'target': 'v50'},
                        {'source': 'k51', 'target': 'v51'},
                        {'source': 'k52', 'target': 'v52'},
                        {'source': 'k53', 'target': 'v53'},
                        {'source': 'k54', 'target': 'v54'},
                        {'source': 'k55', 'target': 'v55'},
                        {'source': 'k56', 'target': 'v56'},
                        {'source': 'k57', 'target': 'v57'},
                        {'source': 'k58', 'target': 'v58'},
                        {'source': 'k59', 'target': 'v59'},
                        {'source': 'k60', 'target': 'v60'},
                        {'source': 'k61', 'target': 'v61'},
                        {'source': 'k62', 'target': 'v62'},
                        {'source': 'k63', 'target': 'v63'}]},
  'expected': {'text': 'v63', 'untranslated': []},
  'oracle': 'max-phrases'},
 {'id': 'max-phrase-width',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'a b c d e f g h',
            'phrases': [{'source': 'a b c d e f g h', 'target': '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15'}]},
  'expected': {'text': '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15', 'untranslated': []},
  'oracle': 'max-phrase-width'},
 {'id': 'whitespace',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': ' good\t  morning\nworld\r',
            'phrases': [{'source': 'good\n morning', 'target': ' merhaba\t  dünya '},
                        {'source': 'world', 'target': 'world'}]},
  'expected': {'text': 'merhaba dünya world', 'untranslated': []},
  'oracle': 'whitespace'},
 {'id': 'case-punctuation',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'Good morning good, good',
            'phrases': [{'source': 'good', 'target': 'iyi'}, {'source': 'morning', 'target': 'sabah'}]},
  'expected': {'text': 'Good sabah good, iyi', 'untranslated': [0, 2]},
  'oracle': 'case-punctuation'},
 {'id': 'unicode-space',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'a\xa0b',
            'phrases': [{'source': 'a b', 'target': 'x'}]},
  'expected': {'text': 'x', 'untranslated': []},
  'oracle': 'unicode-space'},
 {'id': 'language-same',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'en',
            'text': '',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'language-format',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'EN',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'language-region',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en-us',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'text-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'token-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x '
                    'x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x '
                    'x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x ',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'text-control',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'x\x00',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'phrases-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en', 'target_language': 'tr', 'text': '', 'phrases': []},
  'oracle': 'sozlesme'},
 {'id': 'phrase-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'k0', 'target': 'v'},
                        {'source': 'k1', 'target': 'v'},
                        {'source': 'k2', 'target': 'v'},
                        {'source': 'k3', 'target': 'v'},
                        {'source': 'k4', 'target': 'v'},
                        {'source': 'k5', 'target': 'v'},
                        {'source': 'k6', 'target': 'v'},
                        {'source': 'k7', 'target': 'v'},
                        {'source': 'k8', 'target': 'v'},
                        {'source': 'k9', 'target': 'v'},
                        {'source': 'k10', 'target': 'v'},
                        {'source': 'k11', 'target': 'v'},
                        {'source': 'k12', 'target': 'v'},
                        {'source': 'k13', 'target': 'v'},
                        {'source': 'k14', 'target': 'v'},
                        {'source': 'k15', 'target': 'v'},
                        {'source': 'k16', 'target': 'v'},
                        {'source': 'k17', 'target': 'v'},
                        {'source': 'k18', 'target': 'v'},
                        {'source': 'k19', 'target': 'v'},
                        {'source': 'k20', 'target': 'v'},
                        {'source': 'k21', 'target': 'v'},
                        {'source': 'k22', 'target': 'v'},
                        {'source': 'k23', 'target': 'v'},
                        {'source': 'k24', 'target': 'v'},
                        {'source': 'k25', 'target': 'v'},
                        {'source': 'k26', 'target': 'v'},
                        {'source': 'k27', 'target': 'v'},
                        {'source': 'k28', 'target': 'v'},
                        {'source': 'k29', 'target': 'v'},
                        {'source': 'k30', 'target': 'v'},
                        {'source': 'k31', 'target': 'v'},
                        {'source': 'k32', 'target': 'v'},
                        {'source': 'k33', 'target': 'v'},
                        {'source': 'k34', 'target': 'v'},
                        {'source': 'k35', 'target': 'v'},
                        {'source': 'k36', 'target': 'v'},
                        {'source': 'k37', 'target': 'v'},
                        {'source': 'k38', 'target': 'v'},
                        {'source': 'k39', 'target': 'v'},
                        {'source': 'k40', 'target': 'v'},
                        {'source': 'k41', 'target': 'v'},
                        {'source': 'k42', 'target': 'v'},
                        {'source': 'k43', 'target': 'v'},
                        {'source': 'k44', 'target': 'v'},
                        {'source': 'k45', 'target': 'v'},
                        {'source': 'k46', 'target': 'v'},
                        {'source': 'k47', 'target': 'v'},
                        {'source': 'k48', 'target': 'v'},
                        {'source': 'k49', 'target': 'v'},
                        {'source': 'k50', 'target': 'v'},
                        {'source': 'k51', 'target': 'v'},
                        {'source': 'k52', 'target': 'v'},
                        {'source': 'k53', 'target': 'v'},
                        {'source': 'k54', 'target': 'v'},
                        {'source': 'k55', 'target': 'v'},
                        {'source': 'k56', 'target': 'v'},
                        {'source': 'k57', 'target': 'v'},
                        {'source': 'k58', 'target': 'v'},
                        {'source': 'k59', 'target': 'v'},
                        {'source': 'k60', 'target': 'v'},
                        {'source': 'k61', 'target': 'v'},
                        {'source': 'k62', 'target': 'v'},
                        {'source': 'k63', 'target': 'v'},
                        {'source': 'k64', 'target': 'v'}]},
  'oracle': 'sozlesme'},
 {'id': 'duplicate-normalized',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'a b', 'target': 'x'}, {'source': 'a\t b', 'target': 'y'}]},
  'oracle': 'sozlesme'},
 {'id': 'source-blank',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': ' ', 'target': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'target-blank',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'a', 'target': ' '}]},
  'oracle': 'sozlesme'},
 {'id': 'source-many',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'a a a a a a a a a ', 'target': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'target-many',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'a', 'target': 'x x x x x x x x x x x x x x x x x '}]},
  'oracle': 'sozlesme'},
 {'id': 'source-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                         'target': 'y'}]},
  'oracle': 'sozlesme'},
 {'id': 'target-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'x',
                         'target': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy'}]},
  'oracle': 'sozlesme'},
 {'id': 'phrase-control',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': '',
            'phrases': [{'source': 'a', 'target': 'x\u200b'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-source_language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'target_language': 'tr',
            'text': 'good morning world',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-target_language',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'text': 'good morning world',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-phrases',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en', 'target_language': 'tr', 'text': 'good morning world'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'source_language': 'en',
            'target_language': 'tr',
            'text': 'good morning world',
            'phrases': [{'source': 'good', 'target': 'iyi'},
                        {'source': 'morning', 'target': 'sabah'},
                        {'source': 'good morning', 'target': 'günaydın'},
                        {'source': 'world', 'target': 'dünya'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
