"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'polynomial-expand'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Multiply ascending-power polynomial coefficient lists.'

GOVDE = ('# polynomial-expand 0.1.0\n'
 'SP03 atomic function. {"left":[integer,...],"right":[integer,...]} 1..20 coefficients ascending powers, '
 'each -1000..1000. Return {"coefficients":[integer,...]} convolution including trailing zeros, length '
 'len(left)+len(right)-1.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['left', 'right'],
 'additionalProperties': False,
 'properties': {'left': {'type': 'array',
                         'items': {'type': 'integer', 'minimum': -1000, 'maximum': 1000},
                         'minItems': 1,
                         'maxItems': 20,
                         'uniqueItems': False},
                'right': {'type': 'array',
                          'items': {'type': 'integer', 'minimum': -1000, 'maximum': 1000},
                          'minItems': 1,
                          'maxItems': 20,
                          'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['coefficients'],
 'additionalProperties': False,
 'properties': {'coefficients': {'type': 'array',
                                 'items': {'type': 'integer', 'minimum': -20000000, 'maximum': 20000000},
                                 'minItems': 1,
                                 'maxItems': 39,
                                 'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'left-empty'

OGRETI = 'Her derece katkısı eşit toplam üsse sahip katsayı çarpımlarının toplamı.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Her derece katkısı eşit toplam üsse sahip katsayı '
 'çarpımlarının toplamı. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Her derece katkısı eşit toplam üsse sahip katsayı '
 'çarpımlarının toplamı. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"coefficients":[3,10,8]}\n'
 '\n'
 '## cross\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"coefficients":[-4,10,-10,12]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":[-1000000]}\n'
 '\n'
 '## max\n'
 '\n'
 'Üçgen terim adetleri 1..20..1, her çarpım 1000000.\n'
 '\n'
 'Beklenen: '
 '{"coefficients":[1000000,2000000,3000000,4000000,5000000,6000000,7000000,8000000,9000000,10000000,11000000,12000000,13000000,14000000,15000000,16000000,17000000,18000000,19000000,20000000,19000000,18000000,17000000,16000000,15000000,14000000,13000000,12000000,11000000,10000000,9000000,8000000,7000000,6000000,5000000,4000000,3000000,2000000,1000000]}\n'
 '\n'
 '## trailing-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":[2,0,0]}\n'
 '\n'
 '## cancellation\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"coefficients":[1,0,-1]}\n'
 '\n'
 '## left-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## right-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## left-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## right-long\n'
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
 '## missing-left\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-right\n'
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
  'input': {'left': [1, 2], 'right': [3, 4]},
  'expected': {'coefficients': [3, 10, 8]},
  'oracle': 'ordinary'},
 {'id': 'cross',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'left': [2, -1, 3], 'right': [-2, 4]},
  'expected': {'coefficients': [-4, 10, -10, 12]},
  'oracle': 'cross'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'left': [-1000], 'right': [1000]},
  'expected': {'coefficients': [-1000000]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'left': [1000,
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
            'right': [1000,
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
                      1000]},
  'expected': {'coefficients': [1000000,
                                2000000,
                                3000000,
                                4000000,
                                5000000,
                                6000000,
                                7000000,
                                8000000,
                                9000000,
                                10000000,
                                11000000,
                                12000000,
                                13000000,
                                14000000,
                                15000000,
                                16000000,
                                17000000,
                                18000000,
                                19000000,
                                20000000,
                                19000000,
                                18000000,
                                17000000,
                                16000000,
                                15000000,
                                14000000,
                                13000000,
                                12000000,
                                11000000,
                                10000000,
                                9000000,
                                8000000,
                                7000000,
                                6000000,
                                5000000,
                                4000000,
                                3000000,
                                2000000,
                                1000000]},
  'oracle': 'max'},
 {'id': 'trailing-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'left': [1, 0], 'right': [2, 0]},
  'expected': {'coefficients': [2, 0, 0]},
  'oracle': 'trailing-zero'},
 {'id': 'cancellation',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'left': [1, 1], 'right': [1, -1]},
  'expected': {'coefficients': [1, 0, -1]},
  'oracle': 'cancellation'},
 {'id': 'left-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [], 'right': [1]},
  'oracle': 'sozlesme'},
 {'id': 'right-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [1], 'right': []},
  'oracle': 'sozlesme'},
 {'id': 'left-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'right': [1]},
  'oracle': 'sozlesme'},
 {'id': 'right-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [1], 'right': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [-1001], 'right': [1]},
  'oracle': 'sozlesme'},
 {'id': 'high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [1], 'right': [1001]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [True], 'right': [1]},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [1], 'right': [1.5]},
  'oracle': 'sozlesme'},
 {'id': 'missing-left',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'right': [3, 4]},
  'oracle': 'sozlesme'},
 {'id': 'missing-right',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [1, 2]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'left': [1, 2], 'right': [3, 4], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
