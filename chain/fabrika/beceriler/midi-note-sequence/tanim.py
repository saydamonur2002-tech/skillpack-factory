"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'midi-note-sequence'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Midi note sequence.'

GOVDE = ('# midi-note-sequence 0.1.0\n'
 'SP03 atomic function. '
 '{"notes":[{"pitch":integer,"start":integer,"duration":integer,"velocity":integer},...]} 0..100 notes '
 'pitch0..127 start0..1000000 duration1..1000000 velocity1..127. Return '
 '{"events":[{"tick":integer,"type":string,"pitch":integer,"velocity":integer},...]} note-on at start type '
 '"note_on" velocity, note-off at start+duration type "note_off" velocity0; sorted tick, note_off before on, '
 'pitch then velocity. Exact supplied notes only.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['notes'],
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
                          'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['events'],
 'additionalProperties': False,
 'properties': {'events': {'type': 'array',
                           'items': {'type': 'object',
                                     'required': ['tick', 'type', 'pitch', 'velocity'],
                                     'additionalProperties': False,
                                     'properties': {'tick': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 2000000},
                                                    'type': {'enum': ['note_on', 'note_off']},
                                                    'pitch': {'type': 'integer',
                                                              'minimum': 0,
                                                              'maximum': 127},
                                                    'velocity': {'type': 'integer',
                                                                 'minimum': 0,
                                                                 'maximum': 127}}},
                           'minItems': 0,
                           'maxItems': 200,
                           'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'single'

ORNEK_GECERSIZ = 'pitch-high'

OGRETI = 'Synthetic individual note events and coincident boundary fixtures only; event tuple order from contract.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic individual note events and coincident boundary '
 'fixtures only; event tuple order from contract. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic individual note events and coincident boundary '
 'fixtures only; event tuple order from contract. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## single\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"events":[{"tick":10,"type":"note_on","pitch":60,"velocity":80},{"tick":30,"type":"note_off","pitch":60,"velocity":0}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"events":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"events":[{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":1000000,"type":"note_on","pitch":127,"velocity":127},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0},{"tick":2000000,"type":"note_off","pitch":127,"velocity":0}]}\n'
 '\n'
 '## simultaneous\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"events":[{"tick":0,"type":"note_on","pitch":0,"velocity":1},{"tick":1,"type":"note_off","pitch":0,"velocity":0},{"tick":1,"type":"note_on","pitch":127,"velocity":1},{"tick":1,"type":"note_on","pitch":127,"velocity":127},{"tick":2,"type":"note_off","pitch":127,"velocity":0},{"tick":2,"type":"note_off","pitch":127,"velocity":0}]}\n'
 '\n'
 '## pitch-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## pitch-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duration-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## start-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## velocity-zero\n'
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
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'single',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'notes': [{'pitch': 60, 'start': 10, 'duration': 20, 'velocity': 80}]},
  'expected': {'events': [{'tick': 10, 'type': 'note_on', 'pitch': 60, 'velocity': 80},
                          {'tick': 30, 'type': 'note_off', 'pitch': 60, 'velocity': 0}]},
  'oracle': 'single'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': []},
  'expected': {'events': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127},
                      {'pitch': 127, 'start': 1000000, 'duration': 1000000, 'velocity': 127}]},
  'expected': {'events': [{'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 1000000, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2000000, 'type': 'note_off', 'pitch': 127, 'velocity': 0}]},
  'oracle': 'max'},
 {'id': 'simultaneous',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'notes': [{'pitch': 127, 'start': 1, 'duration': 1, 'velocity': 127},
                      {'pitch': 0, 'start': 0, 'duration': 1, 'velocity': 1},
                      {'pitch': 127, 'start': 1, 'duration': 1, 'velocity': 1}]},
  'expected': {'events': [{'tick': 0, 'type': 'note_on', 'pitch': 0, 'velocity': 1},
                          {'tick': 1, 'type': 'note_off', 'pitch': 0, 'velocity': 0},
                          {'tick': 1, 'type': 'note_on', 'pitch': 127, 'velocity': 1},
                          {'tick': 1, 'type': 'note_on', 'pitch': 127, 'velocity': 127},
                          {'tick': 2, 'type': 'note_off', 'pitch': 127, 'velocity': 0},
                          {'tick': 2, 'type': 'note_off', 'pitch': 127, 'velocity': 0}]},
  'oracle': 'simultaneous'},
 {'id': 'pitch-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 128, 'start': 0, 'duration': 1, 'velocity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'pitch-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': -1, 'start': 0, 'duration': 1, 'velocity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'duration-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 0, 'velocity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'start-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 1000001, 'duration': 1, 'velocity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'velocity-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 0}]},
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
                      {'pitch': 60, 'start': 0, 'duration': 1, 'velocity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': True, 'start': 0, 'duration': 1, 'velocity': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-notes', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'pitch': 60, 'start': 10, 'duration': 20, 'velocity': 80}], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
