"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'svg-text-layout'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Svg text layout.'

GOVDE = ('# svg-text-layout 0.1.0\n'
 'SP03 atomic function. {"x":integer,"y":integer,"text":string} coords -10000..10000 text <=512 and valid '
 'XML characters (no forbidden control except tab/LF/CR). Return {"svg":string} \'<text x="X" '
 'y="Y">escaped_text</text>\' escape &,<,> as &amp;,&lt;,&gt;, quotes unchanged.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['x', 'y', 'text'],
 'additionalProperties': False,
 'properties': {'x': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'y': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'text': {'type': 'string', 'minLength': 0, 'maxLength': 512}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['svg'],
 'additionalProperties': False,
 'properties': {'svg': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'x-low'

OGRETI = 'Only markup-sensitive text characters escaped; quotes and allowed XML whitespace literal.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Only markup-sensitive text characters escaped; quotes '
 'and allowed XML whitespace literal. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Only markup-sensitive text characters escaped; quotes '
 'and allowed XML whitespace literal. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"svg":"<text x=\\"10\\" y=\\"-2\\">A &amp; B &lt; C &gt; D</text>"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"svg":"<text x=\\"-10000\\" y=\\"10000\\"></text>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"svg":"<text x=\\"10000\\" '
 'y=\\"-10000\\">xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</text>"}\n'
 '\n'
 '## quotes\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"svg":"<text x=\\"0\\" y=\\"0\\">\\"\\"\'\\"\\t\\n\\r</text>"}\n'
 '\n'
 '## x-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nul\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## control\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long\n'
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
 '## missing-x\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-y\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-text\n'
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
  'input': {'x': 10, 'y': -2, 'text': 'A & B < C > D'},
  'expected': {'svg': '<text x="10" y="-2">A &amp; B &lt; C &gt; D</text>'},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x': -10000, 'y': 10000, 'text': ''},
  'expected': {'svg': '<text x="-10000" y="10000"></text>'},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x': 10000,
            'y': -10000,
            'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'expected': {'svg': '<text x="10000" '
                      'y="-10000">xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</text>'},
  'oracle': 'max'},
 {'id': 'quotes',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x': 0, 'y': -0.0, 'text': '""\'"\t\n\r'},
  'expected': {'svg': '<text x="0" y="0">""\'"\t\n\r</text>'},
  'oracle': 'quotes'},
 {'id': 'x-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': -10001, 'y': 0, 'text': ''},
  'oracle': 'sozlesme'},
 {'id': 'y-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 10001, 'text': ''},
  'oracle': 'sozlesme'},
 {'id': 'nul',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'text': '\x00'},
  'oracle': 'sozlesme'},
 {'id': 'control',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'y': 0, 'text': '\x01'},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0,
            'y': 0,
            'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': True, 'y': 0, 'text': ''},
  'oracle': 'sozlesme'},
 {'id': 'missing-x',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'y': -2, 'text': 'A & B < C > D'},
  'oracle': 'sozlesme'},
 {'id': 'missing-y',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 10, 'text': 'A & B < C > D'},
  'oracle': 'sozlesme'},
 {'id': 'missing-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 10, 'y': -2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 10, 'y': -2, 'text': 'A & B < C > D', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
