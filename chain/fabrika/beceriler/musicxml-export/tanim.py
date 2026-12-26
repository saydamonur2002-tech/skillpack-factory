"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'musicxml-export'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Musicxml export.'

GOVDE = ('# musicxml-export 0.1.0\n'
 'SP03 atomic function. '
 '{"notes":[{"step":string,"octave":integer,"duration":integer},...],"divisions":integer} 0..100 notes A..G '
 'octave0..9 duration1..1000 divisions1..1000. Return {"xml":string} exact \'<score-partwise '
 'version="4.0"><part-list><score-part id="P1"><part-name>Music</part-name></score-part></part-list><part '
 'id="P1"><measure number="1"><attributes><divisions>N</divisions></attributes>\' then each '
 "'<note><pitch><step>S</step><octave>O</octave></pitch><duration>D</duration></note>' then "
 "'</measure></part></score-partwise>'. Only exact supplied notes.\n"
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['notes', 'divisions'],
 'additionalProperties': False,
 'properties': {'notes': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['step', 'octave', 'duration'],
                                    'additionalProperties': False,
                                    'properties': {'step': {'enum': ['A', 'B', 'C', 'D', 'E', 'F', 'G']},
                                                   'octave': {'type': 'integer', 'minimum': 0, 'maximum': 9},
                                                   'duration': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 1000}}},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': False},
                'divisions': {'type': 'integer', 'minimum': 1, 'maximum': 1000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['xml'],
 'additionalProperties': False,
 'properties': {'xml': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'single'

ORNEK_GECERSIZ = 'division-low'

OGRETI = 'Exact markup for isolated and repeated equal-pitch synthetic note records only.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact markup for isolated and repeated equal-pitch '
 'synthetic note records only. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact markup for isolated and repeated equal-pitch '
 'synthetic note records only. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## single\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"xml":"<score-partwise version=\\"4.0\\"><part-list><score-part '
 'id=\\"P1\\"><part-name>Music</part-name></score-part></part-list><part id=\\"P1\\"><measure '
 'number=\\"1\\"><attributes><divisions>4</divisions></attributes><note><pitch><step>C</step><octave>4</octave></pitch><duration>2</duration></note></measure></part></score-partwise>"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"xml":"<score-partwise version=\\"4.0\\"><part-list><score-part '
 'id=\\"P1\\"><part-name>Music</part-name></score-part></part-list><part id=\\"P1\\"><measure '
 'number=\\"1\\"><attributes><divisions>1</divisions></attributes></measure></part></score-partwise>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"xml":"<score-partwise version=\\"4.0\\"><part-list><score-part '
 'id=\\"P1\\"><part-name>Music</part-name></score-part></part-list><part id=\\"P1\\"><measure '
 'number=\\"1\\"><attributes><divisions>1000</divisions></attributes><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note></measure></part></score-partwise>"}\n'
 '\n'
 '## lower-octave\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"xml":"<score-partwise version=\\"4.0\\"><part-list><score-part '
 'id=\\"P1\\"><part-name>Music</part-name></score-part></part-list><part id=\\"P1\\"><measure '
 'number=\\"1\\"><attributes><divisions>1</divisions></attributes><note><pitch><step>A</step><octave>0</octave></pitch><duration>1</duration></note></measure></part></score-partwise>"}\n'
 '\n'
 '## division-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## division-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## step\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## octave\n'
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
 '## count\n'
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
 '## missing-divisions\n'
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
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 2}], 'divisions': 4},
  'expected': {'xml': '<score-partwise version="4.0"><part-list><score-part '
                      'id="P1"><part-name>Music</part-name></score-part></part-list><part id="P1"><measure '
                      'number="1"><attributes><divisions>4</divisions></attributes><note><pitch><step>C</step><octave>4</octave></pitch><duration>2</duration></note></measure></part></score-partwise>'},
  'oracle': 'single'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [], 'divisions': 1},
  'expected': {'xml': '<score-partwise version="4.0"><part-list><score-part '
                      'id="P1"><part-name>Music</part-name></score-part></part-list><part id="P1"><measure '
                      'number="1"><attributes><divisions>1</divisions></attributes></measure></part></score-partwise>'},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000},
                      {'step': 'G', 'octave': 9, 'duration': 1000}],
            'divisions': 1000},
  'expected': {'xml': '<score-partwise version="4.0"><part-list><score-part '
                      'id="P1"><part-name>Music</part-name></score-part></part-list><part id="P1"><measure '
                      'number="1"><attributes><divisions>1000</divisions></attributes><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note><note><pitch><step>G</step><octave>9</octave></pitch><duration>1000</duration></note></measure></part></score-partwise>'},
  'oracle': 'max'},
 {'id': 'lower-octave',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'notes': [{'step': 'A', 'octave': 0, 'duration': 1}], 'divisions': 1},
  'expected': {'xml': '<score-partwise version="4.0"><part-list><score-part '
                      'id="P1"><part-name>Music</part-name></score-part></part-list><part id="P1"><measure '
                      'number="1"><attributes><divisions>1</divisions></attributes><note><pitch><step>A</step><octave>0</octave></pitch><duration>1</duration></note></measure></part></score-partwise>'},
  'oracle': 'lower-octave'},
 {'id': 'division-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [], 'divisions': 0},
  'oracle': 'sozlesme'},
 {'id': 'division-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [], 'divisions': 1001},
  'oracle': 'sozlesme'},
 {'id': 'step',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'H', 'octave': 0, 'duration': 1}], 'divisions': 1},
  'oracle': 'sozlesme'},
 {'id': 'octave',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 10, 'duration': 1}], 'divisions': 1},
  'oracle': 'sozlesme'},
 {'id': 'duration',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 0, 'duration': 0}], 'divisions': 1},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1},
                      {'step': 'C', 'octave': 0, 'duration': 1}],
            'divisions': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-notes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'divisions': 4},
  'oracle': 'sozlesme'},
 {'id': 'missing-divisions',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 2}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'notes': [{'step': 'C', 'octave': 4, 'duration': 2}], 'divisions': 4, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
