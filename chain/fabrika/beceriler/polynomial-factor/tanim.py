"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'polynomial-factor'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Polynomial factor.'

GOVDE = ('# polynomial-factor 0.1.0\n'
 'SP03 atomic function. {"coefficients":[integer,...],"root":integer} 2..20 ascending coefficients '
 '-1000..1000 highest coeff nonzero, root -100..100. Synthetic division by x-root, return '
 '{"quotient":[integer,...],"remainder":integer} ascending, reject if abs intermediate quotient/remainder '
 '>9007199254740991. Valid even if remainder nonzero.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['coefficients', 'root'],
 'additionalProperties': False,
 'properties': {'coefficients': {'type': 'array',
                                 'items': {'type': 'integer', 'minimum': -1000, 'maximum': 1000},
                                 'minItems': 2,
                                 'maxItems': 20,
                                 'uniqueItems': False},
                'root': {'type': 'integer', 'minimum': -100, 'maximum': 100}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['quotient', 'remainder'],
 'additionalProperties': False,
 'properties': {'quotient': {'type': 'array',
                             'items': {'type': 'integer',
                                       'minimum': -9007199254740991,
                                       'maximum': 9007199254740991},
                             'minItems': 1,
                             'maxItems': 19,
                             'uniqueItems': False},
                'remainder': {'type': 'integer', 'minimum': -9007199254740991, 'maximum': 9007199254740991}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'factor'

ORNEK_GECERSIZ = 'short'

OGRETI = 'Synthetic division verified by multiplying ascending quotient by x-root and adding remainder.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic division verified by multiplying ascending '
 'quotient by x-root and adding remainder. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic division verified by multiplying ascending '
 'quotient by x-root and adding remainder. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## factor\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"quotient":[3,1],"remainder":0}\n'
 '\n'
 '## nonfactor\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"quotient":[8,3],"remainder":17}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quotient":[-1000],"remainder":101000}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quotient":[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],"remainder":1}\n'
 '\n'
 '## negative-root\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"quotient":[0,1],"remainder":2}\n'
 '\n'
 '## short\n'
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
 '## leading-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## root-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## coeff-high\n'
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
 '## bool\n'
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
 '## missing-root\n'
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

VEKTORLER = [{'id': 'factor',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'coefficients': [-6, 1, 1], 'root': 2},
  'expected': {'quotient': [3, 1], 'remainder': 0},
  'oracle': 'factor'},
 {'id': 'nonfactor',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'coefficients': [1, 2, 3], 'root': 2},
  'expected': {'quotient': [8, 3], 'remainder': 17},
  'oracle': 'nonfactor'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'coefficients': [1000, -1000], 'root': -100},
  'expected': {'quotient': [-1000], 'remainder': 101000},
  'oracle': 'min'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'coefficients': [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'root': 0},
  'expected': {'quotient': [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'remainder': 1},
  'oracle': 'max-count'},
 {'id': 'negative-root',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'coefficients': [2, 1, 1], 'root': -1},
  'expected': {'quotient': [0, 1], 'remainder': 2},
  'oracle': 'negative-root'},
 {'id': 'short',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1], 'root': 0},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 'root': 0},
  'oracle': 'sozlesme'},
 {'id': 'leading-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1, 0], 'root': 0},
  'oracle': 'sozlesme'},
 {'id': 'root-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1, 1], 'root': -101},
  'oracle': 'sozlesme'},
 {'id': 'coeff-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1001, 1], 'root': 0},
  'oracle': 'sozlesme'},
 {'id': 'overflow',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000,
                             1000],
            'root': 100},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1, True], 'root': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-coefficients',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'root': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-root',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [-6, 1, 1]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [-6, 1, 1], 'root': 2, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
