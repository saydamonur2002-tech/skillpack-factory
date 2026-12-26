"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'partition-layout-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Partition layout validate.'

GOVDE = ('# partition-layout-validate 0.1.0\n'
 'SP03 atomic function. {"disk_sectors":integer,"partitions":[{"start":integer,"length":integer},...]} '
 'disk1..1000000000 <=100 partitions start>=0 length>=1 end<=disk, overlap invalid adjacent okay. Return '
 '{"used_sectors":integer,"free_sectors":integer}. No disk access.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['disk_sectors', 'partitions'],
 'additionalProperties': False,
 'properties': {'disk_sectors': {'type': 'integer', 'minimum': 1, 'maximum': 1000000000},
                'partitions': {'type': 'array',
                               'items': {'type': 'object',
                                         'required': ['start', 'length'],
                                         'additionalProperties': False,
                                         'properties': {'start': {'type': 'integer',
                                                                  'minimum': 0,
                                                                  'maximum': 1000000000},
                                                        'length': {'type': 'integer',
                                                                   'minimum': 1,
                                                                   'maximum': 1000000000}}},
                               'minItems': 0,
                               'maxItems': 100,
                               'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['used_sectors', 'free_sectors'],
 'additionalProperties': False,
 'properties': {'used_sectors': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000},
                'free_sectors': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'overlap'

OGRETI = 'Sum disjoint partition lengths, adjacent okay; unused disk capacity difference.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Sum disjoint partition lengths, adjacent okay; unused '
 'disk capacity difference. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Sum disjoint partition lengths, adjacent okay; unused '
 'disk capacity difference. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"used_sectors":13,"free_sectors":7}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"used_sectors":0,"free_sectors":1}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"used_sectors":1000000000,"free_sectors":0}\n'
 '\n'
 '## one\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"used_sectors":1,"free_sectors":0}\n'
 '\n'
 '## overlap\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## end\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## start-neg\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## disk-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## disk-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## count\n'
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
 '## missing-disk_sectors\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-partitions\n'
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
  'input': {'disk_sectors': 20,
            'partitions': [{'start': 10, 'length': 3}, {'start': 0, 'length': 5}, {'start': 5, 'length': 5}]},
  'expected': {'used_sectors': 13, 'free_sectors': 7},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'disk_sectors': 1, 'partitions': []},
  'expected': {'used_sectors': 0, 'free_sectors': 1},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'disk_sectors': 1000000000,
            'partitions': [{'start': 0, 'length': 10000000},
                           {'start': 10000000, 'length': 10000000},
                           {'start': 20000000, 'length': 10000000},
                           {'start': 30000000, 'length': 10000000},
                           {'start': 40000000, 'length': 10000000},
                           {'start': 50000000, 'length': 10000000},
                           {'start': 60000000, 'length': 10000000},
                           {'start': 70000000, 'length': 10000000},
                           {'start': 80000000, 'length': 10000000},
                           {'start': 90000000, 'length': 10000000},
                           {'start': 100000000, 'length': 10000000},
                           {'start': 110000000, 'length': 10000000},
                           {'start': 120000000, 'length': 10000000},
                           {'start': 130000000, 'length': 10000000},
                           {'start': 140000000, 'length': 10000000},
                           {'start': 150000000, 'length': 10000000},
                           {'start': 160000000, 'length': 10000000},
                           {'start': 170000000, 'length': 10000000},
                           {'start': 180000000, 'length': 10000000},
                           {'start': 190000000, 'length': 10000000},
                           {'start': 200000000, 'length': 10000000},
                           {'start': 210000000, 'length': 10000000},
                           {'start': 220000000, 'length': 10000000},
                           {'start': 230000000, 'length': 10000000},
                           {'start': 240000000, 'length': 10000000},
                           {'start': 250000000, 'length': 10000000},
                           {'start': 260000000, 'length': 10000000},
                           {'start': 270000000, 'length': 10000000},
                           {'start': 280000000, 'length': 10000000},
                           {'start': 290000000, 'length': 10000000},
                           {'start': 300000000, 'length': 10000000},
                           {'start': 310000000, 'length': 10000000},
                           {'start': 320000000, 'length': 10000000},
                           {'start': 330000000, 'length': 10000000},
                           {'start': 340000000, 'length': 10000000},
                           {'start': 350000000, 'length': 10000000},
                           {'start': 360000000, 'length': 10000000},
                           {'start': 370000000, 'length': 10000000},
                           {'start': 380000000, 'length': 10000000},
                           {'start': 390000000, 'length': 10000000},
                           {'start': 400000000, 'length': 10000000},
                           {'start': 410000000, 'length': 10000000},
                           {'start': 420000000, 'length': 10000000},
                           {'start': 430000000, 'length': 10000000},
                           {'start': 440000000, 'length': 10000000},
                           {'start': 450000000, 'length': 10000000},
                           {'start': 460000000, 'length': 10000000},
                           {'start': 470000000, 'length': 10000000},
                           {'start': 480000000, 'length': 10000000},
                           {'start': 490000000, 'length': 10000000},
                           {'start': 500000000, 'length': 10000000},
                           {'start': 510000000, 'length': 10000000},
                           {'start': 520000000, 'length': 10000000},
                           {'start': 530000000, 'length': 10000000},
                           {'start': 540000000, 'length': 10000000},
                           {'start': 550000000, 'length': 10000000},
                           {'start': 560000000, 'length': 10000000},
                           {'start': 570000000, 'length': 10000000},
                           {'start': 580000000, 'length': 10000000},
                           {'start': 590000000, 'length': 10000000},
                           {'start': 600000000, 'length': 10000000},
                           {'start': 610000000, 'length': 10000000},
                           {'start': 620000000, 'length': 10000000},
                           {'start': 630000000, 'length': 10000000},
                           {'start': 640000000, 'length': 10000000},
                           {'start': 650000000, 'length': 10000000},
                           {'start': 660000000, 'length': 10000000},
                           {'start': 670000000, 'length': 10000000},
                           {'start': 680000000, 'length': 10000000},
                           {'start': 690000000, 'length': 10000000},
                           {'start': 700000000, 'length': 10000000},
                           {'start': 710000000, 'length': 10000000},
                           {'start': 720000000, 'length': 10000000},
                           {'start': 730000000, 'length': 10000000},
                           {'start': 740000000, 'length': 10000000},
                           {'start': 750000000, 'length': 10000000},
                           {'start': 760000000, 'length': 10000000},
                           {'start': 770000000, 'length': 10000000},
                           {'start': 780000000, 'length': 10000000},
                           {'start': 790000000, 'length': 10000000},
                           {'start': 800000000, 'length': 10000000},
                           {'start': 810000000, 'length': 10000000},
                           {'start': 820000000, 'length': 10000000},
                           {'start': 830000000, 'length': 10000000},
                           {'start': 840000000, 'length': 10000000},
                           {'start': 850000000, 'length': 10000000},
                           {'start': 860000000, 'length': 10000000},
                           {'start': 870000000, 'length': 10000000},
                           {'start': 880000000, 'length': 10000000},
                           {'start': 890000000, 'length': 10000000},
                           {'start': 900000000, 'length': 10000000},
                           {'start': 910000000, 'length': 10000000},
                           {'start': 920000000, 'length': 10000000},
                           {'start': 930000000, 'length': 10000000},
                           {'start': 940000000, 'length': 10000000},
                           {'start': 950000000, 'length': 10000000},
                           {'start': 960000000, 'length': 10000000},
                           {'start': 970000000, 'length': 10000000},
                           {'start': 980000000, 'length': 10000000},
                           {'start': 990000000, 'length': 10000000}]},
  'expected': {'used_sectors': 1000000000, 'free_sectors': 0},
  'oracle': 'max'},
 {'id': 'one',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'disk_sectors': 1, 'partitions': [{'start': 0, 'length': 1}]},
  'expected': {'used_sectors': 1, 'free_sectors': 0},
  'oracle': 'one'},
 {'id': 'overlap',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 10, 'partitions': [{'start': 0, 'length': 5}, {'start': 4, 'length': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'end',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 10, 'partitions': [{'start': 9, 'length': 2}]},
  'oracle': 'sozlesme'},
 {'id': 'start-neg',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 10, 'partitions': [{'start': -1, 'length': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'length-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 10, 'partitions': [{'start': 0, 'length': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'disk-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 0, 'partitions': []},
  'oracle': 'sozlesme'},
 {'id': 'disk-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 1000000001, 'partitions': []},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 101,
            'partitions': [{'start': 0, 'length': 1},
                           {'start': 1, 'length': 1},
                           {'start': 2, 'length': 1},
                           {'start': 3, 'length': 1},
                           {'start': 4, 'length': 1},
                           {'start': 5, 'length': 1},
                           {'start': 6, 'length': 1},
                           {'start': 7, 'length': 1},
                           {'start': 8, 'length': 1},
                           {'start': 9, 'length': 1},
                           {'start': 10, 'length': 1},
                           {'start': 11, 'length': 1},
                           {'start': 12, 'length': 1},
                           {'start': 13, 'length': 1},
                           {'start': 14, 'length': 1},
                           {'start': 15, 'length': 1},
                           {'start': 16, 'length': 1},
                           {'start': 17, 'length': 1},
                           {'start': 18, 'length': 1},
                           {'start': 19, 'length': 1},
                           {'start': 20, 'length': 1},
                           {'start': 21, 'length': 1},
                           {'start': 22, 'length': 1},
                           {'start': 23, 'length': 1},
                           {'start': 24, 'length': 1},
                           {'start': 25, 'length': 1},
                           {'start': 26, 'length': 1},
                           {'start': 27, 'length': 1},
                           {'start': 28, 'length': 1},
                           {'start': 29, 'length': 1},
                           {'start': 30, 'length': 1},
                           {'start': 31, 'length': 1},
                           {'start': 32, 'length': 1},
                           {'start': 33, 'length': 1},
                           {'start': 34, 'length': 1},
                           {'start': 35, 'length': 1},
                           {'start': 36, 'length': 1},
                           {'start': 37, 'length': 1},
                           {'start': 38, 'length': 1},
                           {'start': 39, 'length': 1},
                           {'start': 40, 'length': 1},
                           {'start': 41, 'length': 1},
                           {'start': 42, 'length': 1},
                           {'start': 43, 'length': 1},
                           {'start': 44, 'length': 1},
                           {'start': 45, 'length': 1},
                           {'start': 46, 'length': 1},
                           {'start': 47, 'length': 1},
                           {'start': 48, 'length': 1},
                           {'start': 49, 'length': 1},
                           {'start': 50, 'length': 1},
                           {'start': 51, 'length': 1},
                           {'start': 52, 'length': 1},
                           {'start': 53, 'length': 1},
                           {'start': 54, 'length': 1},
                           {'start': 55, 'length': 1},
                           {'start': 56, 'length': 1},
                           {'start': 57, 'length': 1},
                           {'start': 58, 'length': 1},
                           {'start': 59, 'length': 1},
                           {'start': 60, 'length': 1},
                           {'start': 61, 'length': 1},
                           {'start': 62, 'length': 1},
                           {'start': 63, 'length': 1},
                           {'start': 64, 'length': 1},
                           {'start': 65, 'length': 1},
                           {'start': 66, 'length': 1},
                           {'start': 67, 'length': 1},
                           {'start': 68, 'length': 1},
                           {'start': 69, 'length': 1},
                           {'start': 70, 'length': 1},
                           {'start': 71, 'length': 1},
                           {'start': 72, 'length': 1},
                           {'start': 73, 'length': 1},
                           {'start': 74, 'length': 1},
                           {'start': 75, 'length': 1},
                           {'start': 76, 'length': 1},
                           {'start': 77, 'length': 1},
                           {'start': 78, 'length': 1},
                           {'start': 79, 'length': 1},
                           {'start': 80, 'length': 1},
                           {'start': 81, 'length': 1},
                           {'start': 82, 'length': 1},
                           {'start': 83, 'length': 1},
                           {'start': 84, 'length': 1},
                           {'start': 85, 'length': 1},
                           {'start': 86, 'length': 1},
                           {'start': 87, 'length': 1},
                           {'start': 88, 'length': 1},
                           {'start': 89, 'length': 1},
                           {'start': 90, 'length': 1},
                           {'start': 91, 'length': 1},
                           {'start': 92, 'length': 1},
                           {'start': 93, 'length': 1},
                           {'start': 94, 'length': 1},
                           {'start': 95, 'length': 1},
                           {'start': 96, 'length': 1},
                           {'start': 97, 'length': 1},
                           {'start': 98, 'length': 1},
                           {'start': 99, 'length': 1},
                           {'start': 100, 'length': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 1, 'partitions': [{'start': True, 'length': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-disk_sectors',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'partitions': [{'start': 10, 'length': 3}, {'start': 0, 'length': 5}, {'start': 5, 'length': 5}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-partitions',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 20},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'disk_sectors': 20,
            'partitions': [{'start': 10, 'length': 3}, {'start': 0, 'length': 5}, {'start': 5, 'length': 5}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
