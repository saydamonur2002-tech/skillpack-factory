"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'fluid-reynolds-number'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute Reynolds number rounded to three decimal places.'

GOVDE = ('# fluid-reynolds-number 0.1.0\n'
 'SP03 atomic function. {"density":number,"velocity":number,"length":number,"viscosity":number} finite '
 'density,length,viscosity in [0.001,10000], velocity [0,10000]. Return {"reynolds":string} '
 'density*velocity*length/viscosity, decimal exact using Decimal(str(input)), round half-even to 3 decimals '
 'fixed. Nonnegative, no bool.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['density', 'velocity', 'length', 'viscosity'],
 'additionalProperties': False,
 'properties': {'density': {'type': 'number', 'minimum': 0.001, 'maximum': 10000},
                'velocity': {'type': 'number', 'minimum': 0, 'maximum': 10000},
                'length': {'type': 'number', 'minimum': 0.001, 'maximum': 10000},
                'viscosity': {'type': 'number', 'minimum': 0.001, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['reynolds'],
 'additionalProperties': False,
 'properties': {'reynolds': {'type': 'string', 'pattern': '^[0-9]+\\.[0-9]{3}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'density-low'

OGRETI = 'rho*v*L/mu; exact decimal fraction, three digits half-even.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. rho*v*L/mu; exact decimal fraction, three digits '
 'half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. rho*v*L/mu; exact decimal fraction, three digits '
 'half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 '1000×2×0.1 / 0.001=200000.\n'
 '\n'
 'Beklenen: {"reynolds":"200000.000"}\n'
 '\n'
 '## fraction\n'
 '\n'
 '1/3 üç basamak.\n'
 '\n'
 'Beklenen: {"reynolds":"0.333"}\n'
 '\n'
 '## lower\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reynolds":"0.000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reynolds":"1000000000000000.000"}\n'
 '\n'
 '## half-even-down\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reynolds":"1.234"}\n'
 '\n'
 '## half-even-up\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reynolds":"1.236"}\n'
 '\n'
 '## tiny\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reynolds":"0.000"}\n'
 '\n'
 '## density-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## density-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## velocity-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## velocity-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## viscosity-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## viscosity-high\n'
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
 '## string\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-density\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-velocity\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-length\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-viscosity\n'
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
  'input': {'density': 1000, 'velocity': 2, 'length': 0.1, 'viscosity': 0.001},
  'expected': {'reynolds': '200000.000'},
  'oracle': 'ordinary'},
 {'id': 'fraction',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'density': 1, 'velocity': 1, 'length': 1, 'viscosity': 3},
  'expected': {'reynolds': '0.333'},
  'oracle': 'fraction'},
 {'id': 'lower',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'density': 0.001, 'velocity': 0, 'length': 0.001, 'viscosity': 10000},
  'expected': {'reynolds': '0.000'},
  'oracle': 'lower'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'density': 10000, 'velocity': 10000, 'length': 10000, 'viscosity': 0.001},
  'expected': {'reynolds': '1000000000000000.000'},
  'oracle': 'max'},
 {'id': 'half-even-down',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'density': 1, 'velocity': 1.2345, 'length': 1, 'viscosity': 1},
  'expected': {'reynolds': '1.234'},
  'oracle': 'half-even-down'},
 {'id': 'half-even-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'density': 1, 'velocity': 1.2355, 'length': 1, 'viscosity': 1},
  'expected': {'reynolds': '1.236'},
  'oracle': 'half-even-up'},
 {'id': 'tiny',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'density': 0.001, 'velocity': 0.001, 'length': 0.001, 'viscosity': 10000},
  'expected': {'reynolds': '0.000'},
  'oracle': 'tiny'},
 {'id': 'density-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 0.0009, 'velocity': 1, 'length': 1, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'density-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 10001, 'velocity': 1, 'length': 1, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'velocity-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': -0.001, 'length': 1, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'velocity-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': 10001, 'length': 1, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'length-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': 1, 'length': 0.0009, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'length-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': 1, 'length': 10001, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'viscosity-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': 1, 'length': 1, 'viscosity': 0.0009},
  'oracle': 'sozlesme'},
 {'id': 'viscosity-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': 1, 'length': 1, 'viscosity': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': True, 'velocity': 1, 'length': 1, 'viscosity': 1},
  'oracle': 'sozlesme'},
 {'id': 'string',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1, 'velocity': 1, 'length': 1, 'viscosity': '1'},
  'oracle': 'sozlesme'},
 {'id': 'missing-density',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'velocity': 2, 'length': 0.1, 'viscosity': 0.001},
  'oracle': 'sozlesme'},
 {'id': 'missing-velocity',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1000, 'length': 0.1, 'viscosity': 0.001},
  'oracle': 'sozlesme'},
 {'id': 'missing-length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1000, 'velocity': 2, 'viscosity': 0.001},
  'oracle': 'sozlesme'},
 {'id': 'missing-viscosity',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1000, 'velocity': 2, 'length': 0.1},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'density': 1000, 'velocity': 2, 'length': 0.1, 'viscosity': 0.001, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
