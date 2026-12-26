"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'db-schema-diff'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Db schema diff.'

GOVDE = ('# db-schema-diff 0.1.0\n'
 'SP03 atomic function. {"old":[{"table":string,"columns":[string,...]},...],"new":[same records]} max 100 '
 'tables unique nonempty <=64, each up to100 unique nonempty column names <=64. Return '
 '{"added_tables":[string,...],"removed_tables":[string,...],"changed":[{"table":string,"added":[string,...],"removed":[string,...]},...]} '
 'only common tables with column set differences, all names codepoint sorted. Column order not considered.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['old', 'new'],
 'additionalProperties': False,
 'properties': {'old': {'type': 'array',
                        'items': {'type': 'object',
                                  'required': ['table', 'columns'],
                                  'additionalProperties': False,
                                  'properties': {'table': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                                 'columns': {'type': 'array',
                                                             'items': {'type': 'string',
                                                                       'minLength': 1,
                                                                       'maxLength': 64},
                                                             'minItems': 0,
                                                             'maxItems': 100,
                                                             'uniqueItems': True}}},
                        'minItems': 0,
                        'maxItems': 100,
                        'uniqueItems': False},
                'new': {'type': 'array',
                        'items': {'type': 'object',
                                  'required': ['table', 'columns'],
                                  'additionalProperties': False,
                                  'properties': {'table': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                                 'columns': {'type': 'array',
                                                             'items': {'type': 'string',
                                                                       'minLength': 1,
                                                                       'maxLength': 64},
                                                             'minItems': 0,
                                                             'maxItems': 100,
                                                             'uniqueItems': True}}},
                        'minItems': 0,
                        'maxItems': 100,
                        'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['added_tables', 'removed_tables', 'changed'],
 'additionalProperties': False,
 'properties': {'added_tables': {'type': 'array',
                                 'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                 'minItems': 0,
                                 'maxItems': 100,
                                 'uniqueItems': False},
                'removed_tables': {'type': 'array',
                                   'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                                   'minItems': 0,
                                   'maxItems': 100,
                                   'uniqueItems': False},
                'changed': {'type': 'array',
                            'items': {'type': 'object',
                                      'required': ['table', 'added', 'removed'],
                                      'additionalProperties': False,
                                      'properties': {'table': {'type': 'string',
                                                               'minLength': 1,
                                                               'maxLength': 64},
                                                     'added': {'type': 'array',
                                                               'items': {'type': 'string',
                                                                         'minLength': 1,
                                                                         'maxLength': 64},
                                                               'minItems': 0,
                                                               'maxItems': 100,
                                                               'uniqueItems': False},
                                                     'removed': {'type': 'array',
                                                                 'items': {'type': 'string',
                                                                           'minLength': 1,
                                                                           'maxLength': 64},
                                                                 'minItems': 0,
                                                                 'maxItems': 100,
                                                                 'uniqueItems': False}}},
                            'minItems': 0,
                            'maxItems': 100,
                            'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'changes'

ORNEK_GECERSIZ = 'duplicate-table'

OGRETI = 'Set differences sorted by code point; ignore order of columns.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Set differences sorted by code point; ignore order of '
 'columns. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Set differences sorted by code point; ignore order of '
 'columns. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## changes\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"added_tables":["new"],"removed_tables":["old"],"changed":[{"table":"z","added":["a","c"],"removed":["b","x"]}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"added_tables":[],"removed_tables":[],"changed":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"added_tables":["t00","t01","t02","t03","t04","t05","t06","t07","t08","t09","t10","t11","t12","t13","t14","t15","t16","t17","t18","t19","t20","t21","t22","t23","t24","t25","t26","t27","t28","t29","t30","t31","t32","t33","t34","t35","t36","t37","t38","t39","t40","t41","t42","t43","t44","t45","t46","t47","t48","t49","t50","t51","t52","t53","t54","t55","t56","t57","t58","t59","t60","t61","t62","t63","t64","t65","t66","t67","t68","t69","t70","t71","t72","t73","t74","t75","t76","t77","t78","t79","t80","t81","t82","t83","t84","t85","t86","t87","t88","t89","t90","t91","t92","t93","t94","t95","t96","t97","t98","t99"],"removed_tables":[],"changed":[]}\n'
 '\n'
 '## reorder\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"added_tables":[],"removed_tables":[],"changed":[]}\n'
 '\n'
 '## case\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"added_tables":["A"],"removed_tables":["a"],"changed":[]}\n'
 '\n'
 '## duplicate-table\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate-column\n'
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
 '## empty-table\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-col\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-old\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-new\n'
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

VEKTORLER = [{'id': 'changes',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'old': [{'table': 'z', 'columns': ['x', 'b']}, {'table': 'old', 'columns': []}],
            'new': [{'table': 'new', 'columns': []}, {'table': 'z', 'columns': ['c', 'a']}]},
  'expected': {'added_tables': ['new'],
               'removed_tables': ['old'],
               'changed': [{'table': 'z', 'added': ['a', 'c'], 'removed': ['b', 'x']}]},
  'oracle': 'changes'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'old': [], 'new': []},
  'expected': {'added_tables': [], 'removed_tables': [], 'changed': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'old': [],
            'new': [{'table': 't99', 'columns': []},
                    {'table': 't98', 'columns': []},
                    {'table': 't97', 'columns': []},
                    {'table': 't96', 'columns': []},
                    {'table': 't95', 'columns': []},
                    {'table': 't94', 'columns': []},
                    {'table': 't93', 'columns': []},
                    {'table': 't92', 'columns': []},
                    {'table': 't91', 'columns': []},
                    {'table': 't90', 'columns': []},
                    {'table': 't89', 'columns': []},
                    {'table': 't88', 'columns': []},
                    {'table': 't87', 'columns': []},
                    {'table': 't86', 'columns': []},
                    {'table': 't85', 'columns': []},
                    {'table': 't84', 'columns': []},
                    {'table': 't83', 'columns': []},
                    {'table': 't82', 'columns': []},
                    {'table': 't81', 'columns': []},
                    {'table': 't80', 'columns': []},
                    {'table': 't79', 'columns': []},
                    {'table': 't78', 'columns': []},
                    {'table': 't77', 'columns': []},
                    {'table': 't76', 'columns': []},
                    {'table': 't75', 'columns': []},
                    {'table': 't74', 'columns': []},
                    {'table': 't73', 'columns': []},
                    {'table': 't72', 'columns': []},
                    {'table': 't71', 'columns': []},
                    {'table': 't70', 'columns': []},
                    {'table': 't69', 'columns': []},
                    {'table': 't68', 'columns': []},
                    {'table': 't67', 'columns': []},
                    {'table': 't66', 'columns': []},
                    {'table': 't65', 'columns': []},
                    {'table': 't64', 'columns': []},
                    {'table': 't63', 'columns': []},
                    {'table': 't62', 'columns': []},
                    {'table': 't61', 'columns': []},
                    {'table': 't60', 'columns': []},
                    {'table': 't59', 'columns': []},
                    {'table': 't58', 'columns': []},
                    {'table': 't57', 'columns': []},
                    {'table': 't56', 'columns': []},
                    {'table': 't55', 'columns': []},
                    {'table': 't54', 'columns': []},
                    {'table': 't53', 'columns': []},
                    {'table': 't52', 'columns': []},
                    {'table': 't51', 'columns': []},
                    {'table': 't50', 'columns': []},
                    {'table': 't49', 'columns': []},
                    {'table': 't48', 'columns': []},
                    {'table': 't47', 'columns': []},
                    {'table': 't46', 'columns': []},
                    {'table': 't45', 'columns': []},
                    {'table': 't44', 'columns': []},
                    {'table': 't43', 'columns': []},
                    {'table': 't42', 'columns': []},
                    {'table': 't41', 'columns': []},
                    {'table': 't40', 'columns': []},
                    {'table': 't39', 'columns': []},
                    {'table': 't38', 'columns': []},
                    {'table': 't37', 'columns': []},
                    {'table': 't36', 'columns': []},
                    {'table': 't35', 'columns': []},
                    {'table': 't34', 'columns': []},
                    {'table': 't33', 'columns': []},
                    {'table': 't32', 'columns': []},
                    {'table': 't31', 'columns': []},
                    {'table': 't30', 'columns': []},
                    {'table': 't29', 'columns': []},
                    {'table': 't28', 'columns': []},
                    {'table': 't27', 'columns': []},
                    {'table': 't26', 'columns': []},
                    {'table': 't25', 'columns': []},
                    {'table': 't24', 'columns': []},
                    {'table': 't23', 'columns': []},
                    {'table': 't22', 'columns': []},
                    {'table': 't21', 'columns': []},
                    {'table': 't20', 'columns': []},
                    {'table': 't19', 'columns': []},
                    {'table': 't18', 'columns': []},
                    {'table': 't17', 'columns': []},
                    {'table': 't16', 'columns': []},
                    {'table': 't15', 'columns': []},
                    {'table': 't14', 'columns': []},
                    {'table': 't13', 'columns': []},
                    {'table': 't12', 'columns': []},
                    {'table': 't11', 'columns': []},
                    {'table': 't10', 'columns': []},
                    {'table': 't09', 'columns': []},
                    {'table': 't08', 'columns': []},
                    {'table': 't07', 'columns': []},
                    {'table': 't06', 'columns': []},
                    {'table': 't05', 'columns': []},
                    {'table': 't04', 'columns': []},
                    {'table': 't03', 'columns': []},
                    {'table': 't02', 'columns': []},
                    {'table': 't01', 'columns': []},
                    {'table': 't00', 'columns': []}]},
  'expected': {'added_tables': ['t00',
                                't01',
                                't02',
                                't03',
                                't04',
                                't05',
                                't06',
                                't07',
                                't08',
                                't09',
                                't10',
                                't11',
                                't12',
                                't13',
                                't14',
                                't15',
                                't16',
                                't17',
                                't18',
                                't19',
                                't20',
                                't21',
                                't22',
                                't23',
                                't24',
                                't25',
                                't26',
                                't27',
                                't28',
                                't29',
                                't30',
                                't31',
                                't32',
                                't33',
                                't34',
                                't35',
                                't36',
                                't37',
                                't38',
                                't39',
                                't40',
                                't41',
                                't42',
                                't43',
                                't44',
                                't45',
                                't46',
                                't47',
                                't48',
                                't49',
                                't50',
                                't51',
                                't52',
                                't53',
                                't54',
                                't55',
                                't56',
                                't57',
                                't58',
                                't59',
                                't60',
                                't61',
                                't62',
                                't63',
                                't64',
                                't65',
                                't66',
                                't67',
                                't68',
                                't69',
                                't70',
                                't71',
                                't72',
                                't73',
                                't74',
                                't75',
                                't76',
                                't77',
                                't78',
                                't79',
                                't80',
                                't81',
                                't82',
                                't83',
                                't84',
                                't85',
                                't86',
                                't87',
                                't88',
                                't89',
                                't90',
                                't91',
                                't92',
                                't93',
                                't94',
                                't95',
                                't96',
                                't97',
                                't98',
                                't99'],
               'removed_tables': [],
               'changed': []},
  'oracle': 'max'},
 {'id': 'reorder',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'old': [{'table': 't', 'columns': ['a', 'b']}], 'new': [{'table': 't', 'columns': ['b', 'a']}]},
  'expected': {'added_tables': [], 'removed_tables': [], 'changed': []},
  'oracle': 'reorder'},
 {'id': 'case',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'old': [{'table': 'a', 'columns': ['a']}], 'new': [{'table': 'A', 'columns': ['a']}]},
  'expected': {'added_tables': ['A'], 'removed_tables': ['a'], 'changed': []},
  'oracle': 'case'},
 {'id': 'duplicate-table',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': 'a', 'columns': []}, {'table': 'a', 'columns': ['x']}], 'new': []},
  'oracle': 'sozlesme'},
 {'id': 'duplicate-column',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': 'a', 'columns': ['x', 'x']}], 'new': []},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': '0', 'columns': []},
                    {'table': '1', 'columns': []},
                    {'table': '2', 'columns': []},
                    {'table': '3', 'columns': []},
                    {'table': '4', 'columns': []},
                    {'table': '5', 'columns': []},
                    {'table': '6', 'columns': []},
                    {'table': '7', 'columns': []},
                    {'table': '8', 'columns': []},
                    {'table': '9', 'columns': []},
                    {'table': '10', 'columns': []},
                    {'table': '11', 'columns': []},
                    {'table': '12', 'columns': []},
                    {'table': '13', 'columns': []},
                    {'table': '14', 'columns': []},
                    {'table': '15', 'columns': []},
                    {'table': '16', 'columns': []},
                    {'table': '17', 'columns': []},
                    {'table': '18', 'columns': []},
                    {'table': '19', 'columns': []},
                    {'table': '20', 'columns': []},
                    {'table': '21', 'columns': []},
                    {'table': '22', 'columns': []},
                    {'table': '23', 'columns': []},
                    {'table': '24', 'columns': []},
                    {'table': '25', 'columns': []},
                    {'table': '26', 'columns': []},
                    {'table': '27', 'columns': []},
                    {'table': '28', 'columns': []},
                    {'table': '29', 'columns': []},
                    {'table': '30', 'columns': []},
                    {'table': '31', 'columns': []},
                    {'table': '32', 'columns': []},
                    {'table': '33', 'columns': []},
                    {'table': '34', 'columns': []},
                    {'table': '35', 'columns': []},
                    {'table': '36', 'columns': []},
                    {'table': '37', 'columns': []},
                    {'table': '38', 'columns': []},
                    {'table': '39', 'columns': []},
                    {'table': '40', 'columns': []},
                    {'table': '41', 'columns': []},
                    {'table': '42', 'columns': []},
                    {'table': '43', 'columns': []},
                    {'table': '44', 'columns': []},
                    {'table': '45', 'columns': []},
                    {'table': '46', 'columns': []},
                    {'table': '47', 'columns': []},
                    {'table': '48', 'columns': []},
                    {'table': '49', 'columns': []},
                    {'table': '50', 'columns': []},
                    {'table': '51', 'columns': []},
                    {'table': '52', 'columns': []},
                    {'table': '53', 'columns': []},
                    {'table': '54', 'columns': []},
                    {'table': '55', 'columns': []},
                    {'table': '56', 'columns': []},
                    {'table': '57', 'columns': []},
                    {'table': '58', 'columns': []},
                    {'table': '59', 'columns': []},
                    {'table': '60', 'columns': []},
                    {'table': '61', 'columns': []},
                    {'table': '62', 'columns': []},
                    {'table': '63', 'columns': []},
                    {'table': '64', 'columns': []},
                    {'table': '65', 'columns': []},
                    {'table': '66', 'columns': []},
                    {'table': '67', 'columns': []},
                    {'table': '68', 'columns': []},
                    {'table': '69', 'columns': []},
                    {'table': '70', 'columns': []},
                    {'table': '71', 'columns': []},
                    {'table': '72', 'columns': []},
                    {'table': '73', 'columns': []},
                    {'table': '74', 'columns': []},
                    {'table': '75', 'columns': []},
                    {'table': '76', 'columns': []},
                    {'table': '77', 'columns': []},
                    {'table': '78', 'columns': []},
                    {'table': '79', 'columns': []},
                    {'table': '80', 'columns': []},
                    {'table': '81', 'columns': []},
                    {'table': '82', 'columns': []},
                    {'table': '83', 'columns': []},
                    {'table': '84', 'columns': []},
                    {'table': '85', 'columns': []},
                    {'table': '86', 'columns': []},
                    {'table': '87', 'columns': []},
                    {'table': '88', 'columns': []},
                    {'table': '89', 'columns': []},
                    {'table': '90', 'columns': []},
                    {'table': '91', 'columns': []},
                    {'table': '92', 'columns': []},
                    {'table': '93', 'columns': []},
                    {'table': '94', 'columns': []},
                    {'table': '95', 'columns': []},
                    {'table': '96', 'columns': []},
                    {'table': '97', 'columns': []},
                    {'table': '98', 'columns': []},
                    {'table': '99', 'columns': []},
                    {'table': '100', 'columns': []}],
            'new': []},
  'oracle': 'sozlesme'},
 {'id': 'empty-table',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': '', 'columns': []}], 'new': []},
  'oracle': 'sozlesme'},
 {'id': 'empty-col',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': 'a', 'columns': ['']}], 'new': []},
  'oracle': 'sozlesme'},
 {'id': 'missing-old',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'new': [{'table': 'new', 'columns': []}, {'table': 'z', 'columns': ['c', 'a']}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-new',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': 'z', 'columns': ['x', 'b']}, {'table': 'old', 'columns': []}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'old': [{'table': 'z', 'columns': ['x', 'b']}, {'table': 'old', 'columns': []}],
            'new': [{'table': 'new', 'columns': []}, {'table': 'z', 'columns': ['c', 'a']}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
