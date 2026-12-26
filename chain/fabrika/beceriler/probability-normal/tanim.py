"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'probability-normal'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Probability normal.'

GOVDE = ('# probability-normal 0.1.0\n'
 'SP03 atomic function. {"x":number,"mean":number,"stddev":number} finite x/mean [-1000,1000], stddev '
 '[0.01,1000]. Return {"cdf":string} normal CDF 0.5*(1+erf((x-mean)/(stddev*sqrt(2)))), fixed6 decimals '
 'nearest ties even.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['x', 'mean', 'stddev'],
 'additionalProperties': False,
 'properties': {'x': {'type': 'number', 'minimum': -1000, 'maximum': 1000},
                'mean': {'type': 'number', 'minimum': -1000, 'maximum': 1000},
                'stddev': {'type': 'number', 'minimum': 0.01, 'maximum': 1000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['cdf'],
 'additionalProperties': False,
 'properties': {'cdf': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'one-sigma'

ORNEK_GECERSIZ = 'x-low'

OGRETI = 'Standard normal integral at z=0, +/-1, 2 and very large tails; known independent rounded constants.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Standard normal integral at z=0, +/-1, 2 and very large '
 'tails; known independent rounded constants. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Standard normal integral at z=0, +/-1, 2 and very large '
 'tails; known independent rounded constants. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## one-sigma\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"cdf":"0.841345"}\n'
 '\n'
 '## negative-sigma\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"cdf":"0.158655"}\n'
 '\n'
 '## low\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cdf":"0.000000"}\n'
 '\n'
 '## high\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cdf":"1.000000"}\n'
 '\n'
 '## center\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cdf":"0.500000"}\n'
 '\n'
 '## two-sigma\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"cdf":"0.977250"}\n'
 '\n'
 '## x-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## mean-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## std-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## std-high\n'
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
 '## missing-mean\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-stddev\n'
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

VEKTORLER = [{'id': 'one-sigma',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'x': 1, 'mean': 0, 'stddev': 1},
  'expected': {'cdf': '0.841345'},
  'oracle': 'one-sigma'},
 {'id': 'negative-sigma',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'x': -1, 'mean': 0, 'stddev': 1},
  'expected': {'cdf': '0.158655'},
  'oracle': 'negative-sigma'},
 {'id': 'low',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x': -1000, 'mean': 1000, 'stddev': 0.01},
  'expected': {'cdf': '0.000000'},
  'oracle': 'low'},
 {'id': 'high',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'x': 1000, 'mean': -1000, 'stddev': 0.01},
  'expected': {'cdf': '1.000000'},
  'oracle': 'high'},
 {'id': 'center',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x': 1000, 'mean': 1000, 'stddev': 1000},
  'expected': {'cdf': '0.500000'},
  'oracle': 'center'},
 {'id': 'two-sigma',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'x': 2, 'mean': 0, 'stddev': 1},
  'expected': {'cdf': '0.977250'},
  'oracle': 'two-sigma'},
 {'id': 'x-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': -1001, 'mean': 0, 'stddev': 1},
  'oracle': 'sozlesme'},
 {'id': 'mean-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'mean': 1001, 'stddev': 1},
  'oracle': 'sozlesme'},
 {'id': 'std-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'mean': 0, 'stddev': 0.009},
  'oracle': 'sozlesme'},
 {'id': 'std-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 0, 'mean': 0, 'stddev': 1001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': True, 'mean': 0, 'stddev': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-x',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'mean': 0, 'stddev': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-mean',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 1, 'stddev': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-stddev',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 1, 'mean': 0},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'x': 1, 'mean': 0, 'stddev': 1, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
