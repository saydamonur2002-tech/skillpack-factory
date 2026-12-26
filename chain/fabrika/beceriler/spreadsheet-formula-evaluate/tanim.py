"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'spreadsheet-formula-evaluate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Spreadsheet formula evaluate.'

GOVDE = ('# spreadsheet-formula-evaluate 0.1.0\n'
 'SP03 atomic function. {"formula":string,"cells":object} formula <=256 exact "=<cell><operator><cell>", + - '
 '* /, cell ASCII [A-Z]{1,3}[1-9][0-9]{0,5}. Cells<=100 mapping valid names to finite number '
 '[-1000000,1000000], both named cells present, division by zero invalid. Return {"value":string} exact '
 'arithmetic decimal/ratio fixed6 half-even, normalize negative zero.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['formula', 'cells'],
 'additionalProperties': False,
 'properties': {'formula': {'type': 'string', 'minLength': 0, 'maxLength': 256},
                'cells': {'type': 'object',
                          'maxProperties': 100,
                          'patternProperties': {'^[A-Z]{1,3}[1-9][0-9]{0,5}$': {'type': 'number',
                                                                                'minimum': -1000000,
                                                                                'maximum': 1000000}},
                          'additionalProperties': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['value'],
 'additionalProperties': False,
 'properties': {'value': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'add'

ORNEK_GECERSIZ = 'missing-cell'

OGRETI = 'Exact decimal arithmetic and rational division; fixed six places half-even.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact decimal arithmetic and rational division; fixed '
 'six places half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact decimal arithmetic and rational division; fixed '
 'six places half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## add\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"value":"0.300000"}\n'
 '\n'
 '## subtract\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"value":"-1.000000"}\n'
 '\n'
 '## multiply\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"value":"-1.500000"}\n'
 '\n'
 '## divide\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"value":"0.666667"}\n'
 '\n'
 '## bounds\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"1000000000000.000000"}\n'
 '\n'
 '## count-max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"101.000000"}\n'
 '\n'
 '## tie\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"0.007812"}\n'
 '\n'
 '## negative-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"0.000000"}\n'
 '\n'
 '## missing-cell\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## operator\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-high\n'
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
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-formula\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-cells\n'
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

VEKTORLER = [{'id': 'add',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'formula': '=A1+B2', 'cells': {'A1': 0.1, 'B2': 0.2}},
  'expected': {'value': '0.300000'},
  'oracle': 'add'},
 {'id': 'subtract',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'formula': '=A1-B2', 'cells': {'A1': 1, 'B2': 2}},
  'expected': {'value': '-1.000000'},
  'oracle': 'subtract'},
 {'id': 'multiply',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'formula': '=A1*B2', 'cells': {'A1': -3, 'B2': 0.5}},
  'expected': {'value': '-1.500000'},
  'oracle': 'multiply'},
 {'id': 'divide',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'formula': '=A1/B2', 'cells': {'A1': 2, 'B2': 3}},
  'expected': {'value': '0.666667'},
  'oracle': 'divide'},
 {'id': 'bounds',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'formula': '=ZZZ999999*A1', 'cells': {'ZZZ999999': 1000000, 'A1': 1000000}},
  'expected': {'value': '1000000000000.000000'},
  'oracle': 'bounds'},
 {'id': 'count-max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'formula': '=A1+A100',
            'cells': {'A1': 1,
                      'A2': 2,
                      'A3': 3,
                      'A4': 4,
                      'A5': 5,
                      'A6': 6,
                      'A7': 7,
                      'A8': 8,
                      'A9': 9,
                      'A10': 10,
                      'A11': 11,
                      'A12': 12,
                      'A13': 13,
                      'A14': 14,
                      'A15': 15,
                      'A16': 16,
                      'A17': 17,
                      'A18': 18,
                      'A19': 19,
                      'A20': 20,
                      'A21': 21,
                      'A22': 22,
                      'A23': 23,
                      'A24': 24,
                      'A25': 25,
                      'A26': 26,
                      'A27': 27,
                      'A28': 28,
                      'A29': 29,
                      'A30': 30,
                      'A31': 31,
                      'A32': 32,
                      'A33': 33,
                      'A34': 34,
                      'A35': 35,
                      'A36': 36,
                      'A37': 37,
                      'A38': 38,
                      'A39': 39,
                      'A40': 40,
                      'A41': 41,
                      'A42': 42,
                      'A43': 43,
                      'A44': 44,
                      'A45': 45,
                      'A46': 46,
                      'A47': 47,
                      'A48': 48,
                      'A49': 49,
                      'A50': 50,
                      'A51': 51,
                      'A52': 52,
                      'A53': 53,
                      'A54': 54,
                      'A55': 55,
                      'A56': 56,
                      'A57': 57,
                      'A58': 58,
                      'A59': 59,
                      'A60': 60,
                      'A61': 61,
                      'A62': 62,
                      'A63': 63,
                      'A64': 64,
                      'A65': 65,
                      'A66': 66,
                      'A67': 67,
                      'A68': 68,
                      'A69': 69,
                      'A70': 70,
                      'A71': 71,
                      'A72': 72,
                      'A73': 73,
                      'A74': 74,
                      'A75': 75,
                      'A76': 76,
                      'A77': 77,
                      'A78': 78,
                      'A79': 79,
                      'A80': 80,
                      'A81': 81,
                      'A82': 82,
                      'A83': 83,
                      'A84': 84,
                      'A85': 85,
                      'A86': 86,
                      'A87': 87,
                      'A88': 88,
                      'A89': 89,
                      'A90': 90,
                      'A91': 91,
                      'A92': 92,
                      'A93': 93,
                      'A94': 94,
                      'A95': 95,
                      'A96': 96,
                      'A97': 97,
                      'A98': 98,
                      'A99': 99,
                      'A100': 100}},
  'expected': {'value': '101.000000'},
  'oracle': 'count-max'},
 {'id': 'tie',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'formula': '=A1/B1', 'cells': {'A1': 1, 'B1': 128}},
  'expected': {'value': '0.007812'},
  'oracle': 'tie'},
 {'id': 'negative-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'formula': '=A1+B1', 'cells': {'A1': -5e-07, 'B1': 0}},
  'expected': {'value': '0.000000'},
  'oracle': 'negative-zero'},
 {'id': 'missing-cell',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1+B1', 'cells': {'A1': 1}},
  'oracle': 'sozlesme'},
 {'id': 'zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1/B1', 'cells': {'A1': 1, 'B1': 0}},
  'oracle': 'sozlesme'},
 {'id': 'operator',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1^B1', 'cells': {'A1': 1, 'B1': 2}},
  'oracle': 'sozlesme'},
 {'id': 'bad-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A0+B1', 'cells': {'A0': 1, 'B1': 2}},
  'oracle': 'sozlesme'},
 {'id': 'value-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1+A1', 'cells': {'A1': 1000001}},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1+A1', 'cells': {'A1': True}},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1+A1',
            'cells': {'A1': 1,
                      'A2': 2,
                      'A3': 3,
                      'A4': 4,
                      'A5': 5,
                      'A6': 6,
                      'A7': 7,
                      'A8': 8,
                      'A9': 9,
                      'A10': 10,
                      'A11': 11,
                      'A12': 12,
                      'A13': 13,
                      'A14': 14,
                      'A15': 15,
                      'A16': 16,
                      'A17': 17,
                      'A18': 18,
                      'A19': 19,
                      'A20': 20,
                      'A21': 21,
                      'A22': 22,
                      'A23': 23,
                      'A24': 24,
                      'A25': 25,
                      'A26': 26,
                      'A27': 27,
                      'A28': 28,
                      'A29': 29,
                      'A30': 30,
                      'A31': 31,
                      'A32': 32,
                      'A33': 33,
                      'A34': 34,
                      'A35': 35,
                      'A36': 36,
                      'A37': 37,
                      'A38': 38,
                      'A39': 39,
                      'A40': 40,
                      'A41': 41,
                      'A42': 42,
                      'A43': 43,
                      'A44': 44,
                      'A45': 45,
                      'A46': 46,
                      'A47': 47,
                      'A48': 48,
                      'A49': 49,
                      'A50': 50,
                      'A51': 51,
                      'A52': 52,
                      'A53': 53,
                      'A54': 54,
                      'A55': 55,
                      'A56': 56,
                      'A57': 57,
                      'A58': 58,
                      'A59': 59,
                      'A60': 60,
                      'A61': 61,
                      'A62': 62,
                      'A63': 63,
                      'A64': 64,
                      'A65': 65,
                      'A66': 66,
                      'A67': 67,
                      'A68': 68,
                      'A69': 69,
                      'A70': 70,
                      'A71': 71,
                      'A72': 72,
                      'A73': 73,
                      'A74': 74,
                      'A75': 75,
                      'A76': 76,
                      'A77': 77,
                      'A78': 78,
                      'A79': 79,
                      'A80': 80,
                      'A81': 81,
                      'A82': 82,
                      'A83': 83,
                      'A84': 84,
                      'A85': 85,
                      'A86': 86,
                      'A87': 87,
                      'A88': 88,
                      'A89': 89,
                      'A90': 90,
                      'A91': 91,
                      'A92': 92,
                      'A93': 93,
                      'A94': 94,
                      'A95': 95,
                      'A96': 96,
                      'A97': 97,
                      'A98': 98,
                      'A99': 99,
                      'A100': 100,
                      'A101': 101}},
  'oracle': 'sozlesme'},
 {'id': 'missing-formula',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cells': {'A1': 0.1, 'B2': 0.2}},
  'oracle': 'sozlesme'},
 {'id': 'missing-cells',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1+B2'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'formula': '=A1+B2', 'cells': {'A1': 0.1, 'B2': 0.2}, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
