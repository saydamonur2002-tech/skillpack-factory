"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'symbolic-integrate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Symbolic integrate.'

GOVDE = ('# symbolic-integrate 0.1.0\n'
 'SP03 atomic function. {"coefficients":[integer,...],"constant":integer} ascending polynomial length1..20 '
 'coeff and constant -100000..100000. Return {"coefficients":[string,...]} exact reduced rational integral '
 'coefficients ascending incl constant; canonical n or n/d d>0.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['coefficients', 'constant'],
 'additionalProperties': False,
 'properties': {'coefficients': {'type': 'array',
                                 'items': {'type': 'integer', 'minimum': -100000, 'maximum': 100000},
                                 'minItems': 1,
                                 'maxItems': 20,
                                 'uniqueItems': False},
                'constant': {'type': 'integer', 'minimum': -100000, 'maximum': 100000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['coefficients'],
 'additionalProperties': False,
 'properties': {'coefficients': {'type': 'array',
                                 'items': {'type': 'string', 'pattern': '^-?[0-9]+(?:/[1-9][0-9]*)?$'},
                                 'minItems': 2,
                                 'maxItems': 21,
                                 'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Known rational coefficients c_i/(i+1), canonical reduced fraction using independent Fraction type.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Known rational coefficients c_i/(i+1), canonical reduced '
 'fraction using independent Fraction type. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Known rational coefficients c_i/(i+1), canonical reduced '
 'fraction using independent Fraction type. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"coefficients":["5","2","3/2","-4/3"]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":["-100000","-100000"]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"coefficients":["100000","100000","50000","100000/3","25000","20000","50000/3","100000/7","12500","100000/9","10000","100000/11","25000/3","100000/13","50000/7","20000/3","6250","100000/17","50000/9","100000/19","5000"]}\n'
 '\n'
 '## zero-and-reduction\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":["0","0","3","3","0"]}\n'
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
 '## coeff-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## constant-low\n'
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
 '## missing-constant\n'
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
  'input': {'coefficients': [2, 3, -4], 'constant': 5},
  'expected': {'coefficients': ['5', '2', '3/2', '-4/3']},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'coefficients': [-100000], 'constant': -100000},
  'expected': {'coefficients': ['-100000', '-100000']},
  'oracle': 'min'},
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
                             100000],
            'constant': 100000},
  'expected': {'coefficients': ['100000',
                                '100000',
                                '50000',
                                '100000/3',
                                '25000',
                                '20000',
                                '50000/3',
                                '100000/7',
                                '12500',
                                '100000/9',
                                '10000',
                                '100000/11',
                                '25000/3',
                                '100000/13',
                                '50000/7',
                                '20000/3',
                                '6250',
                                '100000/17',
                                '50000/9',
                                '100000/19',
                                '5000']},
  'oracle': 'max'},
 {'id': 'zero-and-reduction',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'coefficients': [0, 6, 9, 0], 'constant': 0},
  'expected': {'coefficients': ['0', '0', '3', '3', '0']},
  'oracle': 'zero-and-reduction'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [], 'constant': 0},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'constant': 0},
  'oracle': 'sozlesme'},
 {'id': 'coeff-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [100001], 'constant': 0},
  'oracle': 'sozlesme'},
 {'id': 'constant-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [0], 'constant': -100001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [True], 'constant': 0},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [1], 'constant': 0.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-coefficients',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'constant': 5},
  'oracle': 'sozlesme'},
 {'id': 'missing-constant',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [2, 3, -4]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'coefficients': [2, 3, -4], 'constant': 5, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
