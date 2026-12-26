"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'keymap-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Detect duplicate exact keys in bindings.'

GOVDE = ('# keymap-validate 0.1.0\n'
 'SP03 atomic function. {"bindings":[{"key":string,"action":string},...]} 0..100, keys/action nonempty <=64, '
 'exact case. Return {"valid":boolean,"duplicate_keys":[string,...]} keys appearing >1 sorted codepoint.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['bindings'],
 'additionalProperties': False,
 'properties': {'bindings': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['key', 'action'],
                                       'additionalProperties': False,
                                       'properties': {'key': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 64},
                                                      'action': {'type': 'string',
                                                                 'minLength': 1,
                                                                 'maxLength': 64}}},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['valid', 'duplicate_keys'],
 'additionalProperties': False,
 'properties': {'valid': {'type': 'boolean'},
                'duplicate_keys': {'type': 'array',
                                   'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                   'minItems': 0,
                                   'maxItems': 50,
                                   'uniqueItems': True}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'duplicates'

ORNEK_GECERSIZ = 'count'

OGRETI = 'Tam key eşitliği; her tekrarlanan key bir kez Unicode sıralı döner.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Tam key eşitliği; her tekrarlanan key bir kez Unicode '
 'sıralı döner. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Tam key eşitliği; her tekrarlanan key bir kez Unicode '
 'sıralı döner. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## duplicates\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":false,"duplicate_keys":["a","z"]}\n'
 '\n'
 '## unique\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":true,"duplicate_keys":[]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"duplicate_keys":[]}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"duplicate_keys":[]}\n'
 '\n'
 '## max-text\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"duplicate_keys":[]}\n'
 '\n'
 '## case\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"duplicate_keys":[]}\n'
 '\n'
 '## triple\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false,"duplicate_keys":["x"]}\n'
 '\n'
 '## unicode\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"duplicate_keys":[]}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-key\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-key\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-action\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-action\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## key-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## action-type\n'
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
 '## record-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-bindings\n'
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

VEKTORLER = [{'id': 'duplicates',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'bindings': [{'key': 'z', 'action': 'one'},
                         {'key': 'a', 'action': 'two'},
                         {'key': 'z', 'action': 'three'},
                         {'key': 'a', 'action': 'two'}]},
  'expected': {'valid': False, 'duplicate_keys': ['a', 'z']},
  'oracle': 'duplicates'},
 {'id': 'unique',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'bindings': [{'key': 'x', 'action': 'a'}, {'key': 'y', 'action': 'a'}]},
  'expected': {'valid': True, 'duplicate_keys': []},
  'oracle': 'unique'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'bindings': []},
  'expected': {'valid': True, 'duplicate_keys': []},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'k00', 'action': 'a'},
                         {'key': 'k01', 'action': 'a'},
                         {'key': 'k02', 'action': 'a'},
                         {'key': 'k03', 'action': 'a'},
                         {'key': 'k04', 'action': 'a'},
                         {'key': 'k05', 'action': 'a'},
                         {'key': 'k06', 'action': 'a'},
                         {'key': 'k07', 'action': 'a'},
                         {'key': 'k08', 'action': 'a'},
                         {'key': 'k09', 'action': 'a'},
                         {'key': 'k10', 'action': 'a'},
                         {'key': 'k11', 'action': 'a'},
                         {'key': 'k12', 'action': 'a'},
                         {'key': 'k13', 'action': 'a'},
                         {'key': 'k14', 'action': 'a'},
                         {'key': 'k15', 'action': 'a'},
                         {'key': 'k16', 'action': 'a'},
                         {'key': 'k17', 'action': 'a'},
                         {'key': 'k18', 'action': 'a'},
                         {'key': 'k19', 'action': 'a'},
                         {'key': 'k20', 'action': 'a'},
                         {'key': 'k21', 'action': 'a'},
                         {'key': 'k22', 'action': 'a'},
                         {'key': 'k23', 'action': 'a'},
                         {'key': 'k24', 'action': 'a'},
                         {'key': 'k25', 'action': 'a'},
                         {'key': 'k26', 'action': 'a'},
                         {'key': 'k27', 'action': 'a'},
                         {'key': 'k28', 'action': 'a'},
                         {'key': 'k29', 'action': 'a'},
                         {'key': 'k30', 'action': 'a'},
                         {'key': 'k31', 'action': 'a'},
                         {'key': 'k32', 'action': 'a'},
                         {'key': 'k33', 'action': 'a'},
                         {'key': 'k34', 'action': 'a'},
                         {'key': 'k35', 'action': 'a'},
                         {'key': 'k36', 'action': 'a'},
                         {'key': 'k37', 'action': 'a'},
                         {'key': 'k38', 'action': 'a'},
                         {'key': 'k39', 'action': 'a'},
                         {'key': 'k40', 'action': 'a'},
                         {'key': 'k41', 'action': 'a'},
                         {'key': 'k42', 'action': 'a'},
                         {'key': 'k43', 'action': 'a'},
                         {'key': 'k44', 'action': 'a'},
                         {'key': 'k45', 'action': 'a'},
                         {'key': 'k46', 'action': 'a'},
                         {'key': 'k47', 'action': 'a'},
                         {'key': 'k48', 'action': 'a'},
                         {'key': 'k49', 'action': 'a'},
                         {'key': 'k50', 'action': 'a'},
                         {'key': 'k51', 'action': 'a'},
                         {'key': 'k52', 'action': 'a'},
                         {'key': 'k53', 'action': 'a'},
                         {'key': 'k54', 'action': 'a'},
                         {'key': 'k55', 'action': 'a'},
                         {'key': 'k56', 'action': 'a'},
                         {'key': 'k57', 'action': 'a'},
                         {'key': 'k58', 'action': 'a'},
                         {'key': 'k59', 'action': 'a'},
                         {'key': 'k60', 'action': 'a'},
                         {'key': 'k61', 'action': 'a'},
                         {'key': 'k62', 'action': 'a'},
                         {'key': 'k63', 'action': 'a'},
                         {'key': 'k64', 'action': 'a'},
                         {'key': 'k65', 'action': 'a'},
                         {'key': 'k66', 'action': 'a'},
                         {'key': 'k67', 'action': 'a'},
                         {'key': 'k68', 'action': 'a'},
                         {'key': 'k69', 'action': 'a'},
                         {'key': 'k70', 'action': 'a'},
                         {'key': 'k71', 'action': 'a'},
                         {'key': 'k72', 'action': 'a'},
                         {'key': 'k73', 'action': 'a'},
                         {'key': 'k74', 'action': 'a'},
                         {'key': 'k75', 'action': 'a'},
                         {'key': 'k76', 'action': 'a'},
                         {'key': 'k77', 'action': 'a'},
                         {'key': 'k78', 'action': 'a'},
                         {'key': 'k79', 'action': 'a'},
                         {'key': 'k80', 'action': 'a'},
                         {'key': 'k81', 'action': 'a'},
                         {'key': 'k82', 'action': 'a'},
                         {'key': 'k83', 'action': 'a'},
                         {'key': 'k84', 'action': 'a'},
                         {'key': 'k85', 'action': 'a'},
                         {'key': 'k86', 'action': 'a'},
                         {'key': 'k87', 'action': 'a'},
                         {'key': 'k88', 'action': 'a'},
                         {'key': 'k89', 'action': 'a'},
                         {'key': 'k90', 'action': 'a'},
                         {'key': 'k91', 'action': 'a'},
                         {'key': 'k92', 'action': 'a'},
                         {'key': 'k93', 'action': 'a'},
                         {'key': 'k94', 'action': 'a'},
                         {'key': 'k95', 'action': 'a'},
                         {'key': 'k96', 'action': 'a'},
                         {'key': 'k97', 'action': 'a'},
                         {'key': 'k98', 'action': 'a'},
                         {'key': 'k99', 'action': 'a'}]},
  'expected': {'valid': True, 'duplicate_keys': []},
  'oracle': 'max-count'},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                          'action': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}]},
  'expected': {'valid': True, 'duplicate_keys': []},
  'oracle': 'max-text'},
 {'id': 'case',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'bindings': [{'key': 'A', 'action': 'x'}, {'key': 'a', 'action': 'x'}]},
  'expected': {'valid': True, 'duplicate_keys': []},
  'oracle': 'case'},
 {'id': 'triple',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'bindings': [{'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'}]},
  'expected': {'valid': False, 'duplicate_keys': ['x']},
  'oracle': 'triple'},
 {'id': 'unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'bindings': [{'key': 'é', 'action': 'a'}, {'key': 'é', 'action': 'a'}]},
  'expected': {'valid': True, 'duplicate_keys': []},
  'oracle': 'unicode'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'},
                         {'key': 'x', 'action': 'a'}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-key',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': '', 'action': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'long-key',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                          'action': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-action',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'x', 'action': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'long-action',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'x',
                          'action': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}]},
  'oracle': 'sozlesme'},
 {'id': 'key-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 1, 'action': 'a'}]},
  'oracle': 'sozlesme'},
 {'id': 'action-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'x', 'action': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-record',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'extra-record',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'x', 'action': 'a', 'extra': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [None]},
  'oracle': 'sozlesme'},
 {'id': 'missing-bindings', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'bindings': [{'key': 'z', 'action': 'one'},
                         {'key': 'a', 'action': 'two'},
                         {'key': 'z', 'action': 'three'},
                         {'key': 'a', 'action': 'two'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
