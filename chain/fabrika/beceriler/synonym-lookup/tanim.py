"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'synonym-lookup'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Look up exact Unicode word and preserve its list.'

GOVDE = ('# synonym-lookup 0.1.0\n'
 'SP03 atomic function. {"entries":[{"word":string,"synonyms":[string,...]},...],"word":string} 0..100 '
 'unique exact nonempty keys <=128, synonyms up to 20 strings <=128; return {"synonyms":[string,...]} exact '
 'matching entry or empty; preserve input list and duplicates.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['entries', 'word'],
 'additionalProperties': False,
 'properties': {'entries': {'type': 'array',
                            'items': {'type': 'object',
                                      'required': ['word', 'synonyms'],
                                      'additionalProperties': False,
                                      'properties': {'word': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 128},
                                                     'synonyms': {'type': 'array',
                                                                  'items': {'type': 'string',
                                                                            'minLength': 0,
                                                                            'maxLength': 128},
                                                                  'minItems': 0,
                                                                  'maxItems': 20,
                                                                  'uniqueItems': False}}},
                            'minItems': 0,
                            'maxItems': 100,
                            'uniqueItems': False},
                'word': {'type': 'string', 'minLength': 0, 'maxLength': 128}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['synonyms'],
 'additionalProperties': False,
 'properties': {'synonyms': {'type': 'array',
                             'items': {'type': 'string', 'minLength': 0, 'maxLength': 128},
                             'minItems': 0,
                             'maxItems': 20,
                             'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'found'

ORNEK_GECERSIZ = 'count'

OGRETI = 'Unicode tam eşitlik; liste sırası ve tekrarlar korunur.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Unicode tam eşitlik; liste sırası ve tekrarlar korunur. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Unicode tam eşitlik; liste sırası ve tekrarlar korunur. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## found\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"synonyms":["one","two","one"]}\n'
 '\n'
 '## absent\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"synonyms":[]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"synonyms":[]}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"synonyms":[]}\n'
 '\n'
 '## max-word-list\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"synonyms":["xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"]}\n'
 '\n'
 '## unicode-exact\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"synonyms":["b"]}\n'
 '\n'
 '## empty-value\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"synonyms":[""]}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dup-word\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-word\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-word\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-query\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## values-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## word-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## query-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-record\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra-record\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-entries\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-word\n'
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

VEKTORLER = [{'id': 'found',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'entries': [{'word': 'a', 'synonyms': ['one', 'two', 'one']},
                        {'word': 'b', 'synonyms': ['three']}],
            'word': 'a'},
  'expected': {'synonyms': ['one', 'two', 'one']},
  'oracle': 'found'},
 {'id': 'absent',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'entries': [{'word': 'a', 'synonyms': ['one']}], 'word': 'A'},
  'expected': {'synonyms': []},
  'oracle': 'absent'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'entries': [], 'word': ''},
  'expected': {'synonyms': []},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'w00', 'synonyms': []},
                        {'word': 'w01', 'synonyms': []},
                        {'word': 'w02', 'synonyms': []},
                        {'word': 'w03', 'synonyms': []},
                        {'word': 'w04', 'synonyms': []},
                        {'word': 'w05', 'synonyms': []},
                        {'word': 'w06', 'synonyms': []},
                        {'word': 'w07', 'synonyms': []},
                        {'word': 'w08', 'synonyms': []},
                        {'word': 'w09', 'synonyms': []},
                        {'word': 'w10', 'synonyms': []},
                        {'word': 'w11', 'synonyms': []},
                        {'word': 'w12', 'synonyms': []},
                        {'word': 'w13', 'synonyms': []},
                        {'word': 'w14', 'synonyms': []},
                        {'word': 'w15', 'synonyms': []},
                        {'word': 'w16', 'synonyms': []},
                        {'word': 'w17', 'synonyms': []},
                        {'word': 'w18', 'synonyms': []},
                        {'word': 'w19', 'synonyms': []},
                        {'word': 'w20', 'synonyms': []},
                        {'word': 'w21', 'synonyms': []},
                        {'word': 'w22', 'synonyms': []},
                        {'word': 'w23', 'synonyms': []},
                        {'word': 'w24', 'synonyms': []},
                        {'word': 'w25', 'synonyms': []},
                        {'word': 'w26', 'synonyms': []},
                        {'word': 'w27', 'synonyms': []},
                        {'word': 'w28', 'synonyms': []},
                        {'word': 'w29', 'synonyms': []},
                        {'word': 'w30', 'synonyms': []},
                        {'word': 'w31', 'synonyms': []},
                        {'word': 'w32', 'synonyms': []},
                        {'word': 'w33', 'synonyms': []},
                        {'word': 'w34', 'synonyms': []},
                        {'word': 'w35', 'synonyms': []},
                        {'word': 'w36', 'synonyms': []},
                        {'word': 'w37', 'synonyms': []},
                        {'word': 'w38', 'synonyms': []},
                        {'word': 'w39', 'synonyms': []},
                        {'word': 'w40', 'synonyms': []},
                        {'word': 'w41', 'synonyms': []},
                        {'word': 'w42', 'synonyms': []},
                        {'word': 'w43', 'synonyms': []},
                        {'word': 'w44', 'synonyms': []},
                        {'word': 'w45', 'synonyms': []},
                        {'word': 'w46', 'synonyms': []},
                        {'word': 'w47', 'synonyms': []},
                        {'word': 'w48', 'synonyms': []},
                        {'word': 'w49', 'synonyms': []},
                        {'word': 'w50', 'synonyms': []},
                        {'word': 'w51', 'synonyms': []},
                        {'word': 'w52', 'synonyms': []},
                        {'word': 'w53', 'synonyms': []},
                        {'word': 'w54', 'synonyms': []},
                        {'word': 'w55', 'synonyms': []},
                        {'word': 'w56', 'synonyms': []},
                        {'word': 'w57', 'synonyms': []},
                        {'word': 'w58', 'synonyms': []},
                        {'word': 'w59', 'synonyms': []},
                        {'word': 'w60', 'synonyms': []},
                        {'word': 'w61', 'synonyms': []},
                        {'word': 'w62', 'synonyms': []},
                        {'word': 'w63', 'synonyms': []},
                        {'word': 'w64', 'synonyms': []},
                        {'word': 'w65', 'synonyms': []},
                        {'word': 'w66', 'synonyms': []},
                        {'word': 'w67', 'synonyms': []},
                        {'word': 'w68', 'synonyms': []},
                        {'word': 'w69', 'synonyms': []},
                        {'word': 'w70', 'synonyms': []},
                        {'word': 'w71', 'synonyms': []},
                        {'word': 'w72', 'synonyms': []},
                        {'word': 'w73', 'synonyms': []},
                        {'word': 'w74', 'synonyms': []},
                        {'word': 'w75', 'synonyms': []},
                        {'word': 'w76', 'synonyms': []},
                        {'word': 'w77', 'synonyms': []},
                        {'word': 'w78', 'synonyms': []},
                        {'word': 'w79', 'synonyms': []},
                        {'word': 'w80', 'synonyms': []},
                        {'word': 'w81', 'synonyms': []},
                        {'word': 'w82', 'synonyms': []},
                        {'word': 'w83', 'synonyms': []},
                        {'word': 'w84', 'synonyms': []},
                        {'word': 'w85', 'synonyms': []},
                        {'word': 'w86', 'synonyms': []},
                        {'word': 'w87', 'synonyms': []},
                        {'word': 'w88', 'synonyms': []},
                        {'word': 'w89', 'synonyms': []},
                        {'word': 'w90', 'synonyms': []},
                        {'word': 'w91', 'synonyms': []},
                        {'word': 'w92', 'synonyms': []},
                        {'word': 'w93', 'synonyms': []},
                        {'word': 'w94', 'synonyms': []},
                        {'word': 'w95', 'synonyms': []},
                        {'word': 'w96', 'synonyms': []},
                        {'word': 'w97', 'synonyms': []},
                        {'word': 'w98', 'synonyms': []},
                        {'word': 'w99', 'synonyms': []}],
            'word': 'w99'},
  'expected': {'synonyms': []},
  'oracle': 'max-count'},
 {'id': 'max-word-list',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                         'synonyms': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx']}],
            'word': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'},
  'expected': {'synonyms': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx']},
  'oracle': 'max-word-list'},
 {'id': 'unicode-exact',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'entries': [{'word': 'é', 'synonyms': ['a']}, {'word': 'é', 'synonyms': ['b']}], 'word': 'é'},
  'expected': {'synonyms': ['b']},
  'oracle': 'unicode-exact'},
 {'id': 'empty-value',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'entries': [{'word': 'a', 'synonyms': ['']}], 'word': 'a'},
  'expected': {'synonyms': ['']},
  'oracle': 'empty-value'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'w00', 'synonyms': []},
                        {'word': 'w01', 'synonyms': []},
                        {'word': 'w02', 'synonyms': []},
                        {'word': 'w03', 'synonyms': []},
                        {'word': 'w04', 'synonyms': []},
                        {'word': 'w05', 'synonyms': []},
                        {'word': 'w06', 'synonyms': []},
                        {'word': 'w07', 'synonyms': []},
                        {'word': 'w08', 'synonyms': []},
                        {'word': 'w09', 'synonyms': []},
                        {'word': 'w10', 'synonyms': []},
                        {'word': 'w11', 'synonyms': []},
                        {'word': 'w12', 'synonyms': []},
                        {'word': 'w13', 'synonyms': []},
                        {'word': 'w14', 'synonyms': []},
                        {'word': 'w15', 'synonyms': []},
                        {'word': 'w16', 'synonyms': []},
                        {'word': 'w17', 'synonyms': []},
                        {'word': 'w18', 'synonyms': []},
                        {'word': 'w19', 'synonyms': []},
                        {'word': 'w20', 'synonyms': []},
                        {'word': 'w21', 'synonyms': []},
                        {'word': 'w22', 'synonyms': []},
                        {'word': 'w23', 'synonyms': []},
                        {'word': 'w24', 'synonyms': []},
                        {'word': 'w25', 'synonyms': []},
                        {'word': 'w26', 'synonyms': []},
                        {'word': 'w27', 'synonyms': []},
                        {'word': 'w28', 'synonyms': []},
                        {'word': 'w29', 'synonyms': []},
                        {'word': 'w30', 'synonyms': []},
                        {'word': 'w31', 'synonyms': []},
                        {'word': 'w32', 'synonyms': []},
                        {'word': 'w33', 'synonyms': []},
                        {'word': 'w34', 'synonyms': []},
                        {'word': 'w35', 'synonyms': []},
                        {'word': 'w36', 'synonyms': []},
                        {'word': 'w37', 'synonyms': []},
                        {'word': 'w38', 'synonyms': []},
                        {'word': 'w39', 'synonyms': []},
                        {'word': 'w40', 'synonyms': []},
                        {'word': 'w41', 'synonyms': []},
                        {'word': 'w42', 'synonyms': []},
                        {'word': 'w43', 'synonyms': []},
                        {'word': 'w44', 'synonyms': []},
                        {'word': 'w45', 'synonyms': []},
                        {'word': 'w46', 'synonyms': []},
                        {'word': 'w47', 'synonyms': []},
                        {'word': 'w48', 'synonyms': []},
                        {'word': 'w49', 'synonyms': []},
                        {'word': 'w50', 'synonyms': []},
                        {'word': 'w51', 'synonyms': []},
                        {'word': 'w52', 'synonyms': []},
                        {'word': 'w53', 'synonyms': []},
                        {'word': 'w54', 'synonyms': []},
                        {'word': 'w55', 'synonyms': []},
                        {'word': 'w56', 'synonyms': []},
                        {'word': 'w57', 'synonyms': []},
                        {'word': 'w58', 'synonyms': []},
                        {'word': 'w59', 'synonyms': []},
                        {'word': 'w60', 'synonyms': []},
                        {'word': 'w61', 'synonyms': []},
                        {'word': 'w62', 'synonyms': []},
                        {'word': 'w63', 'synonyms': []},
                        {'word': 'w64', 'synonyms': []},
                        {'word': 'w65', 'synonyms': []},
                        {'word': 'w66', 'synonyms': []},
                        {'word': 'w67', 'synonyms': []},
                        {'word': 'w68', 'synonyms': []},
                        {'word': 'w69', 'synonyms': []},
                        {'word': 'w70', 'synonyms': []},
                        {'word': 'w71', 'synonyms': []},
                        {'word': 'w72', 'synonyms': []},
                        {'word': 'w73', 'synonyms': []},
                        {'word': 'w74', 'synonyms': []},
                        {'word': 'w75', 'synonyms': []},
                        {'word': 'w76', 'synonyms': []},
                        {'word': 'w77', 'synonyms': []},
                        {'word': 'w78', 'synonyms': []},
                        {'word': 'w79', 'synonyms': []},
                        {'word': 'w80', 'synonyms': []},
                        {'word': 'w81', 'synonyms': []},
                        {'word': 'w82', 'synonyms': []},
                        {'word': 'w83', 'synonyms': []},
                        {'word': 'w84', 'synonyms': []},
                        {'word': 'w85', 'synonyms': []},
                        {'word': 'w86', 'synonyms': []},
                        {'word': 'w87', 'synonyms': []},
                        {'word': 'w88', 'synonyms': []},
                        {'word': 'w89', 'synonyms': []},
                        {'word': 'w90', 'synonyms': []},
                        {'word': 'w91', 'synonyms': []},
                        {'word': 'w92', 'synonyms': []},
                        {'word': 'w93', 'synonyms': []},
                        {'word': 'w94', 'synonyms': []},
                        {'word': 'w95', 'synonyms': []},
                        {'word': 'w96', 'synonyms': []},
                        {'word': 'w97', 'synonyms': []},
                        {'word': 'w98', 'synonyms': []},
                        {'word': 'w99', 'synonyms': []},
                        {'word': 'extra', 'synonyms': []}],
            'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'dup-word',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a', 'synonyms': []}, {'word': 'a', 'synonyms': ['x']}], 'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'empty-word',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': '', 'synonyms': []}], 'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'long-word',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                         'synonyms': []}],
            'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'long-query',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [],
            'word': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'values-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a',
                         'synonyms': ['x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x',
                                      'x']}],
            'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'value-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a',
                         'synonyms': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx']}],
            'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'value-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a', 'synonyms': [1]}], 'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'word-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 1, 'synonyms': []}], 'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'query-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [], 'word': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-record',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a'}], 'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'extra-record',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a', 'synonyms': [], 'x': 1}], 'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'missing-entries',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'word': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'missing-word',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a', 'synonyms': ['one', 'two', 'one']},
                        {'word': 'b', 'synonyms': ['three']}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'entries': [{'word': 'a', 'synonyms': ['one', 'two', 'one']},
                        {'word': 'b', 'synonyms': ['three']}],
            'word': 'a',
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
