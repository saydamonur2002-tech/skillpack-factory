"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'srt-time-shift'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Srt time shift.'

GOVDE = ('# srt-time-shift 0.1.0\n'
 'SP03 atomic function. '
 '{"cues":[{"index":integer,"start_ms":integer,"end_ms":integer,"text":string},...],"offset_ms":integer} '
 '0..100 unique positive index <=1000000, times 0..359999999 (99:59:59.999), end>=start, nonempty text '
 '<=2048, offset -359999999..359999999. Reject any shifted time outside range. Return {"cues":[same cue '
 'fields with shifted times]}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['cues', 'offset_ms'],
 'additionalProperties': False,
 'properties': {'cues': {'type': 'array',
                         'items': {'type': 'object',
                                   'required': ['index', 'start_ms', 'end_ms', 'text'],
                                   'additionalProperties': False,
                                   'properties': {'index': {'type': 'integer',
                                                            'minimum': 1,
                                                            'maximum': 1000000},
                                                  'start_ms': {'type': 'integer',
                                                               'minimum': 0,
                                                               'maximum': 359999999},
                                                  'end_ms': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 359999999},
                                                  'text': {'type': 'string',
                                                           'minLength': 1,
                                                           'maxLength': 2048}}},
                         'minItems': 0,
                         'maxItems': 100,
                         'uniqueItems': False},
                'offset_ms': {'type': 'integer', 'minimum': -359999999, 'maximum': 359999999}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['cues'],
 'additionalProperties': False,
 'properties': {'cues': {'type': 'array',
                         'items': {'type': 'object',
                                   'required': ['index', 'start_ms', 'end_ms', 'text'],
                                   'additionalProperties': False,
                                   'properties': {'index': {'type': 'integer',
                                                            'minimum': 1,
                                                            'maximum': 1000000},
                                                  'start_ms': {'type': 'integer',
                                                               'minimum': 0,
                                                               'maximum': 359999999},
                                                  'end_ms': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 359999999},
                                                  'text': {'type': 'string',
                                                           'minLength': 1,
                                                           'maxLength': 2048}}},
                         'minItems': 0,
                         'maxItems': 100,
                         'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'underflow'

OGRETI = 'Add offset to both endpoint times, preserve cue order and strings.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Add offset to both endpoint times, preserve cue order '
 'and strings. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Add offset to both endpoint times, preserve cue order '
 'and strings. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"cues":[{"index":2,"start_ms":101,"end_ms":120,"text":"A"},{"index":1,"start_ms":100,"end_ms":105,"text":"B"}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cues":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"cues":[{"index":1,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":2,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":3,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":4,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":5,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":6,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":7,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":8,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":9,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":10,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":11,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":12,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":13,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":14,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":15,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":16,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":17,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":18,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":19,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":20,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":21,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":22,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":23,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":24,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":25,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":26,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":27,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":28,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":29,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":30,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":31,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":32,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":33,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":34,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":35,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":36,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":37,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":38,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":39,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":40,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":41,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":42,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":43,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":44,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":45,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":46,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":47,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":48,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":49,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":50,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":51,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":52,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":53,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":54,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":55,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":56,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":57,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":58,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":59,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":60,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":61,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":62,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":63,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":64,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":65,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":66,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":67,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":68,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":69,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":70,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":71,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":72,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":73,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":74,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":75,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":76,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":77,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":78,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":79,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":80,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":81,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":82,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":83,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":84,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":85,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":86,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":87,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":88,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":89,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":90,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":91,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":92,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":93,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":94,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":95,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":96,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":97,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":98,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":99,"start_ms":359999999,"end_ms":359999999,"text":"X"},{"index":100,"start_ms":359999999,"end_ms":359999999,"text":"X"}]}\n'
 '\n'
 '## negative\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cues":[{"index":1,"start_ms":0,"end_ms":5,"text":"A"}]}\n'
 '\n'
 '## underflow\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## overflow\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## reverse\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-text\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## offset-out\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-cues\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-offset_ms\n'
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
  'input': {'cues': [{'index': 2, 'start_ms': 1, 'end_ms': 20, 'text': 'A'},
                     {'index': 1, 'start_ms': 0, 'end_ms': 5, 'text': 'B'}],
            'offset_ms': 100},
  'expected': {'cues': [{'index': 2, 'start_ms': 101, 'end_ms': 120, 'text': 'A'},
                        {'index': 1, 'start_ms': 100, 'end_ms': 105, 'text': 'B'}]},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cues': [], 'offset_ms': -359999999},
  'expected': {'cues': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 2, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 3, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 4, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 5, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 6, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 7, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 8, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 9, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 10, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 11, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 12, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 13, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 14, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 15, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 16, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 17, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 18, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 19, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 20, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 21, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 22, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 23, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 24, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 25, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 26, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 27, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 28, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 29, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 30, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 31, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 32, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 33, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 34, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 35, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 36, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 37, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 38, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 39, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 40, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 41, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 42, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 43, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 44, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 45, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 46, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 47, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 48, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 49, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 50, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 51, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 52, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 53, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 54, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 55, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 56, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 57, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 58, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 59, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 60, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 61, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 62, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 63, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 64, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 65, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 66, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 67, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 68, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 69, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 70, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 71, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 72, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 73, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 74, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 75, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 76, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 77, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 78, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 79, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 80, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 81, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 82, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 83, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 84, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 85, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 86, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 87, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 88, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 89, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 90, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 91, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 92, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 93, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 94, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 95, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 96, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 97, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 98, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 99, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 100, 'start_ms': 0, 'end_ms': 0, 'text': 'X'}],
            'offset_ms': 359999999},
  'expected': {'cues': [{'index': 1, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 2, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 3, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 4, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 5, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 6, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 7, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 8, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 9, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 10, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 11, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 12, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 13, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 14, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 15, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 16, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 17, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 18, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 19, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 20, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 21, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 22, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 23, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 24, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 25, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 26, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 27, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 28, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 29, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 30, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 31, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 32, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 33, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 34, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 35, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 36, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 37, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 38, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 39, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 40, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 41, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 42, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 43, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 44, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 45, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 46, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 47, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 48, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 49, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 50, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 51, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 52, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 53, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 54, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 55, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 56, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 57, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 58, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 59, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 60, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 61, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 62, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 63, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 64, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 65, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 66, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 67, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 68, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 69, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 70, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 71, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 72, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 73, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 74, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 75, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 76, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 77, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 78, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 79, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 80, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 81, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 82, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 83, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 84, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 85, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 86, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 87, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 88, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 89, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 90, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 91, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 92, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 93, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 94, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 95, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 96, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 97, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 98, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 99, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                        {'index': 100, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'}]},
  'oracle': 'max'},
 {'id': 'negative',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'cues': [{'index': 1, 'start_ms': 5, 'end_ms': 10, 'text': 'A'}], 'offset_ms': -5},
  'expected': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 5, 'text': 'A'}]},
  'oracle': 'negative'},
 {'id': 'underflow',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 1, 'text': 'A'}], 'offset_ms': -1},
  'oracle': 'sozlesme'},
 {'id': 'overflow',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'}], 'offset_ms': 1},
  'oracle': 'sozlesme'},
 {'id': 'reverse',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 2, 'end_ms': 1, 'text': 'X'}], 'offset_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'A'},
                     {'index': 1, 'start_ms': 1, 'end_ms': 1, 'text': 'B'}],
            'offset_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'empty-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': ''}], 'offset_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'offset-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [], 'offset_ms': 360000000},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 2, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 3, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 4, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 5, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 6, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 7, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 8, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 9, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 10, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 11, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 12, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 13, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 14, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 15, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 16, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 17, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 18, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 19, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 20, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 21, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 22, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 23, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 24, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 25, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 26, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 27, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 28, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 29, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 30, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 31, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 32, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 33, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 34, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 35, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 36, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 37, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 38, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 39, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 40, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 41, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 42, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 43, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 44, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 45, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 46, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 47, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 48, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 49, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 50, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 51, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 52, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 53, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 54, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 55, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 56, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 57, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 58, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 59, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 60, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 61, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 62, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 63, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 64, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 65, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 66, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 67, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 68, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 69, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 70, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 71, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 72, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 73, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 74, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 75, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 76, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 77, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 78, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 79, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 80, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 81, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 82, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 83, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 84, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 85, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 86, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 87, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 88, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 89, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 90, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 91, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 92, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 93, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 94, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 95, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 96, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 97, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 98, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 99, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 100, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 101, 'start_ms': 0, 'end_ms': 0, 'text': 'X'}],
            'offset_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-cues',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'offset_ms': 100},
  'oracle': 'sozlesme'},
 {'id': 'missing-offset_ms',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 2, 'start_ms': 1, 'end_ms': 20, 'text': 'A'},
                     {'index': 1, 'start_ms': 0, 'end_ms': 5, 'text': 'B'}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 2, 'start_ms': 1, 'end_ms': 20, 'text': 'A'},
                     {'index': 1, 'start_ms': 0, 'end_ms': 5, 'text': 'B'}],
            'offset_ms': 100,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
