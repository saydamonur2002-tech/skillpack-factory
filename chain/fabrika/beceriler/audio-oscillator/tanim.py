"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'audio-oscillator'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Audio oscillator.'

GOVDE = ('# audio-oscillator 0.1.0\n'
 'SP03 atomic function. {"frequency_hz":integer,"sample_rate":integer,"samples":integer,"amplitude":integer} '
 'frequency 1..1000 sample_rate 8000..48000 samples 0..512 amplitude 0..32767. Return {"pcm":[integer,...]} '
 'square wave: phase=(i*frequency)%sample_rate; sample amplitude if 2*phase<sample_rate else -amplitude. No '
 'audio file.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['frequency_hz', 'sample_rate', 'samples', 'amplitude'],
 'additionalProperties': False,
 'properties': {'frequency_hz': {'type': 'integer', 'minimum': 1, 'maximum': 1000},
                'sample_rate': {'type': 'integer', 'minimum': 8000, 'maximum': 48000},
                'samples': {'type': 'integer', 'minimum': 0, 'maximum': 512},
                'amplitude': {'type': 'integer', 'minimum': 0, 'maximum': 32767}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['pcm'],
 'additionalProperties': False,
 'properties': {'pcm': {'type': 'array',
                        'items': {'type': 'integer', 'minimum': -32768, 'maximum': 32767},
                        'minItems': 0,
                        'maxItems': 512,
                        'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'period'

ORNEK_GECERSIZ = 'freq-low'

OGRETI = 'Independent phase fractions for square wave; half period boundary negative.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent phase fractions for square wave; half period '
 'boundary negative. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent phase fractions for square wave; half period '
 'boundary negative. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## period\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"pcm":[2,2,2,2,-2,-2,-2,-2,2,2]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"pcm":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"pcm":[32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767,-32767]}\n'
 '\n'
 '## fractional-cycle\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"pcm":[1,1,1,1,1,-1,-1,-1,-1,1]}\n'
 '\n'
 '## silent\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"pcm":[0,0,0,0,0,0,0,0,0,0]}\n'
 '\n'
 '## freq-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## freq-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rate-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rate-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## count-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## amp-high\n'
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
 '## missing-frequency_hz\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-sample_rate\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-samples\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-amplitude\n'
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

VEKTORLER = [{'id': 'period',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'frequency_hz': 1000, 'sample_rate': 8000, 'samples': 10, 'amplitude': 2},
  'expected': {'pcm': [2, 2, 2, 2, -2, -2, -2, -2, 2, 2]},
  'oracle': 'period'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'frequency_hz': 1, 'sample_rate': 8000, 'samples': 0, 'amplitude': 0},
  'expected': {'pcm': []},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'frequency_hz': 1000, 'sample_rate': 48000, 'samples': 512, 'amplitude': 32767},
  'expected': {'pcm': [32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767,
                       -32767]},
  'oracle': 'max'},
 {'id': 'fractional-cycle',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'frequency_hz': 900, 'sample_rate': 8000, 'samples': 10, 'amplitude': 1},
  'expected': {'pcm': [1, 1, 1, 1, 1, -1, -1, -1, -1, 1]},
  'oracle': 'fractional-cycle'},
 {'id': 'silent',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'frequency_hz': 1000, 'sample_rate': 8000, 'samples': 10, 'amplitude': 0},
  'expected': {'pcm': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
  'oracle': 'silent'},
 {'id': 'freq-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 0, 'sample_rate': 8000, 'samples': 0, 'amplitude': 0},
  'oracle': 'sozlesme'},
 {'id': 'freq-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1001, 'sample_rate': 8000, 'samples': 0, 'amplitude': 0},
  'oracle': 'sozlesme'},
 {'id': 'rate-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1, 'sample_rate': 7999, 'samples': 0, 'amplitude': 0},
  'oracle': 'sozlesme'},
 {'id': 'rate-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1, 'sample_rate': 48001, 'samples': 0, 'amplitude': 0},
  'oracle': 'sozlesme'},
 {'id': 'count-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1, 'sample_rate': 8000, 'samples': 513, 'amplitude': 0},
  'oracle': 'sozlesme'},
 {'id': 'amp-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1, 'sample_rate': 8000, 'samples': 0, 'amplitude': 32768},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1, 'sample_rate': 8000, 'samples': True, 'amplitude': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-frequency_hz',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'sample_rate': 8000, 'samples': 10, 'amplitude': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-sample_rate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1000, 'samples': 10, 'amplitude': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-samples',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1000, 'sample_rate': 8000, 'amplitude': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-amplitude',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1000, 'sample_rate': 8000, 'samples': 10},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'frequency_hz': 1000, 'sample_rate': 8000, 'samples': 10, 'amplitude': 2, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
