"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'midi-write'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Midi write.'

GOVDE = ('# midi-write 0.1.0\n'
 'SP03 atomic function. '
 '{"notes":[{"pitch":integer,"start":integer,"duration":integer,"velocity":integer},...],"ticks_per_quarter":integer} '
 'up to100 notes pitch0..127 start0..1000000 duration1..1000000 velocity1..127, PPQ1..32767. Return '
 '{"midi_hex":string} format0 one track MThd length6 format0 track1 PPQ; MTrk length, delta-time VLQ, '
 'channel0 0x90/0x80, event sort tick/off before on/pitch/velocity, note-off velocity0, EOT delta0 FF2F00. '
 'Lower hex. Only user supplied exact notes.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['notes', 'ticks_per_quarter'],
 'additionalProperties': False,
 'properties': {'notes': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['pitch', 'start', 'duration', 'velocity'],
                                    'additionalProperties': False,
                                    'properties': {'pitch': {'type': 'integer', 'minimum': 0, 'maximum': 127},
                                                   'start': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 1000000},
                                                   'duration': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 1000000},
                                                   'velocity': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 127}}},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': False},
                'ticks_per_quarter': {'type': 'integer', 'minimum': 1, 'maximum': 32767}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['midi_hex'],
 'additionalProperties': False,
 'properties': {'midi_hex': {'type': 'string', 'pattern': '^[0-9a-f]+$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'single'

ORNEK_GECERSIZ = 'ppq-zero'

OGRETI = ('Independent MIDI chunk header and manually encoded VLQ bytes; only isolated synthetic notes and repeated '
 'equal pitch.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent MIDI chunk header and manually encoded VLQ '
 'bytes; only isolated synthetic notes and repeated equal pitch. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent MIDI chunk header and manually encoded VLQ '
 'bytes; only isolated synthetic notes and repeated equal pitch. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.\n'
 '\n'
 '## single\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"midi_hex":"4d546864000000060000000101e04d54726b0000000d00903c408100803c0000ff2f00"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"midi_hex":"4d546864000000060000000100014d54726b0000000400ff2f00"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"midi_hex":"4d54686400000006000000017fff4d54726b0000032400907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f01807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000ff2f00"}\n'
 '\n'
 '## tie\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"midi_hex":"4d546864000000060000000100014d54726b0000001400903c0101803c0000903c0201803c0000ff2f00"}\n'
 '\n'
 '## delta\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"midi_hex":"4d546864000000060000000100014d54726b0000000e8180009000010180000000ff2f00"}\n'
 '\n'
 '## ppq-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ppq-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## pitch\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duration\n'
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
 '## missing-notes\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-ticks_per_quarter\n'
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

VEKTORLER = [{'id': 'single',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 128, 'velocity': 64}], 'ticks_per_quarter': 480},
  'expected': {'midi_hex': '4d546864000000060000000101e04d54726b0000000d00903c408100803c0000ff2f00'},
  'oracle': 'single'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [], 'ticks_per_quarter': 1},
  'expected': {'midi_hex': '4d546864000000060000000100014d54726b0000000400ff2f00'},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127},
                      {'pitch': 127, 'start': 0, 'duration': 1, 'velocity': 127}],
            'ticks_per_quarter': 32767},
  'expected': {'midi_hex': '4d54686400000006000000017fff4d54726b0000032400907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f00907f7f01807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000807f0000ff2f00'},
  'oracle': 'max'},
 {'id': 'tie',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'notes': [{'pitch': 60, 'start': 1, 'duration': 1, 'velocity': 2},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1}],
            'ticks_per_quarter': 1},
  'expected': {'midi_hex': '4d546864000000060000000100014d54726b0000001400903c0101803c0000903c0201803c0000ff2f00'},
  'oracle': 'tie'},
 {'id': 'delta',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'notes': [{'pitch': 0, 'start': 16384, 'duration': 1, 'velocity': 1}], 'ticks_per_quarter': 1},
  'expected': {'midi_hex': '4d546864000000060000000100014d54726b0000000e8180009000010180000000ff2f00'},
  'oracle': 'delta'},
 {'id': 'ppq-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [], 'ticks_per_quarter': 0},
  'oracle': 'sozlesme'},
 {'id': 'ppq-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [], 'ticks_per_quarter': 32768},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1}],
            'ticks_per_quarter': 1},
  'oracle': 'sozlesme'},
 {'id': 'pitch',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 128, 'start': 0, 'duration': 1, 'velocity': 1}], 'ticks_per_quarter': 1},
  'oracle': 'sozlesme'},
 {'id': 'duration',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 0, 'velocity': 1}], 'ticks_per_quarter': 1},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [], 'ticks_per_quarter': True},
  'oracle': 'sozlesme'},
 {'id': 'missing-notes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'ticks_per_quarter': 480},
  'oracle': 'sozlesme'},
 {'id': 'missing-ticks_per_quarter',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 128, 'velocity': 64}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 128, 'velocity': 64}],
            'ticks_per_quarter': 480,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
