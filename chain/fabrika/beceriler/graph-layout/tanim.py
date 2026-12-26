"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'graph-layout'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Graph layout.'

GOVDE = ('# graph-layout 0.1.0\n'
 'SP03 atomic function. {"nodes":[string,...],"columns":integer,"spacing":integer} 0..100 unique nonempty '
 '<=64, columns 1..20 spacing 1..1000. Return {"positions":[{"id":string,"x":integer,"y":integer},...]} '
 'row-major x=(i%columns)*spacing, y=(i//columns)*spacing, order preserved.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['nodes', 'columns', 'spacing'],
 'additionalProperties': False,
 'properties': {'nodes': {'type': 'array',
                          'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': True},
                'columns': {'type': 'integer', 'minimum': 1, 'maximum': 20},
                'spacing': {'type': 'integer', 'minimum': 1, 'maximum': 1000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['positions'],
 'additionalProperties': False,
 'properties': {'positions': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['id', 'x', 'y'],
                                        'additionalProperties': False,
                                        'properties': {'id': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 64},
                                                       'x': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 19000},
                                                       'y': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 99000}}},
                              'minItems': 0,
                              'maxItems': 100,
                              'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'duplicate'

OGRETI = 'Row-major grid by index; wrap after supplied column count.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Row-major grid by index; wrap after supplied column '
 'count. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Row-major grid by index; wrap after supplied column '
 'count. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"positions":[{"id":"z","x":0,"y":0},{"id":"a","x":5,"y":0},{"id":"q","x":0,"y":5}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"positions":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"positions":[{"id":"0","x":0,"y":0},{"id":"1","x":0,"y":1000},{"id":"2","x":0,"y":2000},{"id":"3","x":0,"y":3000},{"id":"4","x":0,"y":4000},{"id":"5","x":0,"y":5000},{"id":"6","x":0,"y":6000},{"id":"7","x":0,"y":7000},{"id":"8","x":0,"y":8000},{"id":"9","x":0,"y":9000},{"id":"10","x":0,"y":10000},{"id":"11","x":0,"y":11000},{"id":"12","x":0,"y":12000},{"id":"13","x":0,"y":13000},{"id":"14","x":0,"y":14000},{"id":"15","x":0,"y":15000},{"id":"16","x":0,"y":16000},{"id":"17","x":0,"y":17000},{"id":"18","x":0,"y":18000},{"id":"19","x":0,"y":19000},{"id":"20","x":0,"y":20000},{"id":"21","x":0,"y":21000},{"id":"22","x":0,"y":22000},{"id":"23","x":0,"y":23000},{"id":"24","x":0,"y":24000},{"id":"25","x":0,"y":25000},{"id":"26","x":0,"y":26000},{"id":"27","x":0,"y":27000},{"id":"28","x":0,"y":28000},{"id":"29","x":0,"y":29000},{"id":"30","x":0,"y":30000},{"id":"31","x":0,"y":31000},{"id":"32","x":0,"y":32000},{"id":"33","x":0,"y":33000},{"id":"34","x":0,"y":34000},{"id":"35","x":0,"y":35000},{"id":"36","x":0,"y":36000},{"id":"37","x":0,"y":37000},{"id":"38","x":0,"y":38000},{"id":"39","x":0,"y":39000},{"id":"40","x":0,"y":40000},{"id":"41","x":0,"y":41000},{"id":"42","x":0,"y":42000},{"id":"43","x":0,"y":43000},{"id":"44","x":0,"y":44000},{"id":"45","x":0,"y":45000},{"id":"46","x":0,"y":46000},{"id":"47","x":0,"y":47000},{"id":"48","x":0,"y":48000},{"id":"49","x":0,"y":49000},{"id":"50","x":0,"y":50000},{"id":"51","x":0,"y":51000},{"id":"52","x":0,"y":52000},{"id":"53","x":0,"y":53000},{"id":"54","x":0,"y":54000},{"id":"55","x":0,"y":55000},{"id":"56","x":0,"y":56000},{"id":"57","x":0,"y":57000},{"id":"58","x":0,"y":58000},{"id":"59","x":0,"y":59000},{"id":"60","x":0,"y":60000},{"id":"61","x":0,"y":61000},{"id":"62","x":0,"y":62000},{"id":"63","x":0,"y":63000},{"id":"64","x":0,"y":64000},{"id":"65","x":0,"y":65000},{"id":"66","x":0,"y":66000},{"id":"67","x":0,"y":67000},{"id":"68","x":0,"y":68000},{"id":"69","x":0,"y":69000},{"id":"70","x":0,"y":70000},{"id":"71","x":0,"y":71000},{"id":"72","x":0,"y":72000},{"id":"73","x":0,"y":73000},{"id":"74","x":0,"y":74000},{"id":"75","x":0,"y":75000},{"id":"76","x":0,"y":76000},{"id":"77","x":0,"y":77000},{"id":"78","x":0,"y":78000},{"id":"79","x":0,"y":79000},{"id":"80","x":0,"y":80000},{"id":"81","x":0,"y":81000},{"id":"82","x":0,"y":82000},{"id":"83","x":0,"y":83000},{"id":"84","x":0,"y":84000},{"id":"85","x":0,"y":85000},{"id":"86","x":0,"y":86000},{"id":"87","x":0,"y":87000},{"id":"88","x":0,"y":88000},{"id":"89","x":0,"y":89000},{"id":"90","x":0,"y":90000},{"id":"91","x":0,"y":91000},{"id":"92","x":0,"y":92000},{"id":"93","x":0,"y":93000},{"id":"94","x":0,"y":94000},{"id":"95","x":0,"y":95000},{"id":"96","x":0,"y":96000},{"id":"97","x":0,"y":97000},{"id":"98","x":0,"y":98000},{"id":"99","x":0,"y":99000}]}\n'
 '\n'
 '## wide\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"positions":[{"id":"a","x":0,"y":0},{"id":"b","x":1000,"y":0}]}\n'
 '\n'
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nodes-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## column-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## column-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## space-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## space-high\n'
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
 '## missing-nodes\n'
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
 '## missing-spacing\n'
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
  'input': {'nodes': ['z', 'a', 'q'], 'columns': 2, 'spacing': 5},
  'expected': {'positions': [{'id': 'z', 'x': 0, 'y': 0},
                             {'id': 'a', 'x': 5, 'y': 0},
                             {'id': 'q', 'x': 0, 'y': 5}]},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'nodes': [], 'columns': 20, 'spacing': 1},
  'expected': {'positions': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'nodes': ['0',
                      '1',
                      '2',
                      '3',
                      '4',
                      '5',
                      '6',
                      '7',
                      '8',
                      '9',
                      '10',
                      '11',
                      '12',
                      '13',
                      '14',
                      '15',
                      '16',
                      '17',
                      '18',
                      '19',
                      '20',
                      '21',
                      '22',
                      '23',
                      '24',
                      '25',
                      '26',
                      '27',
                      '28',
                      '29',
                      '30',
                      '31',
                      '32',
                      '33',
                      '34',
                      '35',
                      '36',
                      '37',
                      '38',
                      '39',
                      '40',
                      '41',
                      '42',
                      '43',
                      '44',
                      '45',
                      '46',
                      '47',
                      '48',
                      '49',
                      '50',
                      '51',
                      '52',
                      '53',
                      '54',
                      '55',
                      '56',
                      '57',
                      '58',
                      '59',
                      '60',
                      '61',
                      '62',
                      '63',
                      '64',
                      '65',
                      '66',
                      '67',
                      '68',
                      '69',
                      '70',
                      '71',
                      '72',
                      '73',
                      '74',
                      '75',
                      '76',
                      '77',
                      '78',
                      '79',
                      '80',
                      '81',
                      '82',
                      '83',
                      '84',
                      '85',
                      '86',
                      '87',
                      '88',
                      '89',
                      '90',
                      '91',
                      '92',
                      '93',
                      '94',
                      '95',
                      '96',
                      '97',
                      '98',
                      '99'],
            'columns': 1,
            'spacing': 1000},
  'expected': {'positions': [{'id': '0', 'x': 0, 'y': 0},
                             {'id': '1', 'x': 0, 'y': 1000},
                             {'id': '2', 'x': 0, 'y': 2000},
                             {'id': '3', 'x': 0, 'y': 3000},
                             {'id': '4', 'x': 0, 'y': 4000},
                             {'id': '5', 'x': 0, 'y': 5000},
                             {'id': '6', 'x': 0, 'y': 6000},
                             {'id': '7', 'x': 0, 'y': 7000},
                             {'id': '8', 'x': 0, 'y': 8000},
                             {'id': '9', 'x': 0, 'y': 9000},
                             {'id': '10', 'x': 0, 'y': 10000},
                             {'id': '11', 'x': 0, 'y': 11000},
                             {'id': '12', 'x': 0, 'y': 12000},
                             {'id': '13', 'x': 0, 'y': 13000},
                             {'id': '14', 'x': 0, 'y': 14000},
                             {'id': '15', 'x': 0, 'y': 15000},
                             {'id': '16', 'x': 0, 'y': 16000},
                             {'id': '17', 'x': 0, 'y': 17000},
                             {'id': '18', 'x': 0, 'y': 18000},
                             {'id': '19', 'x': 0, 'y': 19000},
                             {'id': '20', 'x': 0, 'y': 20000},
                             {'id': '21', 'x': 0, 'y': 21000},
                             {'id': '22', 'x': 0, 'y': 22000},
                             {'id': '23', 'x': 0, 'y': 23000},
                             {'id': '24', 'x': 0, 'y': 24000},
                             {'id': '25', 'x': 0, 'y': 25000},
                             {'id': '26', 'x': 0, 'y': 26000},
                             {'id': '27', 'x': 0, 'y': 27000},
                             {'id': '28', 'x': 0, 'y': 28000},
                             {'id': '29', 'x': 0, 'y': 29000},
                             {'id': '30', 'x': 0, 'y': 30000},
                             {'id': '31', 'x': 0, 'y': 31000},
                             {'id': '32', 'x': 0, 'y': 32000},
                             {'id': '33', 'x': 0, 'y': 33000},
                             {'id': '34', 'x': 0, 'y': 34000},
                             {'id': '35', 'x': 0, 'y': 35000},
                             {'id': '36', 'x': 0, 'y': 36000},
                             {'id': '37', 'x': 0, 'y': 37000},
                             {'id': '38', 'x': 0, 'y': 38000},
                             {'id': '39', 'x': 0, 'y': 39000},
                             {'id': '40', 'x': 0, 'y': 40000},
                             {'id': '41', 'x': 0, 'y': 41000},
                             {'id': '42', 'x': 0, 'y': 42000},
                             {'id': '43', 'x': 0, 'y': 43000},
                             {'id': '44', 'x': 0, 'y': 44000},
                             {'id': '45', 'x': 0, 'y': 45000},
                             {'id': '46', 'x': 0, 'y': 46000},
                             {'id': '47', 'x': 0, 'y': 47000},
                             {'id': '48', 'x': 0, 'y': 48000},
                             {'id': '49', 'x': 0, 'y': 49000},
                             {'id': '50', 'x': 0, 'y': 50000},
                             {'id': '51', 'x': 0, 'y': 51000},
                             {'id': '52', 'x': 0, 'y': 52000},
                             {'id': '53', 'x': 0, 'y': 53000},
                             {'id': '54', 'x': 0, 'y': 54000},
                             {'id': '55', 'x': 0, 'y': 55000},
                             {'id': '56', 'x': 0, 'y': 56000},
                             {'id': '57', 'x': 0, 'y': 57000},
                             {'id': '58', 'x': 0, 'y': 58000},
                             {'id': '59', 'x': 0, 'y': 59000},
                             {'id': '60', 'x': 0, 'y': 60000},
                             {'id': '61', 'x': 0, 'y': 61000},
                             {'id': '62', 'x': 0, 'y': 62000},
                             {'id': '63', 'x': 0, 'y': 63000},
                             {'id': '64', 'x': 0, 'y': 64000},
                             {'id': '65', 'x': 0, 'y': 65000},
                             {'id': '66', 'x': 0, 'y': 66000},
                             {'id': '67', 'x': 0, 'y': 67000},
                             {'id': '68', 'x': 0, 'y': 68000},
                             {'id': '69', 'x': 0, 'y': 69000},
                             {'id': '70', 'x': 0, 'y': 70000},
                             {'id': '71', 'x': 0, 'y': 71000},
                             {'id': '72', 'x': 0, 'y': 72000},
                             {'id': '73', 'x': 0, 'y': 73000},
                             {'id': '74', 'x': 0, 'y': 74000},
                             {'id': '75', 'x': 0, 'y': 75000},
                             {'id': '76', 'x': 0, 'y': 76000},
                             {'id': '77', 'x': 0, 'y': 77000},
                             {'id': '78', 'x': 0, 'y': 78000},
                             {'id': '79', 'x': 0, 'y': 79000},
                             {'id': '80', 'x': 0, 'y': 80000},
                             {'id': '81', 'x': 0, 'y': 81000},
                             {'id': '82', 'x': 0, 'y': 82000},
                             {'id': '83', 'x': 0, 'y': 83000},
                             {'id': '84', 'x': 0, 'y': 84000},
                             {'id': '85', 'x': 0, 'y': 85000},
                             {'id': '86', 'x': 0, 'y': 86000},
                             {'id': '87', 'x': 0, 'y': 87000},
                             {'id': '88', 'x': 0, 'y': 88000},
                             {'id': '89', 'x': 0, 'y': 89000},
                             {'id': '90', 'x': 0, 'y': 90000},
                             {'id': '91', 'x': 0, 'y': 91000},
                             {'id': '92', 'x': 0, 'y': 92000},
                             {'id': '93', 'x': 0, 'y': 93000},
                             {'id': '94', 'x': 0, 'y': 94000},
                             {'id': '95', 'x': 0, 'y': 95000},
                             {'id': '96', 'x': 0, 'y': 96000},
                             {'id': '97', 'x': 0, 'y': 97000},
                             {'id': '98', 'x': 0, 'y': 98000},
                             {'id': '99', 'x': 0, 'y': 99000}]},
  'oracle': 'max'},
 {'id': 'wide',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'nodes': ['a', 'b'], 'columns': 20, 'spacing': 1000},
  'expected': {'positions': [{'id': 'a', 'x': 0, 'y': 0}, {'id': 'b', 'x': 1000, 'y': 0}]},
  'oracle': 'wide'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a', 'a'], 'columns': 1, 'spacing': 1},
  'oracle': 'sozlesme'},
 {'id': 'nodes-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['0',
                      '1',
                      '2',
                      '3',
                      '4',
                      '5',
                      '6',
                      '7',
                      '8',
                      '9',
                      '10',
                      '11',
                      '12',
                      '13',
                      '14',
                      '15',
                      '16',
                      '17',
                      '18',
                      '19',
                      '20',
                      '21',
                      '22',
                      '23',
                      '24',
                      '25',
                      '26',
                      '27',
                      '28',
                      '29',
                      '30',
                      '31',
                      '32',
                      '33',
                      '34',
                      '35',
                      '36',
                      '37',
                      '38',
                      '39',
                      '40',
                      '41',
                      '42',
                      '43',
                      '44',
                      '45',
                      '46',
                      '47',
                      '48',
                      '49',
                      '50',
                      '51',
                      '52',
                      '53',
                      '54',
                      '55',
                      '56',
                      '57',
                      '58',
                      '59',
                      '60',
                      '61',
                      '62',
                      '63',
                      '64',
                      '65',
                      '66',
                      '67',
                      '68',
                      '69',
                      '70',
                      '71',
                      '72',
                      '73',
                      '74',
                      '75',
                      '76',
                      '77',
                      '78',
                      '79',
                      '80',
                      '81',
                      '82',
                      '83',
                      '84',
                      '85',
                      '86',
                      '87',
                      '88',
                      '89',
                      '90',
                      '91',
                      '92',
                      '93',
                      '94',
                      '95',
                      '96',
                      '97',
                      '98',
                      '99',
                      '100'],
            'columns': 1,
            'spacing': 1},
  'oracle': 'sozlesme'},
 {'id': 'column-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': [], 'columns': 0, 'spacing': 1},
  'oracle': 'sozlesme'},
 {'id': 'column-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': [], 'columns': 21, 'spacing': 1},
  'oracle': 'sozlesme'},
 {'id': 'space-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': [], 'columns': 1, 'spacing': 0},
  'oracle': 'sozlesme'},
 {'id': 'space-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': [], 'columns': 1, 'spacing': 1001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': [], 'columns': True, 'spacing': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-nodes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'columns': 2, 'spacing': 5},
  'oracle': 'sozlesme'},
 {'id': 'missing-columns',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['z', 'a', 'q'], 'spacing': 5},
  'oracle': 'sozlesme'},
 {'id': 'missing-spacing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['z', 'a', 'q'], 'columns': 2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['z', 'a', 'q'], 'columns': 2, 'spacing': 5, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
