"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'svg-path-build'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Build ordered path command string.'

GOVDE = ('# svg-path-build 0.1.0\n'
 'SP03 atomic function. {"points":[[integer,integer],...],"closed":boolean} 1..100, chars coords '
 '-10000..10000. Return {"d":string} "M x y" first, each remaining " L x y", append " Z" if closed. Exact '
 'spacing.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['points', 'closed'],
 'additionalProperties': False,
 'properties': {'points': {'type': 'array',
                           'items': {'type': 'array',
                                     'items': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                                     'minItems': 2,
                                     'maxItems': 2,
                                     'uniqueItems': False},
                           'minItems': 1,
                           'maxItems': 100,
                           'uniqueItems': False},
                'closed': {'type': 'boolean'}}}

SONUC_SEMASI = {'type': 'object', 'required': ['d'], 'additionalProperties': False, 'properties': {'d': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'open'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Initial M command, L for subsequent points, optional Z; exact spacing.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Initial M command, L for subsequent points, optional Z; '
 'exact spacing. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Initial M command, L for subsequent points, optional Z; '
 'exact spacing. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## open\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"d":"M 1 2 L 3 -4 L 0 0"}\n'
 '\n'
 '## closed\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"d":"M 1 2 L 3 -4 L 0 0 Z"}\n'
 '\n'
 '## one\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"d":"M 0 0"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"d":"M -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 '
 'L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
 '-10000 10000 L -10000 10000 L -10000 10000 Z"}\n'
 '\n'
 '## one-closed\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"d":"M 0 0 Z"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## many\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## short-point\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bool-coordinate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## closed-integer\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-points\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-closed\n'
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

VEKTORLER = [{'id': 'open',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'points': [[1, 2], [3, -4], [0, 0]], 'closed': False},
  'expected': {'d': 'M 1 2 L 3 -4 L 0 0'},
  'oracle': 'open'},
 {'id': 'closed',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'points': [[1, 2], [3, -4], [0, 0]], 'closed': True},
  'expected': {'d': 'M 1 2 L 3 -4 L 0 0 Z'},
  'oracle': 'closed'},
 {'id': 'one',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'points': [[0, 0]], 'closed': False},
  'expected': {'d': 'M 0 0'},
  'oracle': 'one'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'points': [[-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000],
                       [-10000, 10000]],
            'closed': True},
  'expected': {'d': 'M -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 '
                    '10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
                    '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 '
                    'L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 '
                    '10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
                    '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 '
                    'L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 '
                    '10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
                    '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 '
                    'L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 '
                    '10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
                    '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 '
                    'L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 '
                    '10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
                    '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 '
                    'L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 '
                    '10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 L '
                    '-10000 10000 L -10000 10000 L -10000 10000 L -10000 10000 Z'},
  'oracle': 'max'},
 {'id': 'one-closed',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'points': [[0.0, -0.0]], 'closed': True},
  'expected': {'d': 'M 0 0 Z'},
  'oracle': 'one-closed'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [], 'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'many',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0]],
            'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'short-point',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0]], 'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[-10001, 0]], 'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 10001]], 'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'bool-coordinate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[True, 0]], 'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'closed-integer',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0]], 'closed': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-points',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'closed': False},
  'oracle': 'sozlesme'},
 {'id': 'missing-closed',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[1, 2], [3, -4], [0, 0]]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[1, 2], [3, -4], [0, 0]], 'closed': False, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
