"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'dataset-metadata-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Dataset metadata parse.'

GOVDE = ('# dataset-metadata-parse 0.1.0\n'
 'SP03 atomic function. {"metadata":object} exact fields '
 '{"title":string,"license":string,"rows":integer,"columns":[string,...]} nonempty title <=256, license '
 'nonempty <=128, rows 0..1000000000, columns 0..100 unique nonempty <=64. Return '
 '{"column_count":integer,"title":string,"license":string,"rows":integer}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['metadata'],
 'additionalProperties': False,
 'properties': {'metadata': {'type': 'object',
                             'required': ['title', 'license', 'rows', 'columns'],
                             'additionalProperties': False,
                             'properties': {'title': {'type': 'string', 'minLength': 1, 'maxLength': 256},
                                            'license': {'type': 'string', 'minLength': 1, 'maxLength': 128},
                                            'rows': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000},
                                            'columns': {'type': 'array',
                                                        'items': {'type': 'string',
                                                                  'minLength': 1,
                                                                  'maxLength': 64},
                                                        'minItems': 0,
                                                        'maxItems': 100,
                                                        'uniqueItems': True}}}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['title', 'license', 'rows', 'column_count'],
 'additionalProperties': False,
 'properties': {'title': {'type': 'string', 'minLength': 1, 'maxLength': 256},
                'license': {'type': 'string', 'minLength': 1, 'maxLength': 128},
                'rows': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000},
                'column_count': {'type': 'integer', 'minimum': 0, 'maximum': 100}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'duplicate'

OGRETI = 'Count unique validated column names while preserving metadata values.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Count unique validated column names while preserving '
 'metadata values. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Count unique validated column names while preserving '
 'metadata values. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"title":"SYN","license":"CC0","rows":15,"column_count":2}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"title":"x","license":"y","rows":0,"column_count":0}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"title":"tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt","license":"llllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll","rows":1000000000,"column_count":100}\n'
 '\n'
 '## case\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"title":"x","license":"y","rows":0,"column_count":2}\n'
 '\n'
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rows-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rows-high\n'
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
 '## empty-license\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## columns-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## column-empty\n'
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
 '## missing-metadata\n'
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
  'input': {'metadata': {'title': 'SYN', 'license': 'CC0', 'rows': 15, 'columns': ['b', 'a']}},
  'expected': {'title': 'SYN', 'license': 'CC0', 'rows': 15, 'column_count': 2},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': 0, 'columns': []}},
  'expected': {'title': 'x', 'license': 'y', 'rows': 0, 'column_count': 0},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt',
                         'license': 'llllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll',
                         'rows': 1000000000,
                         'columns': ['c0',
                                     'c1',
                                     'c2',
                                     'c3',
                                     'c4',
                                     'c5',
                                     'c6',
                                     'c7',
                                     'c8',
                                     'c9',
                                     'c10',
                                     'c11',
                                     'c12',
                                     'c13',
                                     'c14',
                                     'c15',
                                     'c16',
                                     'c17',
                                     'c18',
                                     'c19',
                                     'c20',
                                     'c21',
                                     'c22',
                                     'c23',
                                     'c24',
                                     'c25',
                                     'c26',
                                     'c27',
                                     'c28',
                                     'c29',
                                     'c30',
                                     'c31',
                                     'c32',
                                     'c33',
                                     'c34',
                                     'c35',
                                     'c36',
                                     'c37',
                                     'c38',
                                     'c39',
                                     'c40',
                                     'c41',
                                     'c42',
                                     'c43',
                                     'c44',
                                     'c45',
                                     'c46',
                                     'c47',
                                     'c48',
                                     'c49',
                                     'c50',
                                     'c51',
                                     'c52',
                                     'c53',
                                     'c54',
                                     'c55',
                                     'c56',
                                     'c57',
                                     'c58',
                                     'c59',
                                     'c60',
                                     'c61',
                                     'c62',
                                     'c63',
                                     'c64',
                                     'c65',
                                     'c66',
                                     'c67',
                                     'c68',
                                     'c69',
                                     'c70',
                                     'c71',
                                     'c72',
                                     'c73',
                                     'c74',
                                     'c75',
                                     'c76',
                                     'c77',
                                     'c78',
                                     'c79',
                                     'c80',
                                     'c81',
                                     'c82',
                                     'c83',
                                     'c84',
                                     'c85',
                                     'c86',
                                     'c87',
                                     'c88',
                                     'c89',
                                     'c90',
                                     'c91',
                                     'c92',
                                     'c93',
                                     'c94',
                                     'c95',
                                     'c96',
                                     'c97',
                                     'c98',
                                     'c99']}},
  'expected': {'title': 'tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt',
               'license': 'llllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll',
               'rows': 1000000000,
               'column_count': 100},
  'oracle': 'max'},
 {'id': 'case',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': 0, 'columns': ['a', 'A']}},
  'expected': {'title': 'x', 'license': 'y', 'rows': 0, 'column_count': 2},
  'oracle': 'case'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': 1, 'columns': ['a', 'a']}},
  'oracle': 'sozlesme'},
 {'id': 'rows-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': -1, 'columns': []}},
  'oracle': 'sozlesme'},
 {'id': 'rows-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': 1000000001, 'columns': []}},
  'oracle': 'sozlesme'},
 {'id': 'empty-title',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': '', 'license': 'y', 'rows': 0, 'columns': []}},
  'oracle': 'sozlesme'},
 {'id': 'empty-license',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': '', 'rows': 0, 'columns': []}},
  'oracle': 'sozlesme'},
 {'id': 'columns-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x',
                         'license': 'y',
                         'rows': 1,
                         'columns': ['c0',
                                     'c1',
                                     'c2',
                                     'c3',
                                     'c4',
                                     'c5',
                                     'c6',
                                     'c7',
                                     'c8',
                                     'c9',
                                     'c10',
                                     'c11',
                                     'c12',
                                     'c13',
                                     'c14',
                                     'c15',
                                     'c16',
                                     'c17',
                                     'c18',
                                     'c19',
                                     'c20',
                                     'c21',
                                     'c22',
                                     'c23',
                                     'c24',
                                     'c25',
                                     'c26',
                                     'c27',
                                     'c28',
                                     'c29',
                                     'c30',
                                     'c31',
                                     'c32',
                                     'c33',
                                     'c34',
                                     'c35',
                                     'c36',
                                     'c37',
                                     'c38',
                                     'c39',
                                     'c40',
                                     'c41',
                                     'c42',
                                     'c43',
                                     'c44',
                                     'c45',
                                     'c46',
                                     'c47',
                                     'c48',
                                     'c49',
                                     'c50',
                                     'c51',
                                     'c52',
                                     'c53',
                                     'c54',
                                     'c55',
                                     'c56',
                                     'c57',
                                     'c58',
                                     'c59',
                                     'c60',
                                     'c61',
                                     'c62',
                                     'c63',
                                     'c64',
                                     'c65',
                                     'c66',
                                     'c67',
                                     'c68',
                                     'c69',
                                     'c70',
                                     'c71',
                                     'c72',
                                     'c73',
                                     'c74',
                                     'c75',
                                     'c76',
                                     'c77',
                                     'c78',
                                     'c79',
                                     'c80',
                                     'c81',
                                     'c82',
                                     'c83',
                                     'c84',
                                     'c85',
                                     'c86',
                                     'c87',
                                     'c88',
                                     'c89',
                                     'c90',
                                     'c91',
                                     'c92',
                                     'c93',
                                     'c94',
                                     'c95',
                                     'c96',
                                     'c97',
                                     'c98',
                                     'c99',
                                     'c100']}},
  'oracle': 'sozlesme'},
 {'id': 'column-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': 1, 'columns': ['']}},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'x', 'license': 'y', 'rows': True, 'columns': []}},
  'oracle': 'sozlesme'},
 {'id': 'missing-metadata', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'metadata': {'title': 'SYN', 'license': 'CC0', 'rows': 15, 'columns': ['b', 'a']}, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
