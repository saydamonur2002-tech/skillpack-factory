"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'map-tile-coordinate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Encode zoom and tile coordinates as a quadkey.'

GOVDE = ('# map-tile-coordinate 0.1.0\n'
 'SP03 atomic function. {"zoom":integer,"x":integer,"y":integer} zoom 0..22, x,y >=0 <2^zoom. Return '
 '{"quadkey":string} for bits from zoom-1 down to 0 append xbit+2*ybit as digit; zoom=0 empty. No bool.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['zoom', 'x', 'y'],
 'additionalProperties': False,
 'properties': {'zoom': {'type': 'integer', 'minimum': 0, 'maximum': 22},
                'x': {'type': 'integer', 'minimum': 0, 'maximum': 4194303},
                'y': {'type': 'integer', 'minimum': 0, 'maximum': 4194303}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['quadkey'],
 'additionalProperties': False,
 'properties': {'quadkey': {'type': 'string', 'maxLength': 22, 'pattern': '^[0-3]*$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'zoom-low'

OGRETI = 'Bit ikilileri yüksek bitten başlar; x=1, y=2 katkısı.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Bit ikilileri yüksek bitten başlar; x=1, y=2 katkısı. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Bit ikilileri yüksek bitten başlar; x=1, y=2 katkısı. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'x=101, y=011; bit çiftleri 10,01,11 → 1,2,3.\n'
 '\n'
 'Beklenen: {"quadkey":"123"}\n'
 '\n'
 '## zoom-zero\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quadkey":""}\n'
 '\n'
 '## zoom-max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quadkey":"3333333333333333333333"}\n'
 '\n'
 '## coordinate-zero\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quadkey":"0000000000000000000000"}\n'
 '\n'
 '## x-only\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quadkey":"11"}\n'
 '\n'
 '## y-only\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quadkey":"22"}\n'
 '\n'
 '## zoom-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## zoom-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x-high\n'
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
 '## zero-x\n'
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
 '## fraction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-zoom\n'
 '\n'
 'Zorunlu alan eksik.\n'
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
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'ordinary',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'zoom': 3, 'x': 5, 'y': 3},
  'expected': {'quadkey': '123'},
  'oracle': 'ordinary'},
 {'id': 'zoom-zero',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'zoom': 0, 'x': 0, 'y': 0},
  'expected': {'quadkey': ''},
  'oracle': 'zoom-zero'},
 {'id': 'zoom-max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'zoom': 22, 'x': 4194303, 'y': 4194303},
  'expected': {'quadkey': '3333333333333333333333'},
  'oracle': 'zoom-max'},
 {'id': 'coordinate-zero',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'zoom': 22, 'x': 0, 'y': 0},
  'expected': {'quadkey': '0000000000000000000000'},
  'oracle': 'coordinate-zero'},
 {'id': 'x-only',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'zoom': 2, 'x': 3, 'y': 0},
  'expected': {'quadkey': '11'},
  'oracle': 'x-only'},
 {'id': 'y-only',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'zoom': 2, 'x': 0, 'y': 3},
  'expected': {'quadkey': '22'},
  'oracle': 'y-only'},
 {'id': 'zoom-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': -1, 'x': 0, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'zoom-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 23, 'x': 0, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'x-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 1, 'x': -1, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'y-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 1, 'x': 0, 'y': -1},
  'oracle': 'sozlesme'},
 {'id': 'x-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 2, 'x': 4, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'y-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 2, 'x': 0, 'y': 4},
  'oracle': 'sozlesme'},
 {'id': 'zero-x',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 0, 'x': 1, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': True, 'x': 0, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 1, 'x': 0.5, 'y': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-zoom',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 5, 'y': 3},
  'oracle': 'sozlesme'},
 {'id': 'missing-x',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 3, 'y': 3},
  'oracle': 'sozlesme'},
 {'id': 'missing-y',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 3, 'x': 5},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'zoom': 3, 'x': 5, 'y': 3, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
