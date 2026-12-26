"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'form-field-schema'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Build object schema with required names in input order.'

GOVDE = ('# form-field-schema 0.1.0\n'
 'SP03 atomic function. {"fields":[{"name":string,"type":string,"required":boolean},...]} 0..100 fields '
 'unique name nonempty <=64, type string/integer/boolean, return '
 '{"schema":{"type":"object","properties":{name:{"type":type},...},"required":[names in input order when '
 'required],"additionalProperties":false}}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['fields'],
 'additionalProperties': False,
 'properties': {'fields': {'type': 'array',
                           'items': {'type': 'object',
                                     'required': ['name', 'type', 'required'],
                                     'additionalProperties': False,
                                     'properties': {'name': {'type': 'string',
                                                             'minLength': 1,
                                                             'maxLength': 64},
                                                    'type': {'enum': ['string', 'integer', 'boolean']},
                                                    'required': {'type': 'boolean'}}},
                           'minItems': 0,
                           'maxItems': 100,
                           'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['schema'],
 'additionalProperties': False,
 'properties': {'schema': {'type': 'object',
                           'required': ['type', 'properties', 'required', 'additionalProperties'],
                           'additionalProperties': False,
                           'properties': {'type': {'const': 'object'},
                                          'properties': {'type': 'object',
                                                         'maxProperties': 100,
                                                         'additionalProperties': {'type': 'object',
                                                                                  'required': ['type'],
                                                                                  'additionalProperties': False,
                                                                                  'properties': {'type': {'enum': ['string',
                                                                                                                   'integer',
                                                                                                                   'boolean']}}}},
                                          'required': {'type': 'array',
                                                       'items': {'type': 'string',
                                                                 'minLength': 1,
                                                                 'maxLength': 64},
                                                       'minItems': 0,
                                                       'maxItems': 100,
                                                       'uniqueItems': True},
                                          'additionalProperties': {'const': False}}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'mixed'

ORNEK_GECERSIZ = 'count'

OGRETI = 'Özellikler isim ve tip, required True kayıtlar girdi sırasıyla, additionalProperties false.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Özellikler isim ve tip, required True kayıtlar girdi '
 'sırasıyla, additionalProperties false. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Özellikler isim ve tip, required True kayıtlar girdi '
 'sırasıyla, additionalProperties false. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## mixed\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"schema":{"type":"object","properties":{"z":{"type":"integer"},"a":{"type":"string"},"b":{"type":"boolean"}},"required":["z","b"],"additionalProperties":false}}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"schema":{"type":"object","properties":{},"required":[],"additionalProperties":false}}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"schema":{"type":"object","properties":{"f00":{"type":"string"},"f01":{"type":"string"},"f02":{"type":"string"},"f03":{"type":"string"},"f04":{"type":"string"},"f05":{"type":"string"},"f06":{"type":"string"},"f07":{"type":"string"},"f08":{"type":"string"},"f09":{"type":"string"},"f10":{"type":"string"},"f11":{"type":"string"},"f12":{"type":"string"},"f13":{"type":"string"},"f14":{"type":"string"},"f15":{"type":"string"},"f16":{"type":"string"},"f17":{"type":"string"},"f18":{"type":"string"},"f19":{"type":"string"},"f20":{"type":"string"},"f21":{"type":"string"},"f22":{"type":"string"},"f23":{"type":"string"},"f24":{"type":"string"},"f25":{"type":"string"},"f26":{"type":"string"},"f27":{"type":"string"},"f28":{"type":"string"},"f29":{"type":"string"},"f30":{"type":"string"},"f31":{"type":"string"},"f32":{"type":"string"},"f33":{"type":"string"},"f34":{"type":"string"},"f35":{"type":"string"},"f36":{"type":"string"},"f37":{"type":"string"},"f38":{"type":"string"},"f39":{"type":"string"},"f40":{"type":"string"},"f41":{"type":"string"},"f42":{"type":"string"},"f43":{"type":"string"},"f44":{"type":"string"},"f45":{"type":"string"},"f46":{"type":"string"},"f47":{"type":"string"},"f48":{"type":"string"},"f49":{"type":"string"},"f50":{"type":"string"},"f51":{"type":"string"},"f52":{"type":"string"},"f53":{"type":"string"},"f54":{"type":"string"},"f55":{"type":"string"},"f56":{"type":"string"},"f57":{"type":"string"},"f58":{"type":"string"},"f59":{"type":"string"},"f60":{"type":"string"},"f61":{"type":"string"},"f62":{"type":"string"},"f63":{"type":"string"},"f64":{"type":"string"},"f65":{"type":"string"},"f66":{"type":"string"},"f67":{"type":"string"},"f68":{"type":"string"},"f69":{"type":"string"},"f70":{"type":"string"},"f71":{"type":"string"},"f72":{"type":"string"},"f73":{"type":"string"},"f74":{"type":"string"},"f75":{"type":"string"},"f76":{"type":"string"},"f77":{"type":"string"},"f78":{"type":"string"},"f79":{"type":"string"},"f80":{"type":"string"},"f81":{"type":"string"},"f82":{"type":"string"},"f83":{"type":"string"},"f84":{"type":"string"},"f85":{"type":"string"},"f86":{"type":"string"},"f87":{"type":"string"},"f88":{"type":"string"},"f89":{"type":"string"},"f90":{"type":"string"},"f91":{"type":"string"},"f92":{"type":"string"},"f93":{"type":"string"},"f94":{"type":"string"},"f95":{"type":"string"},"f96":{"type":"string"},"f97":{"type":"string"},"f98":{"type":"string"},"f99":{"type":"string"}},"required":["f00","f01","f02","f03","f04","f05","f06","f07","f08","f09","f10","f11","f12","f13","f14","f15","f16","f17","f18","f19","f20","f21","f22","f23","f24","f25","f26","f27","f28","f29","f30","f31","f32","f33","f34","f35","f36","f37","f38","f39","f40","f41","f42","f43","f44","f45","f46","f47","f48","f49","f50","f51","f52","f53","f54","f55","f56","f57","f58","f59","f60","f61","f62","f63","f64","f65","f66","f67","f68","f69","f70","f71","f72","f73","f74","f75","f76","f77","f78","f79","f80","f81","f82","f83","f84","f85","f86","f87","f88","f89","f90","f91","f92","f93","f94","f95","f96","f97","f98","f99"],"additionalProperties":false}}\n'
 '\n'
 '## max-name\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"schema":{"type":"object","properties":{"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé":{"type":"boolean"}},"required":["éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé"],"additionalProperties":false}}\n'
 '\n'
 '## all-optional\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"schema":{"type":"object","properties":{"A":{"type":"string"},"a":{"type":"string"}},"required":[],"additionalProperties":false}}\n'
 '\n'
 '## count\n'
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
 '## empty-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-type\n'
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
 '## name-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-field\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra-field\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-fields\n'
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

VEKTORLER = [{'id': 'mixed',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'fields': [{'name': 'z', 'type': 'integer', 'required': True},
                       {'name': 'a', 'type': 'string', 'required': False},
                       {'name': 'b', 'type': 'boolean', 'required': True}]},
  'expected': {'schema': {'type': 'object',
                          'properties': {'z': {'type': 'integer'},
                                         'a': {'type': 'string'},
                                         'b': {'type': 'boolean'}},
                          'required': ['z', 'b'],
                          'additionalProperties': False}},
  'oracle': 'mixed'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'fields': []},
  'expected': {'schema': {'type': 'object', 'properties': {}, 'required': [], 'additionalProperties': False}},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'f00', 'type': 'string', 'required': True},
                       {'name': 'f01', 'type': 'string', 'required': True},
                       {'name': 'f02', 'type': 'string', 'required': True},
                       {'name': 'f03', 'type': 'string', 'required': True},
                       {'name': 'f04', 'type': 'string', 'required': True},
                       {'name': 'f05', 'type': 'string', 'required': True},
                       {'name': 'f06', 'type': 'string', 'required': True},
                       {'name': 'f07', 'type': 'string', 'required': True},
                       {'name': 'f08', 'type': 'string', 'required': True},
                       {'name': 'f09', 'type': 'string', 'required': True},
                       {'name': 'f10', 'type': 'string', 'required': True},
                       {'name': 'f11', 'type': 'string', 'required': True},
                       {'name': 'f12', 'type': 'string', 'required': True},
                       {'name': 'f13', 'type': 'string', 'required': True},
                       {'name': 'f14', 'type': 'string', 'required': True},
                       {'name': 'f15', 'type': 'string', 'required': True},
                       {'name': 'f16', 'type': 'string', 'required': True},
                       {'name': 'f17', 'type': 'string', 'required': True},
                       {'name': 'f18', 'type': 'string', 'required': True},
                       {'name': 'f19', 'type': 'string', 'required': True},
                       {'name': 'f20', 'type': 'string', 'required': True},
                       {'name': 'f21', 'type': 'string', 'required': True},
                       {'name': 'f22', 'type': 'string', 'required': True},
                       {'name': 'f23', 'type': 'string', 'required': True},
                       {'name': 'f24', 'type': 'string', 'required': True},
                       {'name': 'f25', 'type': 'string', 'required': True},
                       {'name': 'f26', 'type': 'string', 'required': True},
                       {'name': 'f27', 'type': 'string', 'required': True},
                       {'name': 'f28', 'type': 'string', 'required': True},
                       {'name': 'f29', 'type': 'string', 'required': True},
                       {'name': 'f30', 'type': 'string', 'required': True},
                       {'name': 'f31', 'type': 'string', 'required': True},
                       {'name': 'f32', 'type': 'string', 'required': True},
                       {'name': 'f33', 'type': 'string', 'required': True},
                       {'name': 'f34', 'type': 'string', 'required': True},
                       {'name': 'f35', 'type': 'string', 'required': True},
                       {'name': 'f36', 'type': 'string', 'required': True},
                       {'name': 'f37', 'type': 'string', 'required': True},
                       {'name': 'f38', 'type': 'string', 'required': True},
                       {'name': 'f39', 'type': 'string', 'required': True},
                       {'name': 'f40', 'type': 'string', 'required': True},
                       {'name': 'f41', 'type': 'string', 'required': True},
                       {'name': 'f42', 'type': 'string', 'required': True},
                       {'name': 'f43', 'type': 'string', 'required': True},
                       {'name': 'f44', 'type': 'string', 'required': True},
                       {'name': 'f45', 'type': 'string', 'required': True},
                       {'name': 'f46', 'type': 'string', 'required': True},
                       {'name': 'f47', 'type': 'string', 'required': True},
                       {'name': 'f48', 'type': 'string', 'required': True},
                       {'name': 'f49', 'type': 'string', 'required': True},
                       {'name': 'f50', 'type': 'string', 'required': True},
                       {'name': 'f51', 'type': 'string', 'required': True},
                       {'name': 'f52', 'type': 'string', 'required': True},
                       {'name': 'f53', 'type': 'string', 'required': True},
                       {'name': 'f54', 'type': 'string', 'required': True},
                       {'name': 'f55', 'type': 'string', 'required': True},
                       {'name': 'f56', 'type': 'string', 'required': True},
                       {'name': 'f57', 'type': 'string', 'required': True},
                       {'name': 'f58', 'type': 'string', 'required': True},
                       {'name': 'f59', 'type': 'string', 'required': True},
                       {'name': 'f60', 'type': 'string', 'required': True},
                       {'name': 'f61', 'type': 'string', 'required': True},
                       {'name': 'f62', 'type': 'string', 'required': True},
                       {'name': 'f63', 'type': 'string', 'required': True},
                       {'name': 'f64', 'type': 'string', 'required': True},
                       {'name': 'f65', 'type': 'string', 'required': True},
                       {'name': 'f66', 'type': 'string', 'required': True},
                       {'name': 'f67', 'type': 'string', 'required': True},
                       {'name': 'f68', 'type': 'string', 'required': True},
                       {'name': 'f69', 'type': 'string', 'required': True},
                       {'name': 'f70', 'type': 'string', 'required': True},
                       {'name': 'f71', 'type': 'string', 'required': True},
                       {'name': 'f72', 'type': 'string', 'required': True},
                       {'name': 'f73', 'type': 'string', 'required': True},
                       {'name': 'f74', 'type': 'string', 'required': True},
                       {'name': 'f75', 'type': 'string', 'required': True},
                       {'name': 'f76', 'type': 'string', 'required': True},
                       {'name': 'f77', 'type': 'string', 'required': True},
                       {'name': 'f78', 'type': 'string', 'required': True},
                       {'name': 'f79', 'type': 'string', 'required': True},
                       {'name': 'f80', 'type': 'string', 'required': True},
                       {'name': 'f81', 'type': 'string', 'required': True},
                       {'name': 'f82', 'type': 'string', 'required': True},
                       {'name': 'f83', 'type': 'string', 'required': True},
                       {'name': 'f84', 'type': 'string', 'required': True},
                       {'name': 'f85', 'type': 'string', 'required': True},
                       {'name': 'f86', 'type': 'string', 'required': True},
                       {'name': 'f87', 'type': 'string', 'required': True},
                       {'name': 'f88', 'type': 'string', 'required': True},
                       {'name': 'f89', 'type': 'string', 'required': True},
                       {'name': 'f90', 'type': 'string', 'required': True},
                       {'name': 'f91', 'type': 'string', 'required': True},
                       {'name': 'f92', 'type': 'string', 'required': True},
                       {'name': 'f93', 'type': 'string', 'required': True},
                       {'name': 'f94', 'type': 'string', 'required': True},
                       {'name': 'f95', 'type': 'string', 'required': True},
                       {'name': 'f96', 'type': 'string', 'required': True},
                       {'name': 'f97', 'type': 'string', 'required': True},
                       {'name': 'f98', 'type': 'string', 'required': True},
                       {'name': 'f99', 'type': 'string', 'required': True}]},
  'expected': {'schema': {'type': 'object',
                          'properties': {'f00': {'type': 'string'},
                                         'f01': {'type': 'string'},
                                         'f02': {'type': 'string'},
                                         'f03': {'type': 'string'},
                                         'f04': {'type': 'string'},
                                         'f05': {'type': 'string'},
                                         'f06': {'type': 'string'},
                                         'f07': {'type': 'string'},
                                         'f08': {'type': 'string'},
                                         'f09': {'type': 'string'},
                                         'f10': {'type': 'string'},
                                         'f11': {'type': 'string'},
                                         'f12': {'type': 'string'},
                                         'f13': {'type': 'string'},
                                         'f14': {'type': 'string'},
                                         'f15': {'type': 'string'},
                                         'f16': {'type': 'string'},
                                         'f17': {'type': 'string'},
                                         'f18': {'type': 'string'},
                                         'f19': {'type': 'string'},
                                         'f20': {'type': 'string'},
                                         'f21': {'type': 'string'},
                                         'f22': {'type': 'string'},
                                         'f23': {'type': 'string'},
                                         'f24': {'type': 'string'},
                                         'f25': {'type': 'string'},
                                         'f26': {'type': 'string'},
                                         'f27': {'type': 'string'},
                                         'f28': {'type': 'string'},
                                         'f29': {'type': 'string'},
                                         'f30': {'type': 'string'},
                                         'f31': {'type': 'string'},
                                         'f32': {'type': 'string'},
                                         'f33': {'type': 'string'},
                                         'f34': {'type': 'string'},
                                         'f35': {'type': 'string'},
                                         'f36': {'type': 'string'},
                                         'f37': {'type': 'string'},
                                         'f38': {'type': 'string'},
                                         'f39': {'type': 'string'},
                                         'f40': {'type': 'string'},
                                         'f41': {'type': 'string'},
                                         'f42': {'type': 'string'},
                                         'f43': {'type': 'string'},
                                         'f44': {'type': 'string'},
                                         'f45': {'type': 'string'},
                                         'f46': {'type': 'string'},
                                         'f47': {'type': 'string'},
                                         'f48': {'type': 'string'},
                                         'f49': {'type': 'string'},
                                         'f50': {'type': 'string'},
                                         'f51': {'type': 'string'},
                                         'f52': {'type': 'string'},
                                         'f53': {'type': 'string'},
                                         'f54': {'type': 'string'},
                                         'f55': {'type': 'string'},
                                         'f56': {'type': 'string'},
                                         'f57': {'type': 'string'},
                                         'f58': {'type': 'string'},
                                         'f59': {'type': 'string'},
                                         'f60': {'type': 'string'},
                                         'f61': {'type': 'string'},
                                         'f62': {'type': 'string'},
                                         'f63': {'type': 'string'},
                                         'f64': {'type': 'string'},
                                         'f65': {'type': 'string'},
                                         'f66': {'type': 'string'},
                                         'f67': {'type': 'string'},
                                         'f68': {'type': 'string'},
                                         'f69': {'type': 'string'},
                                         'f70': {'type': 'string'},
                                         'f71': {'type': 'string'},
                                         'f72': {'type': 'string'},
                                         'f73': {'type': 'string'},
                                         'f74': {'type': 'string'},
                                         'f75': {'type': 'string'},
                                         'f76': {'type': 'string'},
                                         'f77': {'type': 'string'},
                                         'f78': {'type': 'string'},
                                         'f79': {'type': 'string'},
                                         'f80': {'type': 'string'},
                                         'f81': {'type': 'string'},
                                         'f82': {'type': 'string'},
                                         'f83': {'type': 'string'},
                                         'f84': {'type': 'string'},
                                         'f85': {'type': 'string'},
                                         'f86': {'type': 'string'},
                                         'f87': {'type': 'string'},
                                         'f88': {'type': 'string'},
                                         'f89': {'type': 'string'},
                                         'f90': {'type': 'string'},
                                         'f91': {'type': 'string'},
                                         'f92': {'type': 'string'},
                                         'f93': {'type': 'string'},
                                         'f94': {'type': 'string'},
                                         'f95': {'type': 'string'},
                                         'f96': {'type': 'string'},
                                         'f97': {'type': 'string'},
                                         'f98': {'type': 'string'},
                                         'f99': {'type': 'string'}},
                          'required': ['f00',
                                       'f01',
                                       'f02',
                                       'f03',
                                       'f04',
                                       'f05',
                                       'f06',
                                       'f07',
                                       'f08',
                                       'f09',
                                       'f10',
                                       'f11',
                                       'f12',
                                       'f13',
                                       'f14',
                                       'f15',
                                       'f16',
                                       'f17',
                                       'f18',
                                       'f19',
                                       'f20',
                                       'f21',
                                       'f22',
                                       'f23',
                                       'f24',
                                       'f25',
                                       'f26',
                                       'f27',
                                       'f28',
                                       'f29',
                                       'f30',
                                       'f31',
                                       'f32',
                                       'f33',
                                       'f34',
                                       'f35',
                                       'f36',
                                       'f37',
                                       'f38',
                                       'f39',
                                       'f40',
                                       'f41',
                                       'f42',
                                       'f43',
                                       'f44',
                                       'f45',
                                       'f46',
                                       'f47',
                                       'f48',
                                       'f49',
                                       'f50',
                                       'f51',
                                       'f52',
                                       'f53',
                                       'f54',
                                       'f55',
                                       'f56',
                                       'f57',
                                       'f58',
                                       'f59',
                                       'f60',
                                       'f61',
                                       'f62',
                                       'f63',
                                       'f64',
                                       'f65',
                                       'f66',
                                       'f67',
                                       'f68',
                                       'f69',
                                       'f70',
                                       'f71',
                                       'f72',
                                       'f73',
                                       'f74',
                                       'f75',
                                       'f76',
                                       'f77',
                                       'f78',
                                       'f79',
                                       'f80',
                                       'f81',
                                       'f82',
                                       'f83',
                                       'f84',
                                       'f85',
                                       'f86',
                                       'f87',
                                       'f88',
                                       'f89',
                                       'f90',
                                       'f91',
                                       'f92',
                                       'f93',
                                       'f94',
                                       'f95',
                                       'f96',
                                       'f97',
                                       'f98',
                                       'f99'],
                          'additionalProperties': False}},
  'oracle': 'max-count'},
 {'id': 'max-name',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                        'type': 'boolean',
                        'required': True}]},
  'expected': {'schema': {'type': 'object',
                          'properties': {'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé': {'type': 'boolean'}},
                          'required': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
                          'additionalProperties': False}},
  'oracle': 'max-name'},
 {'id': 'all-optional',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'fields': [{'name': 'A', 'type': 'string', 'required': False},
                       {'name': 'a', 'type': 'string', 'required': False}]},
  'expected': {'schema': {'type': 'object',
                          'properties': {'A': {'type': 'string'}, 'a': {'type': 'string'}},
                          'required': [],
                          'additionalProperties': False}},
  'oracle': 'all-optional'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'f00', 'type': 'string', 'required': False},
                       {'name': 'f01', 'type': 'string', 'required': False},
                       {'name': 'f02', 'type': 'string', 'required': False},
                       {'name': 'f03', 'type': 'string', 'required': False},
                       {'name': 'f04', 'type': 'string', 'required': False},
                       {'name': 'f05', 'type': 'string', 'required': False},
                       {'name': 'f06', 'type': 'string', 'required': False},
                       {'name': 'f07', 'type': 'string', 'required': False},
                       {'name': 'f08', 'type': 'string', 'required': False},
                       {'name': 'f09', 'type': 'string', 'required': False},
                       {'name': 'f10', 'type': 'string', 'required': False},
                       {'name': 'f11', 'type': 'string', 'required': False},
                       {'name': 'f12', 'type': 'string', 'required': False},
                       {'name': 'f13', 'type': 'string', 'required': False},
                       {'name': 'f14', 'type': 'string', 'required': False},
                       {'name': 'f15', 'type': 'string', 'required': False},
                       {'name': 'f16', 'type': 'string', 'required': False},
                       {'name': 'f17', 'type': 'string', 'required': False},
                       {'name': 'f18', 'type': 'string', 'required': False},
                       {'name': 'f19', 'type': 'string', 'required': False},
                       {'name': 'f20', 'type': 'string', 'required': False},
                       {'name': 'f21', 'type': 'string', 'required': False},
                       {'name': 'f22', 'type': 'string', 'required': False},
                       {'name': 'f23', 'type': 'string', 'required': False},
                       {'name': 'f24', 'type': 'string', 'required': False},
                       {'name': 'f25', 'type': 'string', 'required': False},
                       {'name': 'f26', 'type': 'string', 'required': False},
                       {'name': 'f27', 'type': 'string', 'required': False},
                       {'name': 'f28', 'type': 'string', 'required': False},
                       {'name': 'f29', 'type': 'string', 'required': False},
                       {'name': 'f30', 'type': 'string', 'required': False},
                       {'name': 'f31', 'type': 'string', 'required': False},
                       {'name': 'f32', 'type': 'string', 'required': False},
                       {'name': 'f33', 'type': 'string', 'required': False},
                       {'name': 'f34', 'type': 'string', 'required': False},
                       {'name': 'f35', 'type': 'string', 'required': False},
                       {'name': 'f36', 'type': 'string', 'required': False},
                       {'name': 'f37', 'type': 'string', 'required': False},
                       {'name': 'f38', 'type': 'string', 'required': False},
                       {'name': 'f39', 'type': 'string', 'required': False},
                       {'name': 'f40', 'type': 'string', 'required': False},
                       {'name': 'f41', 'type': 'string', 'required': False},
                       {'name': 'f42', 'type': 'string', 'required': False},
                       {'name': 'f43', 'type': 'string', 'required': False},
                       {'name': 'f44', 'type': 'string', 'required': False},
                       {'name': 'f45', 'type': 'string', 'required': False},
                       {'name': 'f46', 'type': 'string', 'required': False},
                       {'name': 'f47', 'type': 'string', 'required': False},
                       {'name': 'f48', 'type': 'string', 'required': False},
                       {'name': 'f49', 'type': 'string', 'required': False},
                       {'name': 'f50', 'type': 'string', 'required': False},
                       {'name': 'f51', 'type': 'string', 'required': False},
                       {'name': 'f52', 'type': 'string', 'required': False},
                       {'name': 'f53', 'type': 'string', 'required': False},
                       {'name': 'f54', 'type': 'string', 'required': False},
                       {'name': 'f55', 'type': 'string', 'required': False},
                       {'name': 'f56', 'type': 'string', 'required': False},
                       {'name': 'f57', 'type': 'string', 'required': False},
                       {'name': 'f58', 'type': 'string', 'required': False},
                       {'name': 'f59', 'type': 'string', 'required': False},
                       {'name': 'f60', 'type': 'string', 'required': False},
                       {'name': 'f61', 'type': 'string', 'required': False},
                       {'name': 'f62', 'type': 'string', 'required': False},
                       {'name': 'f63', 'type': 'string', 'required': False},
                       {'name': 'f64', 'type': 'string', 'required': False},
                       {'name': 'f65', 'type': 'string', 'required': False},
                       {'name': 'f66', 'type': 'string', 'required': False},
                       {'name': 'f67', 'type': 'string', 'required': False},
                       {'name': 'f68', 'type': 'string', 'required': False},
                       {'name': 'f69', 'type': 'string', 'required': False},
                       {'name': 'f70', 'type': 'string', 'required': False},
                       {'name': 'f71', 'type': 'string', 'required': False},
                       {'name': 'f72', 'type': 'string', 'required': False},
                       {'name': 'f73', 'type': 'string', 'required': False},
                       {'name': 'f74', 'type': 'string', 'required': False},
                       {'name': 'f75', 'type': 'string', 'required': False},
                       {'name': 'f76', 'type': 'string', 'required': False},
                       {'name': 'f77', 'type': 'string', 'required': False},
                       {'name': 'f78', 'type': 'string', 'required': False},
                       {'name': 'f79', 'type': 'string', 'required': False},
                       {'name': 'f80', 'type': 'string', 'required': False},
                       {'name': 'f81', 'type': 'string', 'required': False},
                       {'name': 'f82', 'type': 'string', 'required': False},
                       {'name': 'f83', 'type': 'string', 'required': False},
                       {'name': 'f84', 'type': 'string', 'required': False},
                       {'name': 'f85', 'type': 'string', 'required': False},
                       {'name': 'f86', 'type': 'string', 'required': False},
                       {'name': 'f87', 'type': 'string', 'required': False},
                       {'name': 'f88', 'type': 'string', 'required': False},
                       {'name': 'f89', 'type': 'string', 'required': False},
                       {'name': 'f90', 'type': 'string', 'required': False},
                       {'name': 'f91', 'type': 'string', 'required': False},
                       {'name': 'f92', 'type': 'string', 'required': False},
                       {'name': 'f93', 'type': 'string', 'required': False},
                       {'name': 'f94', 'type': 'string', 'required': False},
                       {'name': 'f95', 'type': 'string', 'required': False},
                       {'name': 'f96', 'type': 'string', 'required': False},
                       {'name': 'f97', 'type': 'string', 'required': False},
                       {'name': 'f98', 'type': 'string', 'required': False},
                       {'name': 'f99', 'type': 'string', 'required': False},
                       {'name': 'extra', 'type': 'string', 'required': False}]},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'x', 'type': 'string', 'required': True},
                       {'name': 'x', 'type': 'integer', 'required': False}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': '', 'type': 'string', 'required': True}]},
  'oracle': 'sozlesme'},
 {'id': 'long-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                        'type': 'string',
                        'required': True}]},
  'oracle': 'sozlesme'},
 {'id': 'bad-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'x', 'type': 'number', 'required': True}]},
  'oracle': 'sozlesme'},
 {'id': 'required-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'x', 'type': 'string', 'required': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'name-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 1, 'type': 'string', 'required': True}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-field',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'x', 'type': 'string'}]},
  'oracle': 'sozlesme'},
 {'id': 'extra-field',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'x', 'type': 'string', 'required': True, 'x': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [None]},
  'oracle': 'sozlesme'},
 {'id': 'missing-fields', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'fields': [{'name': 'z', 'type': 'integer', 'required': True},
                       {'name': 'a', 'type': 'string', 'required': False},
                       {'name': 'b', 'type': 'boolean', 'required': True}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
