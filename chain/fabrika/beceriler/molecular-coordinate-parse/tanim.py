"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'molecular-coordinate-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Parse ordered lexical coordinates from synthetic XYZ.'

GOVDE = ('# molecular-coordinate-parse 0.1.0\n'
 'SP03 atomic function. {"xyz":string} <=4096, standard XYZ lines: count ASCII integer 1..50, one comment '
 'line (any <=256), exactly count atom lines "Element x y z" separated one or more ASCII spaces/tabs, '
 'Element [A-Z][a-z]?, coordinates signed decimal <=6 fractional digits, magnitude <=10000. Optional final '
 'LF, CRLF okay. Return {"atoms":[{"element":string,"x":string,"y":string,"z":string},...]} coordinates '
 'exact lexical input, preserve atom order.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['xyz'],
 'additionalProperties': False,
 'properties': {'xyz': {'type': 'string', 'minLength': 0, 'maxLength': 4096}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['atoms'],
 'additionalProperties': False,
 'properties': {'atoms': {'type': 'array',
                          'items': {'type': 'object',
                                    'required': ['element', 'x', 'y', 'z'],
                                    'additionalProperties': False,
                                    'properties': {'element': {'type': 'string', 'pattern': '^[A-Z][a-z]?$'},
                                                   'x': {'type': 'string'},
                                                   'y': {'type': 'string'},
                                                   'z': {'type': 'string'}}},
                          'minItems': 1,
                          'maxItems': 50,
                          'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count-zero'

OGRETI = 'Coordinates remain lexical strings including explicit signs and zeroes; comments and order literal.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Coordinates remain lexical strings including explicit '
 'signs and zeroes; comments and order literal. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Coordinates remain lexical strings including explicit '
 'signs and zeroes; comments and order literal. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"atoms":[{"element":"C","x":"0","y":"1","z":"-2"},{"element":"H","x":"1.25","y":"0","z":"3"},{"element":"He","x":"-0.000000","y":"+2","z":"1.00"}]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"atoms":[{"element":"H","x":"-10000","y":"10000","z":"0"}]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"atoms":[{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"},{"element":"He","x":"1","y":"2","z":"3"}]}\n'
 '\n'
 '## tabs-crlf\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"atoms":[{"element":"Na","x":"1.000001","y":"-2","z":"3"}]}\n'
 '\n'
 '## count-zero\n'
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
 '## wrong-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## comment-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## element\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## magnitude\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## precision\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## exponent\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra-coordinate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## max-length\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-xyz\n'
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
  'input': {'xyz': '3\nsynthetic\nC 0 1 -2\nH 1.25 0 3\nHe -0.000000 +2 1.00\n'},
  'expected': {'atoms': [{'element': 'C', 'x': '0', 'y': '1', 'z': '-2'},
                         {'element': 'H', 'x': '1.25', 'y': '0', 'z': '3'},
                         {'element': 'He', 'x': '-0.000000', 'y': '+2', 'z': '1.00'}]},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'xyz': '1\n\nH -10000 10000 0'},
  'expected': {'atoms': [{'element': 'H', 'x': '-10000', 'y': '10000', 'z': '0'}]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'xyz': '50\n'
                   'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'
                   'He 1 2 3\n'},
  'expected': {'atoms': [{'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'},
                         {'element': 'He', 'x': '1', 'y': '2', 'z': '3'}]},
  'oracle': 'max'},
 {'id': 'tabs-crlf',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'xyz': '1\r\ncomment\r\nNa\t1.000001  -2\t3\r\n'},
  'expected': {'atoms': [{'element': 'Na', 'x': '1.000001', 'y': '-2', 'z': '3'}]},
  'oracle': 'tabs-crlf'},
 {'id': 'count-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '0\ncomment\n'},
  'oracle': 'sozlesme'},
 {'id': 'count-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '51\n'
                   'comment\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'
                   'H 0 0 0\n'},
  'oracle': 'sozlesme'},
 {'id': 'wrong-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '2\ncomment\nH 0 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'comment-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '1\n'
                   'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
                   'H 0 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'element',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '1\ncomment\nhe 0 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'magnitude',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '1\ncomment\nH -10000.000001 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'precision',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '1\ncomment\nH 0.0000001 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'exponent',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '1\ncomment\nH 1e1 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'extra-coordinate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '1\ncomment\nH 0 0 0 0'},
  'oracle': 'sozlesme'},
 {'id': 'max-length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'missing-xyz', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xyz': '3\nsynthetic\nC 0 1 -2\nH 1.25 0 3\nHe -0.000000 +2 1.00\n', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
