"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'kmeans-cluster'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Kmeans cluster.'

GOVDE = ('# kmeans-cluster 0.1.0\n'
 'SP03 atomic function. '
 '{"points":[[integer,integer],...],"centers":[[integer,integer],...],"iterations":integer} points 1..100, '
 'centers1..10, coords -1000..1000, iterations1..20. Each Lloyd step assign by exact squared Euclidean '
 'distance tie lowest index, update center to exact rational mean, empty cluster retains prior center. After '
 'iterations, assign once more to final centers. Return '
 '{"centers":[[string,string],...],"labels":[integer,...]} each coordinate reduced rational n or n/d, d>0.\n'
 'All stated fields required, no extra fields. Invalid input ValueError; mathematical JSON integers '
 'accepted, booleans rejected for numeric fields. Original deterministic Python stdlib, no '
 'filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['points', 'centers', 'iterations'],
 'additionalProperties': False,
 'properties': {'points': {'type': 'array',
                           'items': {'type': 'array',
                                     'items': {'type': 'integer', 'minimum': -1000, 'maximum': 1000},
                                     'minItems': 2,
                                     'maxItems': 2,
                                     'uniqueItems': False},
                           'minItems': 1,
                           'maxItems': 100,
                           'uniqueItems': False},
                'centers': {'type': 'array',
                            'items': {'type': 'array',
                                      'items': {'type': 'integer', 'minimum': -1000, 'maximum': 1000},
                                      'minItems': 2,
                                      'maxItems': 2,
                                      'uniqueItems': False},
                            'minItems': 1,
                            'maxItems': 10,
                            'uniqueItems': False},
                'iterations': {'type': 'integer', 'minimum': 1, 'maximum': 20}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['centers', 'labels'],
 'additionalProperties': False,
 'properties': {'centers': {'type': 'array',
                            'items': {'type': 'array',
                                      'items': {'type': 'string', 'pattern': '^-?[0-9]+(?:/[1-9][0-9]*)?$'},
                                      'minItems': 2,
                                      'maxItems': 2,
                                      'uniqueItems': False},
                            'minItems': 1,
                            'maxItems': 10,
                            'uniqueItems': False},
                'labels': {'type': 'array',
                           'items': {'type': 'integer', 'minimum': 0, 'maximum': 9},
                           'minItems': 1,
                           'maxItems': 100,
                           'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'points-empty'

OGRETI = 'Small manually assigned squared-distance examples; mean fractional, tie first index and empty unchanged.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Small manually assigned squared-distance examples; mean '
 'fractional, tie first index and empty unchanged. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Small manually assigned squared-distance examples; mean '
 'fractional, tie first index and empty unchanged. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"centers":[["0","1"],["10","11"]],"labels":[0,0,1,1]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"centers":[["-1000","1000"]],"labels":[0]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"centers":[["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"],["1000","1000"]],"labels":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]}\n'
 '\n'
 '## tie-empty\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"centers":[["0","0"],["1","0"]],"labels":[0]}\n'
 '\n'
 '## rational\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"centers":[["2/3","1/3"]],"labels":[0,0,0]}\n'
 '\n'
 '## final-reassignment\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"centers":[["0","0"],["17/3","0"]],"labels":[0,1,1,1]}\n'
 '\n'
 '## points-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## centers-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## points-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## centers-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## iterations-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## iterations-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## coord\n'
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
 '## missing-points\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-centers\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-iterations\n'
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
  'input': {'points': [[0, 0], [0, 2], [10, 10], [10, 12]], 'centers': [[0, 0], [10, 10]], 'iterations': 1},
  'expected': {'centers': [['0', '1'], ['10', '11']], 'labels': [0, 0, 1, 1]},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'points': [[-1000, 1000]], 'centers': [[-1000, 1000]], 'iterations': 1},
  'expected': {'centers': [['-1000', '1000']], 'labels': [0]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'points': [[1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000],
                       [1000, 1000]],
            'centers': [[1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000],
                        [1000, 1000]],
            'iterations': 20},
  'expected': {'centers': [['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000'],
                           ['1000', '1000']],
               'labels': [0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0,
                          0]},
  'oracle': 'max'},
 {'id': 'tie-empty',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'points': [[0, 0]], 'centers': [[-1, 0], [1, 0]], 'iterations': 1},
  'expected': {'centers': [['0', '0'], ['1', '0']], 'labels': [0]},
  'oracle': 'tie-empty'},
 {'id': 'rational',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'points': [[0, 0], [1, 1], [1, 0]], 'centers': [[0, 0]], 'iterations': 1},
  'expected': {'centers': [['2/3', '1/3']], 'labels': [0, 0, 0]},
  'oracle': 'rational'},
 {'id': 'final-reassignment',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'points': [[0, 0], [3, 0], [4, 0], [10, 0]], 'centers': [[0, 0], [5, 0]], 'iterations': 1},
  'expected': {'centers': [['0', '0'], ['17/3', '0']], 'labels': [0, 1, 1, 1]},
  'oracle': 'final-reassignment'},
 {'id': 'points-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [], 'centers': [[0, 0]], 'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'centers-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0]], 'centers': [], 'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'points-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0],
                       [0, 0]],
            'centers': [[0, 0]],
            'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'centers-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0]],
            'centers': [[0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0],
                        [0, 0]],
            'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'iterations-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0]], 'centers': [[0, 0]], 'iterations': 0},
  'oracle': 'sozlesme'},
 {'id': 'iterations-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0]], 'centers': [[0, 0]], 'iterations': 21},
  'oracle': 'sozlesme'},
 {'id': 'coord',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[1001, 0]], 'centers': [[0, 0]], 'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[True, 0]], 'centers': [[0, 0]], 'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-points',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'centers': [[0, 0], [10, 10]], 'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-centers',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0], [0, 2], [10, 10], [10, 12]], 'iterations': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-iterations',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0], [0, 2], [10, 10], [10, 12]], 'centers': [[0, 0], [10, 10]]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'points': [[0, 0], [0, 2], [10, 10], [10, 12]],
            'centers': [[0, 0], [10, 10]],
            'iterations': 1,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
