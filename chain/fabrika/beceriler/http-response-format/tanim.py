"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'http-response-format'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Format normalized HTTP response metadata.'

GOVDE = ('# http-response-format 0.1.0\n'
 'SP03 atomic function. {"status":integer,"headers":[{"name":string,"value":string},...],"body":string} '
 'status 100..599; headers 0..100 unique case-insensitive name /^[A-Za-z0-9-]+$/ max 64, values <=512 ASCII '
 'printable incl space, no CR/LF, body UTF-8 text <=4096. Return '
 '{"response":{"status":integer,"headers":[{"name":lowercase string,"value":string},...],"body":string}} '
 'header order preserved. No header serialization ambiguity, no IO.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['status', 'headers', 'body'],
 'additionalProperties': False,
 'properties': {'status': {'type': 'integer', 'minimum': 100, 'maximum': 599},
                'headers': {'type': 'array',
                            'items': {'type': 'object',
                                      'required': ['name', 'value'],
                                      'additionalProperties': False,
                                      'properties': {'name': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 64,
                                                              'pattern': '^[A-Za-z0-9-]+$'},
                                                     'value': {'type': 'string',
                                                               'maxLength': 512,
                                                               'pattern': '^[ -~]*$'}}},
                            'minItems': 0,
                            'maxItems': 100,
                            'uniqueItems': False},
                'body': {'type': 'string', 'minLength': 0, 'maxLength': 4096}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['response'],
 'additionalProperties': False,
 'properties': {'response': {'type': 'object',
                             'required': ['status', 'headers', 'body'],
                             'additionalProperties': False,
                             'properties': {'status': {'type': 'integer', 'minimum': 100, 'maximum': 599},
                                            'headers': {'type': 'array',
                                                        'items': {'type': 'object',
                                                                  'required': ['name', 'value'],
                                                                  'additionalProperties': False,
                                                                  'properties': {'name': {'type': 'string',
                                                                                          'minLength': 1,
                                                                                          'maxLength': 64,
                                                                                          'pattern': '^[A-Za-z0-9-]+$'},
                                                                                 'value': {'type': 'string',
                                                                                           'maxLength': 512,
                                                                                           'pattern': '^[ '
                                                                                                      '-~]*$'}}},
                                                        'minItems': 0,
                                                        'maxItems': 100,
                                                        'uniqueItems': False},
                                            'body': {'type': 'string', 'minLength': 0, 'maxLength': 4096}}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'status-low-out'

OGRETI = ('ASCII başlık adı case-insensitive benzersiz; değer printable ASCII; gövde Unicode. Başlık isimleri küçük '
 'harf, değerler ve sıra korunur.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. ASCII başlık adı case-insensitive benzersiz; değer '
 'printable ASCII; gövde Unicode. Başlık isimleri küçük harf, değerler ve sıra korunur. Beklenen vektörler '
 'üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. ASCII başlık adı case-insensitive benzersiz; değer '
 'printable ASCII; gövde Unicode. Başlık isimleri küçük harf, değerler ve sıra korunur. Beklenen vektörler '
 'üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"response":{"status":200,"headers":[{"name":"content-type","value":"text/plain"},{"name":"x-test","value":" '
 'a "}],"body":"abc"}}\n'
 '\n'
 '## status-low\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"response":{"status":100,"headers":[],"body":""}}\n'
 '\n'
 '## status-high\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"response":{"status":599,"headers":[],"body":""}}\n'
 '\n'
 '## header-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"response":{"status":200,"headers":[{"name":"x-00","value":"v"},{"name":"x-01","value":"v"},{"name":"x-02","value":"v"},{"name":"x-03","value":"v"},{"name":"x-04","value":"v"},{"name":"x-05","value":"v"},{"name":"x-06","value":"v"},{"name":"x-07","value":"v"},{"name":"x-08","value":"v"},{"name":"x-09","value":"v"},{"name":"x-10","value":"v"},{"name":"x-11","value":"v"},{"name":"x-12","value":"v"},{"name":"x-13","value":"v"},{"name":"x-14","value":"v"},{"name":"x-15","value":"v"},{"name":"x-16","value":"v"},{"name":"x-17","value":"v"},{"name":"x-18","value":"v"},{"name":"x-19","value":"v"},{"name":"x-20","value":"v"},{"name":"x-21","value":"v"},{"name":"x-22","value":"v"},{"name":"x-23","value":"v"},{"name":"x-24","value":"v"},{"name":"x-25","value":"v"},{"name":"x-26","value":"v"},{"name":"x-27","value":"v"},{"name":"x-28","value":"v"},{"name":"x-29","value":"v"},{"name":"x-30","value":"v"},{"name":"x-31","value":"v"},{"name":"x-32","value":"v"},{"name":"x-33","value":"v"},{"name":"x-34","value":"v"},{"name":"x-35","value":"v"},{"name":"x-36","value":"v"},{"name":"x-37","value":"v"},{"name":"x-38","value":"v"},{"name":"x-39","value":"v"},{"name":"x-40","value":"v"},{"name":"x-41","value":"v"},{"name":"x-42","value":"v"},{"name":"x-43","value":"v"},{"name":"x-44","value":"v"},{"name":"x-45","value":"v"},{"name":"x-46","value":"v"},{"name":"x-47","value":"v"},{"name":"x-48","value":"v"},{"name":"x-49","value":"v"},{"name":"x-50","value":"v"},{"name":"x-51","value":"v"},{"name":"x-52","value":"v"},{"name":"x-53","value":"v"},{"name":"x-54","value":"v"},{"name":"x-55","value":"v"},{"name":"x-56","value":"v"},{"name":"x-57","value":"v"},{"name":"x-58","value":"v"},{"name":"x-59","value":"v"},{"name":"x-60","value":"v"},{"name":"x-61","value":"v"},{"name":"x-62","value":"v"},{"name":"x-63","value":"v"},{"name":"x-64","value":"v"},{"name":"x-65","value":"v"},{"name":"x-66","value":"v"},{"name":"x-67","value":"v"},{"name":"x-68","value":"v"},{"name":"x-69","value":"v"},{"name":"x-70","value":"v"},{"name":"x-71","value":"v"},{"name":"x-72","value":"v"},{"name":"x-73","value":"v"},{"name":"x-74","value":"v"},{"name":"x-75","value":"v"},{"name":"x-76","value":"v"},{"name":"x-77","value":"v"},{"name":"x-78","value":"v"},{"name":"x-79","value":"v"},{"name":"x-80","value":"v"},{"name":"x-81","value":"v"},{"name":"x-82","value":"v"},{"name":"x-83","value":"v"},{"name":"x-84","value":"v"},{"name":"x-85","value":"v"},{"name":"x-86","value":"v"},{"name":"x-87","value":"v"},{"name":"x-88","value":"v"},{"name":"x-89","value":"v"},{"name":"x-90","value":"v"},{"name":"x-91","value":"v"},{"name":"x-92","value":"v"},{"name":"x-93","value":"v"},{"name":"x-94","value":"v"},{"name":"x-95","value":"v"},{"name":"x-96","value":"v"},{"name":"x-97","value":"v"},{"name":"x-98","value":"v"},{"name":"x-99","value":"v"}],"body":""}}\n'
 '\n'
 '## header-length\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"response":{"status":200,"headers":[{"name":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","value":"                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                '
 '"}],"body":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé"}}\n'
 '\n'
 '## unicode-length\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"response":{"status":200,"headers":[{"name":"content-length","value":"4"}],"body":"éé"}}\n'
 '\n'
 '## empty-header-value\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"response":{"status":200,"headers":[{"name":"x","value":""}],"body":""}}\n'
 '\n'
 '## status-low-out\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## status-high-out\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## status-bool\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## status-fraction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## header-count-out\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-unicode\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-cr\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-lf\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-tab\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-unicode\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## body-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## body-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-missing\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-extra\n'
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
 '## preserve-content-length\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"response":{"status":204,"headers":[{"name":"content-length","value":"wrong"}],"body":"x"}}\n'
 '\n'
 '## missing-status\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-headers\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-body\n'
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
  'input': {'status': 200,
            'headers': [{'name': 'Content-Type', 'value': 'text/plain'}, {'name': 'X-Test', 'value': ' a '}],
            'body': 'abc'},
  'expected': {'response': {'status': 200,
                            'headers': [{'name': 'content-type', 'value': 'text/plain'},
                                        {'name': 'x-test', 'value': ' a '}],
                            'body': 'abc'}},
  'oracle': 'ordinary'},
 {'id': 'status-low',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'status': 100, 'headers': [], 'body': ''},
  'expected': {'response': {'status': 100, 'headers': [], 'body': ''}},
  'oracle': 'status-low'},
 {'id': 'status-high',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'status': 599, 'headers': [], 'body': ''},
  'expected': {'response': {'status': 599, 'headers': [], 'body': ''}},
  'oracle': 'status-high'},
 {'id': 'header-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'X-00', 'value': 'v'},
                        {'name': 'X-01', 'value': 'v'},
                        {'name': 'X-02', 'value': 'v'},
                        {'name': 'X-03', 'value': 'v'},
                        {'name': 'X-04', 'value': 'v'},
                        {'name': 'X-05', 'value': 'v'},
                        {'name': 'X-06', 'value': 'v'},
                        {'name': 'X-07', 'value': 'v'},
                        {'name': 'X-08', 'value': 'v'},
                        {'name': 'X-09', 'value': 'v'},
                        {'name': 'X-10', 'value': 'v'},
                        {'name': 'X-11', 'value': 'v'},
                        {'name': 'X-12', 'value': 'v'},
                        {'name': 'X-13', 'value': 'v'},
                        {'name': 'X-14', 'value': 'v'},
                        {'name': 'X-15', 'value': 'v'},
                        {'name': 'X-16', 'value': 'v'},
                        {'name': 'X-17', 'value': 'v'},
                        {'name': 'X-18', 'value': 'v'},
                        {'name': 'X-19', 'value': 'v'},
                        {'name': 'X-20', 'value': 'v'},
                        {'name': 'X-21', 'value': 'v'},
                        {'name': 'X-22', 'value': 'v'},
                        {'name': 'X-23', 'value': 'v'},
                        {'name': 'X-24', 'value': 'v'},
                        {'name': 'X-25', 'value': 'v'},
                        {'name': 'X-26', 'value': 'v'},
                        {'name': 'X-27', 'value': 'v'},
                        {'name': 'X-28', 'value': 'v'},
                        {'name': 'X-29', 'value': 'v'},
                        {'name': 'X-30', 'value': 'v'},
                        {'name': 'X-31', 'value': 'v'},
                        {'name': 'X-32', 'value': 'v'},
                        {'name': 'X-33', 'value': 'v'},
                        {'name': 'X-34', 'value': 'v'},
                        {'name': 'X-35', 'value': 'v'},
                        {'name': 'X-36', 'value': 'v'},
                        {'name': 'X-37', 'value': 'v'},
                        {'name': 'X-38', 'value': 'v'},
                        {'name': 'X-39', 'value': 'v'},
                        {'name': 'X-40', 'value': 'v'},
                        {'name': 'X-41', 'value': 'v'},
                        {'name': 'X-42', 'value': 'v'},
                        {'name': 'X-43', 'value': 'v'},
                        {'name': 'X-44', 'value': 'v'},
                        {'name': 'X-45', 'value': 'v'},
                        {'name': 'X-46', 'value': 'v'},
                        {'name': 'X-47', 'value': 'v'},
                        {'name': 'X-48', 'value': 'v'},
                        {'name': 'X-49', 'value': 'v'},
                        {'name': 'X-50', 'value': 'v'},
                        {'name': 'X-51', 'value': 'v'},
                        {'name': 'X-52', 'value': 'v'},
                        {'name': 'X-53', 'value': 'v'},
                        {'name': 'X-54', 'value': 'v'},
                        {'name': 'X-55', 'value': 'v'},
                        {'name': 'X-56', 'value': 'v'},
                        {'name': 'X-57', 'value': 'v'},
                        {'name': 'X-58', 'value': 'v'},
                        {'name': 'X-59', 'value': 'v'},
                        {'name': 'X-60', 'value': 'v'},
                        {'name': 'X-61', 'value': 'v'},
                        {'name': 'X-62', 'value': 'v'},
                        {'name': 'X-63', 'value': 'v'},
                        {'name': 'X-64', 'value': 'v'},
                        {'name': 'X-65', 'value': 'v'},
                        {'name': 'X-66', 'value': 'v'},
                        {'name': 'X-67', 'value': 'v'},
                        {'name': 'X-68', 'value': 'v'},
                        {'name': 'X-69', 'value': 'v'},
                        {'name': 'X-70', 'value': 'v'},
                        {'name': 'X-71', 'value': 'v'},
                        {'name': 'X-72', 'value': 'v'},
                        {'name': 'X-73', 'value': 'v'},
                        {'name': 'X-74', 'value': 'v'},
                        {'name': 'X-75', 'value': 'v'},
                        {'name': 'X-76', 'value': 'v'},
                        {'name': 'X-77', 'value': 'v'},
                        {'name': 'X-78', 'value': 'v'},
                        {'name': 'X-79', 'value': 'v'},
                        {'name': 'X-80', 'value': 'v'},
                        {'name': 'X-81', 'value': 'v'},
                        {'name': 'X-82', 'value': 'v'},
                        {'name': 'X-83', 'value': 'v'},
                        {'name': 'X-84', 'value': 'v'},
                        {'name': 'X-85', 'value': 'v'},
                        {'name': 'X-86', 'value': 'v'},
                        {'name': 'X-87', 'value': 'v'},
                        {'name': 'X-88', 'value': 'v'},
                        {'name': 'X-89', 'value': 'v'},
                        {'name': 'X-90', 'value': 'v'},
                        {'name': 'X-91', 'value': 'v'},
                        {'name': 'X-92', 'value': 'v'},
                        {'name': 'X-93', 'value': 'v'},
                        {'name': 'X-94', 'value': 'v'},
                        {'name': 'X-95', 'value': 'v'},
                        {'name': 'X-96', 'value': 'v'},
                        {'name': 'X-97', 'value': 'v'},
                        {'name': 'X-98', 'value': 'v'},
                        {'name': 'X-99', 'value': 'v'}],
            'body': ''},
  'expected': {'response': {'status': 200,
                            'headers': [{'name': 'x-00', 'value': 'v'},
                                        {'name': 'x-01', 'value': 'v'},
                                        {'name': 'x-02', 'value': 'v'},
                                        {'name': 'x-03', 'value': 'v'},
                                        {'name': 'x-04', 'value': 'v'},
                                        {'name': 'x-05', 'value': 'v'},
                                        {'name': 'x-06', 'value': 'v'},
                                        {'name': 'x-07', 'value': 'v'},
                                        {'name': 'x-08', 'value': 'v'},
                                        {'name': 'x-09', 'value': 'v'},
                                        {'name': 'x-10', 'value': 'v'},
                                        {'name': 'x-11', 'value': 'v'},
                                        {'name': 'x-12', 'value': 'v'},
                                        {'name': 'x-13', 'value': 'v'},
                                        {'name': 'x-14', 'value': 'v'},
                                        {'name': 'x-15', 'value': 'v'},
                                        {'name': 'x-16', 'value': 'v'},
                                        {'name': 'x-17', 'value': 'v'},
                                        {'name': 'x-18', 'value': 'v'},
                                        {'name': 'x-19', 'value': 'v'},
                                        {'name': 'x-20', 'value': 'v'},
                                        {'name': 'x-21', 'value': 'v'},
                                        {'name': 'x-22', 'value': 'v'},
                                        {'name': 'x-23', 'value': 'v'},
                                        {'name': 'x-24', 'value': 'v'},
                                        {'name': 'x-25', 'value': 'v'},
                                        {'name': 'x-26', 'value': 'v'},
                                        {'name': 'x-27', 'value': 'v'},
                                        {'name': 'x-28', 'value': 'v'},
                                        {'name': 'x-29', 'value': 'v'},
                                        {'name': 'x-30', 'value': 'v'},
                                        {'name': 'x-31', 'value': 'v'},
                                        {'name': 'x-32', 'value': 'v'},
                                        {'name': 'x-33', 'value': 'v'},
                                        {'name': 'x-34', 'value': 'v'},
                                        {'name': 'x-35', 'value': 'v'},
                                        {'name': 'x-36', 'value': 'v'},
                                        {'name': 'x-37', 'value': 'v'},
                                        {'name': 'x-38', 'value': 'v'},
                                        {'name': 'x-39', 'value': 'v'},
                                        {'name': 'x-40', 'value': 'v'},
                                        {'name': 'x-41', 'value': 'v'},
                                        {'name': 'x-42', 'value': 'v'},
                                        {'name': 'x-43', 'value': 'v'},
                                        {'name': 'x-44', 'value': 'v'},
                                        {'name': 'x-45', 'value': 'v'},
                                        {'name': 'x-46', 'value': 'v'},
                                        {'name': 'x-47', 'value': 'v'},
                                        {'name': 'x-48', 'value': 'v'},
                                        {'name': 'x-49', 'value': 'v'},
                                        {'name': 'x-50', 'value': 'v'},
                                        {'name': 'x-51', 'value': 'v'},
                                        {'name': 'x-52', 'value': 'v'},
                                        {'name': 'x-53', 'value': 'v'},
                                        {'name': 'x-54', 'value': 'v'},
                                        {'name': 'x-55', 'value': 'v'},
                                        {'name': 'x-56', 'value': 'v'},
                                        {'name': 'x-57', 'value': 'v'},
                                        {'name': 'x-58', 'value': 'v'},
                                        {'name': 'x-59', 'value': 'v'},
                                        {'name': 'x-60', 'value': 'v'},
                                        {'name': 'x-61', 'value': 'v'},
                                        {'name': 'x-62', 'value': 'v'},
                                        {'name': 'x-63', 'value': 'v'},
                                        {'name': 'x-64', 'value': 'v'},
                                        {'name': 'x-65', 'value': 'v'},
                                        {'name': 'x-66', 'value': 'v'},
                                        {'name': 'x-67', 'value': 'v'},
                                        {'name': 'x-68', 'value': 'v'},
                                        {'name': 'x-69', 'value': 'v'},
                                        {'name': 'x-70', 'value': 'v'},
                                        {'name': 'x-71', 'value': 'v'},
                                        {'name': 'x-72', 'value': 'v'},
                                        {'name': 'x-73', 'value': 'v'},
                                        {'name': 'x-74', 'value': 'v'},
                                        {'name': 'x-75', 'value': 'v'},
                                        {'name': 'x-76', 'value': 'v'},
                                        {'name': 'x-77', 'value': 'v'},
                                        {'name': 'x-78', 'value': 'v'},
                                        {'name': 'x-79', 'value': 'v'},
                                        {'name': 'x-80', 'value': 'v'},
                                        {'name': 'x-81', 'value': 'v'},
                                        {'name': 'x-82', 'value': 'v'},
                                        {'name': 'x-83', 'value': 'v'},
                                        {'name': 'x-84', 'value': 'v'},
                                        {'name': 'x-85', 'value': 'v'},
                                        {'name': 'x-86', 'value': 'v'},
                                        {'name': 'x-87', 'value': 'v'},
                                        {'name': 'x-88', 'value': 'v'},
                                        {'name': 'x-89', 'value': 'v'},
                                        {'name': 'x-90', 'value': 'v'},
                                        {'name': 'x-91', 'value': 'v'},
                                        {'name': 'x-92', 'value': 'v'},
                                        {'name': 'x-93', 'value': 'v'},
                                        {'name': 'x-94', 'value': 'v'},
                                        {'name': 'x-95', 'value': 'v'},
                                        {'name': 'x-96', 'value': 'v'},
                                        {'name': 'x-97', 'value': 'v'},
                                        {'name': 'x-98', 'value': 'v'},
                                        {'name': 'x-99', 'value': 'v'}],
                            'body': ''}},
  'oracle': 'header-count'},
 {'id': 'header-length',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX',
                         'value': '                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                '}],
            'body': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'},
  'expected': {'response': {'status': 200,
                            'headers': [{'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                                         'value': '                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                '}],
                            'body': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'}},
  'oracle': 'header-length'},
 {'id': 'unicode-length',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'status': 200, 'headers': [{'name': 'CONTENT-LENGTH', 'value': '4'}], 'body': 'éé'},
  'expected': {'response': {'status': 200,
                            'headers': [{'name': 'content-length', 'value': '4'}],
                            'body': 'éé'}},
  'oracle': 'unicode-length'},
 {'id': 'empty-header-value',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': ''}], 'body': ''},
  'expected': {'response': {'status': 200, 'headers': [{'name': 'x', 'value': ''}], 'body': ''}},
  'oracle': 'empty-header-value'},
 {'id': 'status-low-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 99, 'headers': [], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'status-high-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 600, 'headers': [], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'status-bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': True, 'headers': [], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'status-fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200.5, 'headers': [], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'header-count-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'X-00', 'value': 'v'},
                        {'name': 'X-01', 'value': 'v'},
                        {'name': 'X-02', 'value': 'v'},
                        {'name': 'X-03', 'value': 'v'},
                        {'name': 'X-04', 'value': 'v'},
                        {'name': 'X-05', 'value': 'v'},
                        {'name': 'X-06', 'value': 'v'},
                        {'name': 'X-07', 'value': 'v'},
                        {'name': 'X-08', 'value': 'v'},
                        {'name': 'X-09', 'value': 'v'},
                        {'name': 'X-10', 'value': 'v'},
                        {'name': 'X-11', 'value': 'v'},
                        {'name': 'X-12', 'value': 'v'},
                        {'name': 'X-13', 'value': 'v'},
                        {'name': 'X-14', 'value': 'v'},
                        {'name': 'X-15', 'value': 'v'},
                        {'name': 'X-16', 'value': 'v'},
                        {'name': 'X-17', 'value': 'v'},
                        {'name': 'X-18', 'value': 'v'},
                        {'name': 'X-19', 'value': 'v'},
                        {'name': 'X-20', 'value': 'v'},
                        {'name': 'X-21', 'value': 'v'},
                        {'name': 'X-22', 'value': 'v'},
                        {'name': 'X-23', 'value': 'v'},
                        {'name': 'X-24', 'value': 'v'},
                        {'name': 'X-25', 'value': 'v'},
                        {'name': 'X-26', 'value': 'v'},
                        {'name': 'X-27', 'value': 'v'},
                        {'name': 'X-28', 'value': 'v'},
                        {'name': 'X-29', 'value': 'v'},
                        {'name': 'X-30', 'value': 'v'},
                        {'name': 'X-31', 'value': 'v'},
                        {'name': 'X-32', 'value': 'v'},
                        {'name': 'X-33', 'value': 'v'},
                        {'name': 'X-34', 'value': 'v'},
                        {'name': 'X-35', 'value': 'v'},
                        {'name': 'X-36', 'value': 'v'},
                        {'name': 'X-37', 'value': 'v'},
                        {'name': 'X-38', 'value': 'v'},
                        {'name': 'X-39', 'value': 'v'},
                        {'name': 'X-40', 'value': 'v'},
                        {'name': 'X-41', 'value': 'v'},
                        {'name': 'X-42', 'value': 'v'},
                        {'name': 'X-43', 'value': 'v'},
                        {'name': 'X-44', 'value': 'v'},
                        {'name': 'X-45', 'value': 'v'},
                        {'name': 'X-46', 'value': 'v'},
                        {'name': 'X-47', 'value': 'v'},
                        {'name': 'X-48', 'value': 'v'},
                        {'name': 'X-49', 'value': 'v'},
                        {'name': 'X-50', 'value': 'v'},
                        {'name': 'X-51', 'value': 'v'},
                        {'name': 'X-52', 'value': 'v'},
                        {'name': 'X-53', 'value': 'v'},
                        {'name': 'X-54', 'value': 'v'},
                        {'name': 'X-55', 'value': 'v'},
                        {'name': 'X-56', 'value': 'v'},
                        {'name': 'X-57', 'value': 'v'},
                        {'name': 'X-58', 'value': 'v'},
                        {'name': 'X-59', 'value': 'v'},
                        {'name': 'X-60', 'value': 'v'},
                        {'name': 'X-61', 'value': 'v'},
                        {'name': 'X-62', 'value': 'v'},
                        {'name': 'X-63', 'value': 'v'},
                        {'name': 'X-64', 'value': 'v'},
                        {'name': 'X-65', 'value': 'v'},
                        {'name': 'X-66', 'value': 'v'},
                        {'name': 'X-67', 'value': 'v'},
                        {'name': 'X-68', 'value': 'v'},
                        {'name': 'X-69', 'value': 'v'},
                        {'name': 'X-70', 'value': 'v'},
                        {'name': 'X-71', 'value': 'v'},
                        {'name': 'X-72', 'value': 'v'},
                        {'name': 'X-73', 'value': 'v'},
                        {'name': 'X-74', 'value': 'v'},
                        {'name': 'X-75', 'value': 'v'},
                        {'name': 'X-76', 'value': 'v'},
                        {'name': 'X-77', 'value': 'v'},
                        {'name': 'X-78', 'value': 'v'},
                        {'name': 'X-79', 'value': 'v'},
                        {'name': 'X-80', 'value': 'v'},
                        {'name': 'X-81', 'value': 'v'},
                        {'name': 'X-82', 'value': 'v'},
                        {'name': 'X-83', 'value': 'v'},
                        {'name': 'X-84', 'value': 'v'},
                        {'name': 'X-85', 'value': 'v'},
                        {'name': 'X-86', 'value': 'v'},
                        {'name': 'X-87', 'value': 'v'},
                        {'name': 'X-88', 'value': 'v'},
                        {'name': 'X-89', 'value': 'v'},
                        {'name': 'X-90', 'value': 'v'},
                        {'name': 'X-91', 'value': 'v'},
                        {'name': 'X-92', 'value': 'v'},
                        {'name': 'X-93', 'value': 'v'},
                        {'name': 'X-94', 'value': 'v'},
                        {'name': 'X-95', 'value': 'v'},
                        {'name': 'X-96', 'value': 'v'},
                        {'name': 'X-97', 'value': 'v'},
                        {'name': 'X-98', 'value': 'v'},
                        {'name': 'X-99', 'value': 'v'},
                        {'name': 'X-extra', 'value': 'x'}],
            'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'name-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': '', 'value': 'x'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'name-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX',
                         'value': 'x'}],
            'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'name-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X Y', 'value': 'x'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'name-unicode',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'é', 'value': 'x'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'name-duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': 'x'}, {'name': 'x', 'value': 'y'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'value-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'X',
                         'value': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}],
            'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'value-cr',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': 'x\r'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'value-lf',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': 'x\n'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'value-tab',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': '\t'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'value-unicode',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': 'é'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'body-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [],
            'body': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'body-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [], 'body': 1},
  'oracle': 'sozlesme'},
 {'id': 'record-missing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X'}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'record-extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [{'name': 'X', 'value': 'x', 'extra': 1}], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'headers': [None], 'body': ''},
  'oracle': 'sozlesme'},
 {'id': 'preserve-content-length',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'status': 204, 'headers': [{'name': 'Content-Length', 'value': 'wrong'}], 'body': 'x'},
  'expected': {'response': {'status': 204,
                            'headers': [{'name': 'content-length', 'value': 'wrong'}],
                            'body': 'x'}},
  'oracle': 'preserve-content-length'},
 {'id': 'missing-status',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'headers': [{'name': 'Content-Type', 'value': 'text/plain'}, {'name': 'X-Test', 'value': ' a '}],
            'body': 'abc'},
  'oracle': 'sozlesme'},
 {'id': 'missing-headers',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200, 'body': 'abc'},
  'oracle': 'sozlesme'},
 {'id': 'missing-body',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'Content-Type', 'value': 'text/plain'}, {'name': 'X-Test', 'value': ' a '}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'status': 200,
            'headers': [{'name': 'Content-Type', 'value': 'text/plain'}, {'name': 'X-Test', 'value': ' a '}],
            'body': 'abc',
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
