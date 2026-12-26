"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'probability-binomial'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute an exact binomial probability rounded to eight places.'

GOVDE = ('# probability-binomial 0.1.0\n'
 'SP03 atomic function. {"n":integer,"k":integer,"p_basis_points":integer} n 0..100, k 0..n, p 0..10000. '
 'Exact C(n,k)*(p/10000)^k*(1-p/10000)^(n-k), 0^0=1. Return {"probability":string} fixed 8 decimals '
 'half-even.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['n', 'k', 'p_basis_points'],
 'additionalProperties': False,
 'properties': {'n': {'type': 'integer', 'minimum': 0, 'maximum': 100},
                'k': {'type': 'integer', 'minimum': 0, 'maximum': 100},
                'p_basis_points': {'type': 'integer', 'minimum': 0, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['probability'],
 'additionalProperties': False,
 'properties': {'probability': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{8}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'n-low'

OGRETI = 'Pascal üçgeni ve exact rational üs; sekiz basamak half-even.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Pascal üçgeni ve exact rational üs; sekiz basamak '
 'half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Pascal üçgeni ve exact rational üs; sekiz basamak '
 'half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 '6/16=0.375.\n'
 '\n'
 'Beklenen: {"probability":"0.37500000"}\n'
 '\n'
 '## weighted\n'
 '\n'
 '3×.25×.75².\n'
 '\n'
 'Beklenen: {"probability":"0.42187500"}\n'
 '\n'
 '## n-zero\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"probability":"1.00000000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Pascal üçgeni C(100,50), 2^100 ile kesin bölme.\n'
 '\n'
 'Beklenen: {"probability":"0.07958924"}\n'
 '\n'
 '## p-zero-kzero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"probability":"1.00000000"}\n'
 '\n'
 '## p-zero-kpositive\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"probability":"0.00000000"}\n'
 '\n'
 '## p-one-all\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"probability":"1.00000000"}\n'
 '\n'
 '## p-one-not-all\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"probability":"0.00000000"}\n'
 '\n'
 '## n-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## n-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## k-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## k-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## k-gt-n\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## p-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## p-high\n'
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
 '## missing-n\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-k\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-p_basis_points\n'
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
  'input': {'n': 4, 'k': 2, 'p_basis_points': 5000},
  'expected': {'probability': '0.37500000'},
  'oracle': 'ordinary'},
 {'id': 'weighted',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'n': 3, 'k': 1, 'p_basis_points': 2500},
  'expected': {'probability': '0.42187500'},
  'oracle': 'weighted'},
 {'id': 'n-zero',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'n': 0, 'k': 0, 'p_basis_points': 0},
  'expected': {'probability': '1.00000000'},
  'oracle': 'n-zero'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'n': 100, 'k': 50, 'p_basis_points': 5000},
  'expected': {'probability': '0.07958924'},
  'oracle': 'max'},
 {'id': 'p-zero-kzero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'n': 10, 'k': 0, 'p_basis_points': 0},
  'expected': {'probability': '1.00000000'},
  'oracle': 'p-zero-kzero'},
 {'id': 'p-zero-kpositive',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'n': 10, 'k': 1, 'p_basis_points': 0},
  'expected': {'probability': '0.00000000'},
  'oracle': 'p-zero-kpositive'},
 {'id': 'p-one-all',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'n': 10, 'k': 10, 'p_basis_points': 10000},
  'expected': {'probability': '1.00000000'},
  'oracle': 'p-one-all'},
 {'id': 'p-one-not-all',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'n': 10, 'k': 9, 'p_basis_points': 10000},
  'expected': {'probability': '0.00000000'},
  'oracle': 'p-one-not-all'},
 {'id': 'n-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': -1, 'k': 0, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'n-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 101, 'k': 0, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'k-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 1, 'k': -1, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'k-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 100, 'k': 101, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'k-gt-n',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 1, 'k': 2, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'p-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 1, 'k': 1, 'p_basis_points': -1},
  'oracle': 'sozlesme'},
 {'id': 'p-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 1, 'k': 1, 'p_basis_points': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': True, 'k': 0, 'p_basis_points': 0},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 1, 'k': 1, 'p_basis_points': 0.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-n',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'k': 2, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'missing-k',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 4, 'p_basis_points': 5000},
  'oracle': 'sozlesme'},
 {'id': 'missing-p_basis_points',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 4, 'k': 2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'n': 4, 'k': 2, 'p_basis_points': 5000, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
