"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'source-evidence-compare'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Source evidence compare.'

GOVDE = ('# source-evidence-compare 0.1.0\n'
 'SP03 atomic function. {"claims":[{"id":string,"value":string},...],"evidence":[same records,...]} each '
 '0..100 unique nonempty id <=64, values <=1024. Return '
 '{"matching":[string,...],"conflicting":[string,...],"missing":[string,...]} classify each claim by exact '
 'evidence id/value, lists in claim input order. No source credibility judgment.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['claims', 'evidence'],
 'additionalProperties': False,
 'properties': {'claims': {'type': 'array',
                           'items': {'type': 'object',
                                     'required': ['id', 'value'],
                                     'additionalProperties': False,
                                     'properties': {'id': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                                    'value': {'type': 'string',
                                                              'minLength': 0,
                                                              'maxLength': 1024}}},
                           'minItems': 0,
                           'maxItems': 100,
                           'uniqueItems': False},
                'evidence': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['id', 'value'],
                                       'additionalProperties': False,
                                       'properties': {'id': {'type': 'string',
                                                             'minLength': 1,
                                                             'maxLength': 64},
                                                      'value': {'type': 'string',
                                                                'minLength': 0,
                                                                'maxLength': 1024}}},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['matching', 'conflicting', 'missing'],
 'additionalProperties': False,
 'properties': {'matching': {'type': 'array',
                             'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': False},
                'conflicting': {'type': 'array',
                                'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                'minItems': 0,
                                'maxItems': 100,
                                'uniqueItems': False},
                'missing': {'type': 'array',
                            'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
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

ORNEK_GECERSIZ = 'claim-duplicate'

OGRETI = 'Classify each claim against keyed exact evidence string and preserve claim order.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Classify each claim against keyed exact evidence string '
 'and preserve claim order. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Classify each claim against keyed exact evidence string '
 'and preserve claim order. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"matching":["z","c"],"conflicting":["b"],"missing":["a"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"matching":[],"conflicting":[],"missing":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"matching":[],"conflicting":[],"missing":["0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","43","44","45","46","47","48","49","50","51","52","53","54","55","56","57","58","59","60","61","62","63","64","65","66","67","68","69","70","71","72","73","74","75","76","77","78","79","80","81","82","83","84","85","86","87","88","89","90","91","92","93","94","95","96","97","98","99"]}\n'
 '\n'
 '## exact\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"matching":[],"conflicting":["x"],"missing":[]}\n'
 '\n'
 '## claim-duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## evidence-duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-length\n'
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
 '## missing-claims\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-evidence\n'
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
  'input': {'claims': [{'id': 'z', 'value': '1'},
                       {'id': 'b', 'value': '2'},
                       {'id': 'a', 'value': '3'},
                       {'id': 'c', 'value': '4'}],
            'evidence': [{'id': 'c', 'value': '4'}, {'id': 'z', 'value': '1'}, {'id': 'b', 'value': 'X'}]},
  'expected': {'matching': ['z', 'c'], 'conflicting': ['b'], 'missing': ['a']},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'claims': [], 'evidence': []},
  'expected': {'matching': [], 'conflicting': [], 'missing': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'claims': [{'id': '0', 'value': 'X'},
                       {'id': '1', 'value': 'X'},
                       {'id': '2', 'value': 'X'},
                       {'id': '3', 'value': 'X'},
                       {'id': '4', 'value': 'X'},
                       {'id': '5', 'value': 'X'},
                       {'id': '6', 'value': 'X'},
                       {'id': '7', 'value': 'X'},
                       {'id': '8', 'value': 'X'},
                       {'id': '9', 'value': 'X'},
                       {'id': '10', 'value': 'X'},
                       {'id': '11', 'value': 'X'},
                       {'id': '12', 'value': 'X'},
                       {'id': '13', 'value': 'X'},
                       {'id': '14', 'value': 'X'},
                       {'id': '15', 'value': 'X'},
                       {'id': '16', 'value': 'X'},
                       {'id': '17', 'value': 'X'},
                       {'id': '18', 'value': 'X'},
                       {'id': '19', 'value': 'X'},
                       {'id': '20', 'value': 'X'},
                       {'id': '21', 'value': 'X'},
                       {'id': '22', 'value': 'X'},
                       {'id': '23', 'value': 'X'},
                       {'id': '24', 'value': 'X'},
                       {'id': '25', 'value': 'X'},
                       {'id': '26', 'value': 'X'},
                       {'id': '27', 'value': 'X'},
                       {'id': '28', 'value': 'X'},
                       {'id': '29', 'value': 'X'},
                       {'id': '30', 'value': 'X'},
                       {'id': '31', 'value': 'X'},
                       {'id': '32', 'value': 'X'},
                       {'id': '33', 'value': 'X'},
                       {'id': '34', 'value': 'X'},
                       {'id': '35', 'value': 'X'},
                       {'id': '36', 'value': 'X'},
                       {'id': '37', 'value': 'X'},
                       {'id': '38', 'value': 'X'},
                       {'id': '39', 'value': 'X'},
                       {'id': '40', 'value': 'X'},
                       {'id': '41', 'value': 'X'},
                       {'id': '42', 'value': 'X'},
                       {'id': '43', 'value': 'X'},
                       {'id': '44', 'value': 'X'},
                       {'id': '45', 'value': 'X'},
                       {'id': '46', 'value': 'X'},
                       {'id': '47', 'value': 'X'},
                       {'id': '48', 'value': 'X'},
                       {'id': '49', 'value': 'X'},
                       {'id': '50', 'value': 'X'},
                       {'id': '51', 'value': 'X'},
                       {'id': '52', 'value': 'X'},
                       {'id': '53', 'value': 'X'},
                       {'id': '54', 'value': 'X'},
                       {'id': '55', 'value': 'X'},
                       {'id': '56', 'value': 'X'},
                       {'id': '57', 'value': 'X'},
                       {'id': '58', 'value': 'X'},
                       {'id': '59', 'value': 'X'},
                       {'id': '60', 'value': 'X'},
                       {'id': '61', 'value': 'X'},
                       {'id': '62', 'value': 'X'},
                       {'id': '63', 'value': 'X'},
                       {'id': '64', 'value': 'X'},
                       {'id': '65', 'value': 'X'},
                       {'id': '66', 'value': 'X'},
                       {'id': '67', 'value': 'X'},
                       {'id': '68', 'value': 'X'},
                       {'id': '69', 'value': 'X'},
                       {'id': '70', 'value': 'X'},
                       {'id': '71', 'value': 'X'},
                       {'id': '72', 'value': 'X'},
                       {'id': '73', 'value': 'X'},
                       {'id': '74', 'value': 'X'},
                       {'id': '75', 'value': 'X'},
                       {'id': '76', 'value': 'X'},
                       {'id': '77', 'value': 'X'},
                       {'id': '78', 'value': 'X'},
                       {'id': '79', 'value': 'X'},
                       {'id': '80', 'value': 'X'},
                       {'id': '81', 'value': 'X'},
                       {'id': '82', 'value': 'X'},
                       {'id': '83', 'value': 'X'},
                       {'id': '84', 'value': 'X'},
                       {'id': '85', 'value': 'X'},
                       {'id': '86', 'value': 'X'},
                       {'id': '87', 'value': 'X'},
                       {'id': '88', 'value': 'X'},
                       {'id': '89', 'value': 'X'},
                       {'id': '90', 'value': 'X'},
                       {'id': '91', 'value': 'X'},
                       {'id': '92', 'value': 'X'},
                       {'id': '93', 'value': 'X'},
                       {'id': '94', 'value': 'X'},
                       {'id': '95', 'value': 'X'},
                       {'id': '96', 'value': 'X'},
                       {'id': '97', 'value': 'X'},
                       {'id': '98', 'value': 'X'},
                       {'id': '99', 'value': 'X'}],
            'evidence': []},
  'expected': {'matching': [],
               'conflicting': [],
               'missing': ['0',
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
                           '99']},
  'oracle': 'max'},
 {'id': 'exact',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'claims': [{'id': 'x', 'value': ' A '}], 'evidence': [{'id': 'x', 'value': 'A'}]},
  'expected': {'matching': [], 'conflicting': ['x'], 'missing': []},
  'oracle': 'exact'},
 {'id': 'claim-duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [{'id': 'x', 'value': ''}, {'id': 'x', 'value': ''}], 'evidence': []},
  'oracle': 'sozlesme'},
 {'id': 'evidence-duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [], 'evidence': [{'id': 'x', 'value': ''}, {'id': 'x', 'value': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'id-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [{'id': '', 'value': ''}], 'evidence': []},
  'oracle': 'sozlesme'},
 {'id': 'value-length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [{'id': 'x',
                        'value': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}],
            'evidence': []},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [{'id': '0', 'value': ''},
                       {'id': '1', 'value': ''},
                       {'id': '2', 'value': ''},
                       {'id': '3', 'value': ''},
                       {'id': '4', 'value': ''},
                       {'id': '5', 'value': ''},
                       {'id': '6', 'value': ''},
                       {'id': '7', 'value': ''},
                       {'id': '8', 'value': ''},
                       {'id': '9', 'value': ''},
                       {'id': '10', 'value': ''},
                       {'id': '11', 'value': ''},
                       {'id': '12', 'value': ''},
                       {'id': '13', 'value': ''},
                       {'id': '14', 'value': ''},
                       {'id': '15', 'value': ''},
                       {'id': '16', 'value': ''},
                       {'id': '17', 'value': ''},
                       {'id': '18', 'value': ''},
                       {'id': '19', 'value': ''},
                       {'id': '20', 'value': ''},
                       {'id': '21', 'value': ''},
                       {'id': '22', 'value': ''},
                       {'id': '23', 'value': ''},
                       {'id': '24', 'value': ''},
                       {'id': '25', 'value': ''},
                       {'id': '26', 'value': ''},
                       {'id': '27', 'value': ''},
                       {'id': '28', 'value': ''},
                       {'id': '29', 'value': ''},
                       {'id': '30', 'value': ''},
                       {'id': '31', 'value': ''},
                       {'id': '32', 'value': ''},
                       {'id': '33', 'value': ''},
                       {'id': '34', 'value': ''},
                       {'id': '35', 'value': ''},
                       {'id': '36', 'value': ''},
                       {'id': '37', 'value': ''},
                       {'id': '38', 'value': ''},
                       {'id': '39', 'value': ''},
                       {'id': '40', 'value': ''},
                       {'id': '41', 'value': ''},
                       {'id': '42', 'value': ''},
                       {'id': '43', 'value': ''},
                       {'id': '44', 'value': ''},
                       {'id': '45', 'value': ''},
                       {'id': '46', 'value': ''},
                       {'id': '47', 'value': ''},
                       {'id': '48', 'value': ''},
                       {'id': '49', 'value': ''},
                       {'id': '50', 'value': ''},
                       {'id': '51', 'value': ''},
                       {'id': '52', 'value': ''},
                       {'id': '53', 'value': ''},
                       {'id': '54', 'value': ''},
                       {'id': '55', 'value': ''},
                       {'id': '56', 'value': ''},
                       {'id': '57', 'value': ''},
                       {'id': '58', 'value': ''},
                       {'id': '59', 'value': ''},
                       {'id': '60', 'value': ''},
                       {'id': '61', 'value': ''},
                       {'id': '62', 'value': ''},
                       {'id': '63', 'value': ''},
                       {'id': '64', 'value': ''},
                       {'id': '65', 'value': ''},
                       {'id': '66', 'value': ''},
                       {'id': '67', 'value': ''},
                       {'id': '68', 'value': ''},
                       {'id': '69', 'value': ''},
                       {'id': '70', 'value': ''},
                       {'id': '71', 'value': ''},
                       {'id': '72', 'value': ''},
                       {'id': '73', 'value': ''},
                       {'id': '74', 'value': ''},
                       {'id': '75', 'value': ''},
                       {'id': '76', 'value': ''},
                       {'id': '77', 'value': ''},
                       {'id': '78', 'value': ''},
                       {'id': '79', 'value': ''},
                       {'id': '80', 'value': ''},
                       {'id': '81', 'value': ''},
                       {'id': '82', 'value': ''},
                       {'id': '83', 'value': ''},
                       {'id': '84', 'value': ''},
                       {'id': '85', 'value': ''},
                       {'id': '86', 'value': ''},
                       {'id': '87', 'value': ''},
                       {'id': '88', 'value': ''},
                       {'id': '89', 'value': ''},
                       {'id': '90', 'value': ''},
                       {'id': '91', 'value': ''},
                       {'id': '92', 'value': ''},
                       {'id': '93', 'value': ''},
                       {'id': '94', 'value': ''},
                       {'id': '95', 'value': ''},
                       {'id': '96', 'value': ''},
                       {'id': '97', 'value': ''},
                       {'id': '98', 'value': ''},
                       {'id': '99', 'value': ''},
                       {'id': '100', 'value': ''}],
            'evidence': []},
  'oracle': 'sozlesme'},
 {'id': 'missing-claims',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'evidence': [{'id': 'c', 'value': '4'}, {'id': 'z', 'value': '1'}, {'id': 'b', 'value': 'X'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-evidence',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [{'id': 'z', 'value': '1'},
                       {'id': 'b', 'value': '2'},
                       {'id': 'a', 'value': '3'},
                       {'id': 'c', 'value': '4'}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'claims': [{'id': 'z', 'value': '1'},
                       {'id': 'b', 'value': '2'},
                       {'id': 'a', 'value': '3'},
                       {'id': 'c', 'value': '4'}],
            'evidence': [{'id': 'c', 'value': '4'}, {'id': 'z', 'value': '1'}, {'id': 'b', 'value': 'X'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
