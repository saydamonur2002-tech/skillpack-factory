"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'invoice-total'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Sum invoice line net and per-line half-up tax, in cents.'

GOVDE = ('# invoice-total 0.1.0\n'
 'SP03 atomic function. {"lines":[{"unit_cents":integer,"quantity":integer,"tax_basis_points":integer},...]} '
 '0..100, unit 0..1000000 qty 0..10000 tax 0..10000. Per-line net=unit*qty, '
 'tax=round-half-up(net*rate/10000) integer. Return '
 '{"net_cents":integer,"tax_cents":integer,"total_cents":integer} sums.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['lines'],
 'additionalProperties': False,
 'properties': {'lines': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['unit_cents', 'quantity', 'tax_basis_points'],
                                    'additionalProperties': False,
                                    'properties': {'unit_cents': {'type': 'integer',
                                                                  'minimum': 0,
                                                                  'maximum': 1000000},
                                                   'quantity': {'type': 'integer',
                                                                'minimum': 0,
                                                                'maximum': 10000},
                                                   'tax_basis_points': {'type': 'integer',
                                                                        'minimum': 0,
                                                                        'maximum': 10000}}},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['net_cents', 'tax_cents', 'total_cents'],
 'additionalProperties': False,
 'properties': {'net_cents': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000000},
                'tax_cents': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000000},
                'total_cents': {'type': 'integer', 'minimum': 0, 'maximum': 2000000000000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count'

OGRETI = 'Net = unit*qty; her line tax = half-up(net*rate/10000); üç toplam tam cent.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Net = unit*qty; her line tax = half-up(net*rate/10000); '
 'üç toplam tam cent. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Net = unit*qty; her line tax = half-up(net*rate/10000); '
 'üç toplam tam cent. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 '200×.10=20; 300×.20=60.\n'
 '\n'
 'Beklenen: {"net_cents":500,"tax_cents":80,"total_cents":580}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"net_cents":0,"tax_cents":0,"total_cents":0}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"net_cents":1000000000000,"tax_cents":1000000000000,"total_cents":2000000000000}\n'
 '\n'
 '## lower\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"net_cents":0,"tax_cents":0,"total_cents":0}\n'
 '\n'
 '## half-up\n'
 '\n'
 'Her satır 0.5 cent → 1; satır bazlı toplam 2.\n'
 '\n'
 'Beklenen: {"net_cents":2,"tax_cents":2,"total_cents":4}\n'
 '\n'
 '## below-half\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"net_cents":1,"tax_cents":0,"total_cents":1}\n'
 '\n'
 '## above-half\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"net_cents":1,"tax_cents":1,"total_cents":2}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## qty-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## qty-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## tax-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## tax-high\n'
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
 '## fraction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing\n'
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
 '## missing-lines\n'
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
  'input': {'lines': [{'unit_cents': 100, 'quantity': 2, 'tax_basis_points': 1000},
                      {'unit_cents': 300, 'quantity': 1, 'tax_basis_points': 2000}]},
  'expected': {'net_cents': 500, 'tax_cents': 80, 'total_cents': 580},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'lines': []},
  'expected': {'net_cents': 0, 'tax_cents': 0, 'total_cents': 0},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000},
                      {'unit_cents': 1000000, 'quantity': 10000, 'tax_basis_points': 10000}]},
  'expected': {'net_cents': 1000000000000, 'tax_cents': 1000000000000, 'total_cents': 2000000000000},
  'oracle': 'max'},
 {'id': 'lower',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0}]},
  'expected': {'net_cents': 0, 'tax_cents': 0, 'total_cents': 0},
  'oracle': 'lower'},
 {'id': 'half-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'lines': [{'unit_cents': 1, 'quantity': 1, 'tax_basis_points': 5000},
                      {'unit_cents': 1, 'quantity': 1, 'tax_basis_points': 5000}]},
  'expected': {'net_cents': 2, 'tax_cents': 2, 'total_cents': 4},
  'oracle': 'half-up'},
 {'id': 'below-half',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'lines': [{'unit_cents': 1, 'quantity': 1, 'tax_basis_points': 4999}]},
  'expected': {'net_cents': 1, 'tax_cents': 0, 'total_cents': 1},
  'oracle': 'below-half'},
 {'id': 'above-half',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'lines': [{'unit_cents': 1, 'quantity': 1, 'tax_basis_points': 5001}]},
  'expected': {'net_cents': 1, 'tax_cents': 1, 'total_cents': 2},
  'oracle': 'above-half'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0},
                      {'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'unit-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': -1, 'quantity': 0, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'unit-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 1000001, 'quantity': 0, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'qty-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 0, 'quantity': -1, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'qty-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 0, 'quantity': 10001, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'tax-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 0, 'quantity': 0, 'tax_basis_points': -1}]},
  'oracle': 'sozlesme'},
 {'id': 'tax-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 0, 'quantity': 0, 'tax_basis_points': 10001}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': True, 'quantity': 1, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 1, 'quantity': 1.5, 'tax_basis_points': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'missing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 1, 'quantity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 1, 'quantity': 1, 'tax_basis_points': 0, 'x': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [None]},
  'oracle': 'sozlesme'},
 {'id': 'missing-lines', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'lines': [{'unit_cents': 100, 'quantity': 2, 'tax_basis_points': 1000},
                      {'unit_cents': 300, 'quantity': 1, 'tax_basis_points': 2000}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
