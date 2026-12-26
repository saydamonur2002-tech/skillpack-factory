"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'musicxml-note-edit'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Musicxml note edit.'

GOVDE = ('# musicxml-note-edit 0.1.0\n'
 'SP03 atomic function. '
 '{"notes":[{"step":string,"octave":integer,"duration":integer},...],"index":integer,"duration":integer} '
 '1..100 supplied notes A..G octave0..9 duration1..1000, index valid, new duration1..1000. Return '
 '{"notes":[same records]} change selected duration only.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['notes', 'index', 'duration'],
 'additionalProperties': False,
 'properties': {'notes': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['step', 'octave', 'duration'],
                                    'additionalProperties': False,
                                    'properties': {'step': {'enum': ['A', 'B', 'C', 'D', 'E', 'F', 'G']},
                                                   'octave': {'type': 'integer', 'minimum': 0, 'maximum': 9},
                                                   'duration': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 1000}}},
                          'minItems': 1,
                          'maxItems': 100,
                          'uniqueItems': False},
                'index': {'type': 'integer', 'minimum': 0, 'maximum': 99},
                'duration': {'type': 'integer', 'minimum': 1, 'maximum': 1000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['notes'],
 'additionalProperties': False,
 'properties': {'notes': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['step', 'octave', 'duration'],
                                    'additionalProperties': False,
                                    'properties': {'step': {'enum': ['A', 'B', 'C', 'D', 'E', 'F', 'G']},
                                                   'octave': {'type': 'integer', 'minimum': 0, 'maximum': 9},
                                                   'duration': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 1000}}},
                          'minItems': 1,
                          'maxItems': 100,
                          'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Synthetic repeated pitches; only selected lexical record duration changes.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic repeated pitches; only selected lexical record '
 'duration changes. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic repeated pitches; only selected lexical record '
 'duration changes. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"notes":[{"step":"C","octave":4,"duration":1},{"step":"C","octave":4,"duration":3}]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"notes":[{"step":"A","octave":0,"duration":1}]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"notes":[{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1},{"step":"G","octave":9,"duration":1000}]}\n'
 '\n'
 '## same\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"notes":[{"step":"C","octave":4,"duration":3}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## index-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## index-out\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duration-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duration-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## step\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bool\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-notes\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-index\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-duration\n'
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

VEKTORLER = [{'id': 'ordinary',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}, {'step': 'C', 'octave': 4, 'duration': 2}],
            'index': 1,
            'duration': 3},
  'expected': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1},
                         {'step': 'C', 'octave': 4, 'duration': 3}]},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'A', 'octave': 0, 'duration': 1}], 'index': 0, 'duration': 1},
  'expected': {'notes': [{'step': 'A', 'octave': 0, 'duration': 1}]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1},
                      {'step': 'G', 'octave': 9, 'duration': 1}],
            'index': 99,
            'duration': 1000},
  'expected': {'notes': [{'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1},
                         {'step': 'G', 'octave': 9, 'duration': 1000}]},
  'oracle': 'max'},
 {'id': 'same',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 3}], 'index': 0, 'duration': 3},
  'expected': {'notes': [{'step': 'C', 'octave': 4, 'duration': 3}]},
  'oracle': 'same'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [], 'index': 0, 'duration': 1},
  'oracle': 'sozlesme'},
 {'id': 'index-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}], 'index': -1, 'duration': 1},
  'oracle': 'sozlesme'},
 {'id': 'index-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}], 'index': 1, 'duration': 1},
  'oracle': 'sozlesme'},
 {'id': 'duration-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}], 'index': 0, 'duration': 0},
  'oracle': 'sozlesme'},
 {'id': 'duration-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}], 'index': 0, 'duration': 1001},
  'oracle': 'sozlesme'},
 {'id': 'step',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'c', 'octave': 4, 'duration': 1}], 'index': 0, 'duration': 1},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}], 'index': True, 'duration': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-notes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'index': 1, 'duration': 3},
  'oracle': 'sozlesme'},
 {'id': 'missing-index',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}, {'step': 'C', 'octave': 4, 'duration': 2}],
            'duration': 3},
  'oracle': 'sozlesme'},
 {'id': 'missing-duration',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}, {'step': 'C', 'octave': 4, 'duration': 2}],
            'index': 1},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 1}, {'step': 'C', 'octave': 4, 'duration': 2}],
            'index': 1,
            'duration': 3,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
