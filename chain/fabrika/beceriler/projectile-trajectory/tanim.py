"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'projectile-trajectory'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute projectile displacement under fixed gravity.'

GOVDE = ('# projectile-trajectory 0.1.0\n'
 'SP03 atomic function. {"vx_mm_s":integer,"vy_mm_s":integer,"time_ms":integer} velocities -100000..100000, '
 'time 0..10000, gravitational downward g=9810 mm/s². Return {"x_mm":string,"y_mm":string} x=vx*t, y=vy*t - '
 'g*t²/2 where t=time_ms/1000, fixed 3 decimals half-even, normalize negative zero.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['vx_mm_s', 'vy_mm_s', 'time_ms'],
 'additionalProperties': False,
 'properties': {'vx_mm_s': {'type': 'integer', 'minimum': -100000, 'maximum': 100000},
                'vy_mm_s': {'type': 'integer', 'minimum': -100000, 'maximum': 100000},
                'time_ms': {'type': 'integer', 'minimum': 0, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['x_mm', 'y_mm'],
 'additionalProperties': False,
 'properties': {'x_mm': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'},
                'y_mm': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'vx-low'

OGRETI = 'x=vx*t, y=vy*t−4905*t²; t=saniye, exact rational.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. x=vx*t, y=vy*t−4905*t²; t=saniye, exact rational. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. x=vx*t, y=vy*t−4905*t²; t=saniye, exact rational. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"x_mm":"1000.000","y_mm":"5095.000"}\n'
 '\n'
 '## negative\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"x_mm":"-4000.000","y_mm":"-21620.000"}\n'
 '\n'
 '## zero-time\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x_mm":"0.000","y_mm":"0.000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x_mm":"1000000.000","y_mm":"509500.000"}\n'
 '\n'
 '## min-vel\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x_mm":"-1000000.000","y_mm":"-1490500.000"}\n'
 '\n'
 '## millisecond\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x_mm":"0.001","y_mm":"-0.005"}\n'
 '\n'
 '## fraction\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x_mm":"50.000","y_mm":"-1126.250"}\n'
 '\n'
 '## vx-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## vx-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## vy-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## vy-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## time-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## time-high\n'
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
 '## fraction-input\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-vx_mm_s\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-vy_mm_s\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-time_ms\n'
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
  'input': {'vx_mm_s': 1000, 'vy_mm_s': 10000, 'time_ms': 1000},
  'expected': {'x_mm': '1000.000', 'y_mm': '5095.000'},
  'oracle': 'ordinary'},
 {'id': 'negative',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'vx_mm_s': -2000, 'vy_mm_s': -1000, 'time_ms': 2000},
  'expected': {'x_mm': '-4000.000', 'y_mm': '-21620.000'},
  'oracle': 'negative'},
 {'id': 'zero-time',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'vx_mm_s': -100000, 'vy_mm_s': 100000, 'time_ms': 0},
  'expected': {'x_mm': '0.000', 'y_mm': '0.000'},
  'oracle': 'zero-time'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'vx_mm_s': 100000, 'vy_mm_s': 100000, 'time_ms': 10000},
  'expected': {'x_mm': '1000000.000', 'y_mm': '509500.000'},
  'oracle': 'max'},
 {'id': 'min-vel',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'vx_mm_s': -100000, 'vy_mm_s': -100000, 'time_ms': 10000},
  'expected': {'x_mm': '-1000000.000', 'y_mm': '-1490500.000'},
  'oracle': 'min-vel'},
 {'id': 'millisecond',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'vx_mm_s': 1, 'vy_mm_s': 0, 'time_ms': 1},
  'expected': {'x_mm': '0.001', 'y_mm': '-0.005'},
  'oracle': 'millisecond'},
 {'id': 'fraction',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'vx_mm_s': 100, 'vy_mm_s': 200, 'time_ms': 500},
  'expected': {'x_mm': '50.000', 'y_mm': '-1126.250'},
  'oracle': 'fraction'},
 {'id': 'vx-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': -100001, 'vy_mm_s': 0, 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'vx-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 100001, 'vy_mm_s': 0, 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'vy-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 0, 'vy_mm_s': -100001, 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'vy-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 0, 'vy_mm_s': 100001, 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'time-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 0, 'vy_mm_s': 0, 'time_ms': -1},
  'oracle': 'sozlesme'},
 {'id': 'time-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 0, 'vy_mm_s': 0, 'time_ms': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': True, 'vy_mm_s': 0, 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'fraction-input',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 0, 'vy_mm_s': 0, 'time_ms': 0.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-vx_mm_s',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vy_mm_s': 10000, 'time_ms': 1000},
  'oracle': 'sozlesme'},
 {'id': 'missing-vy_mm_s',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 1000, 'time_ms': 1000},
  'oracle': 'sozlesme'},
 {'id': 'missing-time_ms',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 1000, 'vy_mm_s': 10000},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'vx_mm_s': 1000, 'vy_mm_s': 10000, 'time_ms': 1000, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
