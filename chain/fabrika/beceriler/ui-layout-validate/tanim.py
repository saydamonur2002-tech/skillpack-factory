"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'ui-layout-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Ui layout validate.'

GOVDE = ('# ui-layout-validate 0.1.0\n'
 'SP03 atomic function. '
 '{"width":integer,"height":integer,"components":[{"id":string,"x":integer,"y":integer,"width":integer,"height":integer},...]} '
 'container dims1..10000 comps<=100 unique nonempty id<=64, x/y>=0 positive dimensions fully inside. Return '
 '{"overlaps":[[string,string],...]} overlapping interior pairs in input index order, touching false.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['width', 'height', 'components'],
 'additionalProperties': False,
 'properties': {'width': {'type': 'integer', 'minimum': 1, 'maximum': 10000},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 10000},
                'components': {'type': 'array',
                               'items': {'type': 'object',
                                         'required': ['id', 'x', 'y', 'width', 'height'],
                                         'additionalProperties': False,
                                         'properties': {'id': {'type': 'string',
                                                               'minLength': 1,
                                                               'maxLength': 64},
                                                        'x': {'type': 'integer',
                                                              'minimum': 0,
                                                              'maximum': 9999},
                                                        'y': {'type': 'integer',
                                                              'minimum': 0,
                                                              'maximum': 9999},
                                                        'width': {'type': 'integer',
                                                                  'minimum': 1,
                                                                  'maximum': 10000},
                                                        'height': {'type': 'integer',
                                                                   'minimum': 1,
                                                                   'maximum': 10000}}},
                               'minItems': 0,
                               'maxItems': 100,
                               'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['overlaps'],
 'additionalProperties': False,
 'properties': {'overlaps': {'type': 'array',
                             'items': {'type': 'array',
                                       'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                       'minItems': 2,
                                       'maxItems': 2,
                                       'uniqueItems': False},
                             'minItems': 0,
                             'maxItems': 4950,
                             'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'outside'

OGRETI = 'Interior overlap requires positive intersection along both axes; pairs ordered original i,j.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Interior overlap requires positive intersection along '
 'both axes; pairs ordered original i,j. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Interior overlap requires positive intersection along '
 'both axes; pairs ordered original i,j. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"overlaps":[["z","a"],["a","b"]]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"overlaps":[]}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"overlaps":[]}\n'
 '\n'
 '## all-overlap\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"overlaps":[["c","b"],["c","a"],["b","a"]]}\n'
 '\n'
 '## touching\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"overlaps":[]}\n'
 '\n'
 '## outside\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## negative\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-repeat\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## container-low\n'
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
 '## missing-components\n'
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
  'input': {'width': 10,
            'height': 10,
            'components': [{'id': 'z', 'x': 0, 'y': 0, 'width': 3, 'height': 3},
                           {'id': 'a', 'x': 2, 'y': 2, 'width': 4, 'height': 4},
                           {'id': 'b', 'x': 3, 'y': 3, 'width': 1, 'height': 1}]},
  'expected': {'overlaps': [['z', 'a'], ['a', 'b']]},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'components': []},
  'expected': {'overlaps': []},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 10000,
            'height': 10000,
            'components': [{'id': '0', 'x': 0, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '1', 'x': 1, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '2', 'x': 2, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '3', 'x': 3, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '4', 'x': 4, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '5', 'x': 5, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '6', 'x': 6, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '7', 'x': 7, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '8', 'x': 8, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '9', 'x': 9, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '10', 'x': 10, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '11', 'x': 11, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '12', 'x': 12, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '13', 'x': 13, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '14', 'x': 14, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '15', 'x': 15, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '16', 'x': 16, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '17', 'x': 17, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '18', 'x': 18, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '19', 'x': 19, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '20', 'x': 20, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '21', 'x': 21, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '22', 'x': 22, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '23', 'x': 23, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '24', 'x': 24, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '25', 'x': 25, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '26', 'x': 26, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '27', 'x': 27, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '28', 'x': 28, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '29', 'x': 29, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '30', 'x': 30, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '31', 'x': 31, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '32', 'x': 32, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '33', 'x': 33, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '34', 'x': 34, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '35', 'x': 35, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '36', 'x': 36, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '37', 'x': 37, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '38', 'x': 38, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '39', 'x': 39, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '40', 'x': 40, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '41', 'x': 41, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '42', 'x': 42, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '43', 'x': 43, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '44', 'x': 44, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '45', 'x': 45, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '46', 'x': 46, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '47', 'x': 47, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '48', 'x': 48, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '49', 'x': 49, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '50', 'x': 50, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '51', 'x': 51, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '52', 'x': 52, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '53', 'x': 53, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '54', 'x': 54, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '55', 'x': 55, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '56', 'x': 56, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '57', 'x': 57, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '58', 'x': 58, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '59', 'x': 59, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '60', 'x': 60, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '61', 'x': 61, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '62', 'x': 62, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '63', 'x': 63, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '64', 'x': 64, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '65', 'x': 65, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '66', 'x': 66, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '67', 'x': 67, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '68', 'x': 68, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '69', 'x': 69, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '70', 'x': 70, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '71', 'x': 71, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '72', 'x': 72, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '73', 'x': 73, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '74', 'x': 74, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '75', 'x': 75, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '76', 'x': 76, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '77', 'x': 77, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '78', 'x': 78, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '79', 'x': 79, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '80', 'x': 80, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '81', 'x': 81, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '82', 'x': 82, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '83', 'x': 83, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '84', 'x': 84, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '85', 'x': 85, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '86', 'x': 86, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '87', 'x': 87, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '88', 'x': 88, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '89', 'x': 89, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '90', 'x': 90, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '91', 'x': 91, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '92', 'x': 92, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '93', 'x': 93, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '94', 'x': 94, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '95', 'x': 95, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '96', 'x': 96, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '97', 'x': 97, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '98', 'x': 98, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '99', 'x': 99, 'y': 0, 'width': 1, 'height': 1}]},
  'expected': {'overlaps': []},
  'oracle': 'max-count'},
 {'id': 'all-overlap',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'width': 2,
            'height': 2,
            'components': [{'id': 'c', 'x': 0, 'y': 0, 'width': 2, 'height': 2},
                           {'id': 'b', 'x': 0, 'y': 0, 'width': 2, 'height': 2},
                           {'id': 'a', 'x': 0, 'y': 0, 'width': 2, 'height': 2}]},
  'expected': {'overlaps': [['c', 'b'], ['c', 'a'], ['b', 'a']]},
  'oracle': 'all-overlap'},
 {'id': 'touching',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'width': 2,
            'height': 2,
            'components': [{'id': 'x', 'x': 0, 'y': 0, 'width': 1, 'height': 1},
                           {'id': 'y', 'x': 1, 'y': 1, 'width': 1, 'height': 1}]},
  'expected': {'overlaps': []},
  'oracle': 'touching'},
 {'id': 'outside',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'components': [{'id': 'x', 'x': 1, 'y': 0, 'width': 1, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'negative',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2, 'height': 2, 'components': [{'id': 'x', 'x': -1, 'y': 0, 'width': 1, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2, 'height': 2, 'components': [{'id': 'x', 'x': 0, 'y': 0, 'width': 0, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'id-repeat',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2,
            'height': 2,
            'components': [{'id': 'x', 'x': 0, 'y': 0, 'width': 1, 'height': 1},
                           {'id': 'x', 'x': 1, 'y': 1, 'width': 1, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'container-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 0, 'height': 1, 'components': []},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 101,
            'height': 1,
            'components': [{'id': '0', 'x': 0, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '1', 'x': 1, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '2', 'x': 2, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '3', 'x': 3, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '4', 'x': 4, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '5', 'x': 5, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '6', 'x': 6, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '7', 'x': 7, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '8', 'x': 8, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '9', 'x': 9, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '10', 'x': 10, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '11', 'x': 11, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '12', 'x': 12, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '13', 'x': 13, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '14', 'x': 14, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '15', 'x': 15, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '16', 'x': 16, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '17', 'x': 17, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '18', 'x': 18, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '19', 'x': 19, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '20', 'x': 20, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '21', 'x': 21, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '22', 'x': 22, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '23', 'x': 23, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '24', 'x': 24, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '25', 'x': 25, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '26', 'x': 26, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '27', 'x': 27, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '28', 'x': 28, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '29', 'x': 29, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '30', 'x': 30, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '31', 'x': 31, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '32', 'x': 32, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '33', 'x': 33, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '34', 'x': 34, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '35', 'x': 35, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '36', 'x': 36, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '37', 'x': 37, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '38', 'x': 38, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '39', 'x': 39, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '40', 'x': 40, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '41', 'x': 41, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '42', 'x': 42, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '43', 'x': 43, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '44', 'x': 44, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '45', 'x': 45, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '46', 'x': 46, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '47', 'x': 47, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '48', 'x': 48, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '49', 'x': 49, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '50', 'x': 50, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '51', 'x': 51, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '52', 'x': 52, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '53', 'x': 53, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '54', 'x': 54, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '55', 'x': 55, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '56', 'x': 56, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '57', 'x': 57, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '58', 'x': 58, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '59', 'x': 59, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '60', 'x': 60, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '61', 'x': 61, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '62', 'x': 62, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '63', 'x': 63, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '64', 'x': 64, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '65', 'x': 65, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '66', 'x': 66, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '67', 'x': 67, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '68', 'x': 68, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '69', 'x': 69, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '70', 'x': 70, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '71', 'x': 71, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '72', 'x': 72, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '73', 'x': 73, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '74', 'x': 74, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '75', 'x': 75, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '76', 'x': 76, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '77', 'x': 77, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '78', 'x': 78, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '79', 'x': 79, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '80', 'x': 80, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '81', 'x': 81, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '82', 'x': 82, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '83', 'x': 83, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '84', 'x': 84, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '85', 'x': 85, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '86', 'x': 86, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '87', 'x': 87, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '88', 'x': 88, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '89', 'x': 89, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '90', 'x': 90, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '91', 'x': 91, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '92', 'x': 92, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '93', 'x': 93, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '94', 'x': 94, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '95', 'x': 95, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '96', 'x': 96, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '97', 'x': 97, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '98', 'x': 98, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '99', 'x': 99, 'y': 0, 'width': 1, 'height': 1},
                           {'id': '100', 'x': 100, 'y': 0, 'width': 1, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'height': 10,
            'components': [{'id': 'z', 'x': 0, 'y': 0, 'width': 3, 'height': 3},
                           {'id': 'a', 'x': 2, 'y': 2, 'width': 4, 'height': 4},
                           {'id': 'b', 'x': 3, 'y': 3, 'width': 1, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-height',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 10,
            'components': [{'id': 'z', 'x': 0, 'y': 0, 'width': 3, 'height': 3},
                           {'id': 'a', 'x': 2, 'y': 2, 'width': 4, 'height': 4},
                           {'id': 'b', 'x': 3, 'y': 3, 'width': 1, 'height': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-components',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 10, 'height': 10},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 10,
            'height': 10,
            'components': [{'id': 'z', 'x': 0, 'y': 0, 'width': 3, 'height': 3},
                           {'id': 'a', 'x': 2, 'y': 2, 'width': 4, 'height': 4},
                           {'id': 'b', 'x': 3, 'y': 3, 'width': 1, 'height': 1}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
