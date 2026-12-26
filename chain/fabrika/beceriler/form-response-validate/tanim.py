"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'form-response-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Check required form answers in required-field order.'

GOVDE = ('# form-response-validate 0.1.0\n'
 'SP03 atomic function. {"required":[string,...],"answers":object} required unique nonempty names <=64 chars '
 'max 100; answers string keys and string values <=1024 chars max 100. Return '
 '{"missing":[string,...],"valid":boolean} required keys absent or exact empty value, missing in required '
 'order.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['required', 'answers'],
 'additionalProperties': False,
 'properties': {'required': {'type': 'array',
                             'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': True},
                'answers': {'type': 'object',
                            'maxProperties': 100,
                            'additionalProperties': {'type': 'string', 'minLength': 0, 'maxLength': 1024}}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['missing', 'valid'],
 'additionalProperties': False,
 'properties': {'missing': {'type': 'array',
                            'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                            'minItems': 0,
                            'maxItems': 100,
                            'uniqueItems': True},
                'valid': {'type': 'boolean'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'missing'

ORNEK_GECERSIZ = 'required-over-count'

OGRETI = 'Eksik anahtar veya tam boş değer eksik sayılır; sıra required dizisi.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Eksik anahtar veya tam boş değer eksik sayılır; sıra '
 'required dizisi. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Eksik anahtar veya tam boş değer eksik sayılır; sıra '
 'required dizisi. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## missing\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"missing":["a","c"],"valid":false}\n'
 '\n'
 '## valid\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"missing":[],"valid":true}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"missing":[],"valid":true}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"missing":[],"valid":true}\n'
 '\n'
 '## max-length\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"missing":[],"valid":true}\n'
 '\n'
 '## spaces\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"missing":[],"valid":true}\n'
 '\n'
 '## case\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"missing":["A"],"valid":false}\n'
 '\n'
 '## order\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"missing":["z","a"],"valid":false}\n'
 '\n'
 '## required-over-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## answers-over-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-required\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-required\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-value\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## required-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## answers-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-required\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-answers\n'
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

VEKTORLER = [{'id': 'missing',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'required': ['b', 'a', 'c'], 'answers': {'a': '', 'b': 'ok'}},
  'expected': {'missing': ['a', 'c'], 'valid': False},
  'oracle': 'missing'},
 {'id': 'valid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'required': ['x'], 'answers': {'x': 'yes', 'extra': 'any'}},
  'expected': {'missing': [], 'valid': True},
  'oracle': 'valid'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'required': [], 'answers': {}},
  'expected': {'missing': [], 'valid': True},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'required': ['k00',
                         'k01',
                         'k02',
                         'k03',
                         'k04',
                         'k05',
                         'k06',
                         'k07',
                         'k08',
                         'k09',
                         'k10',
                         'k11',
                         'k12',
                         'k13',
                         'k14',
                         'k15',
                         'k16',
                         'k17',
                         'k18',
                         'k19',
                         'k20',
                         'k21',
                         'k22',
                         'k23',
                         'k24',
                         'k25',
                         'k26',
                         'k27',
                         'k28',
                         'k29',
                         'k30',
                         'k31',
                         'k32',
                         'k33',
                         'k34',
                         'k35',
                         'k36',
                         'k37',
                         'k38',
                         'k39',
                         'k40',
                         'k41',
                         'k42',
                         'k43',
                         'k44',
                         'k45',
                         'k46',
                         'k47',
                         'k48',
                         'k49',
                         'k50',
                         'k51',
                         'k52',
                         'k53',
                         'k54',
                         'k55',
                         'k56',
                         'k57',
                         'k58',
                         'k59',
                         'k60',
                         'k61',
                         'k62',
                         'k63',
                         'k64',
                         'k65',
                         'k66',
                         'k67',
                         'k68',
                         'k69',
                         'k70',
                         'k71',
                         'k72',
                         'k73',
                         'k74',
                         'k75',
                         'k76',
                         'k77',
                         'k78',
                         'k79',
                         'k80',
                         'k81',
                         'k82',
                         'k83',
                         'k84',
                         'k85',
                         'k86',
                         'k87',
                         'k88',
                         'k89',
                         'k90',
                         'k91',
                         'k92',
                         'k93',
                         'k94',
                         'k95',
                         'k96',
                         'k97',
                         'k98',
                         'k99'],
            'answers': {'k00': 'x',
                        'k01': 'x',
                        'k02': 'x',
                        'k03': 'x',
                        'k04': 'x',
                        'k05': 'x',
                        'k06': 'x',
                        'k07': 'x',
                        'k08': 'x',
                        'k09': 'x',
                        'k10': 'x',
                        'k11': 'x',
                        'k12': 'x',
                        'k13': 'x',
                        'k14': 'x',
                        'k15': 'x',
                        'k16': 'x',
                        'k17': 'x',
                        'k18': 'x',
                        'k19': 'x',
                        'k20': 'x',
                        'k21': 'x',
                        'k22': 'x',
                        'k23': 'x',
                        'k24': 'x',
                        'k25': 'x',
                        'k26': 'x',
                        'k27': 'x',
                        'k28': 'x',
                        'k29': 'x',
                        'k30': 'x',
                        'k31': 'x',
                        'k32': 'x',
                        'k33': 'x',
                        'k34': 'x',
                        'k35': 'x',
                        'k36': 'x',
                        'k37': 'x',
                        'k38': 'x',
                        'k39': 'x',
                        'k40': 'x',
                        'k41': 'x',
                        'k42': 'x',
                        'k43': 'x',
                        'k44': 'x',
                        'k45': 'x',
                        'k46': 'x',
                        'k47': 'x',
                        'k48': 'x',
                        'k49': 'x',
                        'k50': 'x',
                        'k51': 'x',
                        'k52': 'x',
                        'k53': 'x',
                        'k54': 'x',
                        'k55': 'x',
                        'k56': 'x',
                        'k57': 'x',
                        'k58': 'x',
                        'k59': 'x',
                        'k60': 'x',
                        'k61': 'x',
                        'k62': 'x',
                        'k63': 'x',
                        'k64': 'x',
                        'k65': 'x',
                        'k66': 'x',
                        'k67': 'x',
                        'k68': 'x',
                        'k69': 'x',
                        'k70': 'x',
                        'k71': 'x',
                        'k72': 'x',
                        'k73': 'x',
                        'k74': 'x',
                        'k75': 'x',
                        'k76': 'x',
                        'k77': 'x',
                        'k78': 'x',
                        'k79': 'x',
                        'k80': 'x',
                        'k81': 'x',
                        'k82': 'x',
                        'k83': 'x',
                        'k84': 'x',
                        'k85': 'x',
                        'k86': 'x',
                        'k87': 'x',
                        'k88': 'x',
                        'k89': 'x',
                        'k90': 'x',
                        'k91': 'x',
                        'k92': 'x',
                        'k93': 'x',
                        'k94': 'x',
                        'k95': 'x',
                        'k96': 'x',
                        'k97': 'x',
                        'k98': 'x',
                        'k99': 'x'}},
  'expected': {'missing': [], 'valid': True},
  'oracle': 'max-count'},
 {'id': 'max-length',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'required': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
            'answers': {'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé': 'vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv'}},
  'expected': {'missing': [], 'valid': True},
  'oracle': 'max-length'},
 {'id': 'spaces',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'required': ['x'], 'answers': {'x': ' '}},
  'expected': {'missing': [], 'valid': True},
  'oracle': 'spaces'},
 {'id': 'case',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'required': ['A'], 'answers': {'a': 'yes'}},
  'expected': {'missing': ['A'], 'valid': False},
  'oracle': 'case'},
 {'id': 'order',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'required': ['z', 'a'], 'answers': {}},
  'expected': {'missing': ['z', 'a'], 'valid': False},
  'oracle': 'order'},
 {'id': 'required-over-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': ['k00',
                         'k01',
                         'k02',
                         'k03',
                         'k04',
                         'k05',
                         'k06',
                         'k07',
                         'k08',
                         'k09',
                         'k10',
                         'k11',
                         'k12',
                         'k13',
                         'k14',
                         'k15',
                         'k16',
                         'k17',
                         'k18',
                         'k19',
                         'k20',
                         'k21',
                         'k22',
                         'k23',
                         'k24',
                         'k25',
                         'k26',
                         'k27',
                         'k28',
                         'k29',
                         'k30',
                         'k31',
                         'k32',
                         'k33',
                         'k34',
                         'k35',
                         'k36',
                         'k37',
                         'k38',
                         'k39',
                         'k40',
                         'k41',
                         'k42',
                         'k43',
                         'k44',
                         'k45',
                         'k46',
                         'k47',
                         'k48',
                         'k49',
                         'k50',
                         'k51',
                         'k52',
                         'k53',
                         'k54',
                         'k55',
                         'k56',
                         'k57',
                         'k58',
                         'k59',
                         'k60',
                         'k61',
                         'k62',
                         'k63',
                         'k64',
                         'k65',
                         'k66',
                         'k67',
                         'k68',
                         'k69',
                         'k70',
                         'k71',
                         'k72',
                         'k73',
                         'k74',
                         'k75',
                         'k76',
                         'k77',
                         'k78',
                         'k79',
                         'k80',
                         'k81',
                         'k82',
                         'k83',
                         'k84',
                         'k85',
                         'k86',
                         'k87',
                         'k88',
                         'k89',
                         'k90',
                         'k91',
                         'k92',
                         'k93',
                         'k94',
                         'k95',
                         'k96',
                         'k97',
                         'k98',
                         'k99',
                         'extra'],
            'answers': {}},
  'oracle': 'sozlesme'},
 {'id': 'answers-over-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': [],
            'answers': {'k00': '',
                        'k01': '',
                        'k02': '',
                        'k03': '',
                        'k04': '',
                        'k05': '',
                        'k06': '',
                        'k07': '',
                        'k08': '',
                        'k09': '',
                        'k10': '',
                        'k11': '',
                        'k12': '',
                        'k13': '',
                        'k14': '',
                        'k15': '',
                        'k16': '',
                        'k17': '',
                        'k18': '',
                        'k19': '',
                        'k20': '',
                        'k21': '',
                        'k22': '',
                        'k23': '',
                        'k24': '',
                        'k25': '',
                        'k26': '',
                        'k27': '',
                        'k28': '',
                        'k29': '',
                        'k30': '',
                        'k31': '',
                        'k32': '',
                        'k33': '',
                        'k34': '',
                        'k35': '',
                        'k36': '',
                        'k37': '',
                        'k38': '',
                        'k39': '',
                        'k40': '',
                        'k41': '',
                        'k42': '',
                        'k43': '',
                        'k44': '',
                        'k45': '',
                        'k46': '',
                        'k47': '',
                        'k48': '',
                        'k49': '',
                        'k50': '',
                        'k51': '',
                        'k52': '',
                        'k53': '',
                        'k54': '',
                        'k55': '',
                        'k56': '',
                        'k57': '',
                        'k58': '',
                        'k59': '',
                        'k60': '',
                        'k61': '',
                        'k62': '',
                        'k63': '',
                        'k64': '',
                        'k65': '',
                        'k66': '',
                        'k67': '',
                        'k68': '',
                        'k69': '',
                        'k70': '',
                        'k71': '',
                        'k72': '',
                        'k73': '',
                        'k74': '',
                        'k75': '',
                        'k76': '',
                        'k77': '',
                        'k78': '',
                        'k79': '',
                        'k80': '',
                        'k81': '',
                        'k82': '',
                        'k83': '',
                        'k84': '',
                        'k85': '',
                        'k86': '',
                        'k87': '',
                        'k88': '',
                        'k89': '',
                        'k90': '',
                        'k91': '',
                        'k92': '',
                        'k93': '',
                        'k94': '',
                        'k95': '',
                        'k96': '',
                        'k97': '',
                        'k98': '',
                        'k99': '',
                        'extra': ''}},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': ['x', 'x'], 'answers': {}},
  'oracle': 'sozlesme'},
 {'id': 'empty-required',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': [''], 'answers': {}},
  'oracle': 'sozlesme'},
 {'id': 'long-required',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'], 'answers': {}},
  'oracle': 'sozlesme'},
 {'id': 'long-value',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': [],
            'answers': {'x': 'vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv'}},
  'oracle': 'sozlesme'},
 {'id': 'value-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': [], 'answers': {'x': 1}},
  'oracle': 'sozlesme'},
 {'id': 'required-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': [1], 'answers': {}},
  'oracle': 'sozlesme'},
 {'id': 'answers-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': [], 'answers': []},
  'oracle': 'sozlesme'},
 {'id': 'missing-required',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'answers': {'a': '', 'b': 'ok'}},
  'oracle': 'sozlesme'},
 {'id': 'missing-answers',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': ['b', 'a', 'c']},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'required': ['b', 'a', 'c'], 'answers': {'a': '', 'b': 'ok'}, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
