"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'svg-transform'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Scale integer coordinates, then translate.'

GOVDE = ('# svg-transform 0.1.0\n'
 'SP03 atomic function. {"x":integer,"y":integer,"scale":integer,"dx":integer,"dy":integer} coords and '
 'offsets -10000..10000 scale -100..100, return {"x":integer,"y":integer} x*scale+dx,y*scale+dy.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['x', 'y', 'scale', 'dx', 'dy'],
 'additionalProperties': False,
 'properties': {'x': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'y': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'scale': {'type': 'integer', 'minimum': -100, 'maximum': 100},
                'dx': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'dy': {'type': 'integer', 'minimum': -10000, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['x', 'y'],
 'additionalProperties': False,
 'properties': {'x': {'type': 'integer', 'minimum': -1010000, 'maximum': 1010000},
                'y': {'type': 'integer', 'minimum': -1010000, 'maximum': 1010000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'x-low'

OGRETI = 'Scale components first and add offset; negative/zero scaling permitted.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Scale components first and add offset; negative/zero '
 'scaling permitted. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Scale components first and add offset; negative/zero '
 'scaling permitted. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"x":7,"y":-10}\n'
 '\n'
 '## maximum\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":1010000,"y":-1010000}\n'
 '\n'
 '## negative-scale\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":1010000,"y":-1010000}\n'
 '\n'
 '## zero-scale\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":-100,"y":40}\n'
 '\n'
 '## identity\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":2,"y":3}\n'
 '\n'
 '## x-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## scale-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## scale-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dx-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dy-low\n'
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
 '## missing-x\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-y\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-scale\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-dx\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-dy\n'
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
  'input': {'x': 2, 'y': -3, 'scale': 4, 'dx': -1, 'dy': 2},
  'expected': {'x': 7, 'y': -10},
  'oracle': 'ordinary'},
 {'id': 'maximum',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x': 10000, 'y': -10000, 'scale': 100, 'dx': 10000, 'dy': -10000},
  'expected': {'x': 1010000, 'y': -1010000},
  'oracle': 'maximum'},
 {'id': 'negative-scale',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x': -10000, 'y': 10000, 'scale': -100, 'dx': 10000, 'dy': -10000},
  'expected': {'x': 1010000, 'y': -1010000},
  'oracle': 'negative-scale'},
 {'id': 'zero-scale',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x': 500, 'y': 100, 'scale': 0, 'dx': -100, 'dy': 40},
  'expected': {'x': -100, 'y': 40},
  'oracle': 'zero-scale'},
 {'id': 'identity',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x': 2, 'y': 3, 'scale': 1, 'dx': 0, 'dy': 0},
  'expected': {'x': 2, 'y': 3},
  'oracle': 'identity'},
 {'id': 'x-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': -10001, 'y': 0, 'scale': 1, 'dx': 0, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'y-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 10001, 'scale': 1, 'dx': 0, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'scale-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'scale': -101, 'dx': 0, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'scale-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'scale': 101, 'dx': 0, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'dx-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'scale': 0, 'dx': 10001, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'dy-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'scale': 0, 'dx': 0, 'dy': -10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'scale': True, 'dx': 0, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-x',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'y': -3, 'scale': 4, 'dx': -1, 'dy': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-y',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 2, 'scale': 4, 'dx': -1, 'dy': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-scale',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 2, 'y': -3, 'dx': -1, 'dy': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-dx',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 2, 'y': -3, 'scale': 4, 'dy': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-dy',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 2, 'y': -3, 'scale': 4, 'dx': -1},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 2, 'y': -3, 'scale': 4, 'dx': -1, 'dy': 2, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
