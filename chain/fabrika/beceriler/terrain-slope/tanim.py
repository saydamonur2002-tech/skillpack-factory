"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'terrain-slope'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Terrain slope.'

GOVDE = ('# terrain-slope 0.1.0\n'
 'SP03 atomic function. {"rise":number,"run":number} finite rise [-10000,10000], run [0.001,10000]. Return '
 '{"slope_percent":string} rise/run*100 fixed 3 decimals half-even exact decimal, normalize negative zero.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['rise', 'run'],
 'additionalProperties': False,
 'properties': {'rise': {'type': 'number', 'minimum': -10000, 'maximum': 10000},
                'run': {'type': 'number', 'minimum': 0.001, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['slope_percent'],
 'additionalProperties': False,
 'properties': {'slope_percent': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'rise-low'

OGRETI = 'Exact decimal slope ratio times 100, round-half-even to three places.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact decimal slope ratio times 100, round-half-even to '
 'three places. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact decimal slope ratio times 100, round-half-even to '
 'three places. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"slope_percent":"25.000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slope_percent":"1000000000.000"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slope_percent":"-1000000000.000"}\n'
 '\n'
 '## tie-even\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slope_percent":"0.000"}\n'
 '\n'
 '## tie-up\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slope_percent":"0.002"}\n'
 '\n'
 '## negative-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slope_percent":"0.000"}\n'
 '\n'
 '## rise-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rise-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## run-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## run-high\n'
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
 '## missing-rise\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-run\n'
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
  'input': {'rise': 1, 'run': 4},
  'expected': {'slope_percent': '25.000'},
  'oracle': 'ordinary'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'rise': 10000, 'run': 0.001},
  'expected': {'slope_percent': '1000000000.000'},
  'oracle': 'max'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'rise': -10000, 'run': 0.001},
  'expected': {'slope_percent': '-1000000000.000'},
  'oracle': 'min'},
 {'id': 'tie-even',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'rise': 5e-06, 'run': 1},
  'expected': {'slope_percent': '0.000'},
  'oracle': 'tie-even'},
 {'id': 'tie-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'rise': 1.5e-05, 'run': 1},
  'expected': {'slope_percent': '0.002'},
  'oracle': 'tie-up'},
 {'id': 'negative-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'rise': -5e-06, 'run': 1},
  'expected': {'slope_percent': '0.000'},
  'oracle': 'negative-zero'},
 {'id': 'rise-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'rise': -10001, 'run': 1},
  'oracle': 'sozlesme'},
 {'id': 'rise-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'rise': 10001, 'run': 1},
  'oracle': 'sozlesme'},
 {'id': 'run-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'rise': 0, 'run': 0},
  'oracle': 'sozlesme'},
 {'id': 'run-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'rise': 0, 'run': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'rise': True, 'run': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-rise', 'case': 'invalid', 'covers': ['limits'], 'input': {'run': 4}, 'oracle': 'sozlesme'},
 {'id': 'missing-run', 'case': 'invalid', 'covers': ['limits'], 'input': {'rise': 1}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'rise': 1, 'run': 4, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
