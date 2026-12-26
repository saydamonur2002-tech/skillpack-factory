"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'package-manifest-build'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Package manifest build.'

GOVDE = ('# package-manifest-build 0.1.0\n'
 'SP03 atomic function. '
 '{"name":string,"version":string,"dependencies":[{"name":string,"version":string},...]} names lowercase '
 'ASCII [a-z0-9-]{1,64}, strict x.y.z no leading zeros each 0..999999, deps<=100 unique and no self. Return '
 '{"manifest":{"name":string,"version":string,"dependencies":{name:version,...}}}.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['name', 'version', 'dependencies'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'pattern': '^[a-z0-9-]{1,64}$'},
                'version': {'type': 'string',
                            'pattern': '^(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})$'},
                'dependencies': {'type': 'array',
                                 'items': {'type': 'object',
                                           'required': ['name', 'version'],
                                           'additionalProperties': False,
                                           'properties': {'name': {'type': 'string',
                                                                   'pattern': '^[a-z0-9-]{1,64}$'},
                                                          'version': {'type': 'string',
                                                                      'pattern': '^(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})$'}}},
                                 'minItems': 0,
                                 'maxItems': 100,
                                 'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['manifest'],
 'additionalProperties': False,
 'properties': {'manifest': {'type': 'object',
                             'required': ['name', 'version', 'dependencies'],
                             'additionalProperties': False,
                             'properties': {'name': {'type': 'string', 'pattern': '^[a-z0-9-]{1,64}$'},
                                            'version': {'type': 'string',
                                                        'pattern': '^(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})$'},
                                            'dependencies': {'type': 'object',
                                                             'additionalProperties': {'type': 'string',
                                                                                      'pattern': '^(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})\\.(0|[1-9][0-9]{0,5})$'}}}}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'self'

OGRETI = 'Dependency map from unique package names, preserve strict supplied versions.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Dependency map from unique package names, preserve '
 'strict supplied versions. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Dependency map from unique package names, preserve '
 'strict supplied versions. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"manifest":{"name":"app","version":"1.2.3","dependencies":{"z":"0.0.0","a":"2.0.0"}}}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"manifest":{"name":"a","version":"0.0.0","dependencies":{}}}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"manifest":{"name":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","version":"999999.999999.999999","dependencies":{"p0":"1.0.0","p1":"1.0.0","p2":"1.0.0","p3":"1.0.0","p4":"1.0.0","p5":"1.0.0","p6":"1.0.0","p7":"1.0.0","p8":"1.0.0","p9":"1.0.0","p10":"1.0.0","p11":"1.0.0","p12":"1.0.0","p13":"1.0.0","p14":"1.0.0","p15":"1.0.0","p16":"1.0.0","p17":"1.0.0","p18":"1.0.0","p19":"1.0.0","p20":"1.0.0","p21":"1.0.0","p22":"1.0.0","p23":"1.0.0","p24":"1.0.0","p25":"1.0.0","p26":"1.0.0","p27":"1.0.0","p28":"1.0.0","p29":"1.0.0","p30":"1.0.0","p31":"1.0.0","p32":"1.0.0","p33":"1.0.0","p34":"1.0.0","p35":"1.0.0","p36":"1.0.0","p37":"1.0.0","p38":"1.0.0","p39":"1.0.0","p40":"1.0.0","p41":"1.0.0","p42":"1.0.0","p43":"1.0.0","p44":"1.0.0","p45":"1.0.0","p46":"1.0.0","p47":"1.0.0","p48":"1.0.0","p49":"1.0.0","p50":"1.0.0","p51":"1.0.0","p52":"1.0.0","p53":"1.0.0","p54":"1.0.0","p55":"1.0.0","p56":"1.0.0","p57":"1.0.0","p58":"1.0.0","p59":"1.0.0","p60":"1.0.0","p61":"1.0.0","p62":"1.0.0","p63":"1.0.0","p64":"1.0.0","p65":"1.0.0","p66":"1.0.0","p67":"1.0.0","p68":"1.0.0","p69":"1.0.0","p70":"1.0.0","p71":"1.0.0","p72":"1.0.0","p73":"1.0.0","p74":"1.0.0","p75":"1.0.0","p76":"1.0.0","p77":"1.0.0","p78":"1.0.0","p79":"1.0.0","p80":"1.0.0","p81":"1.0.0","p82":"1.0.0","p83":"1.0.0","p84":"1.0.0","p85":"1.0.0","p86":"1.0.0","p87":"1.0.0","p88":"1.0.0","p89":"1.0.0","p90":"1.0.0","p91":"1.0.0","p92":"1.0.0","p93":"1.0.0","p94":"1.0.0","p95":"1.0.0","p96":"1.0.0","p97":"1.0.0","p98":"1.0.0","p99":"1.0.0"}}}\n'
 '\n'
 '## hyphen\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"manifest":{"name":"-","version":"0.0.0","dependencies":{}}}\n'
 '\n'
 '## self\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## repeat\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-version\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dep-version\n'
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
 '## missing-name\n'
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
 '## missing-dependencies\n'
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
  'input': {'name': 'app',
            'version': '1.2.3',
            'dependencies': [{'name': 'z', 'version': '0.0.0'}, {'name': 'a', 'version': '2.0.0'}]},
  'expected': {'manifest': {'name': 'app', 'version': '1.2.3', 'dependencies': {'z': '0.0.0', 'a': '2.0.0'}}},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'a', 'version': '0.0.0', 'dependencies': []},
  'expected': {'manifest': {'name': 'a', 'version': '0.0.0', 'dependencies': {}}},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'version': '999999.999999.999999',
            'dependencies': [{'name': 'p0', 'version': '1.0.0'},
                             {'name': 'p1', 'version': '1.0.0'},
                             {'name': 'p2', 'version': '1.0.0'},
                             {'name': 'p3', 'version': '1.0.0'},
                             {'name': 'p4', 'version': '1.0.0'},
                             {'name': 'p5', 'version': '1.0.0'},
                             {'name': 'p6', 'version': '1.0.0'},
                             {'name': 'p7', 'version': '1.0.0'},
                             {'name': 'p8', 'version': '1.0.0'},
                             {'name': 'p9', 'version': '1.0.0'},
                             {'name': 'p10', 'version': '1.0.0'},
                             {'name': 'p11', 'version': '1.0.0'},
                             {'name': 'p12', 'version': '1.0.0'},
                             {'name': 'p13', 'version': '1.0.0'},
                             {'name': 'p14', 'version': '1.0.0'},
                             {'name': 'p15', 'version': '1.0.0'},
                             {'name': 'p16', 'version': '1.0.0'},
                             {'name': 'p17', 'version': '1.0.0'},
                             {'name': 'p18', 'version': '1.0.0'},
                             {'name': 'p19', 'version': '1.0.0'},
                             {'name': 'p20', 'version': '1.0.0'},
                             {'name': 'p21', 'version': '1.0.0'},
                             {'name': 'p22', 'version': '1.0.0'},
                             {'name': 'p23', 'version': '1.0.0'},
                             {'name': 'p24', 'version': '1.0.0'},
                             {'name': 'p25', 'version': '1.0.0'},
                             {'name': 'p26', 'version': '1.0.0'},
                             {'name': 'p27', 'version': '1.0.0'},
                             {'name': 'p28', 'version': '1.0.0'},
                             {'name': 'p29', 'version': '1.0.0'},
                             {'name': 'p30', 'version': '1.0.0'},
                             {'name': 'p31', 'version': '1.0.0'},
                             {'name': 'p32', 'version': '1.0.0'},
                             {'name': 'p33', 'version': '1.0.0'},
                             {'name': 'p34', 'version': '1.0.0'},
                             {'name': 'p35', 'version': '1.0.0'},
                             {'name': 'p36', 'version': '1.0.0'},
                             {'name': 'p37', 'version': '1.0.0'},
                             {'name': 'p38', 'version': '1.0.0'},
                             {'name': 'p39', 'version': '1.0.0'},
                             {'name': 'p40', 'version': '1.0.0'},
                             {'name': 'p41', 'version': '1.0.0'},
                             {'name': 'p42', 'version': '1.0.0'},
                             {'name': 'p43', 'version': '1.0.0'},
                             {'name': 'p44', 'version': '1.0.0'},
                             {'name': 'p45', 'version': '1.0.0'},
                             {'name': 'p46', 'version': '1.0.0'},
                             {'name': 'p47', 'version': '1.0.0'},
                             {'name': 'p48', 'version': '1.0.0'},
                             {'name': 'p49', 'version': '1.0.0'},
                             {'name': 'p50', 'version': '1.0.0'},
                             {'name': 'p51', 'version': '1.0.0'},
                             {'name': 'p52', 'version': '1.0.0'},
                             {'name': 'p53', 'version': '1.0.0'},
                             {'name': 'p54', 'version': '1.0.0'},
                             {'name': 'p55', 'version': '1.0.0'},
                             {'name': 'p56', 'version': '1.0.0'},
                             {'name': 'p57', 'version': '1.0.0'},
                             {'name': 'p58', 'version': '1.0.0'},
                             {'name': 'p59', 'version': '1.0.0'},
                             {'name': 'p60', 'version': '1.0.0'},
                             {'name': 'p61', 'version': '1.0.0'},
                             {'name': 'p62', 'version': '1.0.0'},
                             {'name': 'p63', 'version': '1.0.0'},
                             {'name': 'p64', 'version': '1.0.0'},
                             {'name': 'p65', 'version': '1.0.0'},
                             {'name': 'p66', 'version': '1.0.0'},
                             {'name': 'p67', 'version': '1.0.0'},
                             {'name': 'p68', 'version': '1.0.0'},
                             {'name': 'p69', 'version': '1.0.0'},
                             {'name': 'p70', 'version': '1.0.0'},
                             {'name': 'p71', 'version': '1.0.0'},
                             {'name': 'p72', 'version': '1.0.0'},
                             {'name': 'p73', 'version': '1.0.0'},
                             {'name': 'p74', 'version': '1.0.0'},
                             {'name': 'p75', 'version': '1.0.0'},
                             {'name': 'p76', 'version': '1.0.0'},
                             {'name': 'p77', 'version': '1.0.0'},
                             {'name': 'p78', 'version': '1.0.0'},
                             {'name': 'p79', 'version': '1.0.0'},
                             {'name': 'p80', 'version': '1.0.0'},
                             {'name': 'p81', 'version': '1.0.0'},
                             {'name': 'p82', 'version': '1.0.0'},
                             {'name': 'p83', 'version': '1.0.0'},
                             {'name': 'p84', 'version': '1.0.0'},
                             {'name': 'p85', 'version': '1.0.0'},
                             {'name': 'p86', 'version': '1.0.0'},
                             {'name': 'p87', 'version': '1.0.0'},
                             {'name': 'p88', 'version': '1.0.0'},
                             {'name': 'p89', 'version': '1.0.0'},
                             {'name': 'p90', 'version': '1.0.0'},
                             {'name': 'p91', 'version': '1.0.0'},
                             {'name': 'p92', 'version': '1.0.0'},
                             {'name': 'p93', 'version': '1.0.0'},
                             {'name': 'p94', 'version': '1.0.0'},
                             {'name': 'p95', 'version': '1.0.0'},
                             {'name': 'p96', 'version': '1.0.0'},
                             {'name': 'p97', 'version': '1.0.0'},
                             {'name': 'p98', 'version': '1.0.0'},
                             {'name': 'p99', 'version': '1.0.0'}]},
  'expected': {'manifest': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                            'version': '999999.999999.999999',
                            'dependencies': {'p0': '1.0.0',
                                             'p1': '1.0.0',
                                             'p2': '1.0.0',
                                             'p3': '1.0.0',
                                             'p4': '1.0.0',
                                             'p5': '1.0.0',
                                             'p6': '1.0.0',
                                             'p7': '1.0.0',
                                             'p8': '1.0.0',
                                             'p9': '1.0.0',
                                             'p10': '1.0.0',
                                             'p11': '1.0.0',
                                             'p12': '1.0.0',
                                             'p13': '1.0.0',
                                             'p14': '1.0.0',
                                             'p15': '1.0.0',
                                             'p16': '1.0.0',
                                             'p17': '1.0.0',
                                             'p18': '1.0.0',
                                             'p19': '1.0.0',
                                             'p20': '1.0.0',
                                             'p21': '1.0.0',
                                             'p22': '1.0.0',
                                             'p23': '1.0.0',
                                             'p24': '1.0.0',
                                             'p25': '1.0.0',
                                             'p26': '1.0.0',
                                             'p27': '1.0.0',
                                             'p28': '1.0.0',
                                             'p29': '1.0.0',
                                             'p30': '1.0.0',
                                             'p31': '1.0.0',
                                             'p32': '1.0.0',
                                             'p33': '1.0.0',
                                             'p34': '1.0.0',
                                             'p35': '1.0.0',
                                             'p36': '1.0.0',
                                             'p37': '1.0.0',
                                             'p38': '1.0.0',
                                             'p39': '1.0.0',
                                             'p40': '1.0.0',
                                             'p41': '1.0.0',
                                             'p42': '1.0.0',
                                             'p43': '1.0.0',
                                             'p44': '1.0.0',
                                             'p45': '1.0.0',
                                             'p46': '1.0.0',
                                             'p47': '1.0.0',
                                             'p48': '1.0.0',
                                             'p49': '1.0.0',
                                             'p50': '1.0.0',
                                             'p51': '1.0.0',
                                             'p52': '1.0.0',
                                             'p53': '1.0.0',
                                             'p54': '1.0.0',
                                             'p55': '1.0.0',
                                             'p56': '1.0.0',
                                             'p57': '1.0.0',
                                             'p58': '1.0.0',
                                             'p59': '1.0.0',
                                             'p60': '1.0.0',
                                             'p61': '1.0.0',
                                             'p62': '1.0.0',
                                             'p63': '1.0.0',
                                             'p64': '1.0.0',
                                             'p65': '1.0.0',
                                             'p66': '1.0.0',
                                             'p67': '1.0.0',
                                             'p68': '1.0.0',
                                             'p69': '1.0.0',
                                             'p70': '1.0.0',
                                             'p71': '1.0.0',
                                             'p72': '1.0.0',
                                             'p73': '1.0.0',
                                             'p74': '1.0.0',
                                             'p75': '1.0.0',
                                             'p76': '1.0.0',
                                             'p77': '1.0.0',
                                             'p78': '1.0.0',
                                             'p79': '1.0.0',
                                             'p80': '1.0.0',
                                             'p81': '1.0.0',
                                             'p82': '1.0.0',
                                             'p83': '1.0.0',
                                             'p84': '1.0.0',
                                             'p85': '1.0.0',
                                             'p86': '1.0.0',
                                             'p87': '1.0.0',
                                             'p88': '1.0.0',
                                             'p89': '1.0.0',
                                             'p90': '1.0.0',
                                             'p91': '1.0.0',
                                             'p92': '1.0.0',
                                             'p93': '1.0.0',
                                             'p94': '1.0.0',
                                             'p95': '1.0.0',
                                             'p96': '1.0.0',
                                             'p97': '1.0.0',
                                             'p98': '1.0.0',
                                             'p99': '1.0.0'}}},
  'oracle': 'max'},
 {'id': 'hyphen',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'name': '-', 'version': '0.0.0', 'dependencies': []},
  'expected': {'manifest': {'name': '-', 'version': '0.0.0', 'dependencies': {}}},
  'oracle': 'hyphen'},
 {'id': 'self',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'version': '1.2.3', 'dependencies': [{'name': 'a', 'version': '0.0.0'}]},
  'oracle': 'sozlesme'},
 {'id': 'repeat',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a',
            'version': '0.0.0',
            'dependencies': [{'name': 'b', 'version': '0.0.0'}, {'name': 'b', 'version': '0.0.1'}]},
  'oracle': 'sozlesme'},
 {'id': 'bad-version',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'version': '1.02.3', 'dependencies': []},
  'oracle': 'sozlesme'},
 {'id': 'bad-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'A', 'version': '0.0.0', 'dependencies': []},
  'oracle': 'sozlesme'},
 {'id': 'dep-version',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'version': '0.0.0', 'dependencies': [{'name': 'b', 'version': '1000000.0.0'}]},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a',
            'version': '0.0.0',
            'dependencies': [{'name': 'p0', 'version': '1.0.0'},
                             {'name': 'p1', 'version': '1.0.0'},
                             {'name': 'p2', 'version': '1.0.0'},
                             {'name': 'p3', 'version': '1.0.0'},
                             {'name': 'p4', 'version': '1.0.0'},
                             {'name': 'p5', 'version': '1.0.0'},
                             {'name': 'p6', 'version': '1.0.0'},
                             {'name': 'p7', 'version': '1.0.0'},
                             {'name': 'p8', 'version': '1.0.0'},
                             {'name': 'p9', 'version': '1.0.0'},
                             {'name': 'p10', 'version': '1.0.0'},
                             {'name': 'p11', 'version': '1.0.0'},
                             {'name': 'p12', 'version': '1.0.0'},
                             {'name': 'p13', 'version': '1.0.0'},
                             {'name': 'p14', 'version': '1.0.0'},
                             {'name': 'p15', 'version': '1.0.0'},
                             {'name': 'p16', 'version': '1.0.0'},
                             {'name': 'p17', 'version': '1.0.0'},
                             {'name': 'p18', 'version': '1.0.0'},
                             {'name': 'p19', 'version': '1.0.0'},
                             {'name': 'p20', 'version': '1.0.0'},
                             {'name': 'p21', 'version': '1.0.0'},
                             {'name': 'p22', 'version': '1.0.0'},
                             {'name': 'p23', 'version': '1.0.0'},
                             {'name': 'p24', 'version': '1.0.0'},
                             {'name': 'p25', 'version': '1.0.0'},
                             {'name': 'p26', 'version': '1.0.0'},
                             {'name': 'p27', 'version': '1.0.0'},
                             {'name': 'p28', 'version': '1.0.0'},
                             {'name': 'p29', 'version': '1.0.0'},
                             {'name': 'p30', 'version': '1.0.0'},
                             {'name': 'p31', 'version': '1.0.0'},
                             {'name': 'p32', 'version': '1.0.0'},
                             {'name': 'p33', 'version': '1.0.0'},
                             {'name': 'p34', 'version': '1.0.0'},
                             {'name': 'p35', 'version': '1.0.0'},
                             {'name': 'p36', 'version': '1.0.0'},
                             {'name': 'p37', 'version': '1.0.0'},
                             {'name': 'p38', 'version': '1.0.0'},
                             {'name': 'p39', 'version': '1.0.0'},
                             {'name': 'p40', 'version': '1.0.0'},
                             {'name': 'p41', 'version': '1.0.0'},
                             {'name': 'p42', 'version': '1.0.0'},
                             {'name': 'p43', 'version': '1.0.0'},
                             {'name': 'p44', 'version': '1.0.0'},
                             {'name': 'p45', 'version': '1.0.0'},
                             {'name': 'p46', 'version': '1.0.0'},
                             {'name': 'p47', 'version': '1.0.0'},
                             {'name': 'p48', 'version': '1.0.0'},
                             {'name': 'p49', 'version': '1.0.0'},
                             {'name': 'p50', 'version': '1.0.0'},
                             {'name': 'p51', 'version': '1.0.0'},
                             {'name': 'p52', 'version': '1.0.0'},
                             {'name': 'p53', 'version': '1.0.0'},
                             {'name': 'p54', 'version': '1.0.0'},
                             {'name': 'p55', 'version': '1.0.0'},
                             {'name': 'p56', 'version': '1.0.0'},
                             {'name': 'p57', 'version': '1.0.0'},
                             {'name': 'p58', 'version': '1.0.0'},
                             {'name': 'p59', 'version': '1.0.0'},
                             {'name': 'p60', 'version': '1.0.0'},
                             {'name': 'p61', 'version': '1.0.0'},
                             {'name': 'p62', 'version': '1.0.0'},
                             {'name': 'p63', 'version': '1.0.0'},
                             {'name': 'p64', 'version': '1.0.0'},
                             {'name': 'p65', 'version': '1.0.0'},
                             {'name': 'p66', 'version': '1.0.0'},
                             {'name': 'p67', 'version': '1.0.0'},
                             {'name': 'p68', 'version': '1.0.0'},
                             {'name': 'p69', 'version': '1.0.0'},
                             {'name': 'p70', 'version': '1.0.0'},
                             {'name': 'p71', 'version': '1.0.0'},
                             {'name': 'p72', 'version': '1.0.0'},
                             {'name': 'p73', 'version': '1.0.0'},
                             {'name': 'p74', 'version': '1.0.0'},
                             {'name': 'p75', 'version': '1.0.0'},
                             {'name': 'p76', 'version': '1.0.0'},
                             {'name': 'p77', 'version': '1.0.0'},
                             {'name': 'p78', 'version': '1.0.0'},
                             {'name': 'p79', 'version': '1.0.0'},
                             {'name': 'p80', 'version': '1.0.0'},
                             {'name': 'p81', 'version': '1.0.0'},
                             {'name': 'p82', 'version': '1.0.0'},
                             {'name': 'p83', 'version': '1.0.0'},
                             {'name': 'p84', 'version': '1.0.0'},
                             {'name': 'p85', 'version': '1.0.0'},
                             {'name': 'p86', 'version': '1.0.0'},
                             {'name': 'p87', 'version': '1.0.0'},
                             {'name': 'p88', 'version': '1.0.0'},
                             {'name': 'p89', 'version': '1.0.0'},
                             {'name': 'p90', 'version': '1.0.0'},
                             {'name': 'p91', 'version': '1.0.0'},
                             {'name': 'p92', 'version': '1.0.0'},
                             {'name': 'p93', 'version': '1.0.0'},
                             {'name': 'p94', 'version': '1.0.0'},
                             {'name': 'p95', 'version': '1.0.0'},
                             {'name': 'p96', 'version': '1.0.0'},
                             {'name': 'p97', 'version': '1.0.0'},
                             {'name': 'p98', 'version': '1.0.0'},
                             {'name': 'p99', 'version': '1.0.0'},
                             {'name': 'p100', 'version': '1.0.0'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'version': '1.2.3',
            'dependencies': [{'name': 'z', 'version': '0.0.0'}, {'name': 'a', 'version': '2.0.0'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-version',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'app',
            'dependencies': [{'name': 'z', 'version': '0.0.0'}, {'name': 'a', 'version': '2.0.0'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-dependencies',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'app', 'version': '1.2.3'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'app',
            'version': '1.2.3',
            'dependencies': [{'name': 'z', 'version': '0.0.0'}, {'name': 'a', 'version': '2.0.0'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
