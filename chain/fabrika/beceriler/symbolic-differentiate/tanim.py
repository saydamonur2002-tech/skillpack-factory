"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'symbolic-differentiate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Symbolic differentiate.'

GOVDE = ('# symbolic-differentiate 0.1.0\n'
 'SP03 atomic function. {"coefficients":[integer,...]} ascending powers length1..20 coeff -100000..100000. '
 'Return {"coefficients":[integer,...]} exact derivative i*c_i; constant -> [0].\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['coefficients'],
 'additionalProperties': False,
 'properties': {'coefficients': {'type': 'array',
                                 'items': {'type': 'integer', 'minimum': -100000, 'maximum': 100000},
                                 'minItems': 1,
                                 'maxItems': 20,
                                 'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['coefficients'],
 'additionalProperties': False,
 'properties': {'coefficients': {'type': 'array',
                                 'items': {'type': 'integer', 'minimum': -1900000, 'maximum': 1900000},
                                 'minItems': 1,
                                 'maxItems': 19,
                                 'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Each coefficient of power i contributes i*c_i to derivative power i-1.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Each coefficient of power i contributes i*c_i to '
 'derivative power i-1. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Each coefficient of power i contributes i*c_i to '
 'derivative power i-1. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"coefficients":[-2,6,12]}\n'
 '\n'
 '## constant\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":[0]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"coefficients":[100000,200000,300000,400000,500000,600000,700000,800000,900000,1000000,1100000,1200000,1300000,1400000,1500000,1600000,1700000,1800000,1900000]}\n'
 '\n'
 '## trailing-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":[2,0,0]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long\n'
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
 '## low\n'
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
 '## missing-coefficients\n'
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
  'input': {'coefficients': [5, -2, 3, 4]},
  'expected': {'coefficients': [-2, 6, 12]},
  'oracle': 'ordinary'},
 {'id': 'constant',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'coefficients': [100000]},
  'expected': {'coefficients': [0]},
  'oracle': 'constant'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'coefficients': [100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000,
                             100000]},
  'expected': {'coefficients': [100000,
                                200000,
                                300000,
                                400000,
                                500000,
                                600000,
                                700000,
                                800000,
                                900000,
                                1000000,
                                1100000,
                                1200000,
                                1300000,
                                1400000,
                                1500000,
                                1600000,
                                1700000,
                                1800000,
                                1900000]},
  'oracle': 'max'},
 {'id': 'trailing-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'coefficients': [0, 2, 0, 0]},
  'expected': {'coefficients': [2, 0, 0]},
  'oracle': 'trailing-zero'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': []},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [100001]},
  'oracle': 'sozlesme'},
 {'id': 'low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [-100001]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [True]},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1.5]},
  'oracle': 'sozlesme'},
 {'id': 'missing-coefficients', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [5, -2, 3, 4], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
