"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'beam-load-solve'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Calculate reactions and moment for centered load on a supported beam.'

GOVDE = ('# beam-load-solve 0.1.0\n'
 'SP03 atomic function. {"span_mm":number,"load_n":number} finite span [0.001,1000000], load [0,1000000]; '
 'simply supported beam with centered point load. Return '
 '{"reaction_left_n":string,"reaction_right_n":string,"moment_n_mm":string} load/2, load/2, span*load/4 all '
 'fixed 3 decimal half-even from exact decimal inputs.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['span_mm', 'load_n'],
 'additionalProperties': False,
 'properties': {'span_mm': {'type': 'number', 'minimum': 0.001, 'maximum': 1000000},
                'load_n': {'type': 'number', 'minimum': 0, 'maximum': 1000000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['reaction_left_n', 'reaction_right_n', 'moment_n_mm'],
 'additionalProperties': False,
 'properties': {'reaction_left_n': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'},
                'reaction_right_n': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'},
                'moment_n_mm': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'span-low'

OGRETI = 'Reaksiyonlar P/2; merkez momenti LP/4 exact decimal 3 basamak.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Reaksiyonlar P/2; merkez momenti LP/4 exact decimal 3 '
 'basamak. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Reaksiyonlar P/2; merkez momenti LP/4 exact decimal 3 '
 'basamak. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"reaction_left_n":"100.000","reaction_right_n":"100.000","moment_n_mm":"50000.000"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reaction_left_n":"0.000","reaction_right_n":"0.000","moment_n_mm":"0.000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"reaction_left_n":"500000.000","reaction_right_n":"500000.000","moment_n_mm":"250000000000.000"}\n'
 '\n'
 '## half-even-down\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reaction_left_n":"0.000","reaction_right_n":"0.000","moment_n_mm":"0.000"}\n'
 '\n'
 '## half-even-up\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reaction_left_n":"0.002","reaction_right_n":"0.002","moment_n_mm":"0.002"}\n'
 '\n'
 '## fraction\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"reaction_left_n":"1.750","reaction_right_n":"1.750","moment_n_mm":"1.312"}\n'
 '\n'
 '## span-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## span-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## load-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## load-high\n'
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
 '## number-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-span_mm\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-load_n\n'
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
  'input': {'span_mm': 1000, 'load_n': 200},
  'expected': {'reaction_left_n': '100.000', 'reaction_right_n': '100.000', 'moment_n_mm': '50000.000'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'span_mm': 0.001, 'load_n': 0},
  'expected': {'reaction_left_n': '0.000', 'reaction_right_n': '0.000', 'moment_n_mm': '0.000'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'span_mm': 1000000, 'load_n': 1000000},
  'expected': {'reaction_left_n': '500000.000',
               'reaction_right_n': '500000.000',
               'moment_n_mm': '250000000000.000'},
  'oracle': 'max'},
 {'id': 'half-even-down',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'span_mm': 1, 'load_n': 0.001},
  'expected': {'reaction_left_n': '0.000', 'reaction_right_n': '0.000', 'moment_n_mm': '0.000'},
  'oracle': 'half-even-down'},
 {'id': 'half-even-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'span_mm': 2, 'load_n': 0.003},
  'expected': {'reaction_left_n': '0.002', 'reaction_right_n': '0.002', 'moment_n_mm': '0.002'},
  'oracle': 'half-even-up'},
 {'id': 'fraction',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'span_mm': 1.5, 'load_n': 3.5},
  'expected': {'reaction_left_n': '1.750', 'reaction_right_n': '1.750', 'moment_n_mm': '1.312'},
  'oracle': 'fraction'},
 {'id': 'span-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 0.0009, 'load_n': 1},
  'oracle': 'sozlesme'},
 {'id': 'span-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 1000001, 'load_n': 1},
  'oracle': 'sozlesme'},
 {'id': 'load-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 1, 'load_n': -1},
  'oracle': 'sozlesme'},
 {'id': 'load-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 1, 'load_n': 1000001},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': True, 'load_n': 1},
  'oracle': 'sozlesme'},
 {'id': 'number-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 1, 'load_n': '1'},
  'oracle': 'sozlesme'},
 {'id': 'missing-span_mm',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'load_n': 200},
  'oracle': 'sozlesme'},
 {'id': 'missing-load_n',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 1000},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'span_mm': 1000, 'load_n': 200, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
