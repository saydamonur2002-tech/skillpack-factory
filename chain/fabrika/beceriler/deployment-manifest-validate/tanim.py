"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'deployment-manifest-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Deployment manifest validate.'

GOVDE = ('# deployment-manifest-validate 0.1.0\n'
 'SP03 atomic function. {"name":string,"replicas":integer,"image":string} name lowercase DNS-style ASCII '
 '1..63, alnum start/end and hyphens inside; replicas 0..1000, image nonempty ASCII <=128 '
 '[A-Za-z0-9][A-Za-z0-9._/:@-]*. Return same fields. No deployment.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['name', 'replicas', 'image'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'pattern': '^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$'},
                'replicas': {'type': 'integer', 'minimum': 0, 'maximum': 1000},
                'image': {'type': 'string', 'pattern': '^[A-Za-z0-9][A-Za-z0-9._/:@-]{0,127}$'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['name', 'replicas', 'image'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'pattern': '^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$'},
                'replicas': {'type': 'integer', 'minimum': 0, 'maximum': 1000},
                'image': {'type': 'string', 'pattern': '^[A-Za-z0-9][A-Za-z0-9._/:@-]{0,127}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'name-upper'

OGRETI = 'Return validated synthetic manifest unchanged.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Return validated synthetic manifest unchanged. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Return validated synthetic manifest unchanged. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"name":"syn-app","replicas":3,"image":"syn/image:v1"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"name":"a","replicas":0,"image":"x"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"name":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","replicas":1000,"image":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}\n'
 '\n'
 '## double-hyphen\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"name":"a--b","replicas":1,"image":"x"}\n'
 '\n'
 '## name-upper\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-end\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## replicas-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## replicas-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-image\n'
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
 '## missing-name\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-replicas\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-image\n'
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
  'input': {'name': 'syn-app', 'replicas': 3, 'image': 'syn/image:v1'},
  'expected': {'name': 'syn-app', 'replicas': 3, 'image': 'syn/image:v1'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'a', 'replicas': 0, 'image': 'x'},
  'expected': {'name': 'a', 'replicas': 0, 'image': 'x'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
            'replicas': 1000,
            'image': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'expected': {'name': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
               'replicas': 1000,
               'image': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'max'},
 {'id': 'double-hyphen',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'name': 'a--b', 'replicas': 1.0, 'image': 'x'},
  'expected': {'name': 'a--b', 'replicas': 1, 'image': 'x'},
  'oracle': 'double-hyphen'},
 {'id': 'name-upper',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'A', 'replicas': 1, 'image': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'name-end',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a-', 'replicas': 1, 'image': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'name-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
            'replicas': 1,
            'image': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'replicas-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'replicas': -1, 'image': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'replicas-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'replicas': 1001, 'image': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'bad-image',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'replicas': 1, 'image': '!x'},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a', 'replicas': True, 'image': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'missing-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'replicas': 3, 'image': 'syn/image:v1'},
  'oracle': 'sozlesme'},
 {'id': 'missing-replicas',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'syn-app', 'image': 'syn/image:v1'},
  'oracle': 'sozlesme'},
 {'id': 'missing-image',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'syn-app', 'replicas': 3},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'syn-app', 'replicas': 3, 'image': 'syn/image:v1', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
