"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'ui-component-render'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Ui component render.'

GOVDE = ('# ui-component-render 0.1.0\n'
 'SP03 atomic function. {"type":string,"label":string,"id":string} type button/label/input, label<=256, id '
 'ASCII [A-Za-z_][A-Za-z0-9_-]{0,31}. Return {"html":string} button \'<button id="ID">escaped '
 'label</button>\', label \'<label for="ID">escaped label</label>\', input \'<input id="ID" '
 'aria-label="escaped label"/>\'; html.escape quote=True.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['type', 'label', 'id'],
 'additionalProperties': False,
 'properties': {'type': {'enum': ['button', 'label', 'input']},
                'label': {'type': 'string', 'minLength': 0, 'maxLength': 256},
                'id': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z0-9_-]{0,31}$'}}}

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

ORNEK_GECERLI = 'button'

ORNEK_GECERSIZ = 'type'

OGRETI = 'Literal element templates with HTML escaping including quotes.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Literal element templates with HTML escaping including '
 'quotes. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Literal element templates with HTML escaping including '
 'quotes. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## button\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"html":"<button id=\\"x\\">Demo</button>"}\n'
 '\n'
 '## label\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"html":"<label for=\\"_x\\">Value</label>"}\n'
 '\n'
 '## input\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"html":"<input id=\\"name\\" aria-label=\\"A&amp;B&quot;&#x27;\\"/>"}\n'
 '\n'
 '## empty-label\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"html":"<button id=\\"x\\"></button>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"html":"<label '
 'for=\\"yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\\">xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</label>"}\n'
 '\n'
 '## escape\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"html":"<button id=\\"A-1\\">&lt;&amp;&gt;</button>"}\n'
 '\n'
 '## type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## label-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-start\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-type\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-label\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-id\n'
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

VEKTORLER = [{'id': 'button',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'type': 'button', 'label': 'Demo', 'id': 'x'},
  'expected': {'html': '<button id="x">Demo</button>'},
  'oracle': 'button'},
 {'id': 'label',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'type': 'label', 'label': 'Value', 'id': '_x'},
  'expected': {'html': '<label for="_x">Value</label>'},
  'oracle': 'label'},
 {'id': 'input',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'type': 'input', 'label': 'A&B"\'', 'id': 'name'},
  'expected': {'html': '<input id="name" aria-label="A&amp;B&quot;&#x27;"/>'},
  'oracle': 'input'},
 {'id': 'empty-label',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'type': 'button', 'label': '', 'id': 'x'},
  'expected': {'html': '<button id="x"></button>'},
  'oracle': 'empty-label'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'type': 'label',
            'label': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'id': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy'},
  'expected': {'html': '<label '
                       'for="yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy">xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</label>'},
  'oracle': 'max'},
 {'id': 'escape',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'type': 'button', 'label': '<&>', 'id': 'A-1'},
  'expected': {'html': '<button id="A-1">&lt;&amp;&gt;</button>'},
  'oracle': 'escape'},
 {'id': 'type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'select', 'label': 'x', 'id': 'y'},
  'oracle': 'sozlesme'},
 {'id': 'label-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button',
            'label': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'id': 'y'},
  'oracle': 'sozlesme'},
 {'id': 'id-start',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button', 'label': 'x', 'id': '1'},
  'oracle': 'sozlesme'},
 {'id': 'id-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button', 'label': 'x', 'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'},
  'oracle': 'sozlesme'},
 {'id': 'id-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button', 'label': 'x', 'id': ''},
  'oracle': 'sozlesme'},
 {'id': 'missing-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'label': 'Demo', 'id': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'missing-label',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button', 'id': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'missing-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button', 'label': 'Demo'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'type': 'button', 'label': 'Demo', 'id': 'x', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
