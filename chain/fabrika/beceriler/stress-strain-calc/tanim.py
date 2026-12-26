"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'stress-strain-calc'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute stress and strain using six-place half-even rounding.'

GOVDE = ('# stress-strain-calc 0.1.0\n'
 'SP03 atomic function. {"force_n":number,"area_mm2":number,"extension_mm":number,"length_mm":number} finite '
 'force/extension [-10000,10000], area/length [0.001,10000]. Return {"stress_mpa":string,"strain":string} '
 'force/area and extension/length each fixed six decimals half-even Decimal(str(input)); negative zero '
 'normalize positive.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['force_n', 'area_mm2', 'extension_mm', 'length_mm'],
 'additionalProperties': False,
 'properties': {'force_n': {'type': 'number', 'minimum': -10000, 'maximum': 10000},
                'area_mm2': {'type': 'number', 'minimum': 0.001, 'maximum': 10000},
                'extension_mm': {'type': 'number', 'minimum': -10000, 'maximum': 10000},
                'length_mm': {'type': 'number', 'minimum': 0.001, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['stress_mpa', 'strain'],
 'additionalProperties': False,
 'properties': {'stress_mpa': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'},
                'strain': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'force-low'

OGRETI = 'Kuvvet/alan ve uzama/uzunluk; exact decimal, altı basamak ties-to-even, negatif sıfır pozitif.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Kuvvet/alan ve uzama/uzunluk; exact decimal, altı '
 'basamak ties-to-even, negatif sıfır pozitif. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Kuvvet/alan ve uzama/uzunluk; exact decimal, altı '
 'basamak ties-to-even, negatif sıfır pozitif. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"stress_mpa":"30.000000","strain":"0.020000"}\n'
 '\n'
 '## negative\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"stress_mpa":"-10.000000","strain":"-0.125000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"stress_mpa":"10000000.000000","strain":"10000000.000000"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"stress_mpa":"-10000000.000000","strain":"-10000000.000000"}\n'
 '\n'
 '## denominator-max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"stress_mpa":"0.000100","strain":"0.000100"}\n'
 '\n'
 '## half-even\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"stress_mpa":"1.234566","strain":"1.234568"}\n'
 '\n'
 '## negative-zero\n'
 '\n'
 '−10⁻⁷ yuvarlanınca pozitif sıfır.\n'
 '\n'
 'Beklenen: {"stress_mpa":"0.000000","strain":"0.000000"}\n'
 '\n'
 '## third\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"stress_mpa":"0.333333","strain":"0.666667"}\n'
 '\n'
 '## force-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## force-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## area-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## area-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extension-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extension-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-high\n'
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
 '## string\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-force_n\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-area_mm2\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-extension_mm\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-length_mm\n'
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
  'input': {'force_n': 300, 'area_mm2': 10, 'extension_mm': 2, 'length_mm': 100},
  'expected': {'stress_mpa': '30.000000', 'strain': '0.020000'},
  'oracle': 'ordinary'},
 {'id': 'negative',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'force_n': -30, 'area_mm2': 3, 'extension_mm': -1, 'length_mm': 8},
  'expected': {'stress_mpa': '-10.000000', 'strain': '-0.125000'},
  'oracle': 'negative'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'force_n': 10000, 'area_mm2': 0.001, 'extension_mm': 10000, 'length_mm': 0.001},
  'expected': {'stress_mpa': '10000000.000000', 'strain': '10000000.000000'},
  'oracle': 'max'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'force_n': -10000, 'area_mm2': 0.001, 'extension_mm': -10000, 'length_mm': 0.001},
  'expected': {'stress_mpa': '-10000000.000000', 'strain': '-10000000.000000'},
  'oracle': 'min'},
 {'id': 'denominator-max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 10000, 'extension_mm': 1, 'length_mm': 10000},
  'expected': {'stress_mpa': '0.000100', 'strain': '0.000100'},
  'oracle': 'denominator-max'},
 {'id': 'half-even',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'force_n': 1.2345665, 'area_mm2': 1, 'extension_mm': 1.2345675, 'length_mm': 1},
  'expected': {'stress_mpa': '1.234566', 'strain': '1.234568'},
  'oracle': 'half-even'},
 {'id': 'negative-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'force_n': -0.001, 'area_mm2': 10000, 'extension_mm': -0.001, 'length_mm': 10000},
  'expected': {'stress_mpa': '0.000000', 'strain': '0.000000'},
  'oracle': 'negative-zero'},
 {'id': 'third',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'force_n': 1, 'area_mm2': 3, 'extension_mm': 2, 'length_mm': 3},
  'expected': {'stress_mpa': '0.333333', 'strain': '0.666667'},
  'oracle': 'third'},
 {'id': 'force-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': -10001, 'area_mm2': 1, 'extension_mm': 1, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'force-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 10001, 'area_mm2': 1, 'extension_mm': 1, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'area-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 0, 'extension_mm': 1, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'area-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 10001, 'extension_mm': 1, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'extension-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 1, 'extension_mm': -10001, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'extension-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 1, 'extension_mm': 10001, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'length-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 1, 'extension_mm': 1, 'length_mm': 0},
  'oracle': 'sozlesme'},
 {'id': 'length-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 1, 'extension_mm': 1, 'length_mm': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': True, 'extension_mm': 1, 'length_mm': 1},
  'oracle': 'sozlesme'},
 {'id': 'string',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 1, 'area_mm2': 1, 'extension_mm': 1, 'length_mm': '1'},
  'oracle': 'sozlesme'},
 {'id': 'missing-force_n',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'area_mm2': 10, 'extension_mm': 2, 'length_mm': 100},
  'oracle': 'sozlesme'},
 {'id': 'missing-area_mm2',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 300, 'extension_mm': 2, 'length_mm': 100},
  'oracle': 'sozlesme'},
 {'id': 'missing-extension_mm',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 300, 'area_mm2': 10, 'length_mm': 100},
  'oracle': 'sozlesme'},
 {'id': 'missing-length_mm',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 300, 'area_mm2': 10, 'extension_mm': 2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'force_n': 300, 'area_mm2': 10, 'extension_mm': 2, 'length_mm': 100, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
