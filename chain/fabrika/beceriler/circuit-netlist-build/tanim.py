"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'circuit-netlist-build'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Format ordered resistor records.'

GOVDE = ('# circuit-netlist-build 0.1.0\n'
 'SP03 atomic function. {"resistors":[{"id":string,"from":string,"to":string,"ohms":integer},...]} 0..100 '
 'unique id ASCII R[0-9]{1,5}, nodes ASCII [A-Za-z0-9_]{1,16} distinct from/to, ohms 1..1000000000. Return '
 '{"netlist":string} lines in order "id from to ohms\\n"; empty "".\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['resistors'],
 'additionalProperties': False,
 'properties': {'resistors': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['id', 'from', 'to', 'ohms'],
                                        'additionalProperties': False,
                                        'properties': {'id': {'type': 'string', 'pattern': '^R[0-9]{1,5}$'},
                                                       'from': {'type': 'string',
                                                                'pattern': '^[A-Za-z0-9_]{1,16}$'},
                                                       'to': {'type': 'string',
                                                              'pattern': '^[A-Za-z0-9_]{1,16}$'},
                                                       'ohms': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 1000000000}}},
                              'minItems': 0,
                              'maxItems': 100,
                              'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['netlist'],
 'additionalProperties': False,
 'properties': {'netlist': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count'

OGRETI = 'Each input record contributes one newline-terminated line, no ordering change.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Each input record contributes one newline-terminated '
 'line, no ordering change. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Each input record contributes one newline-terminated '
 'line, no ordering change. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"netlist":"R2 A B 12\\nR1 B C 24\\n"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"netlist":""}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"netlist":"R0 A B 1000000000\\nR1 A B 1000000000\\nR2 A B 1000000000\\nR3 A B 1000000000\\nR4 A '
 'B 1000000000\\nR5 A B 1000000000\\nR6 A B 1000000000\\nR7 A B 1000000000\\nR8 A B 1000000000\\nR9 A B '
 '1000000000\\nR10 A B 1000000000\\nR11 A B 1000000000\\nR12 A B 1000000000\\nR13 A B 1000000000\\nR14 A B '
 '1000000000\\nR15 A B 1000000000\\nR16 A B 1000000000\\nR17 A B 1000000000\\nR18 A B 1000000000\\nR19 A B '
 '1000000000\\nR20 A B 1000000000\\nR21 A B 1000000000\\nR22 A B 1000000000\\nR23 A B 1000000000\\nR24 A B '
 '1000000000\\nR25 A B 1000000000\\nR26 A B 1000000000\\nR27 A B 1000000000\\nR28 A B 1000000000\\nR29 A B '
 '1000000000\\nR30 A B 1000000000\\nR31 A B 1000000000\\nR32 A B 1000000000\\nR33 A B 1000000000\\nR34 A B '
 '1000000000\\nR35 A B 1000000000\\nR36 A B 1000000000\\nR37 A B 1000000000\\nR38 A B 1000000000\\nR39 A B '
 '1000000000\\nR40 A B 1000000000\\nR41 A B 1000000000\\nR42 A B 1000000000\\nR43 A B 1000000000\\nR44 A B '
 '1000000000\\nR45 A B 1000000000\\nR46 A B 1000000000\\nR47 A B 1000000000\\nR48 A B 1000000000\\nR49 A B '
 '1000000000\\nR50 A B 1000000000\\nR51 A B 1000000000\\nR52 A B 1000000000\\nR53 A B 1000000000\\nR54 A B '
 '1000000000\\nR55 A B 1000000000\\nR56 A B 1000000000\\nR57 A B 1000000000\\nR58 A B 1000000000\\nR59 A B '
 '1000000000\\nR60 A B 1000000000\\nR61 A B 1000000000\\nR62 A B 1000000000\\nR63 A B 1000000000\\nR64 A B '
 '1000000000\\nR65 A B 1000000000\\nR66 A B 1000000000\\nR67 A B 1000000000\\nR68 A B 1000000000\\nR69 A B '
 '1000000000\\nR70 A B 1000000000\\nR71 A B 1000000000\\nR72 A B 1000000000\\nR73 A B 1000000000\\nR74 A B '
 '1000000000\\nR75 A B 1000000000\\nR76 A B 1000000000\\nR77 A B 1000000000\\nR78 A B 1000000000\\nR79 A B '
 '1000000000\\nR80 A B 1000000000\\nR81 A B 1000000000\\nR82 A B 1000000000\\nR83 A B 1000000000\\nR84 A B '
 '1000000000\\nR85 A B 1000000000\\nR86 A B 1000000000\\nR87 A B 1000000000\\nR88 A B 1000000000\\nR89 A B '
 '1000000000\\nR90 A B 1000000000\\nR91 A B 1000000000\\nR92 A B 1000000000\\nR93 A B 1000000000\\nR94 A B '
 '1000000000\\nR95 A B 1000000000\\nR96 A B 1000000000\\nR97 A B 1000000000\\nR98 A B 1000000000\\nR99 A B '
 '1000000000\\n"}\n'
 '\n'
 '## leading-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"netlist":"R00001 A_A_A_A_A_A_A_A_ 0 1\\n"}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-repeat\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## node-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## node-same\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ohms-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ohms-high\n'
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
 '## missing-resistors\n'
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
  'input': {'resistors': [{'id': 'R2', 'from': 'A', 'to': 'B', 'ohms': 12},
                          {'id': 'R1', 'from': 'B', 'to': 'C', 'ohms': 24}]},
  'expected': {'netlist': 'R2 A B 12\nR1 B C 24\n'},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'resistors': []},
  'expected': {'netlist': ''},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R0', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R1', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R2', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R3', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R4', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R5', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R6', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R7', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R8', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R9', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R10', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R11', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R12', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R13', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R14', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R15', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R16', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R17', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R18', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R19', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R20', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R21', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R22', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R23', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R24', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R25', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R26', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R27', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R28', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R29', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R30', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R31', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R32', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R33', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R34', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R35', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R36', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R37', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R38', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R39', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R40', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R41', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R42', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R43', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R44', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R45', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R46', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R47', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R48', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R49', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R50', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R51', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R52', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R53', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R54', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R55', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R56', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R57', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R58', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R59', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R60', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R61', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R62', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R63', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R64', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R65', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R66', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R67', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R68', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R69', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R70', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R71', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R72', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R73', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R74', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R75', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R76', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R77', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R78', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R79', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R80', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R81', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R82', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R83', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R84', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R85', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R86', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R87', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R88', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R89', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R90', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R91', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R92', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R93', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R94', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R95', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R96', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R97', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R98', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R99', 'from': 'A', 'to': 'B', 'ohms': 1000000000}]},
  'expected': {'netlist': 'R0 A B 1000000000\n'
                          'R1 A B 1000000000\n'
                          'R2 A B 1000000000\n'
                          'R3 A B 1000000000\n'
                          'R4 A B 1000000000\n'
                          'R5 A B 1000000000\n'
                          'R6 A B 1000000000\n'
                          'R7 A B 1000000000\n'
                          'R8 A B 1000000000\n'
                          'R9 A B 1000000000\n'
                          'R10 A B 1000000000\n'
                          'R11 A B 1000000000\n'
                          'R12 A B 1000000000\n'
                          'R13 A B 1000000000\n'
                          'R14 A B 1000000000\n'
                          'R15 A B 1000000000\n'
                          'R16 A B 1000000000\n'
                          'R17 A B 1000000000\n'
                          'R18 A B 1000000000\n'
                          'R19 A B 1000000000\n'
                          'R20 A B 1000000000\n'
                          'R21 A B 1000000000\n'
                          'R22 A B 1000000000\n'
                          'R23 A B 1000000000\n'
                          'R24 A B 1000000000\n'
                          'R25 A B 1000000000\n'
                          'R26 A B 1000000000\n'
                          'R27 A B 1000000000\n'
                          'R28 A B 1000000000\n'
                          'R29 A B 1000000000\n'
                          'R30 A B 1000000000\n'
                          'R31 A B 1000000000\n'
                          'R32 A B 1000000000\n'
                          'R33 A B 1000000000\n'
                          'R34 A B 1000000000\n'
                          'R35 A B 1000000000\n'
                          'R36 A B 1000000000\n'
                          'R37 A B 1000000000\n'
                          'R38 A B 1000000000\n'
                          'R39 A B 1000000000\n'
                          'R40 A B 1000000000\n'
                          'R41 A B 1000000000\n'
                          'R42 A B 1000000000\n'
                          'R43 A B 1000000000\n'
                          'R44 A B 1000000000\n'
                          'R45 A B 1000000000\n'
                          'R46 A B 1000000000\n'
                          'R47 A B 1000000000\n'
                          'R48 A B 1000000000\n'
                          'R49 A B 1000000000\n'
                          'R50 A B 1000000000\n'
                          'R51 A B 1000000000\n'
                          'R52 A B 1000000000\n'
                          'R53 A B 1000000000\n'
                          'R54 A B 1000000000\n'
                          'R55 A B 1000000000\n'
                          'R56 A B 1000000000\n'
                          'R57 A B 1000000000\n'
                          'R58 A B 1000000000\n'
                          'R59 A B 1000000000\n'
                          'R60 A B 1000000000\n'
                          'R61 A B 1000000000\n'
                          'R62 A B 1000000000\n'
                          'R63 A B 1000000000\n'
                          'R64 A B 1000000000\n'
                          'R65 A B 1000000000\n'
                          'R66 A B 1000000000\n'
                          'R67 A B 1000000000\n'
                          'R68 A B 1000000000\n'
                          'R69 A B 1000000000\n'
                          'R70 A B 1000000000\n'
                          'R71 A B 1000000000\n'
                          'R72 A B 1000000000\n'
                          'R73 A B 1000000000\n'
                          'R74 A B 1000000000\n'
                          'R75 A B 1000000000\n'
                          'R76 A B 1000000000\n'
                          'R77 A B 1000000000\n'
                          'R78 A B 1000000000\n'
                          'R79 A B 1000000000\n'
                          'R80 A B 1000000000\n'
                          'R81 A B 1000000000\n'
                          'R82 A B 1000000000\n'
                          'R83 A B 1000000000\n'
                          'R84 A B 1000000000\n'
                          'R85 A B 1000000000\n'
                          'R86 A B 1000000000\n'
                          'R87 A B 1000000000\n'
                          'R88 A B 1000000000\n'
                          'R89 A B 1000000000\n'
                          'R90 A B 1000000000\n'
                          'R91 A B 1000000000\n'
                          'R92 A B 1000000000\n'
                          'R93 A B 1000000000\n'
                          'R94 A B 1000000000\n'
                          'R95 A B 1000000000\n'
                          'R96 A B 1000000000\n'
                          'R97 A B 1000000000\n'
                          'R98 A B 1000000000\n'
                          'R99 A B 1000000000\n'},
  'oracle': 'max'},
 {'id': 'leading-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'resistors': [{'id': 'R00001', 'from': 'A_A_A_A_A_A_A_A_', 'to': '0', 'ohms': 1.0}]},
  'expected': {'netlist': 'R00001 A_A_A_A_A_A_A_A_ 0 1\n'},
  'oracle': 'leading-zero'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R0', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R1', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R2', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R3', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R4', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R5', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R6', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R7', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R8', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R9', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R10', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R11', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R12', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R13', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R14', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R15', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R16', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R17', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R18', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R19', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R20', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R21', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R22', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R23', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R24', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R25', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R26', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R27', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R28', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R29', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R30', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R31', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R32', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R33', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R34', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R35', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R36', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R37', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R38', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R39', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R40', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R41', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R42', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R43', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R44', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R45', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R46', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R47', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R48', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R49', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R50', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R51', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R52', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R53', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R54', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R55', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R56', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R57', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R58', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R59', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R60', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R61', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R62', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R63', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R64', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R65', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R66', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R67', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R68', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R69', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R70', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R71', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R72', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R73', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R74', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R75', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R76', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R77', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R78', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R79', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R80', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R81', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R82', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R83', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R84', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R85', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R86', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R87', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R88', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R89', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R90', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R91', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R92', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R93', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R94', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R95', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R96', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R97', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R98', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R99', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R100', 'from': 'A', 'to': 'B', 'ohms': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'id-repeat',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R0', 'from': 'A', 'to': 'B', 'ohms': 1000000000},
                          {'id': 'R0', 'from': 'C', 'to': 'D', 'ohms': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'id-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R', 'from': 'A', 'to': 'B', 'ohms': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'node-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R1', 'from': 'A B', 'to': 'B', 'ohms': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'node-same',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R1', 'from': 'A', 'to': 'A', 'ohms': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'ohms-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R1', 'from': 'A', 'to': 'B', 'ohms': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'ohms-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R1', 'from': 'A', 'to': 'B', 'ohms': 1000000001}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R1', 'from': 'A', 'to': 'B', 'ohms': True}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-resistors', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'id': 'R2', 'from': 'A', 'to': 'B', 'ohms': 12},
                          {'id': 'R1', 'from': 'B', 'to': 'C', 'ohms': 24}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
