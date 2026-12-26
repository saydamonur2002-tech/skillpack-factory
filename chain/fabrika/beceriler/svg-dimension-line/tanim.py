"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'svg-dimension-line'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Format line with exactly four canonical coordinates.'

GOVDE = ('# svg-dimension-line 0.1.0\n'
 'SP03 atomic function. {"x1":integer,"y1":integer,"x2":integer,"y2":integer} coords -10000..10000. Return '
 '{"svg":string} exact \'<line x1="X1" y1="Y1" x2="X2" y2="Y2" stroke="black"/>\' using canonical integers.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['x1', 'y1', 'x2', 'y2'],
 'additionalProperties': False,
 'properties': {'x1': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'y1': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'x2': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                'y2': {'type': 'integer', 'minimum': -10000, 'maximum': 10000}}}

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

ORNEK_GECERSIZ = 'x1-low'

OGRETI = 'Exact markup literal; mathematical integer formatting canonicalizes zero.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact markup literal; mathematical integer formatting '
 'canonicalizes zero. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact markup literal; mathematical integer formatting '
 'canonicalizes zero. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"svg":"<line x1=\\"1\\" y1=\\"2\\" x2=\\"3\\" y2=\\"4\\" stroke=\\"black\\"/>"}\n'
 '\n'
 '## bounds\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"svg":"<line x1=\\"-10000\\" y1=\\"10000\\" x2=\\"10000\\" y2=\\"-10000\\" '
 'stroke=\\"black\\"/>"}\n'
 '\n'
 '## coincident\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"svg":"<line x1=\\"0\\" y1=\\"0\\" x2=\\"0\\" y2=\\"0\\" stroke=\\"black\\"/>"}\n'
 '\n'
 '## integer-number\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"svg":"<line x1=\\"1\\" y1=\\"0\\" x2=\\"-2\\" y2=\\"3\\" stroke=\\"black\\"/>"}\n'
 '\n'
 '## x1-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y1-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x2-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y2-high\n'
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
 '## fractional\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-x1\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-y1\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-x2\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-y2\n'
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
  'input': {'x1': 1, 'y1': 2, 'x2': 3, 'y2': 4},
  'expected': {'svg': '<line x1="1" y1="2" x2="3" y2="4" stroke="black"/>'},
  'oracle': 'ordinary'},
 {'id': 'bounds',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x1': -10000, 'y1': 10000, 'x2': 10000, 'y2': -10000},
  'expected': {'svg': '<line x1="-10000" y1="10000" x2="10000" y2="-10000" stroke="black"/>'},
  'oracle': 'bounds'},
 {'id': 'coincident',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x1': 0, 'y1': 0, 'x2': 0, 'y2': 0},
  'expected': {'svg': '<line x1="0" y1="0" x2="0" y2="0" stroke="black"/>'},
  'oracle': 'coincident'},
 {'id': 'integer-number',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x1': 1.0, 'y1': -0.0, 'x2': -2.0, 'y2': 3.0},
  'expected': {'svg': '<line x1="1" y1="0" x2="-2" y2="3" stroke="black"/>'},
  'oracle': 'integer-number'},
 {'id': 'x1-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': -10001, 'y1': 0, 'x2': 0, 'y2': 0},
  'oracle': 'sozlesme'},
 {'id': 'y1-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 0, 'y1': 10001, 'x2': 0, 'y2': 0},
  'oracle': 'sozlesme'},
 {'id': 'x2-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 0, 'y1': 0, 'x2': -10001, 'y2': 0},
  'oracle': 'sozlesme'},
 {'id': 'y2-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 0, 'y1': 0, 'x2': 0, 'y2': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': False, 'y1': 0, 'x2': 0, 'y2': 0},
  'oracle': 'sozlesme'},
 {'id': 'fractional',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 0, 'y1': 0, 'x2': 0, 'y2': 0.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-x1',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'y1': 2, 'x2': 3, 'y2': 4},
  'oracle': 'sozlesme'},
 {'id': 'missing-y1',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 1, 'x2': 3, 'y2': 4},
  'oracle': 'sozlesme'},
 {'id': 'missing-x2',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 1, 'y1': 2, 'y2': 4},
  'oracle': 'sozlesme'},
 {'id': 'missing-y2',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 1, 'y1': 2, 'x2': 3},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x1': 1, 'y1': 2, 'x2': 3, 'y2': 4, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
