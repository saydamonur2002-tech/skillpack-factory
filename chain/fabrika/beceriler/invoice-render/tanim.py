"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'invoice-render'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Invoice render.'

GOVDE = ('# invoice-render 0.1.0\n'
 'SP03 atomic function. '
 '{"number":string,"customer":string,"lines":[{"description":string,"quantity":integer,"unit_cents":integer},...]} '
 'nonempty strings <=128, lines<=100, qty0..10000 unit0..1000000. Return {"html":string} exact '
 "'<article><h1>Invoice '+escaped(number)+'</h1><p>'+escaped(customer)+'</p><table>' + each "
 "'<tr><td>'+escaped(description)+'</td><td>'+qty+'</td><td>'+unit+'</td><td>'+qty*unit+'</td></tr>' + "
 "'</table><p>Total: '+sum+'</p></article>'; html.escape quote=True.\n"
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['number', 'customer', 'lines'],
 'additionalProperties': False,
 'properties': {'number': {'type': 'string', 'minLength': 1, 'maxLength': 128},
                'customer': {'type': 'string', 'minLength': 1, 'maxLength': 128},
                'lines': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['description', 'quantity', 'unit_cents'],
                                    'additionalProperties': False,
                                    'properties': {'description': {'type': 'string',
                                                                   'minLength': 1,
                                                                   'maxLength': 128},
                                                   'quantity': {'type': 'integer',
                                                                'minimum': 0,
                                                                'maximum': 10000},
                                                   'unit_cents': {'type': 'integer',
                                                                  'minimum': 0,
                                                                  'maximum': 1000000}}},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['html'],
 'additionalProperties': False,
 'properties': {'html': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty-number'

OGRETI = 'Manual cents multiplication and exact escaped HTML template. Synthetic identifiers.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual cents multiplication and exact escaped HTML '
 'template. Synthetic identifiers. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual cents multiplication and exact escaped HTML '
 'template. Synthetic identifiers. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"html":"<article><h1>Invoice '
 'SYN-1</h1><p>Demo</p><table><tr><td>A</td><td>2</td><td>50</td><td>100</td></tr><tr><td>B</td><td>3</td><td>17</td><td>51</td></tr></table><p>Total: '
 '151</p></article>"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"html":"<article><h1>Invoice x</h1><p>y</p><table></table><p>Total: 0</p></article>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"html":"<article><h1>Invoice '
 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</h1><p>yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy</p><table><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr></table><p>Total: '
 '1000000000000</p></article>"}\n'
 '\n'
 '## escape\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"html":"<article><h1>Invoice '
 '&lt;&amp;</h1><p>&quot;&#x27;</p><table><tr><td>&gt;</td><td>0</td><td>1</td><td>0</td></tr></table><p>Total: '
 '0</p></article>"}\n'
 '\n'
 '## empty-number\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-desc\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## negative\n'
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
 '## count\n'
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
 '## missing-number\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-customer\n'
 '\n'
 'Zorunlu alan eksik.\n'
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
  'input': {'number': 'SYN-1',
            'customer': 'Demo',
            'lines': [{'description': 'A', 'quantity': 2, 'unit_cents': 50},
                      {'description': 'B', 'quantity': 3, 'unit_cents': 17}]},
  'expected': {'html': '<article><h1>Invoice '
                       'SYN-1</h1><p>Demo</p><table><tr><td>A</td><td>2</td><td>50</td><td>100</td></tr><tr><td>B</td><td>3</td><td>17</td><td>51</td></tr></table><p>Total: '
                       '151</p></article>'},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'number': 'x', 'customer': 'y', 'lines': []},
  'expected': {'html': '<article><h1>Invoice x</h1><p>y</p><table></table><p>Total: 0</p></article>'},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'number': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'customer': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy',
            'lines': [{'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000},
                      {'description': 'Z', 'quantity': 10000, 'unit_cents': 1000000}]},
  'expected': {'html': '<article><h1>Invoice '
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</h1><p>yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy</p><table><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr><tr><td>Z</td><td>10000</td><td>1000000</td><td>10000000000</td></tr></table><p>Total: '
                       '1000000000000</p></article>'},
  'oracle': 'max'},
 {'id': 'escape',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'number': '<&',
            'customer': '"\'',
            'lines': [{'description': '>', 'quantity': 0, 'unit_cents': 1}]},
  'expected': {'html': '<article><h1>Invoice '
                       '&lt;&amp;</h1><p>&quot;&#x27;</p><table><tr><td>&gt;</td><td>0</td><td>1</td><td>0</td></tr></table><p>Total: '
                       '0</p></article>'},
  'oracle': 'escape'},
 {'id': 'empty-number',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': '', 'customer': 'y', 'lines': []},
  'oracle': 'sozlesme'},
 {'id': 'empty-desc',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'x', 'customer': 'y', 'lines': [{'description': '', 'quantity': 0, 'unit_cents': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'negative',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'x', 'customer': 'y', 'lines': [{'description': 'd', 'quantity': -1, 'unit_cents': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'unit-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'x',
            'customer': 'y',
            'lines': [{'description': 'd', 'quantity': 1, 'unit_cents': 1000001}]},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'x',
            'customer': 'y',
            'lines': [{'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0},
                      {'description': 'd', 'quantity': 0, 'unit_cents': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'x',
            'customer': 'y',
            'lines': [{'description': 'd', 'quantity': True, 'unit_cents': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-number',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'customer': 'Demo',
            'lines': [{'description': 'A', 'quantity': 2, 'unit_cents': 50},
                      {'description': 'B', 'quantity': 3, 'unit_cents': 17}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-customer',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'SYN-1',
            'lines': [{'description': 'A', 'quantity': 2, 'unit_cents': 50},
                      {'description': 'B', 'quantity': 3, 'unit_cents': 17}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-lines',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'SYN-1', 'customer': 'Demo'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'number': 'SYN-1',
            'customer': 'Demo',
            'lines': [{'description': 'A', 'quantity': 2, 'unit_cents': 50},
                      {'description': 'B', 'quantity': 3, 'unit_cents': 17}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
