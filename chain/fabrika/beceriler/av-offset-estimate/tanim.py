"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'av-offset-estimate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Av offset estimate.'

GOVDE = ('# av-offset-estimate 0.1.0\n'
 'SP03 atomic function. {"audio_ms":integer,"video_ms":integer} each 0..1000000000. Return '
 '{"offset_ms":integer} video_ms-audio_ms so adding to audio aligns markers.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['audio_ms', 'video_ms'],
 'additionalProperties': False,
 'properties': {'audio_ms': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000},
                'video_ms': {'type': 'integer', 'minimum': 0, 'maximum': 1000000000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['offset_ms'],
 'additionalProperties': False,
 'properties': {'offset_ms': {'type': 'integer', 'minimum': -1000000000, 'maximum': 1000000000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'positive'

ORNEK_GECERSIZ = 'audio-low'

OGRETI = 'Video minus audio; adding offset aligns the marks.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Video minus audio; adding offset aligns the marks. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Video minus audio; adding offset aligns the marks. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## positive\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"offset_ms":15}\n'
 '\n'
 '## negative\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"offset_ms":-10}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"offset_ms":-1000000000}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"offset_ms":1000000000}\n'
 '\n'
 '## same\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"offset_ms":0}\n'
 '\n'
 '## audio-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## audio-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## video-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## video-high\n'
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
 '## missing-audio_ms\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-video_ms\n'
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
  'input': {'audio_ms': 20, 'video_ms': 35},
  'expected': {'offset_ms': 15},
  'oracle': 'positive'},
 {'id': 'negative',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'audio_ms': 20, 'video_ms': 10},
  'expected': {'offset_ms': -10},
  'oracle': 'negative'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'audio_ms': 1000000000, 'video_ms': 0},
  'expected': {'offset_ms': -1000000000},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'audio_ms': 0, 'video_ms': 1000000000},
  'expected': {'offset_ms': 1000000000},
  'oracle': 'max'},
 {'id': 'same',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'audio_ms': 5, 'video_ms': 5},
  'expected': {'offset_ms': 0},
  'oracle': 'same'},
 {'id': 'audio-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': -1, 'video_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'audio-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': 1000000001, 'video_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'video-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': 0, 'video_ms': -1},
  'oracle': 'sozlesme'},
 {'id': 'video-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': 0, 'video_ms': 1000000001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': True, 'video_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-audio_ms',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'video_ms': 35},
  'oracle': 'sozlesme'},
 {'id': 'missing-video_ms',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': 20},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'audio_ms': 20, 'video_ms': 35, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
