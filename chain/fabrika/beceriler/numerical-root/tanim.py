"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'numerical-root'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Solve a nonzero-slope linear equation.'

GOVDE = ('# numerical-root 0.1.0\n'
 'SP03 atomic function. {"a":integer,"b":integer} -100000..100000, a nonzero. Linear root ax+b=0; return '
 '{"root":string} -b/a fixed 6 decimals half-even, normalize negative zero.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['a', 'b'],
 'additionalProperties': False,
 'properties': {'a': {'type': 'integer', 'minimum': -100000, 'maximum': 100000},
                'b': {'type': 'integer', 'minimum': -100000, 'maximum': 100000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['root'],
 'additionalProperties': False,
 'properties': {'root': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'a-zero'

OGRETI = 'ax+b=0 → -b/a; exact rational half-even.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. ax+b=0 → -b/a; exact rational half-even. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. ax+b=0 → -b/a; exact rational half-even. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"root":"2.500000"}\n'
 '\n'
 '## fraction\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"root":"-0.333333"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"root":"1.000000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"root":"100000.000000"}\n'
 '\n'
 '## zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"root":"0.000000"}\n'
 '\n'
 '## half-even-down\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"root":"0.007812"}\n'
 '\n'
 '## half-even-up\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"root":"0.023438"}\n'
 '\n'
 '## a-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## a-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## a-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## b-high\n'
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
 '## fraction-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-a\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-b\n'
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
  'input': {'a': 2, 'b': -5},
  'expected': {'root': '2.500000'},
  'oracle': 'ordinary'},
 {'id': 'fraction',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'a': 3, 'b': 1},
  'expected': {'root': '-0.333333'},
  'oracle': 'fraction'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'a': -100000, 'b': 100000},
  'expected': {'root': '1.000000'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'a': 1, 'b': -100000},
  'expected': {'root': '100000.000000'},
  'oracle': 'max'},
 {'id': 'zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'a': 7, 'b': 0},
  'expected': {'root': '0.000000'},
  'oracle': 'zero'},
 {'id': 'half-even-down',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'a': 128, 'b': -1},
  'expected': {'root': '0.007812'},
  'oracle': 'half-even-down'},
 {'id': 'half-even-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'a': 128, 'b': -3},
  'expected': {'root': '0.023438'},
  'oracle': 'half-even-up'},
 {'id': 'a-zero', 'case': 'invalid', 'covers': ['limits'], 'input': {'a': 0, 'b': 1}, 'oracle': 'sozlesme'},
 {'id': 'a-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'a': -100001, 'b': 1},
  'oracle': 'sozlesme'},
 {'id': 'a-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'a': 100001, 'b': 1},
  'oracle': 'sozlesme'},
 {'id': 'b-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'a': 1, 'b': -100001},
  'oracle': 'sozlesme'},
 {'id': 'b-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'a': 1, 'b': 100001},
  'oracle': 'sozlesme'},
 {'id': 'bool', 'case': 'invalid', 'covers': ['limits'], 'input': {'a': True, 'b': 0}, 'oracle': 'sozlesme'},
 {'id': 'fraction-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'a': 1, 'b': 0.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-a', 'case': 'invalid', 'covers': ['limits'], 'input': {'b': -5}, 'oracle': 'sozlesme'},
 {'id': 'missing-b', 'case': 'invalid', 'covers': ['limits'], 'input': {'a': 2}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'a': 2, 'b': -5, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
