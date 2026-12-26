"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'measurement-record-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Check inclusive numeric range membership.'

GOVDE = ('# measurement-record-validate 0.1.0\n'
 'SP03 atomic function. {"value":number,"min":number,"max":number} finite -1000000000..1000000000; min<=max. '
 'Return {"within":boolean} inclusive range. No bool.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['value', 'min', 'max'],
 'additionalProperties': False,
 'properties': {'value': {'type': 'number', 'minimum': -1000000000, 'maximum': 1000000000},
                'min': {'type': 'number', 'minimum': -1000000000, 'maximum': 1000000000},
                'max': {'type': 'number', 'minimum': -1000000000, 'maximum': 1000000000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['within'],
 'additionalProperties': False,
 'properties': {'within': {'type': 'boolean'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'inside'

ORNEK_GECERSIZ = 'reversed'

OGRETI = 'min≤value≤max, iki sınır dahil.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. min≤value≤max, iki sınır dahil. Beklenen vektörler '
 'üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. min≤value≤max, iki sınır dahil. Beklenen vektörler '
 'üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## inside\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"within":true}\n'
 '\n'
 '## outside\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"within":false}\n'
 '\n'
 '## lower\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"within":true}\n'
 '\n'
 '## upper\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"within":true}\n'
 '\n'
 '## equal\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"within":true}\n'
 '\n'
 '## below-fraction\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"within":false}\n'
 '\n'
 '## above-fraction\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"within":false}\n'
 '\n'
 '## reversed\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-below\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-above\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## min-below\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## max-above\n'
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
 '## missing-value\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-min\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-max\n'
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

VEKTORLER = [{'id': 'inside',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'value': 1.25, 'min': -2, 'max': 2},
  'expected': {'within': True},
  'oracle': 'inside'},
 {'id': 'outside',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'value': -3, 'min': -2, 'max': 2},
  'expected': {'within': False},
  'oracle': 'outside'},
 {'id': 'lower',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'value': -1000000000, 'min': -1000000000, 'max': 1000000000},
  'expected': {'within': True},
  'oracle': 'lower'},
 {'id': 'upper',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'value': 1000000000, 'min': -1000000000, 'max': 1000000000},
  'expected': {'within': True},
  'oracle': 'upper'},
 {'id': 'equal',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'value': 0.5, 'min': 0.5, 'max': 0.5},
  'expected': {'within': True},
  'oracle': 'equal'},
 {'id': 'below-fraction',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'value': 0.49, 'min': 0.5, 'max': 1},
  'expected': {'within': False},
  'oracle': 'below-fraction'},
 {'id': 'above-fraction',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'value': 1.01, 'min': 0.5, 'max': 1},
  'expected': {'within': False},
  'oracle': 'above-fraction'},
 {'id': 'reversed',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 0, 'min': 2, 'max': 1},
  'oracle': 'sozlesme'},
 {'id': 'value-below',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': -1000000001, 'min': -1000000000, 'max': 1000000000},
  'oracle': 'sozlesme'},
 {'id': 'value-above',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1000000001, 'min': -1000000000, 'max': 1000000000},
  'oracle': 'sozlesme'},
 {'id': 'min-below',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 0, 'min': -1000000001, 'max': 1000000000},
  'oracle': 'sozlesme'},
 {'id': 'max-above',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 0, 'min': -1000000000, 'max': 1000000001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': True, 'min': 0, 'max': 1},
  'oracle': 'sozlesme'},
 {'id': 'string',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': '0', 'min': 0, 'max': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-value',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'min': -2, 'max': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-min',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1.25, 'max': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-max',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1.25, 'min': -2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1.25, 'min': -2, 'max': 2, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
