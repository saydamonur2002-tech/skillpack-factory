"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'flashcard-export'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Export flashcards as escaped TSV lines.'

GOVDE = ('# flashcard-export 0.1.0\n'
 'SP03 atomic function. {"cards":[{"front":string,"back":string},...]} 0..100 each string <=256, may contain '
 'Unicode/tab/LF/CR/backslash. Return {"tsv":string} each card line front TAB back LF; escape backslash as '
 'double backslash then tab/LF/CR as literal backslash-t/n/r respectively. Empty list empty text.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['cards'],
 'additionalProperties': False,
 'properties': {'cards': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['front', 'back'],
                                    'additionalProperties': False,
                                    'properties': {'front': {'type': 'string',
                                                             'minLength': 0,
                                                             'maxLength': 256},
                                                   'back': {'type': 'string',
                                                            'minLength': 0,
                                                            'maxLength': 256}}},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['tsv'],
 'additionalProperties': False,
 'properties': {'tsv': {'type': 'string', 'minLength': 0, 'maxLength': 102600}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count'

OGRETI = 'Her kart front TAB back LF; literal backslash çiftlenir, tab/LF/CR ters eğik çizgi ve t/n/r.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Her kart front TAB back LF; literal backslash çiftlenir, '
 'tab/LF/CR ters eğik çizgi ve t/n/r. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Her kart front TAB back LF; literal backslash çiftlenir, '
 'tab/LF/CR ters eğik çizgi ve t/n/r. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"tsv":"A\\tB\\nC\\tD\\n"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"tsv":""}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"tsv":"a\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\na\\tb\\n"}\n'
 '\n'
 '## max-text\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"tsv":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé\\txxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\\n"}\n'
 '\n'
 '## escape\n'
 '\n'
 'Ters eğik çizgi önce, tab/LF/CR sonra kaçışlanır.\n'
 '\n'
 'Beklenen: {"tsv":"a\\\\tb\\\\nc\\\\rd\\\\\\\\e\\t\\\\\\\\t\\\\t\\n"}\n'
 '\n'
 '## empty-card\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"tsv":"\\t\\n"}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## front-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## back-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## front-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## back-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-record\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra-record\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## list-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-cards\n'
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
  'input': {'cards': [{'front': 'A', 'back': 'B'}, {'front': 'C', 'back': 'D'}]},
  'expected': {'tsv': 'A\tB\nC\tD\n'},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cards': []},
  'expected': {'tsv': ''},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cards': [{'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'},
                      {'front': 'a', 'back': 'b'}]},
  'expected': {'tsv': 'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'
                      'a\tb\n'},
  'oracle': 'max-count'},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cards': [{'front': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                       'back': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}]},
  'expected': {'tsv': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé\t'
                      'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'},
  'oracle': 'max-text'},
 {'id': 'escape',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'cards': [{'front': 'a\tb\nc\rd\\e', 'back': '\\t\t'}]},
  'expected': {'tsv': 'a\\tb\\nc\\rd\\\\e\t\\\\t\\t\n'},
  'oracle': 'escape'},
 {'id': 'empty-card',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'cards': [{'front': '', 'back': ''}]},
  'expected': {'tsv': '\t\n'},
  'oracle': 'empty-card'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''},
                      {'front': '', 'back': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'front-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'back': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'back-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': '',
                       'back': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}]},
  'oracle': 'sozlesme'},
 {'id': 'front-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': 1, 'back': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'back-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': '', 'back': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-record',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'extra-record',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': 'a', 'back': 'b', 'x': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [None]},
  'oracle': 'sozlesme'},
 {'id': 'list-type', 'case': 'invalid', 'covers': ['limits'], 'input': {'cards': 'x'}, 'oracle': 'sozlesme'},
 {'id': 'missing-cards', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cards': [{'front': 'A', 'back': 'B'}, {'front': 'C', 'back': 'D'}], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
