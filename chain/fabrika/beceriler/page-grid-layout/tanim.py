"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'page-grid-layout'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Page grid layout.'

GOVDE = ('# page-grid-layout 0.1.0\n'
 'SP03 atomic function. {"width":integer,"height":integer,"columns":integer,"rows":integer,"gap":integer} '
 'dimensions1..10000 cols/rows1..20 gap0..1000, usable width/height>=cols/rows. Floor division equally '
 'sized, remainder unused right/bottom. Return '
 '{"cells":[{"x":integer,"y":integer,"width":integer,"height":integer},...]} row-major.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['width', 'height', 'columns', 'rows', 'gap'],
 'additionalProperties': False,
 'properties': {'width': {'type': 'integer', 'minimum': 1, 'maximum': 10000},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 10000},
                'columns': {'type': 'integer', 'minimum': 1, 'maximum': 20},
                'rows': {'type': 'integer', 'minimum': 1, 'maximum': 20},
                'gap': {'type': 'integer', 'minimum': 0, 'maximum': 1000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['cells'],
 'additionalProperties': False,
 'properties': {'cells': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['x', 'y', 'width', 'height'],
                                    'additionalProperties': False,
                                    'properties': {'x': {'type': 'integer', 'minimum': 0, 'maximum': 10000},
                                                   'y': {'type': 'integer', 'minimum': 0, 'maximum': 10000},
                                                   'width': {'type': 'integer',
                                                             'minimum': 1,
                                                             'maximum': 10000},
                                                   'height': {'type': 'integer',
                                                              'minimum': 1,
                                                              'maximum': 10000}}},
                          'minItems': 1,
                          'maxItems': 400,
                          'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'usable-width'

OGRETI = 'Subtract inter-cell gaps, floor dimensions; leftover space unused.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Subtract inter-cell gaps, floor dimensions; leftover '
 'space unused. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Subtract inter-cell gaps, floor dimensions; leftover '
 'space unused. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"cells":[{"x":0,"y":0,"width":5,"height":3},{"x":6,"y":0,"width":5,"height":3},{"x":0,"y":4,"width":5,"height":3},{"x":6,"y":4,"width":5,"height":3}]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cells":[{"x":0,"y":0,"width":1,"height":1}]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"cells":[{"x":0,"y":0,"width":500,"height":500},{"x":500,"y":0,"width":500,"height":500},{"x":1000,"y":0,"width":500,"height":500},{"x":1500,"y":0,"width":500,"height":500},{"x":2000,"y":0,"width":500,"height":500},{"x":2500,"y":0,"width":500,"height":500},{"x":3000,"y":0,"width":500,"height":500},{"x":3500,"y":0,"width":500,"height":500},{"x":4000,"y":0,"width":500,"height":500},{"x":4500,"y":0,"width":500,"height":500},{"x":5000,"y":0,"width":500,"height":500},{"x":5500,"y":0,"width":500,"height":500},{"x":6000,"y":0,"width":500,"height":500},{"x":6500,"y":0,"width":500,"height":500},{"x":7000,"y":0,"width":500,"height":500},{"x":7500,"y":0,"width":500,"height":500},{"x":8000,"y":0,"width":500,"height":500},{"x":8500,"y":0,"width":500,"height":500},{"x":9000,"y":0,"width":500,"height":500},{"x":9500,"y":0,"width":500,"height":500},{"x":0,"y":500,"width":500,"height":500},{"x":500,"y":500,"width":500,"height":500},{"x":1000,"y":500,"width":500,"height":500},{"x":1500,"y":500,"width":500,"height":500},{"x":2000,"y":500,"width":500,"height":500},{"x":2500,"y":500,"width":500,"height":500},{"x":3000,"y":500,"width":500,"height":500},{"x":3500,"y":500,"width":500,"height":500},{"x":4000,"y":500,"width":500,"height":500},{"x":4500,"y":500,"width":500,"height":500},{"x":5000,"y":500,"width":500,"height":500},{"x":5500,"y":500,"width":500,"height":500},{"x":6000,"y":500,"width":500,"height":500},{"x":6500,"y":500,"width":500,"height":500},{"x":7000,"y":500,"width":500,"height":500},{"x":7500,"y":500,"width":500,"height":500},{"x":8000,"y":500,"width":500,"height":500},{"x":8500,"y":500,"width":500,"height":500},{"x":9000,"y":500,"width":500,"height":500},{"x":9500,"y":500,"width":500,"height":500},{"x":0,"y":1000,"width":500,"height":500},{"x":500,"y":1000,"width":500,"height":500},{"x":1000,"y":1000,"width":500,"height":500},{"x":1500,"y":1000,"width":500,"height":500},{"x":2000,"y":1000,"width":500,"height":500},{"x":2500,"y":1000,"width":500,"height":500},{"x":3000,"y":1000,"width":500,"height":500},{"x":3500,"y":1000,"width":500,"height":500},{"x":4000,"y":1000,"width":500,"height":500},{"x":4500,"y":1000,"width":500,"height":500},{"x":5000,"y":1000,"width":500,"height":500},{"x":5500,"y":1000,"width":500,"height":500},{"x":6000,"y":1000,"width":500,"height":500},{"x":6500,"y":1000,"width":500,"height":500},{"x":7000,"y":1000,"width":500,"height":500},{"x":7500,"y":1000,"width":500,"height":500},{"x":8000,"y":1000,"width":500,"height":500},{"x":8500,"y":1000,"width":500,"height":500},{"x":9000,"y":1000,"width":500,"height":500},{"x":9500,"y":1000,"width":500,"height":500},{"x":0,"y":1500,"width":500,"height":500},{"x":500,"y":1500,"width":500,"height":500},{"x":1000,"y":1500,"width":500,"height":500},{"x":1500,"y":1500,"width":500,"height":500},{"x":2000,"y":1500,"width":500,"height":500},{"x":2500,"y":1500,"width":500,"height":500},{"x":3000,"y":1500,"width":500,"height":500},{"x":3500,"y":1500,"width":500,"height":500},{"x":4000,"y":1500,"width":500,"height":500},{"x":4500,"y":1500,"width":500,"height":500},{"x":5000,"y":1500,"width":500,"height":500},{"x":5500,"y":1500,"width":500,"height":500},{"x":6000,"y":1500,"width":500,"height":500},{"x":6500,"y":1500,"width":500,"height":500},{"x":7000,"y":1500,"width":500,"height":500},{"x":7500,"y":1500,"width":500,"height":500},{"x":8000,"y":1500,"width":500,"height":500},{"x":8500,"y":1500,"width":500,"height":500},{"x":9000,"y":1500,"width":500,"height":500},{"x":9500,"y":1500,"width":500,"height":500},{"x":0,"y":2000,"width":500,"height":500},{"x":500,"y":2000,"width":500,"height":500},{"x":1000,"y":2000,"width":500,"height":500},{"x":1500,"y":2000,"width":500,"height":500},{"x":2000,"y":2000,"width":500,"height":500},{"x":2500,"y":2000,"width":500,"height":500},{"x":3000,"y":2000,"width":500,"height":500},{"x":3500,"y":2000,"width":500,"height":500},{"x":4000,"y":2000,"width":500,"height":500},{"x":4500,"y":2000,"width":500,"height":500},{"x":5000,"y":2000,"width":500,"height":500},{"x":5500,"y":2000,"width":500,"height":500},{"x":6000,"y":2000,"width":500,"height":500},{"x":6500,"y":2000,"width":500,"height":500},{"x":7000,"y":2000,"width":500,"height":500},{"x":7500,"y":2000,"width":500,"height":500},{"x":8000,"y":2000,"width":500,"height":500},{"x":8500,"y":2000,"width":500,"height":500},{"x":9000,"y":2000,"width":500,"height":500},{"x":9500,"y":2000,"width":500,"height":500},{"x":0,"y":2500,"width":500,"height":500},{"x":500,"y":2500,"width":500,"height":500},{"x":1000,"y":2500,"width":500,"height":500},{"x":1500,"y":2500,"width":500,"height":500},{"x":2000,"y":2500,"width":500,"height":500},{"x":2500,"y":2500,"width":500,"height":500},{"x":3000,"y":2500,"width":500,"height":500},{"x":3500,"y":2500,"width":500,"height":500},{"x":4000,"y":2500,"width":500,"height":500},{"x":4500,"y":2500,"width":500,"height":500},{"x":5000,"y":2500,"width":500,"height":500},{"x":5500,"y":2500,"width":500,"height":500},{"x":6000,"y":2500,"width":500,"height":500},{"x":6500,"y":2500,"width":500,"height":500},{"x":7000,"y":2500,"width":500,"height":500},{"x":7500,"y":2500,"width":500,"height":500},{"x":8000,"y":2500,"width":500,"height":500},{"x":8500,"y":2500,"width":500,"height":500},{"x":9000,"y":2500,"width":500,"height":500},{"x":9500,"y":2500,"width":500,"height":500},{"x":0,"y":3000,"width":500,"height":500},{"x":500,"y":3000,"width":500,"height":500},{"x":1000,"y":3000,"width":500,"height":500},{"x":1500,"y":3000,"width":500,"height":500},{"x":2000,"y":3000,"width":500,"height":500},{"x":2500,"y":3000,"width":500,"height":500},{"x":3000,"y":3000,"width":500,"height":500},{"x":3500,"y":3000,"width":500,"height":500},{"x":4000,"y":3000,"width":500,"height":500},{"x":4500,"y":3000,"width":500,"height":500},{"x":5000,"y":3000,"width":500,"height":500},{"x":5500,"y":3000,"width":500,"height":500},{"x":6000,"y":3000,"width":500,"height":500},{"x":6500,"y":3000,"width":500,"height":500},{"x":7000,"y":3000,"width":500,"height":500},{"x":7500,"y":3000,"width":500,"height":500},{"x":8000,"y":3000,"width":500,"height":500},{"x":8500,"y":3000,"width":500,"height":500},{"x":9000,"y":3000,"width":500,"height":500},{"x":9500,"y":3000,"width":500,"height":500},{"x":0,"y":3500,"width":500,"height":500},{"x":500,"y":3500,"width":500,"height":500},{"x":1000,"y":3500,"width":500,"height":500},{"x":1500,"y":3500,"width":500,"height":500},{"x":2000,"y":3500,"width":500,"height":500},{"x":2500,"y":3500,"width":500,"height":500},{"x":3000,"y":3500,"width":500,"height":500},{"x":3500,"y":3500,"width":500,"height":500},{"x":4000,"y":3500,"width":500,"height":500},{"x":4500,"y":3500,"width":500,"height":500},{"x":5000,"y":3500,"width":500,"height":500},{"x":5500,"y":3500,"width":500,"height":500},{"x":6000,"y":3500,"width":500,"height":500},{"x":6500,"y":3500,"width":500,"height":500},{"x":7000,"y":3500,"width":500,"height":500},{"x":7500,"y":3500,"width":500,"height":500},{"x":8000,"y":3500,"width":500,"height":500},{"x":8500,"y":3500,"width":500,"height":500},{"x":9000,"y":3500,"width":500,"height":500},{"x":9500,"y":3500,"width":500,"height":500},{"x":0,"y":4000,"width":500,"height":500},{"x":500,"y":4000,"width":500,"height":500},{"x":1000,"y":4000,"width":500,"height":500},{"x":1500,"y":4000,"width":500,"height":500},{"x":2000,"y":4000,"width":500,"height":500},{"x":2500,"y":4000,"width":500,"height":500},{"x":3000,"y":4000,"width":500,"height":500},{"x":3500,"y":4000,"width":500,"height":500},{"x":4000,"y":4000,"width":500,"height":500},{"x":4500,"y":4000,"width":500,"height":500},{"x":5000,"y":4000,"width":500,"height":500},{"x":5500,"y":4000,"width":500,"height":500},{"x":6000,"y":4000,"width":500,"height":500},{"x":6500,"y":4000,"width":500,"height":500},{"x":7000,"y":4000,"width":500,"height":500},{"x":7500,"y":4000,"width":500,"height":500},{"x":8000,"y":4000,"width":500,"height":500},{"x":8500,"y":4000,"width":500,"height":500},{"x":9000,"y":4000,"width":500,"height":500},{"x":9500,"y":4000,"width":500,"height":500},{"x":0,"y":4500,"width":500,"height":500},{"x":500,"y":4500,"width":500,"height":500},{"x":1000,"y":4500,"width":500,"height":500},{"x":1500,"y":4500,"width":500,"height":500},{"x":2000,"y":4500,"width":500,"height":500},{"x":2500,"y":4500,"width":500,"height":500},{"x":3000,"y":4500,"width":500,"height":500},{"x":3500,"y":4500,"width":500,"height":500},{"x":4000,"y":4500,"width":500,"height":500},{"x":4500,"y":4500,"width":500,"height":500},{"x":5000,"y":4500,"width":500,"height":500},{"x":5500,"y":4500,"width":500,"height":500},{"x":6000,"y":4500,"width":500,"height":500},{"x":6500,"y":4500,"width":500,"height":500},{"x":7000,"y":4500,"width":500,"height":500},{"x":7500,"y":4500,"width":500,"height":500},{"x":8000,"y":4500,"width":500,"height":500},{"x":8500,"y":4500,"width":500,"height":500},{"x":9000,"y":4500,"width":500,"height":500},{"x":9500,"y":4500,"width":500,"height":500},{"x":0,"y":5000,"width":500,"height":500},{"x":500,"y":5000,"width":500,"height":500},{"x":1000,"y":5000,"width":500,"height":500},{"x":1500,"y":5000,"width":500,"height":500},{"x":2000,"y":5000,"width":500,"height":500},{"x":2500,"y":5000,"width":500,"height":500},{"x":3000,"y":5000,"width":500,"height":500},{"x":3500,"y":5000,"width":500,"height":500},{"x":4000,"y":5000,"width":500,"height":500},{"x":4500,"y":5000,"width":500,"height":500},{"x":5000,"y":5000,"width":500,"height":500},{"x":5500,"y":5000,"width":500,"height":500},{"x":6000,"y":5000,"width":500,"height":500},{"x":6500,"y":5000,"width":500,"height":500},{"x":7000,"y":5000,"width":500,"height":500},{"x":7500,"y":5000,"width":500,"height":500},{"x":8000,"y":5000,"width":500,"height":500},{"x":8500,"y":5000,"width":500,"height":500},{"x":9000,"y":5000,"width":500,"height":500},{"x":9500,"y":5000,"width":500,"height":500},{"x":0,"y":5500,"width":500,"height":500},{"x":500,"y":5500,"width":500,"height":500},{"x":1000,"y":5500,"width":500,"height":500},{"x":1500,"y":5500,"width":500,"height":500},{"x":2000,"y":5500,"width":500,"height":500},{"x":2500,"y":5500,"width":500,"height":500},{"x":3000,"y":5500,"width":500,"height":500},{"x":3500,"y":5500,"width":500,"height":500},{"x":4000,"y":5500,"width":500,"height":500},{"x":4500,"y":5500,"width":500,"height":500},{"x":5000,"y":5500,"width":500,"height":500},{"x":5500,"y":5500,"width":500,"height":500},{"x":6000,"y":5500,"width":500,"height":500},{"x":6500,"y":5500,"width":500,"height":500},{"x":7000,"y":5500,"width":500,"height":500},{"x":7500,"y":5500,"width":500,"height":500},{"x":8000,"y":5500,"width":500,"height":500},{"x":8500,"y":5500,"width":500,"height":500},{"x":9000,"y":5500,"width":500,"height":500},{"x":9500,"y":5500,"width":500,"height":500},{"x":0,"y":6000,"width":500,"height":500},{"x":500,"y":6000,"width":500,"height":500},{"x":1000,"y":6000,"width":500,"height":500},{"x":1500,"y":6000,"width":500,"height":500},{"x":2000,"y":6000,"width":500,"height":500},{"x":2500,"y":6000,"width":500,"height":500},{"x":3000,"y":6000,"width":500,"height":500},{"x":3500,"y":6000,"width":500,"height":500},{"x":4000,"y":6000,"width":500,"height":500},{"x":4500,"y":6000,"width":500,"height":500},{"x":5000,"y":6000,"width":500,"height":500},{"x":5500,"y":6000,"width":500,"height":500},{"x":6000,"y":6000,"width":500,"height":500},{"x":6500,"y":6000,"width":500,"height":500},{"x":7000,"y":6000,"width":500,"height":500},{"x":7500,"y":6000,"width":500,"height":500},{"x":8000,"y":6000,"width":500,"height":500},{"x":8500,"y":6000,"width":500,"height":500},{"x":9000,"y":6000,"width":500,"height":500},{"x":9500,"y":6000,"width":500,"height":500},{"x":0,"y":6500,"width":500,"height":500},{"x":500,"y":6500,"width":500,"height":500},{"x":1000,"y":6500,"width":500,"height":500},{"x":1500,"y":6500,"width":500,"height":500},{"x":2000,"y":6500,"width":500,"height":500},{"x":2500,"y":6500,"width":500,"height":500},{"x":3000,"y":6500,"width":500,"height":500},{"x":3500,"y":6500,"width":500,"height":500},{"x":4000,"y":6500,"width":500,"height":500},{"x":4500,"y":6500,"width":500,"height":500},{"x":5000,"y":6500,"width":500,"height":500},{"x":5500,"y":6500,"width":500,"height":500},{"x":6000,"y":6500,"width":500,"height":500},{"x":6500,"y":6500,"width":500,"height":500},{"x":7000,"y":6500,"width":500,"height":500},{"x":7500,"y":6500,"width":500,"height":500},{"x":8000,"y":6500,"width":500,"height":500},{"x":8500,"y":6500,"width":500,"height":500},{"x":9000,"y":6500,"width":500,"height":500},{"x":9500,"y":6500,"width":500,"height":500},{"x":0,"y":7000,"width":500,"height":500},{"x":500,"y":7000,"width":500,"height":500},{"x":1000,"y":7000,"width":500,"height":500},{"x":1500,"y":7000,"width":500,"height":500},{"x":2000,"y":7000,"width":500,"height":500},{"x":2500,"y":7000,"width":500,"height":500},{"x":3000,"y":7000,"width":500,"height":500},{"x":3500,"y":7000,"width":500,"height":500},{"x":4000,"y":7000,"width":500,"height":500},{"x":4500,"y":7000,"width":500,"height":500},{"x":5000,"y":7000,"width":500,"height":500},{"x":5500,"y":7000,"width":500,"height":500},{"x":6000,"y":7000,"width":500,"height":500},{"x":6500,"y":7000,"width":500,"height":500},{"x":7000,"y":7000,"width":500,"height":500},{"x":7500,"y":7000,"width":500,"height":500},{"x":8000,"y":7000,"width":500,"height":500},{"x":8500,"y":7000,"width":500,"height":500},{"x":9000,"y":7000,"width":500,"height":500},{"x":9500,"y":7000,"width":500,"height":500},{"x":0,"y":7500,"width":500,"height":500},{"x":500,"y":7500,"width":500,"height":500},{"x":1000,"y":7500,"width":500,"height":500},{"x":1500,"y":7500,"width":500,"height":500},{"x":2000,"y":7500,"width":500,"height":500},{"x":2500,"y":7500,"width":500,"height":500},{"x":3000,"y":7500,"width":500,"height":500},{"x":3500,"y":7500,"width":500,"height":500},{"x":4000,"y":7500,"width":500,"height":500},{"x":4500,"y":7500,"width":500,"height":500},{"x":5000,"y":7500,"width":500,"height":500},{"x":5500,"y":7500,"width":500,"height":500},{"x":6000,"y":7500,"width":500,"height":500},{"x":6500,"y":7500,"width":500,"height":500},{"x":7000,"y":7500,"width":500,"height":500},{"x":7500,"y":7500,"width":500,"height":500},{"x":8000,"y":7500,"width":500,"height":500},{"x":8500,"y":7500,"width":500,"height":500},{"x":9000,"y":7500,"width":500,"height":500},{"x":9500,"y":7500,"width":500,"height":500},{"x":0,"y":8000,"width":500,"height":500},{"x":500,"y":8000,"width":500,"height":500},{"x":1000,"y":8000,"width":500,"height":500},{"x":1500,"y":8000,"width":500,"height":500},{"x":2000,"y":8000,"width":500,"height":500},{"x":2500,"y":8000,"width":500,"height":500},{"x":3000,"y":8000,"width":500,"height":500},{"x":3500,"y":8000,"width":500,"height":500},{"x":4000,"y":8000,"width":500,"height":500},{"x":4500,"y":8000,"width":500,"height":500},{"x":5000,"y":8000,"width":500,"height":500},{"x":5500,"y":8000,"width":500,"height":500},{"x":6000,"y":8000,"width":500,"height":500},{"x":6500,"y":8000,"width":500,"height":500},{"x":7000,"y":8000,"width":500,"height":500},{"x":7500,"y":8000,"width":500,"height":500},{"x":8000,"y":8000,"width":500,"height":500},{"x":8500,"y":8000,"width":500,"height":500},{"x":9000,"y":8000,"width":500,"height":500},{"x":9500,"y":8000,"width":500,"height":500},{"x":0,"y":8500,"width":500,"height":500},{"x":500,"y":8500,"width":500,"height":500},{"x":1000,"y":8500,"width":500,"height":500},{"x":1500,"y":8500,"width":500,"height":500},{"x":2000,"y":8500,"width":500,"height":500},{"x":2500,"y":8500,"width":500,"height":500},{"x":3000,"y":8500,"width":500,"height":500},{"x":3500,"y":8500,"width":500,"height":500},{"x":4000,"y":8500,"width":500,"height":500},{"x":4500,"y":8500,"width":500,"height":500},{"x":5000,"y":8500,"width":500,"height":500},{"x":5500,"y":8500,"width":500,"height":500},{"x":6000,"y":8500,"width":500,"height":500},{"x":6500,"y":8500,"width":500,"height":500},{"x":7000,"y":8500,"width":500,"height":500},{"x":7500,"y":8500,"width":500,"height":500},{"x":8000,"y":8500,"width":500,"height":500},{"x":8500,"y":8500,"width":500,"height":500},{"x":9000,"y":8500,"width":500,"height":500},{"x":9500,"y":8500,"width":500,"height":500},{"x":0,"y":9000,"width":500,"height":500},{"x":500,"y":9000,"width":500,"height":500},{"x":1000,"y":9000,"width":500,"height":500},{"x":1500,"y":9000,"width":500,"height":500},{"x":2000,"y":9000,"width":500,"height":500},{"x":2500,"y":9000,"width":500,"height":500},{"x":3000,"y":9000,"width":500,"height":500},{"x":3500,"y":9000,"width":500,"height":500},{"x":4000,"y":9000,"width":500,"height":500},{"x":4500,"y":9000,"width":500,"height":500},{"x":5000,"y":9000,"width":500,"height":500},{"x":5500,"y":9000,"width":500,"height":500},{"x":6000,"y":9000,"width":500,"height":500},{"x":6500,"y":9000,"width":500,"height":500},{"x":7000,"y":9000,"width":500,"height":500},{"x":7500,"y":9000,"width":500,"height":500},{"x":8000,"y":9000,"width":500,"height":500},{"x":8500,"y":9000,"width":500,"height":500},{"x":9000,"y":9000,"width":500,"height":500},{"x":9500,"y":9000,"width":500,"height":500},{"x":0,"y":9500,"width":500,"height":500},{"x":500,"y":9500,"width":500,"height":500},{"x":1000,"y":9500,"width":500,"height":500},{"x":1500,"y":9500,"width":500,"height":500},{"x":2000,"y":9500,"width":500,"height":500},{"x":2500,"y":9500,"width":500,"height":500},{"x":3000,"y":9500,"width":500,"height":500},{"x":3500,"y":9500,"width":500,"height":500},{"x":4000,"y":9500,"width":500,"height":500},{"x":4500,"y":9500,"width":500,"height":500},{"x":5000,"y":9500,"width":500,"height":500},{"x":5500,"y":9500,"width":500,"height":500},{"x":6000,"y":9500,"width":500,"height":500},{"x":6500,"y":9500,"width":500,"height":500},{"x":7000,"y":9500,"width":500,"height":500},{"x":7500,"y":9500,"width":500,"height":500},{"x":8000,"y":9500,"width":500,"height":500},{"x":8500,"y":9500,"width":500,"height":500},{"x":9000,"y":9500,"width":500,"height":500},{"x":9500,"y":9500,"width":500,"height":500}]}\n'
 '\n'
 '## gap-max\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"cells":[{"x":0,"y":0,"width":1,"height":1},{"x":1001,"y":0,"width":1,"height":1},{"x":0,"y":1001,"width":1,"height":1},{"x":1001,"y":1001,"width":1,"height":1}]}\n'
 '\n'
 '## usable-width\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## usable-height\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rows-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## gap-high\n'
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
 '## missing-width\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-height\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-columns\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-rows\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-gap\n'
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
  'input': {'width': 11, 'height': 8, 'columns': 2, 'rows': 2, 'gap': 1},
  'expected': {'cells': [{'x': 0, 'y': 0, 'width': 5, 'height': 3},
                         {'x': 6, 'y': 0, 'width': 5, 'height': 3},
                         {'x': 0, 'y': 4, 'width': 5, 'height': 3},
                         {'x': 6, 'y': 4, 'width': 5, 'height': 3}]},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'columns': 1, 'rows': 1, 'gap': 0},
  'expected': {'cells': [{'x': 0, 'y': 0, 'width': 1, 'height': 1}]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 10000, 'height': 10000, 'columns': 20, 'rows': 20, 'gap': 0},
  'expected': {'cells': [{'x': 0, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 0, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 1000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 1500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 2000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 2500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 3000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 3500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 4000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 4500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 5000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 5500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 6000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 6500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 7000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 7500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 8000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 8500, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 9000, 'width': 500, 'height': 500},
                         {'x': 0, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 1000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 1500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 2000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 2500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 3000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 3500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 4000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 4500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 5000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 5500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 6000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 6500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 7000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 7500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 8000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 8500, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 9000, 'y': 9500, 'width': 500, 'height': 500},
                         {'x': 9500, 'y': 9500, 'width': 500, 'height': 500}]},
  'oracle': 'max'},
 {'id': 'gap-max',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'width': 1002, 'height': 1002, 'columns': 2, 'rows': 2, 'gap': 1000},
  'expected': {'cells': [{'x': 0, 'y': 0, 'width': 1, 'height': 1},
                         {'x': 1001, 'y': 0, 'width': 1, 'height': 1},
                         {'x': 0, 'y': 1001, 'width': 1, 'height': 1},
                         {'x': 1001, 'y': 1001, 'width': 1, 'height': 1}]},
  'oracle': 'gap-max'},
 {'id': 'usable-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2, 'height': 2, 'columns': 2, 'rows': 1, 'gap': 1},
  'oracle': 'sozlesme'},
 {'id': 'usable-height',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2, 'height': 2, 'columns': 1, 'rows': 2, 'gap': 1},
  'oracle': 'sozlesme'},
 {'id': 'width-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 0, 'height': 1, 'columns': 1, 'rows': 1, 'gap': 0},
  'oracle': 'sozlesme'},
 {'id': 'rows-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 100, 'height': 100, 'columns': 1, 'rows': 21, 'gap': 0},
  'oracle': 'sozlesme'},
 {'id': 'gap-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 10000, 'height': 10000, 'columns': 1, 'rows': 1, 'gap': 1001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'columns': True, 'rows': 1, 'gap': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'height': 8, 'columns': 2, 'rows': 2, 'gap': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-height',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 11, 'columns': 2, 'rows': 2, 'gap': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-columns',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 11, 'height': 8, 'rows': 2, 'gap': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-rows',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 11, 'height': 8, 'columns': 2, 'gap': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-gap',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 11, 'height': 8, 'columns': 2, 'rows': 2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 11, 'height': 8, 'columns': 2, 'rows': 2, 'gap': 1, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
