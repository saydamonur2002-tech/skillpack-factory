"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'package-dependency-resolve'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Package dependency resolve.'

GOVDE = ('# package-dependency-resolve 0.1.0\n'
 'SP03 atomic function. {"packages":[{"name":string,"requires":[string,...]},...],"roots":[string,...]} '
 '<=100 package unique ASCII lowercase names [a-z0-9-]{1,64}; requires<=100 unique names, roots unique '
 'present; reject reached missing dependency or cycle. Return {"install_order":[string,...]} '
 'dependency-first DFS roots/requires sorted codepoint, each once, unreachable excluded.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['packages', 'roots'],
 'additionalProperties': False,
 'properties': {'packages': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['name', 'requires'],
                                       'additionalProperties': False,
                                       'properties': {'name': {'type': 'string',
                                                               'pattern': '^[a-z0-9-]{1,64}$'},
                                                      'requires': {'type': 'array',
                                                                   'items': {'type': 'string',
                                                                             'pattern': '^[a-z0-9-]{1,64}$'},
                                                                   'minItems': 0,
                                                                   'maxItems': 100,
                                                                   'uniqueItems': True}}},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': False},
                'roots': {'type': 'array',
                          'items': {'type': 'string', 'pattern': '^[a-z0-9-]{1,64}$'},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': True}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['install_order'],
 'additionalProperties': False,
 'properties': {'install_order': {'type': 'array',
                                  'items': {'type': 'string', 'pattern': '^[a-z0-9-]{1,64}$'},
                                  'minItems': 0,
                                  'maxItems': 100,
                                  'uniqueItems': True}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'diamond'

ORNEK_GECERSIZ = 'missing-root'

OGRETI = 'Manually traverse sorted dependency-first roots, deduplicate visited packages; unreachable skipped.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manually traverse sorted dependency-first roots, '
 'deduplicate visited packages; unreachable skipped. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manually traverse sorted dependency-first roots, '
 'deduplicate visited packages; unreachable skipped. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## diamond\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"install_order":["d","b","c","a"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"install_order":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"install_order":["p00","p01","p02","p03","p04","p05","p06","p07","p08","p09","p10","p11","p12","p13","p14","p15","p16","p17","p18","p19","p20","p21","p22","p23","p24","p25","p26","p27","p28","p29","p30","p31","p32","p33","p34","p35","p36","p37","p38","p39","p40","p41","p42","p43","p44","p45","p46","p47","p48","p49","p50","p51","p52","p53","p54","p55","p56","p57","p58","p59","p60","p61","p62","p63","p64","p65","p66","p67","p68","p69","p70","p71","p72","p73","p74","p75","p76","p77","p78","p79","p80","p81","p82","p83","p84","p85","p86","p87","p88","p89","p90","p91","p92","p93","p94","p95","p96","p97","p98","p99"]}\n'
 '\n'
 '## unreachable\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"install_order":["a"]}\n'
 '\n'
 '## missing-root\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-dep\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## cycle\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate-dep\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate-root\n'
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
 '## missing-packages\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-roots\n'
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

VEKTORLER = [{'id': 'diamond',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'packages': [{'name': 'd', 'requires': []},
                         {'name': 'c', 'requires': ['d']},
                         {'name': 'b', 'requires': ['d']},
                         {'name': 'a', 'requires': ['c', 'b']}],
            'roots': ['a']},
  'expected': {'install_order': ['d', 'b', 'c', 'a']},
  'oracle': 'diamond'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'packages': [], 'roots': []},
  'expected': {'install_order': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'p00', 'requires': []},
                         {'name': 'p01', 'requires': []},
                         {'name': 'p02', 'requires': []},
                         {'name': 'p03', 'requires': []},
                         {'name': 'p04', 'requires': []},
                         {'name': 'p05', 'requires': []},
                         {'name': 'p06', 'requires': []},
                         {'name': 'p07', 'requires': []},
                         {'name': 'p08', 'requires': []},
                         {'name': 'p09', 'requires': []},
                         {'name': 'p10', 'requires': []},
                         {'name': 'p11', 'requires': []},
                         {'name': 'p12', 'requires': []},
                         {'name': 'p13', 'requires': []},
                         {'name': 'p14', 'requires': []},
                         {'name': 'p15', 'requires': []},
                         {'name': 'p16', 'requires': []},
                         {'name': 'p17', 'requires': []},
                         {'name': 'p18', 'requires': []},
                         {'name': 'p19', 'requires': []},
                         {'name': 'p20', 'requires': []},
                         {'name': 'p21', 'requires': []},
                         {'name': 'p22', 'requires': []},
                         {'name': 'p23', 'requires': []},
                         {'name': 'p24', 'requires': []},
                         {'name': 'p25', 'requires': []},
                         {'name': 'p26', 'requires': []},
                         {'name': 'p27', 'requires': []},
                         {'name': 'p28', 'requires': []},
                         {'name': 'p29', 'requires': []},
                         {'name': 'p30', 'requires': []},
                         {'name': 'p31', 'requires': []},
                         {'name': 'p32', 'requires': []},
                         {'name': 'p33', 'requires': []},
                         {'name': 'p34', 'requires': []},
                         {'name': 'p35', 'requires': []},
                         {'name': 'p36', 'requires': []},
                         {'name': 'p37', 'requires': []},
                         {'name': 'p38', 'requires': []},
                         {'name': 'p39', 'requires': []},
                         {'name': 'p40', 'requires': []},
                         {'name': 'p41', 'requires': []},
                         {'name': 'p42', 'requires': []},
                         {'name': 'p43', 'requires': []},
                         {'name': 'p44', 'requires': []},
                         {'name': 'p45', 'requires': []},
                         {'name': 'p46', 'requires': []},
                         {'name': 'p47', 'requires': []},
                         {'name': 'p48', 'requires': []},
                         {'name': 'p49', 'requires': []},
                         {'name': 'p50', 'requires': []},
                         {'name': 'p51', 'requires': []},
                         {'name': 'p52', 'requires': []},
                         {'name': 'p53', 'requires': []},
                         {'name': 'p54', 'requires': []},
                         {'name': 'p55', 'requires': []},
                         {'name': 'p56', 'requires': []},
                         {'name': 'p57', 'requires': []},
                         {'name': 'p58', 'requires': []},
                         {'name': 'p59', 'requires': []},
                         {'name': 'p60', 'requires': []},
                         {'name': 'p61', 'requires': []},
                         {'name': 'p62', 'requires': []},
                         {'name': 'p63', 'requires': []},
                         {'name': 'p64', 'requires': []},
                         {'name': 'p65', 'requires': []},
                         {'name': 'p66', 'requires': []},
                         {'name': 'p67', 'requires': []},
                         {'name': 'p68', 'requires': []},
                         {'name': 'p69', 'requires': []},
                         {'name': 'p70', 'requires': []},
                         {'name': 'p71', 'requires': []},
                         {'name': 'p72', 'requires': []},
                         {'name': 'p73', 'requires': []},
                         {'name': 'p74', 'requires': []},
                         {'name': 'p75', 'requires': []},
                         {'name': 'p76', 'requires': []},
                         {'name': 'p77', 'requires': []},
                         {'name': 'p78', 'requires': []},
                         {'name': 'p79', 'requires': []},
                         {'name': 'p80', 'requires': []},
                         {'name': 'p81', 'requires': []},
                         {'name': 'p82', 'requires': []},
                         {'name': 'p83', 'requires': []},
                         {'name': 'p84', 'requires': []},
                         {'name': 'p85', 'requires': []},
                         {'name': 'p86', 'requires': []},
                         {'name': 'p87', 'requires': []},
                         {'name': 'p88', 'requires': []},
                         {'name': 'p89', 'requires': []},
                         {'name': 'p90', 'requires': []},
                         {'name': 'p91', 'requires': []},
                         {'name': 'p92', 'requires': []},
                         {'name': 'p93', 'requires': []},
                         {'name': 'p94', 'requires': []},
                         {'name': 'p95', 'requires': []},
                         {'name': 'p96', 'requires': []},
                         {'name': 'p97', 'requires': []},
                         {'name': 'p98', 'requires': []},
                         {'name': 'p99', 'requires': []}],
            'roots': ['p99',
                      'p98',
                      'p97',
                      'p96',
                      'p95',
                      'p94',
                      'p93',
                      'p92',
                      'p91',
                      'p90',
                      'p89',
                      'p88',
                      'p87',
                      'p86',
                      'p85',
                      'p84',
                      'p83',
                      'p82',
                      'p81',
                      'p80',
                      'p79',
                      'p78',
                      'p77',
                      'p76',
                      'p75',
                      'p74',
                      'p73',
                      'p72',
                      'p71',
                      'p70',
                      'p69',
                      'p68',
                      'p67',
                      'p66',
                      'p65',
                      'p64',
                      'p63',
                      'p62',
                      'p61',
                      'p60',
                      'p59',
                      'p58',
                      'p57',
                      'p56',
                      'p55',
                      'p54',
                      'p53',
                      'p52',
                      'p51',
                      'p50',
                      'p49',
                      'p48',
                      'p47',
                      'p46',
                      'p45',
                      'p44',
                      'p43',
                      'p42',
                      'p41',
                      'p40',
                      'p39',
                      'p38',
                      'p37',
                      'p36',
                      'p35',
                      'p34',
                      'p33',
                      'p32',
                      'p31',
                      'p30',
                      'p29',
                      'p28',
                      'p27',
                      'p26',
                      'p25',
                      'p24',
                      'p23',
                      'p22',
                      'p21',
                      'p20',
                      'p19',
                      'p18',
                      'p17',
                      'p16',
                      'p15',
                      'p14',
                      'p13',
                      'p12',
                      'p11',
                      'p10',
                      'p09',
                      'p08',
                      'p07',
                      'p06',
                      'p05',
                      'p04',
                      'p03',
                      'p02',
                      'p01',
                      'p00']},
  'expected': {'install_order': ['p00',
                                 'p01',
                                 'p02',
                                 'p03',
                                 'p04',
                                 'p05',
                                 'p06',
                                 'p07',
                                 'p08',
                                 'p09',
                                 'p10',
                                 'p11',
                                 'p12',
                                 'p13',
                                 'p14',
                                 'p15',
                                 'p16',
                                 'p17',
                                 'p18',
                                 'p19',
                                 'p20',
                                 'p21',
                                 'p22',
                                 'p23',
                                 'p24',
                                 'p25',
                                 'p26',
                                 'p27',
                                 'p28',
                                 'p29',
                                 'p30',
                                 'p31',
                                 'p32',
                                 'p33',
                                 'p34',
                                 'p35',
                                 'p36',
                                 'p37',
                                 'p38',
                                 'p39',
                                 'p40',
                                 'p41',
                                 'p42',
                                 'p43',
                                 'p44',
                                 'p45',
                                 'p46',
                                 'p47',
                                 'p48',
                                 'p49',
                                 'p50',
                                 'p51',
                                 'p52',
                                 'p53',
                                 'p54',
                                 'p55',
                                 'p56',
                                 'p57',
                                 'p58',
                                 'p59',
                                 'p60',
                                 'p61',
                                 'p62',
                                 'p63',
                                 'p64',
                                 'p65',
                                 'p66',
                                 'p67',
                                 'p68',
                                 'p69',
                                 'p70',
                                 'p71',
                                 'p72',
                                 'p73',
                                 'p74',
                                 'p75',
                                 'p76',
                                 'p77',
                                 'p78',
                                 'p79',
                                 'p80',
                                 'p81',
                                 'p82',
                                 'p83',
                                 'p84',
                                 'p85',
                                 'p86',
                                 'p87',
                                 'p88',
                                 'p89',
                                 'p90',
                                 'p91',
                                 'p92',
                                 'p93',
                                 'p94',
                                 'p95',
                                 'p96',
                                 'p97',
                                 'p98',
                                 'p99']},
  'oracle': 'max'},
 {'id': 'unreachable',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'packages': [{'name': 'a', 'requires': []},
                         {'name': 'b', 'requires': ['missing']},
                         {'name': 'c', 'requires': ['c']}],
            'roots': ['a']},
  'expected': {'install_order': ['a']},
  'oracle': 'unreachable'},
 {'id': 'missing-root',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [], 'roots': ['a']},
  'oracle': 'sozlesme'},
 {'id': 'missing-dep',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'a', 'requires': ['b']}], 'roots': ['a']},
  'oracle': 'sozlesme'},
 {'id': 'cycle',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'a', 'requires': ['b']}, {'name': 'b', 'requires': ['a']}], 'roots': ['a']},
  'oracle': 'sozlesme'},
 {'id': 'duplicate-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'a', 'requires': []}, {'name': 'a', 'requires': []}], 'roots': []},
  'oracle': 'sozlesme'},
 {'id': 'duplicate-dep',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'a', 'requires': ['b', 'b']}], 'roots': []},
  'oracle': 'sozlesme'},
 {'id': 'duplicate-root',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'a', 'requires': []}], 'roots': ['a', 'a']},
  'oracle': 'sozlesme'},
 {'id': 'name-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'A', 'requires': []}], 'roots': []},
  'oracle': 'sozlesme'},
 {'id': 'missing-packages',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'roots': ['a']},
  'oracle': 'sozlesme'},
 {'id': 'missing-roots',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'd', 'requires': []},
                         {'name': 'c', 'requires': ['d']},
                         {'name': 'b', 'requires': ['d']},
                         {'name': 'a', 'requires': ['c', 'b']}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'packages': [{'name': 'd', 'requires': []},
                         {'name': 'c', 'requires': ['d']},
                         {'name': 'b', 'requires': ['d']},
                         {'name': 'a', 'requires': ['c', 'b']}],
            'roots': ['a'],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
