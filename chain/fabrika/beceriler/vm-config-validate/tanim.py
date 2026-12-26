"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'vm-config-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Vm config validate.'

GOVDE = ('# vm-config-validate 0.1.0\n'
 'SP03 atomic function. {"name":string,"memory_mib":integer,"vcpus":integer,"disk_gib":integer} name ASCII '
 '[A-Za-z0-9_-]{1,64}, memory128..1048576, vcpus1..256 disk1..10000. Return same fields, no VM launch.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['name', 'memory_mib', 'vcpus', 'disk_gib'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'pattern': '^[A-Za-z0-9_-]{1,64}$'},
                'memory_mib': {'type': 'integer', 'minimum': 128, 'maximum': 1048576},
                'vcpus': {'type': 'integer', 'minimum': 1, 'maximum': 256},
                'disk_gib': {'type': 'integer', 'minimum': 1, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['name', 'memory_mib', 'vcpus', 'disk_gib'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'pattern': '^[A-Za-z0-9_-]{1,64}$'},
                'memory_mib': {'type': 'integer', 'minimum': 128, 'maximum': 1048576},
                'vcpus': {'type': 'integer', 'minimum': 1, 'maximum': 256},
                'disk_gib': {'type': 'integer', 'minimum': 1, 'maximum': 10000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'name'

OGRETI = 'Synthetic valid configuration returned unchanged after bounded syntactic validation.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic valid configuration returned unchanged after '
 'bounded syntactic validation. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic valid configuration returned unchanged after '
 'bounded syntactic validation. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"name":"SYN-vm","memory_mib":2048,"vcpus":2,"disk_gib":30}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"name":"x","memory_mib":128,"vcpus":1,"disk_gib":1}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"name":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","memory_mib":1048576,"vcpus":256,"disk_gib":10000}\n'
 '\n'
 '## canonical\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"name":"_","memory_mib":128,"vcpus":1,"disk_gib":1}\n'
 '\n'
 '## name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## mem-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## mem-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## cpu-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## cpu-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## disk-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## disk-high\n'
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
 '## missing-memory_mib\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-vcpus\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-disk_gib\n'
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
  'input': {'name': 'SYN-vm', 'memory_mib': 2048, 'vcpus': 2, 'disk_gib': 30},
  'expected': {'name': 'SYN-vm', 'memory_mib': 2048, 'vcpus': 2, 'disk_gib': 30},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 1},
  'expected': {'name': 'x', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 1},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'memory_mib': 1048576,
            'vcpus': 256,
            'disk_gib': 10000},
  'expected': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
               'memory_mib': 1048576,
               'vcpus': 256,
               'disk_gib': 10000},
  'oracle': 'max'},
 {'id': 'canonical',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'name': '_', 'memory_mib': 128.0, 'vcpus': 1.0, 'disk_gib': 1.0},
  'expected': {'name': '_', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 1},
  'oracle': 'canonical'},
 {'id': 'name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'a b', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'name-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': '', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'mem-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 127, 'vcpus': 1, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'mem-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 1048577, 'vcpus': 1, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'cpu-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 128, 'vcpus': 0, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'cpu-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 128, 'vcpus': 257, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'disk-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 0},
  'oracle': 'sozlesme'},
 {'id': 'disk-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 128, 'vcpus': 1, 'disk_gib': 10001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'memory_mib': 128, 'vcpus': True, 'disk_gib': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'memory_mib': 2048, 'vcpus': 2, 'disk_gib': 30},
  'oracle': 'sozlesme'},
 {'id': 'missing-memory_mib',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'SYN-vm', 'vcpus': 2, 'disk_gib': 30},
  'oracle': 'sozlesme'},
 {'id': 'missing-vcpus',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'SYN-vm', 'memory_mib': 2048, 'disk_gib': 30},
  'oracle': 'sozlesme'},
 {'id': 'missing-disk_gib',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'SYN-vm', 'memory_mib': 2048, 'vcpus': 2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'SYN-vm', 'memory_mib': 2048, 'vcpus': 2, 'disk_gib': 30, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
