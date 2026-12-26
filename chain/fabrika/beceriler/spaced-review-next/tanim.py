"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'spaced-review-next'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute next review interval with grade-dependent multiplier and cap.'

GOVDE = ('# spaced-review-next 0.1.0\n'
 'SP03 atomic function. {"interval_days":integer,"grade":integer} interval 0..3650, grade 0..5. Grade 0..2 '
 '->1; grade3 ->max(1,interval); grade4 ->max(1,interval*2) capped 3650; grade5 ->max(1,interval*3) capped '
 '3650. Return {"next_interval_days":integer}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['interval_days', 'grade'],
 'additionalProperties': False,
 'properties': {'interval_days': {'type': 'integer', 'minimum': 0, 'maximum': 3650},
                'grade': {'type': 'integer', 'minimum': 0, 'maximum': 5}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['next_interval_days'],
 'additionalProperties': False,
 'properties': {'next_interval_days': {'type': 'integer', 'minimum': 1, 'maximum': 3650}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'grade0'

ORNEK_GECERSIZ = 'interval-low'

OGRETI = '0..2 =>1, 3 =>max(1,interval), 4/5 => interval×2/3, alt 1 üst 3650.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. 0..2 =>1, 3 =>max(1,interval), 4/5 => interval×2/3, alt '
 '1 üst 3650. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. 0..2 =>1, 3 =>max(1,interval), 4/5 => interval×2/3, alt '
 '1 üst 3650. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## grade0\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"next_interval_days":1}\n'
 '\n'
 '## grade1\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"next_interval_days":1}\n'
 '\n'
 '## grade2\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"next_interval_days":1}\n'
 '\n'
 '## grade3\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"next_interval_days":7}\n'
 '\n'
 '## grade4\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"next_interval_days":14}\n'
 '\n'
 '## grade5\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"next_interval_days":21}\n'
 '\n'
 '## zero-interval\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":1}\n'
 '\n'
 '## max-interval\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":3650}\n'
 '\n'
 '## double-cap\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":3650}\n'
 '\n'
 '## triple-cap\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":3650}\n'
 '\n'
 '## double-exact\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":3650}\n'
 '\n'
 '## triple-below\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":3648}\n'
 '\n'
 '## zero-mult\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"next_interval_days":1}\n'
 '\n'
 '## interval-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## interval-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## grade-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## grade-high\n'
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
 '## missing-interval_days\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-grade\n'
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

VEKTORLER = [{'id': 'grade0',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'interval_days': 7, 'grade': 0},
  'expected': {'next_interval_days': 1},
  'oracle': 'grade0'},
 {'id': 'grade1',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'interval_days': 7, 'grade': 1},
  'expected': {'next_interval_days': 1},
  'oracle': 'grade1'},
 {'id': 'grade2',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'interval_days': 7, 'grade': 2},
  'expected': {'next_interval_days': 1},
  'oracle': 'grade2'},
 {'id': 'grade3',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'interval_days': 7, 'grade': 3},
  'expected': {'next_interval_days': 7},
  'oracle': 'grade3'},
 {'id': 'grade4',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'interval_days': 7, 'grade': 4},
  'expected': {'next_interval_days': 14},
  'oracle': 'grade4'},
 {'id': 'grade5',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'interval_days': 7, 'grade': 5},
  'expected': {'next_interval_days': 21},
  'oracle': 'grade5'},
 {'id': 'zero-interval',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'interval_days': 0, 'grade': 3},
  'expected': {'next_interval_days': 1},
  'oracle': 'zero-interval'},
 {'id': 'max-interval',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'interval_days': 3650, 'grade': 5},
  'expected': {'next_interval_days': 3650},
  'oracle': 'max-interval'},
 {'id': 'double-cap',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'interval_days': 1826, 'grade': 4},
  'expected': {'next_interval_days': 3650},
  'oracle': 'double-cap'},
 {'id': 'triple-cap',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'interval_days': 1217, 'grade': 5},
  'expected': {'next_interval_days': 3650},
  'oracle': 'triple-cap'},
 {'id': 'double-exact',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'interval_days': 1825, 'grade': 4},
  'expected': {'next_interval_days': 3650},
  'oracle': 'double-exact'},
 {'id': 'triple-below',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'interval_days': 1216, 'grade': 5},
  'expected': {'next_interval_days': 3648},
  'oracle': 'triple-below'},
 {'id': 'zero-mult',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'interval_days': 0, 'grade': 5},
  'expected': {'next_interval_days': 1},
  'oracle': 'zero-mult'},
 {'id': 'interval-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': -1, 'grade': 0},
  'oracle': 'sozlesme'},
 {'id': 'interval-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': 3651, 'grade': 0},
  'oracle': 'sozlesme'},
 {'id': 'grade-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': 7, 'grade': -1},
  'oracle': 'sozlesme'},
 {'id': 'grade-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': 7, 'grade': 6},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': True, 'grade': 1},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': 1, 'grade': 1.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-interval_days',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'grade': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-grade',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': 7},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'interval_days': 7, 'grade': 0, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
