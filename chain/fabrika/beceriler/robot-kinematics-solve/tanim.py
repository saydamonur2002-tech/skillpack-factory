"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'robot-kinematics-solve'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Robot kinematics solve.'

GOVDE = ('# robot-kinematics-solve 0.1.0\n'
 'SP03 atomic function. {"length1":number,"length2":number,"angle1_deg":number,"angle2_deg":number} finite '
 'positive lengths [0.001,1000], angles -360..360. Planar 2-link forward kinematics '
 'x=l1*cos(a1)+l2*cos(a1+a2), y same sin; radians. Return {"x":string,"y":string} fixed6 decimals nearest '
 'ties-even, normalize negative zero.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['length1', 'length2', 'angle1_deg', 'angle2_deg'],
 'additionalProperties': False,
 'properties': {'length1': {'type': 'number', 'minimum': 0.001, 'maximum': 1000},
                'length2': {'type': 'number', 'minimum': 0.001, 'maximum': 1000},
                'angle1_deg': {'type': 'number', 'minimum': -360, 'maximum': 360},
                'angle2_deg': {'type': 'number', 'minimum': -360, 'maximum': 360}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['x', 'y'],
 'additionalProperties': False,
 'properties': {'x': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'},
                'y': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'right-angle'

ORNEK_GECERSIZ = 'length-low'

OGRETI = 'Known trigonometric special angles and sqrt(2), negative zero normalized.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Known trigonometric special angles and sqrt(2), negative '
 'zero normalized. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Known trigonometric special angles and sqrt(2), negative '
 'zero normalized. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## right-angle\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"x":"2.000000","y":"3.000000"}\n'
 '\n'
 '## two-angles\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"x":"-2.000000","y":"1.000000"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":"0.002000","y":"0.000000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":"2000.000000","y":"0.000000"}\n'
 '\n'
 '## folded\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":"0.000000","y":"0.000000"}\n'
 '\n'
 '## diagonal\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"x":"1.414214","y":"1.414214"}\n'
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
 '## angle-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## angle-high\n'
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
 '## missing-length1\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-length2\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-angle1_deg\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-angle2_deg\n'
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

VEKTORLER = [{'id': 'right-angle',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'length1': 2, 'length2': 3, 'angle1_deg': 0, 'angle2_deg': 90},
  'expected': {'x': '2.000000', 'y': '3.000000'},
  'oracle': 'right-angle'},
 {'id': 'two-angles',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'length1': 1, 'length2': 2, 'angle1_deg': 90, 'angle2_deg': 90},
  'expected': {'x': '-2.000000', 'y': '1.000000'},
  'oracle': 'two-angles'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'length1': 0.001, 'length2': 0.001, 'angle1_deg': -360, 'angle2_deg': 360},
  'expected': {'x': '0.002000', 'y': '0.000000'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'length1': 1000, 'length2': 1000, 'angle1_deg': 360, 'angle2_deg': 0},
  'expected': {'x': '2000.000000', 'y': '0.000000'},
  'oracle': 'max'},
 {'id': 'folded',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'length1': 1, 'length2': 1, 'angle1_deg': 0, 'angle2_deg': 180},
  'expected': {'x': '0.000000', 'y': '0.000000'},
  'oracle': 'folded'},
 {'id': 'diagonal',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'length1': 1, 'length2': 1, 'angle1_deg': 45, 'angle2_deg': 0},
  'expected': {'x': '1.414214', 'y': '1.414214'},
  'oracle': 'diagonal'},
 {'id': 'length-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 0, 'length2': 1, 'angle1_deg': 0, 'angle2_deg': 0},
  'oracle': 'sozlesme'},
 {'id': 'length-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 1, 'length2': 1001, 'angle1_deg': 0, 'angle2_deg': 0},
  'oracle': 'sozlesme'},
 {'id': 'angle-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 1, 'length2': 1, 'angle1_deg': -361, 'angle2_deg': 0},
  'oracle': 'sozlesme'},
 {'id': 'angle-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 1, 'length2': 1, 'angle1_deg': 0, 'angle2_deg': 361},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 1, 'length2': 1, 'angle1_deg': True, 'angle2_deg': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-length1',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length2': 3, 'angle1_deg': 0, 'angle2_deg': 90},
  'oracle': 'sozlesme'},
 {'id': 'missing-length2',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 2, 'angle1_deg': 0, 'angle2_deg': 90},
  'oracle': 'sozlesme'},
 {'id': 'missing-angle1_deg',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 2, 'length2': 3, 'angle2_deg': 90},
  'oracle': 'sozlesme'},
 {'id': 'missing-angle2_deg',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 2, 'length2': 3, 'angle1_deg': 0},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'length1': 2, 'length2': 3, 'angle1_deg': 0, 'angle2_deg': 90, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
