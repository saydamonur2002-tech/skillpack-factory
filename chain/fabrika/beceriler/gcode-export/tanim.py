"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'gcode-export'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Gcode export.'

GOVDE = ('# gcode-export 0.1.0\n'
 'SP03 atomic function. {"points":[[integer,integer,integer],...],"feed":integer} 1..100, coords '
 '-100000..100000, feed 1..100000. Return {"gcode":string} exact "G21\\nG90\\n" then for each point "G1 Xx '
 'Yy Zz Ffeed\\n" canonical integers. No device control.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['points', 'feed'],
 'additionalProperties': False,
 'properties': {'points': {'type': 'array',
                           'items': {'type': 'array',
                                     'items': {'type': 'integer', 'minimum': -100000, 'maximum': 100000},
                                     'minItems': 3,
                                     'maxItems': 3,
                                     'uniqueItems': False},
                           'minItems': 1,
                           'maxItems': 100,
                           'uniqueItems': False},
                'feed': {'type': 'integer', 'minimum': 1, 'maximum': 100000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['gcode'],
 'additionalProperties': False,
 'properties': {'gcode': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Fixed header and one G1 line per point; canonical integers.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Fixed header and one G1 line per point; canonical '
 'integers. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Fixed header and one G1 line per point; canonical '
 'integers. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"gcode":"G21\\nG90\\nG1 X1 Y2 Z3 F15\\nG1 X-4 Y0 Z9 F15\\n"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"gcode":"G21\\nG90\\nG1 X-100000 Y0 Z100000 F1\\n"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"gcode":"G21\\nG90\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 '
 'Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 '
 'Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 '
 'X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 '
 'F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 '
 'Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 '
 'Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 '
 'X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 '
 'F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 '
 'Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 '
 'Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 '
 'X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 '
 'F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 '
 'Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 '
 'Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 '
 'X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 '
 'F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 '
 'Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 '
 'Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 '
 'X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 '
 'F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 Z0 F100000\\nG1 X0 Y0 '
 'Z0 F100000\\nG1 X0 Y0 Z0 F100000\\n"}\n'
 '\n'
 '## canonical\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"gcode":"G21\\nG90\\nG1 X1 Y0 Z2 F1\\n"}\n'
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
 '## coord\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## feed-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## feed-high\n'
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
 '## missing-points\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-feed\n'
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
  'input': {'points': [[1, 2, 3], [-4, 0, 9]], 'feed': 15},
  'expected': {'gcode': 'G21\nG90\nG1 X1 Y2 Z3 F15\nG1 X-4 Y0 Z9 F15\n'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'points': [[-100000, 0, 100000]], 'feed': 1},
  'expected': {'gcode': 'G21\nG90\nG1 X-100000 Y0 Z100000 F1\n'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'points': [[0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0]],
            'feed': 100000},
  'expected': {'gcode': 'G21\n'
                        'G90\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'
                        'G1 X0 Y0 Z0 F100000\n'},
  'oracle': 'max'},
 {'id': 'canonical',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'points': [[1.0, -0.0, 2.0]], 'feed': 1.0},
  'expected': {'gcode': 'G21\nG90\nG1 X1 Y0 Z2 F1\n'},
  'oracle': 'canonical'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [], 'feed': 1},
  'oracle': 'sozlesme'},
 {'id': 'many',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0]],
            'feed': 1},
  'oracle': 'sozlesme'},
 {'id': 'coord',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0, 100001]], 'feed': 1},
  'oracle': 'sozlesme'},
 {'id': 'feed-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0, 0]], 'feed': 0},
  'oracle': 'sozlesme'},
 {'id': 'feed-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0, 0]], 'feed': 100001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[False, 0, 0]], 'feed': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-points',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'feed': 15},
  'oracle': 'sozlesme'},
 {'id': 'missing-feed',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[1, 2, 3], [-4, 0, 9]]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[1, 2, 3], [-4, 0, 9]], 'feed': 15, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
