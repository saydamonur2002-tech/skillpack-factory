"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'openapi-schema-build'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Openapi schema build.'

GOVDE = ('# openapi-schema-build 0.1.0\n'
 'SP03 atomic function. '
 '{"title":string,"version":string,"routes":[{"path":string,"method":string,"operation_id":string},...]} '
 'title/version nonempty<=128; routes<=100 unique path/method and operation_id nonempty<=128; path starts '
 "'/' no whitespace <=128; methods get,post,put,patch,delete. Return "
 '{"openapi":{"openapi":"3.1.0","info":{"title":string,"version":string},"paths":{path:{method:{"operationId":id,"responses":{"200":{"description":"OK"}}}}}}}.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['title', 'version', 'routes'],
 'additionalProperties': False,
 'properties': {'title': {'type': 'string', 'minLength': 1, 'maxLength': 128},
                'version': {'type': 'string', 'minLength': 1, 'maxLength': 128},
                'routes': {'type': 'array',
                           'items': {'type': 'object',
                                     'required': ['path', 'method', 'operation_id'],
                                     'additionalProperties': False,
                                     'properties': {'path': {'type': 'string', 'pattern': '^/[^\\s]{0,127}$'},
                                                    'method': {'enum': ['get',
                                                                        'post',
                                                                        'put',
                                                                        'patch',
                                                                        'delete']},
                                                    'operation_id': {'type': 'string',
                                                                     'minLength': 1,
                                                                     'maxLength': 128}}},
                           'minItems': 0,
                           'maxItems': 100,
                           'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['openapi'],
 'additionalProperties': False,
 'properties': {'openapi': {'type': 'object',
                            'required': ['openapi', 'info', 'paths'],
                            'additionalProperties': False,
                            'properties': {'openapi': {'const': '3.1.0'},
                                           'info': {'type': 'object',
                                                    'required': ['title', 'version'],
                                                    'additionalProperties': False,
                                                    'properties': {'title': {'type': 'string',
                                                                             'minLength': 1,
                                                                             'maxLength': 128},
                                                                   'version': {'type': 'string',
                                                                               'minLength': 1,
                                                                               'maxLength': 128}}},
                                           'paths': {'type': 'object'}}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'path'

OGRETI = 'Construct OpenAPI 3.1 schema with exact operation/response maps.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Construct OpenAPI 3.1 schema with exact '
 'operation/response maps. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Construct OpenAPI 3.1 schema with exact '
 'operation/response maps. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"openapi":{"openapi":"3.1.0","info":{"title":"SYN","version":"v1"},"paths":{"/x":{"get":{"operationId":"g","responses":{"200":{"description":"OK"}}},"post":{"operationId":"p","responses":{"200":{"description":"OK"}}}},"/y":{"delete":{"operationId":"d","responses":{"200":{"description":"OK"}}}}}}}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"openapi":{"openapi":"3.1.0","info":{"title":"x","version":"y"},"paths":{}}}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"openapi":{"openapi":"3.1.0","info":{"title":"tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt","version":"vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv"},"paths":{"/0":{"put":{"operationId":"o0","responses":{"200":{"description":"OK"}}}},"/1":{"put":{"operationId":"o1","responses":{"200":{"description":"OK"}}}},"/2":{"put":{"operationId":"o2","responses":{"200":{"description":"OK"}}}},"/3":{"put":{"operationId":"o3","responses":{"200":{"description":"OK"}}}},"/4":{"put":{"operationId":"o4","responses":{"200":{"description":"OK"}}}},"/5":{"put":{"operationId":"o5","responses":{"200":{"description":"OK"}}}},"/6":{"put":{"operationId":"o6","responses":{"200":{"description":"OK"}}}},"/7":{"put":{"operationId":"o7","responses":{"200":{"description":"OK"}}}},"/8":{"put":{"operationId":"o8","responses":{"200":{"description":"OK"}}}},"/9":{"put":{"operationId":"o9","responses":{"200":{"description":"OK"}}}},"/10":{"put":{"operationId":"o10","responses":{"200":{"description":"OK"}}}},"/11":{"put":{"operationId":"o11","responses":{"200":{"description":"OK"}}}},"/12":{"put":{"operationId":"o12","responses":{"200":{"description":"OK"}}}},"/13":{"put":{"operationId":"o13","responses":{"200":{"description":"OK"}}}},"/14":{"put":{"operationId":"o14","responses":{"200":{"description":"OK"}}}},"/15":{"put":{"operationId":"o15","responses":{"200":{"description":"OK"}}}},"/16":{"put":{"operationId":"o16","responses":{"200":{"description":"OK"}}}},"/17":{"put":{"operationId":"o17","responses":{"200":{"description":"OK"}}}},"/18":{"put":{"operationId":"o18","responses":{"200":{"description":"OK"}}}},"/19":{"put":{"operationId":"o19","responses":{"200":{"description":"OK"}}}},"/20":{"put":{"operationId":"o20","responses":{"200":{"description":"OK"}}}},"/21":{"put":{"operationId":"o21","responses":{"200":{"description":"OK"}}}},"/22":{"put":{"operationId":"o22","responses":{"200":{"description":"OK"}}}},"/23":{"put":{"operationId":"o23","responses":{"200":{"description":"OK"}}}},"/24":{"put":{"operationId":"o24","responses":{"200":{"description":"OK"}}}},"/25":{"put":{"operationId":"o25","responses":{"200":{"description":"OK"}}}},"/26":{"put":{"operationId":"o26","responses":{"200":{"description":"OK"}}}},"/27":{"put":{"operationId":"o27","responses":{"200":{"description":"OK"}}}},"/28":{"put":{"operationId":"o28","responses":{"200":{"description":"OK"}}}},"/29":{"put":{"operationId":"o29","responses":{"200":{"description":"OK"}}}},"/30":{"put":{"operationId":"o30","responses":{"200":{"description":"OK"}}}},"/31":{"put":{"operationId":"o31","responses":{"200":{"description":"OK"}}}},"/32":{"put":{"operationId":"o32","responses":{"200":{"description":"OK"}}}},"/33":{"put":{"operationId":"o33","responses":{"200":{"description":"OK"}}}},"/34":{"put":{"operationId":"o34","responses":{"200":{"description":"OK"}}}},"/35":{"put":{"operationId":"o35","responses":{"200":{"description":"OK"}}}},"/36":{"put":{"operationId":"o36","responses":{"200":{"description":"OK"}}}},"/37":{"put":{"operationId":"o37","responses":{"200":{"description":"OK"}}}},"/38":{"put":{"operationId":"o38","responses":{"200":{"description":"OK"}}}},"/39":{"put":{"operationId":"o39","responses":{"200":{"description":"OK"}}}},"/40":{"put":{"operationId":"o40","responses":{"200":{"description":"OK"}}}},"/41":{"put":{"operationId":"o41","responses":{"200":{"description":"OK"}}}},"/42":{"put":{"operationId":"o42","responses":{"200":{"description":"OK"}}}},"/43":{"put":{"operationId":"o43","responses":{"200":{"description":"OK"}}}},"/44":{"put":{"operationId":"o44","responses":{"200":{"description":"OK"}}}},"/45":{"put":{"operationId":"o45","responses":{"200":{"description":"OK"}}}},"/46":{"put":{"operationId":"o46","responses":{"200":{"description":"OK"}}}},"/47":{"put":{"operationId":"o47","responses":{"200":{"description":"OK"}}}},"/48":{"put":{"operationId":"o48","responses":{"200":{"description":"OK"}}}},"/49":{"put":{"operationId":"o49","responses":{"200":{"description":"OK"}}}},"/50":{"put":{"operationId":"o50","responses":{"200":{"description":"OK"}}}},"/51":{"put":{"operationId":"o51","responses":{"200":{"description":"OK"}}}},"/52":{"put":{"operationId":"o52","responses":{"200":{"description":"OK"}}}},"/53":{"put":{"operationId":"o53","responses":{"200":{"description":"OK"}}}},"/54":{"put":{"operationId":"o54","responses":{"200":{"description":"OK"}}}},"/55":{"put":{"operationId":"o55","responses":{"200":{"description":"OK"}}}},"/56":{"put":{"operationId":"o56","responses":{"200":{"description":"OK"}}}},"/57":{"put":{"operationId":"o57","responses":{"200":{"description":"OK"}}}},"/58":{"put":{"operationId":"o58","responses":{"200":{"description":"OK"}}}},"/59":{"put":{"operationId":"o59","responses":{"200":{"description":"OK"}}}},"/60":{"put":{"operationId":"o60","responses":{"200":{"description":"OK"}}}},"/61":{"put":{"operationId":"o61","responses":{"200":{"description":"OK"}}}},"/62":{"put":{"operationId":"o62","responses":{"200":{"description":"OK"}}}},"/63":{"put":{"operationId":"o63","responses":{"200":{"description":"OK"}}}},"/64":{"put":{"operationId":"o64","responses":{"200":{"description":"OK"}}}},"/65":{"put":{"operationId":"o65","responses":{"200":{"description":"OK"}}}},"/66":{"put":{"operationId":"o66","responses":{"200":{"description":"OK"}}}},"/67":{"put":{"operationId":"o67","responses":{"200":{"description":"OK"}}}},"/68":{"put":{"operationId":"o68","responses":{"200":{"description":"OK"}}}},"/69":{"put":{"operationId":"o69","responses":{"200":{"description":"OK"}}}},"/70":{"put":{"operationId":"o70","responses":{"200":{"description":"OK"}}}},"/71":{"put":{"operationId":"o71","responses":{"200":{"description":"OK"}}}},"/72":{"put":{"operationId":"o72","responses":{"200":{"description":"OK"}}}},"/73":{"put":{"operationId":"o73","responses":{"200":{"description":"OK"}}}},"/74":{"put":{"operationId":"o74","responses":{"200":{"description":"OK"}}}},"/75":{"put":{"operationId":"o75","responses":{"200":{"description":"OK"}}}},"/76":{"put":{"operationId":"o76","responses":{"200":{"description":"OK"}}}},"/77":{"put":{"operationId":"o77","responses":{"200":{"description":"OK"}}}},"/78":{"put":{"operationId":"o78","responses":{"200":{"description":"OK"}}}},"/79":{"put":{"operationId":"o79","responses":{"200":{"description":"OK"}}}},"/80":{"put":{"operationId":"o80","responses":{"200":{"description":"OK"}}}},"/81":{"put":{"operationId":"o81","responses":{"200":{"description":"OK"}}}},"/82":{"put":{"operationId":"o82","responses":{"200":{"description":"OK"}}}},"/83":{"put":{"operationId":"o83","responses":{"200":{"description":"OK"}}}},"/84":{"put":{"operationId":"o84","responses":{"200":{"description":"OK"}}}},"/85":{"put":{"operationId":"o85","responses":{"200":{"description":"OK"}}}},"/86":{"put":{"operationId":"o86","responses":{"200":{"description":"OK"}}}},"/87":{"put":{"operationId":"o87","responses":{"200":{"description":"OK"}}}},"/88":{"put":{"operationId":"o88","responses":{"200":{"description":"OK"}}}},"/89":{"put":{"operationId":"o89","responses":{"200":{"description":"OK"}}}},"/90":{"put":{"operationId":"o90","responses":{"200":{"description":"OK"}}}},"/91":{"put":{"operationId":"o91","responses":{"200":{"description":"OK"}}}},"/92":{"put":{"operationId":"o92","responses":{"200":{"description":"OK"}}}},"/93":{"put":{"operationId":"o93","responses":{"200":{"description":"OK"}}}},"/94":{"put":{"operationId":"o94","responses":{"200":{"description":"OK"}}}},"/95":{"put":{"operationId":"o95","responses":{"200":{"description":"OK"}}}},"/96":{"put":{"operationId":"o96","responses":{"200":{"description":"OK"}}}},"/97":{"put":{"operationId":"o97","responses":{"200":{"description":"OK"}}}},"/98":{"put":{"operationId":"o98","responses":{"200":{"description":"OK"}}}},"/99":{"put":{"operationId":"o99","responses":{"200":{"description":"OK"}}}}}}}\n'
 '\n'
 '## root\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"openapi":{"openapi":"3.1.0","info":{"title":"x","version":"y"},"paths":{"/":{"patch":{"operationId":"x","responses":{"200":{"description":"OK"}}}}}}}\n'
 '\n'
 '## path\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## space\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## method\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## operation-repeat\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## route-repeat\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-title\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-title\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-version\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-routes\n'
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
  'input': {'title': 'SYN',
            'version': 'v1',
            'routes': [{'path': '/x', 'method': 'get', 'operation_id': 'g'},
                       {'path': '/x', 'method': 'post', 'operation_id': 'p'},
                       {'path': '/y', 'method': 'delete', 'operation_id': 'd'}]},
  'expected': {'openapi': {'openapi': '3.1.0',
                           'info': {'title': 'SYN', 'version': 'v1'},
                           'paths': {'/x': {'get': {'operationId': 'g',
                                                    'responses': {'200': {'description': 'OK'}}},
                                            'post': {'operationId': 'p',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/y': {'delete': {'operationId': 'd',
                                                       'responses': {'200': {'description': 'OK'}}}}}}},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'title': 'x', 'version': 'y', 'routes': []},
  'expected': {'openapi': {'openapi': '3.1.0', 'info': {'title': 'x', 'version': 'y'}, 'paths': {}}},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'title': 'tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt',
            'version': 'vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv',
            'routes': [{'path': '/0', 'method': 'put', 'operation_id': 'o0'},
                       {'path': '/1', 'method': 'put', 'operation_id': 'o1'},
                       {'path': '/2', 'method': 'put', 'operation_id': 'o2'},
                       {'path': '/3', 'method': 'put', 'operation_id': 'o3'},
                       {'path': '/4', 'method': 'put', 'operation_id': 'o4'},
                       {'path': '/5', 'method': 'put', 'operation_id': 'o5'},
                       {'path': '/6', 'method': 'put', 'operation_id': 'o6'},
                       {'path': '/7', 'method': 'put', 'operation_id': 'o7'},
                       {'path': '/8', 'method': 'put', 'operation_id': 'o8'},
                       {'path': '/9', 'method': 'put', 'operation_id': 'o9'},
                       {'path': '/10', 'method': 'put', 'operation_id': 'o10'},
                       {'path': '/11', 'method': 'put', 'operation_id': 'o11'},
                       {'path': '/12', 'method': 'put', 'operation_id': 'o12'},
                       {'path': '/13', 'method': 'put', 'operation_id': 'o13'},
                       {'path': '/14', 'method': 'put', 'operation_id': 'o14'},
                       {'path': '/15', 'method': 'put', 'operation_id': 'o15'},
                       {'path': '/16', 'method': 'put', 'operation_id': 'o16'},
                       {'path': '/17', 'method': 'put', 'operation_id': 'o17'},
                       {'path': '/18', 'method': 'put', 'operation_id': 'o18'},
                       {'path': '/19', 'method': 'put', 'operation_id': 'o19'},
                       {'path': '/20', 'method': 'put', 'operation_id': 'o20'},
                       {'path': '/21', 'method': 'put', 'operation_id': 'o21'},
                       {'path': '/22', 'method': 'put', 'operation_id': 'o22'},
                       {'path': '/23', 'method': 'put', 'operation_id': 'o23'},
                       {'path': '/24', 'method': 'put', 'operation_id': 'o24'},
                       {'path': '/25', 'method': 'put', 'operation_id': 'o25'},
                       {'path': '/26', 'method': 'put', 'operation_id': 'o26'},
                       {'path': '/27', 'method': 'put', 'operation_id': 'o27'},
                       {'path': '/28', 'method': 'put', 'operation_id': 'o28'},
                       {'path': '/29', 'method': 'put', 'operation_id': 'o29'},
                       {'path': '/30', 'method': 'put', 'operation_id': 'o30'},
                       {'path': '/31', 'method': 'put', 'operation_id': 'o31'},
                       {'path': '/32', 'method': 'put', 'operation_id': 'o32'},
                       {'path': '/33', 'method': 'put', 'operation_id': 'o33'},
                       {'path': '/34', 'method': 'put', 'operation_id': 'o34'},
                       {'path': '/35', 'method': 'put', 'operation_id': 'o35'},
                       {'path': '/36', 'method': 'put', 'operation_id': 'o36'},
                       {'path': '/37', 'method': 'put', 'operation_id': 'o37'},
                       {'path': '/38', 'method': 'put', 'operation_id': 'o38'},
                       {'path': '/39', 'method': 'put', 'operation_id': 'o39'},
                       {'path': '/40', 'method': 'put', 'operation_id': 'o40'},
                       {'path': '/41', 'method': 'put', 'operation_id': 'o41'},
                       {'path': '/42', 'method': 'put', 'operation_id': 'o42'},
                       {'path': '/43', 'method': 'put', 'operation_id': 'o43'},
                       {'path': '/44', 'method': 'put', 'operation_id': 'o44'},
                       {'path': '/45', 'method': 'put', 'operation_id': 'o45'},
                       {'path': '/46', 'method': 'put', 'operation_id': 'o46'},
                       {'path': '/47', 'method': 'put', 'operation_id': 'o47'},
                       {'path': '/48', 'method': 'put', 'operation_id': 'o48'},
                       {'path': '/49', 'method': 'put', 'operation_id': 'o49'},
                       {'path': '/50', 'method': 'put', 'operation_id': 'o50'},
                       {'path': '/51', 'method': 'put', 'operation_id': 'o51'},
                       {'path': '/52', 'method': 'put', 'operation_id': 'o52'},
                       {'path': '/53', 'method': 'put', 'operation_id': 'o53'},
                       {'path': '/54', 'method': 'put', 'operation_id': 'o54'},
                       {'path': '/55', 'method': 'put', 'operation_id': 'o55'},
                       {'path': '/56', 'method': 'put', 'operation_id': 'o56'},
                       {'path': '/57', 'method': 'put', 'operation_id': 'o57'},
                       {'path': '/58', 'method': 'put', 'operation_id': 'o58'},
                       {'path': '/59', 'method': 'put', 'operation_id': 'o59'},
                       {'path': '/60', 'method': 'put', 'operation_id': 'o60'},
                       {'path': '/61', 'method': 'put', 'operation_id': 'o61'},
                       {'path': '/62', 'method': 'put', 'operation_id': 'o62'},
                       {'path': '/63', 'method': 'put', 'operation_id': 'o63'},
                       {'path': '/64', 'method': 'put', 'operation_id': 'o64'},
                       {'path': '/65', 'method': 'put', 'operation_id': 'o65'},
                       {'path': '/66', 'method': 'put', 'operation_id': 'o66'},
                       {'path': '/67', 'method': 'put', 'operation_id': 'o67'},
                       {'path': '/68', 'method': 'put', 'operation_id': 'o68'},
                       {'path': '/69', 'method': 'put', 'operation_id': 'o69'},
                       {'path': '/70', 'method': 'put', 'operation_id': 'o70'},
                       {'path': '/71', 'method': 'put', 'operation_id': 'o71'},
                       {'path': '/72', 'method': 'put', 'operation_id': 'o72'},
                       {'path': '/73', 'method': 'put', 'operation_id': 'o73'},
                       {'path': '/74', 'method': 'put', 'operation_id': 'o74'},
                       {'path': '/75', 'method': 'put', 'operation_id': 'o75'},
                       {'path': '/76', 'method': 'put', 'operation_id': 'o76'},
                       {'path': '/77', 'method': 'put', 'operation_id': 'o77'},
                       {'path': '/78', 'method': 'put', 'operation_id': 'o78'},
                       {'path': '/79', 'method': 'put', 'operation_id': 'o79'},
                       {'path': '/80', 'method': 'put', 'operation_id': 'o80'},
                       {'path': '/81', 'method': 'put', 'operation_id': 'o81'},
                       {'path': '/82', 'method': 'put', 'operation_id': 'o82'},
                       {'path': '/83', 'method': 'put', 'operation_id': 'o83'},
                       {'path': '/84', 'method': 'put', 'operation_id': 'o84'},
                       {'path': '/85', 'method': 'put', 'operation_id': 'o85'},
                       {'path': '/86', 'method': 'put', 'operation_id': 'o86'},
                       {'path': '/87', 'method': 'put', 'operation_id': 'o87'},
                       {'path': '/88', 'method': 'put', 'operation_id': 'o88'},
                       {'path': '/89', 'method': 'put', 'operation_id': 'o89'},
                       {'path': '/90', 'method': 'put', 'operation_id': 'o90'},
                       {'path': '/91', 'method': 'put', 'operation_id': 'o91'},
                       {'path': '/92', 'method': 'put', 'operation_id': 'o92'},
                       {'path': '/93', 'method': 'put', 'operation_id': 'o93'},
                       {'path': '/94', 'method': 'put', 'operation_id': 'o94'},
                       {'path': '/95', 'method': 'put', 'operation_id': 'o95'},
                       {'path': '/96', 'method': 'put', 'operation_id': 'o96'},
                       {'path': '/97', 'method': 'put', 'operation_id': 'o97'},
                       {'path': '/98', 'method': 'put', 'operation_id': 'o98'},
                       {'path': '/99', 'method': 'put', 'operation_id': 'o99'}]},
  'expected': {'openapi': {'openapi': '3.1.0',
                           'info': {'title': 'tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt',
                                    'version': 'vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv'},
                           'paths': {'/0': {'put': {'operationId': 'o0',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/1': {'put': {'operationId': 'o1',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/2': {'put': {'operationId': 'o2',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/3': {'put': {'operationId': 'o3',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/4': {'put': {'operationId': 'o4',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/5': {'put': {'operationId': 'o5',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/6': {'put': {'operationId': 'o6',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/7': {'put': {'operationId': 'o7',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/8': {'put': {'operationId': 'o8',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/9': {'put': {'operationId': 'o9',
                                                    'responses': {'200': {'description': 'OK'}}}},
                                     '/10': {'put': {'operationId': 'o10',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/11': {'put': {'operationId': 'o11',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/12': {'put': {'operationId': 'o12',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/13': {'put': {'operationId': 'o13',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/14': {'put': {'operationId': 'o14',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/15': {'put': {'operationId': 'o15',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/16': {'put': {'operationId': 'o16',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/17': {'put': {'operationId': 'o17',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/18': {'put': {'operationId': 'o18',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/19': {'put': {'operationId': 'o19',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/20': {'put': {'operationId': 'o20',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/21': {'put': {'operationId': 'o21',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/22': {'put': {'operationId': 'o22',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/23': {'put': {'operationId': 'o23',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/24': {'put': {'operationId': 'o24',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/25': {'put': {'operationId': 'o25',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/26': {'put': {'operationId': 'o26',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/27': {'put': {'operationId': 'o27',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/28': {'put': {'operationId': 'o28',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/29': {'put': {'operationId': 'o29',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/30': {'put': {'operationId': 'o30',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/31': {'put': {'operationId': 'o31',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/32': {'put': {'operationId': 'o32',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/33': {'put': {'operationId': 'o33',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/34': {'put': {'operationId': 'o34',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/35': {'put': {'operationId': 'o35',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/36': {'put': {'operationId': 'o36',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/37': {'put': {'operationId': 'o37',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/38': {'put': {'operationId': 'o38',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/39': {'put': {'operationId': 'o39',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/40': {'put': {'operationId': 'o40',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/41': {'put': {'operationId': 'o41',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/42': {'put': {'operationId': 'o42',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/43': {'put': {'operationId': 'o43',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/44': {'put': {'operationId': 'o44',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/45': {'put': {'operationId': 'o45',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/46': {'put': {'operationId': 'o46',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/47': {'put': {'operationId': 'o47',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/48': {'put': {'operationId': 'o48',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/49': {'put': {'operationId': 'o49',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/50': {'put': {'operationId': 'o50',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/51': {'put': {'operationId': 'o51',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/52': {'put': {'operationId': 'o52',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/53': {'put': {'operationId': 'o53',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/54': {'put': {'operationId': 'o54',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/55': {'put': {'operationId': 'o55',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/56': {'put': {'operationId': 'o56',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/57': {'put': {'operationId': 'o57',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/58': {'put': {'operationId': 'o58',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/59': {'put': {'operationId': 'o59',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/60': {'put': {'operationId': 'o60',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/61': {'put': {'operationId': 'o61',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/62': {'put': {'operationId': 'o62',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/63': {'put': {'operationId': 'o63',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/64': {'put': {'operationId': 'o64',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/65': {'put': {'operationId': 'o65',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/66': {'put': {'operationId': 'o66',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/67': {'put': {'operationId': 'o67',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/68': {'put': {'operationId': 'o68',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/69': {'put': {'operationId': 'o69',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/70': {'put': {'operationId': 'o70',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/71': {'put': {'operationId': 'o71',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/72': {'put': {'operationId': 'o72',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/73': {'put': {'operationId': 'o73',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/74': {'put': {'operationId': 'o74',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/75': {'put': {'operationId': 'o75',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/76': {'put': {'operationId': 'o76',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/77': {'put': {'operationId': 'o77',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/78': {'put': {'operationId': 'o78',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/79': {'put': {'operationId': 'o79',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/80': {'put': {'operationId': 'o80',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/81': {'put': {'operationId': 'o81',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/82': {'put': {'operationId': 'o82',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/83': {'put': {'operationId': 'o83',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/84': {'put': {'operationId': 'o84',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/85': {'put': {'operationId': 'o85',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/86': {'put': {'operationId': 'o86',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/87': {'put': {'operationId': 'o87',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/88': {'put': {'operationId': 'o88',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/89': {'put': {'operationId': 'o89',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/90': {'put': {'operationId': 'o90',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/91': {'put': {'operationId': 'o91',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/92': {'put': {'operationId': 'o92',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/93': {'put': {'operationId': 'o93',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/94': {'put': {'operationId': 'o94',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/95': {'put': {'operationId': 'o95',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/96': {'put': {'operationId': 'o96',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/97': {'put': {'operationId': 'o97',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/98': {'put': {'operationId': 'o98',
                                                     'responses': {'200': {'description': 'OK'}}}},
                                     '/99': {'put': {'operationId': 'o99',
                                                     'responses': {'200': {'description': 'OK'}}}}}}},
  'oracle': 'max'},
 {'id': 'root',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'title': 'x', 'version': 'y', 'routes': [{'path': '/', 'method': 'patch', 'operation_id': 'x'}]},
  'expected': {'openapi': {'openapi': '3.1.0',
                           'info': {'title': 'x', 'version': 'y'},
                           'paths': {'/': {'patch': {'operationId': 'x',
                                                     'responses': {'200': {'description': 'OK'}}}}}}},
  'oracle': 'root'},
 {'id': 'path',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'x', 'version': 'y', 'routes': [{'path': 'x', 'method': 'get', 'operation_id': 'a'}]},
  'oracle': 'sozlesme'},
 {'id': 'space',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'x', 'version': 'y', 'routes': [{'path': '/a b', 'method': 'get', 'operation_id': 'a'}]},
  'oracle': 'sozlesme'},
 {'id': 'method',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'x', 'version': 'y', 'routes': [{'path': '/x', 'method': 'GET', 'operation_id': 'a'}]},
  'oracle': 'sozlesme'},
 {'id': 'operation-repeat',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'x',
            'version': 'y',
            'routes': [{'path': '/x', 'method': 'get', 'operation_id': 'a'},
                       {'path': '/y', 'method': 'get', 'operation_id': 'a'}]},
  'oracle': 'sozlesme'},
 {'id': 'route-repeat',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'x',
            'version': 'y',
            'routes': [{'path': '/x', 'method': 'get', 'operation_id': 'a'},
                       {'path': '/x', 'method': 'get', 'operation_id': 'b'}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-title',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': '', 'version': 'y', 'routes': []},
  'oracle': 'sozlesme'},
 {'id': 'missing-title',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'version': 'v1',
            'routes': [{'path': '/x', 'method': 'get', 'operation_id': 'g'},
                       {'path': '/x', 'method': 'post', 'operation_id': 'p'},
                       {'path': '/y', 'method': 'delete', 'operation_id': 'd'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-version',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'SYN',
            'routes': [{'path': '/x', 'method': 'get', 'operation_id': 'g'},
                       {'path': '/x', 'method': 'post', 'operation_id': 'p'},
                       {'path': '/y', 'method': 'delete', 'operation_id': 'd'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-routes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'SYN', 'version': 'v1'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'title': 'SYN',
            'version': 'v1',
            'routes': [{'path': '/x', 'method': 'get', 'operation_id': 'g'},
                       {'path': '/x', 'method': 'post', 'operation_id': 'p'},
                       {'path': '/y', 'method': 'delete', 'operation_id': 'd'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
