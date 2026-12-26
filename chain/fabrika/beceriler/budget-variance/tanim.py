"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'budget-variance'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Subtract actual spending from budget.'

GOVDE = ('# budget-variance 0.1.0\n'
 'SP03 atomic function. {"budget":integer,"actual":integer} each -1000000000..1000000000, return '
 '{"variance":integer} budget-actual. No bool.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['budget', 'actual'],
 'additionalProperties': False,
 'properties': {'budget': {'type': 'integer', 'minimum': -1000000000, 'maximum': 1000000000},
                'actual': {'type': 'integer', 'minimum': -1000000000, 'maximum': 1000000000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['variance'],
 'additionalProperties': False,
 'properties': {'variance': {'type': 'integer', 'minimum': -2000000000, 'maximum': 2000000000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'positive'

ORNEK_GECERSIZ = 'budget-below'

OGRETI = 'Bütçe eksi gerçekleşen tutar.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Bütçe eksi gerçekleşen tutar. Beklenen vektörler üretim '
 'koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Bütçe eksi gerçekleşen tutar. Beklenen vektörler üretim '
 'koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## positive\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"variance":25}\n'
 '\n'
 '## negative\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"variance":-25}\n'
 '\n'
 '## upper\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"variance":2000000000}\n'
 '\n'
 '## lower\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"variance":-2000000000}\n'
 '\n'
 '## equal\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"variance":0}\n'
 '\n'
 '## signed\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"variance":20}\n'
 '\n'
 '## budget-below\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## budget-above\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## actual-below\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## actual-above\n'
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
 '## type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-budget\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-actual\n'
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

VEKTORLER = [{'id': 'positive',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'budget': 100, 'actual': 75},
  'expected': {'variance': 25},
  'oracle': 'positive'},
 {'id': 'negative',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'budget': 50, 'actual': 75},
  'expected': {'variance': -25},
  'oracle': 'negative'},
 {'id': 'upper',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'budget': 1000000000, 'actual': -1000000000},
  'expected': {'variance': 2000000000},
  'oracle': 'upper'},
 {'id': 'lower',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'budget': -1000000000, 'actual': 1000000000},
  'expected': {'variance': -2000000000},
  'oracle': 'lower'},
 {'id': 'equal',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'budget': 0, 'actual': 0},
  'expected': {'variance': 0},
  'oracle': 'equal'},
 {'id': 'signed',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'budget': -30, 'actual': -50},
  'expected': {'variance': 20},
  'oracle': 'signed'},
 {'id': 'budget-below',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': -1000000001, 'actual': 0},
  'oracle': 'sozlesme'},
 {'id': 'budget-above',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': 1000000001, 'actual': 0},
  'oracle': 'sozlesme'},
 {'id': 'actual-below',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': 0, 'actual': -1000000001},
  'oracle': 'sozlesme'},
 {'id': 'actual-above',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': 0, 'actual': 1000000001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': True, 'actual': 1},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': 1, 'actual': 1.5},
  'oracle': 'sozlesme'},
 {'id': 'type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': '1', 'actual': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-budget',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'actual': 75},
  'oracle': 'sozlesme'},
 {'id': 'missing-actual',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': 100},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'budget': 100, 'actual': 75, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
