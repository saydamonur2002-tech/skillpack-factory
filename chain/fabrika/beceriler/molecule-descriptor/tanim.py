"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'molecule-descriptor'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Molecule descriptor.'

GOVDE = ('# molecule-descriptor 0.1.0\n'
 'SP03 atomic function. {"atoms":[{"element":string,"x":number,"y":number,"z":number},...]} 1..100 atoms '
 'element ASCII [A-Z][a-z]?, finite coords [-10000,10000]. Return '
 '{"atom_count":integer,"element_counts":object} count per element.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['atoms'],
 'additionalProperties': False,
 'properties': {'atoms': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['element', 'x', 'y', 'z'],
                                    'additionalProperties': False,
                                    'properties': {'element': {'type': 'string', 'pattern': '^[A-Z][a-z]?$'},
                                                   'x': {'type': 'number',
                                                         'minimum': -10000,
                                                         'maximum': 10000},
                                                   'y': {'type': 'number',
                                                         'minimum': -10000,
                                                         'maximum': 10000},
                                                   'z': {'type': 'number',
                                                         'minimum': -10000,
                                                         'maximum': 10000}}},
                          'minItems': 1,
                          'maxItems': 100,
                          'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['atom_count', 'element_counts'],
 'additionalProperties': False,
 'properties': {'atom_count': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                'element_counts': {'type': 'object',
                                   'additionalProperties': {'type': 'integer',
                                                            'minimum': 1,
                                                            'maximum': 100}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Count each element label based on supplied synthetic atom records.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Count each element label based on supplied synthetic '
 'atom records. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Count each element label based on supplied synthetic '
 'atom records. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"atom_count":3,"element_counts":{"H":2,"O":1}}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"atom_count":1,"element_counts":{"X":1}}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"atom_count":100,"element_counts":{"He":100}}\n'
 '\n'
 '## syntactic\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"atom_count":1,"element_counts":{"Zz":1}}\n'
 '\n'
 '## empty\n'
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
 '## element\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x-out\n'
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
 '## missing-atoms\n'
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
  'input': {'atoms': [{'element': 'H', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'O', 'x': 0, 'y': 1, 'z': 0},
                      {'element': 'H', 'x': 1, 'y': 0, 'z': 0}]},
  'expected': {'atom_count': 3, 'element_counts': {'H': 2, 'O': 1}},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'X', 'x': -10000, 'y': 10000, 'z': 0}]},
  'expected': {'atom_count': 1, 'element_counts': {'X': 1}},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'He', 'x': 0, 'y': 0, 'z': 0}]},
  'expected': {'atom_count': 100, 'element_counts': {'He': 100}},
  'oracle': 'max'},
 {'id': 'syntactic',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'atoms': [{'element': 'Zz', 'x': 0.1, 'y': -0.1, 'z': 0}]},
  'expected': {'atom_count': 1, 'element_counts': {'Zz': 1}},
  'oracle': 'syntactic'},
 {'id': 'empty', 'case': 'invalid', 'covers': ['limits'], 'input': {'atoms': []}, 'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'C', 'x': 0, 'y': 0, 'z': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'element',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'he', 'x': 0, 'y': 0, 'z': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'x-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'C', 'x': 10001, 'y': 0, 'z': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'C', 'x': True, 'y': 0, 'z': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-atoms', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'atoms': [{'element': 'H', 'x': 0, 'y': 0, 'z': 0},
                      {'element': 'O', 'x': 0, 'y': 1, 'z': 0},
                      {'element': 'H', 'x': 1, 'y': 0, 'z': 0}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
