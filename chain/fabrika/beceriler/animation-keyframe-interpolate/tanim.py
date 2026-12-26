"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'animation-keyframe-interpolate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Linearly interpolate or clamp integer keyframe values.'

GOVDE = ('# animation-keyframe-interpolate 0.1.0\n'
 'SP03 atomic function. {"keyframes":[{"time_ms":integer,"value":integer},...],"time_ms":integer} 1..100 '
 'strictly increasing unique times 0..1000000, value -1000000..1000000; query same range; clamp outside '
 'first/last, exact linear interpolation between, result {"value":string} fixed 3 decimals round half-even, '
 'no negative zero.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['keyframes', 'time_ms'],
 'additionalProperties': False,
 'properties': {'keyframes': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['time_ms', 'value'],
                                        'additionalProperties': False,
                                        'properties': {'time_ms': {'type': 'integer',
                                                                   'minimum': 0,
                                                                   'maximum': 1000000},
                                                       'value': {'type': 'integer',
                                                                 'minimum': -1000000,
                                                                 'maximum': 1000000}}},
                              'minItems': 1,
                              'maxItems': 100,
                              'uniqueItems': False},
                'time_ms': {'type': 'integer', 'minimum': 0, 'maximum': 1000000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['value'],
 'additionalProperties': False,
 'properties': {'value': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{3}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count-low'

OGRETI = 'Doğrusal interpolasyon, uçlarda clamp; exact fraction ve ties-to-even.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Doğrusal interpolasyon, uçlarda clamp; exact fraction ve '
 'ties-to-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Doğrusal interpolasyon, uçlarda clamp; exact fraction ve '
 'ties-to-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"value":"2.500"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"-1000000.000"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"1000000.000"}\n'
 '\n'
 '## count-max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"101.000"}\n'
 '\n'
 '## clamp-low\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"3.000"}\n'
 '\n'
 '## clamp-high\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"6.000"}\n'
 '\n'
 '## exact\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"-3.000"}\n'
 '\n'
 '## half-even-down\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"0.000"}\n'
 '\n'
 '## half-even-up\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"0.002"}\n'
 '\n'
 '## negative-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"value":"0.000"}\n'
 '\n'
 '## count-low\n'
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
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unsorted\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## time-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## time-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## query-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## query-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-low\n'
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
 '## record-missing\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-extra\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-keyframes\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-time_ms\n'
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
  'input': {'keyframes': [{'time_ms': 100, 'value': 0}, {'time_ms': 200, 'value': 10}], 'time_ms': 125},
  'expected': {'value': '2.500'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': -1000000}], 'time_ms': 0},
  'expected': {'value': '-1000000.000'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': -1000000}, {'time_ms': 1000000, 'value': 1000000}],
            'time_ms': 1000000},
  'expected': {'value': '1000000.000'},
  'oracle': 'max'},
 {'id': 'count-max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 0},
                          {'time_ms': 100, 'value': 2},
                          {'time_ms': 200, 'value': 4},
                          {'time_ms': 300, 'value': 6},
                          {'time_ms': 400, 'value': 8},
                          {'time_ms': 500, 'value': 10},
                          {'time_ms': 600, 'value': 12},
                          {'time_ms': 700, 'value': 14},
                          {'time_ms': 800, 'value': 16},
                          {'time_ms': 900, 'value': 18},
                          {'time_ms': 1000, 'value': 20},
                          {'time_ms': 1100, 'value': 22},
                          {'time_ms': 1200, 'value': 24},
                          {'time_ms': 1300, 'value': 26},
                          {'time_ms': 1400, 'value': 28},
                          {'time_ms': 1500, 'value': 30},
                          {'time_ms': 1600, 'value': 32},
                          {'time_ms': 1700, 'value': 34},
                          {'time_ms': 1800, 'value': 36},
                          {'time_ms': 1900, 'value': 38},
                          {'time_ms': 2000, 'value': 40},
                          {'time_ms': 2100, 'value': 42},
                          {'time_ms': 2200, 'value': 44},
                          {'time_ms': 2300, 'value': 46},
                          {'time_ms': 2400, 'value': 48},
                          {'time_ms': 2500, 'value': 50},
                          {'time_ms': 2600, 'value': 52},
                          {'time_ms': 2700, 'value': 54},
                          {'time_ms': 2800, 'value': 56},
                          {'time_ms': 2900, 'value': 58},
                          {'time_ms': 3000, 'value': 60},
                          {'time_ms': 3100, 'value': 62},
                          {'time_ms': 3200, 'value': 64},
                          {'time_ms': 3300, 'value': 66},
                          {'time_ms': 3400, 'value': 68},
                          {'time_ms': 3500, 'value': 70},
                          {'time_ms': 3600, 'value': 72},
                          {'time_ms': 3700, 'value': 74},
                          {'time_ms': 3800, 'value': 76},
                          {'time_ms': 3900, 'value': 78},
                          {'time_ms': 4000, 'value': 80},
                          {'time_ms': 4100, 'value': 82},
                          {'time_ms': 4200, 'value': 84},
                          {'time_ms': 4300, 'value': 86},
                          {'time_ms': 4400, 'value': 88},
                          {'time_ms': 4500, 'value': 90},
                          {'time_ms': 4600, 'value': 92},
                          {'time_ms': 4700, 'value': 94},
                          {'time_ms': 4800, 'value': 96},
                          {'time_ms': 4900, 'value': 98},
                          {'time_ms': 5000, 'value': 100},
                          {'time_ms': 5100, 'value': 102},
                          {'time_ms': 5200, 'value': 104},
                          {'time_ms': 5300, 'value': 106},
                          {'time_ms': 5400, 'value': 108},
                          {'time_ms': 5500, 'value': 110},
                          {'time_ms': 5600, 'value': 112},
                          {'time_ms': 5700, 'value': 114},
                          {'time_ms': 5800, 'value': 116},
                          {'time_ms': 5900, 'value': 118},
                          {'time_ms': 6000, 'value': 120},
                          {'time_ms': 6100, 'value': 122},
                          {'time_ms': 6200, 'value': 124},
                          {'time_ms': 6300, 'value': 126},
                          {'time_ms': 6400, 'value': 128},
                          {'time_ms': 6500, 'value': 130},
                          {'time_ms': 6600, 'value': 132},
                          {'time_ms': 6700, 'value': 134},
                          {'time_ms': 6800, 'value': 136},
                          {'time_ms': 6900, 'value': 138},
                          {'time_ms': 7000, 'value': 140},
                          {'time_ms': 7100, 'value': 142},
                          {'time_ms': 7200, 'value': 144},
                          {'time_ms': 7300, 'value': 146},
                          {'time_ms': 7400, 'value': 148},
                          {'time_ms': 7500, 'value': 150},
                          {'time_ms': 7600, 'value': 152},
                          {'time_ms': 7700, 'value': 154},
                          {'time_ms': 7800, 'value': 156},
                          {'time_ms': 7900, 'value': 158},
                          {'time_ms': 8000, 'value': 160},
                          {'time_ms': 8100, 'value': 162},
                          {'time_ms': 8200, 'value': 164},
                          {'time_ms': 8300, 'value': 166},
                          {'time_ms': 8400, 'value': 168},
                          {'time_ms': 8500, 'value': 170},
                          {'time_ms': 8600, 'value': 172},
                          {'time_ms': 8700, 'value': 174},
                          {'time_ms': 8800, 'value': 176},
                          {'time_ms': 8900, 'value': 178},
                          {'time_ms': 9000, 'value': 180},
                          {'time_ms': 9100, 'value': 182},
                          {'time_ms': 9200, 'value': 184},
                          {'time_ms': 9300, 'value': 186},
                          {'time_ms': 9400, 'value': 188},
                          {'time_ms': 9500, 'value': 190},
                          {'time_ms': 9600, 'value': 192},
                          {'time_ms': 9700, 'value': 194},
                          {'time_ms': 9800, 'value': 196},
                          {'time_ms': 9900, 'value': 198}],
            'time_ms': 5050},
  'expected': {'value': '101.000'},
  'oracle': 'count-max'},
 {'id': 'clamp-low',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'keyframes': [{'time_ms': 100, 'value': 3}, {'time_ms': 200, 'value': 6}], 'time_ms': 0},
  'expected': {'value': '3.000'},
  'oracle': 'clamp-low'},
 {'id': 'clamp-high',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'keyframes': [{'time_ms': 100, 'value': 3}, {'time_ms': 200, 'value': 6}], 'time_ms': 1000000},
  'expected': {'value': '6.000'},
  'oracle': 'clamp-high'},
 {'id': 'exact',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'keyframes': [{'time_ms': 10, 'value': 1},
                          {'time_ms': 20, 'value': -3},
                          {'time_ms': 30, 'value': 7}],
            'time_ms': 20},
  'expected': {'value': '-3.000'},
  'oracle': 'exact'},
 {'id': 'half-even-down',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 0}, {'time_ms': 2000, 'value': 1}], 'time_ms': 1},
  'expected': {'value': '0.000'},
  'oracle': 'half-even-down'},
 {'id': 'half-even-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 0}, {'time_ms': 2000, 'value': 1}], 'time_ms': 3},
  'expected': {'value': '0.002'},
  'oracle': 'half-even-up'},
 {'id': 'negative-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 0}, {'time_ms': 2000, 'value': -1}], 'time_ms': 1},
  'expected': {'value': '0.000'},
  'oracle': 'negative-zero'},
 {'id': 'count-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'count-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 0},
                          {'time_ms': 100, 'value': 2},
                          {'time_ms': 200, 'value': 4},
                          {'time_ms': 300, 'value': 6},
                          {'time_ms': 400, 'value': 8},
                          {'time_ms': 500, 'value': 10},
                          {'time_ms': 600, 'value': 12},
                          {'time_ms': 700, 'value': 14},
                          {'time_ms': 800, 'value': 16},
                          {'time_ms': 900, 'value': 18},
                          {'time_ms': 1000, 'value': 20},
                          {'time_ms': 1100, 'value': 22},
                          {'time_ms': 1200, 'value': 24},
                          {'time_ms': 1300, 'value': 26},
                          {'time_ms': 1400, 'value': 28},
                          {'time_ms': 1500, 'value': 30},
                          {'time_ms': 1600, 'value': 32},
                          {'time_ms': 1700, 'value': 34},
                          {'time_ms': 1800, 'value': 36},
                          {'time_ms': 1900, 'value': 38},
                          {'time_ms': 2000, 'value': 40},
                          {'time_ms': 2100, 'value': 42},
                          {'time_ms': 2200, 'value': 44},
                          {'time_ms': 2300, 'value': 46},
                          {'time_ms': 2400, 'value': 48},
                          {'time_ms': 2500, 'value': 50},
                          {'time_ms': 2600, 'value': 52},
                          {'time_ms': 2700, 'value': 54},
                          {'time_ms': 2800, 'value': 56},
                          {'time_ms': 2900, 'value': 58},
                          {'time_ms': 3000, 'value': 60},
                          {'time_ms': 3100, 'value': 62},
                          {'time_ms': 3200, 'value': 64},
                          {'time_ms': 3300, 'value': 66},
                          {'time_ms': 3400, 'value': 68},
                          {'time_ms': 3500, 'value': 70},
                          {'time_ms': 3600, 'value': 72},
                          {'time_ms': 3700, 'value': 74},
                          {'time_ms': 3800, 'value': 76},
                          {'time_ms': 3900, 'value': 78},
                          {'time_ms': 4000, 'value': 80},
                          {'time_ms': 4100, 'value': 82},
                          {'time_ms': 4200, 'value': 84},
                          {'time_ms': 4300, 'value': 86},
                          {'time_ms': 4400, 'value': 88},
                          {'time_ms': 4500, 'value': 90},
                          {'time_ms': 4600, 'value': 92},
                          {'time_ms': 4700, 'value': 94},
                          {'time_ms': 4800, 'value': 96},
                          {'time_ms': 4900, 'value': 98},
                          {'time_ms': 5000, 'value': 100},
                          {'time_ms': 5100, 'value': 102},
                          {'time_ms': 5200, 'value': 104},
                          {'time_ms': 5300, 'value': 106},
                          {'time_ms': 5400, 'value': 108},
                          {'time_ms': 5500, 'value': 110},
                          {'time_ms': 5600, 'value': 112},
                          {'time_ms': 5700, 'value': 114},
                          {'time_ms': 5800, 'value': 116},
                          {'time_ms': 5900, 'value': 118},
                          {'time_ms': 6000, 'value': 120},
                          {'time_ms': 6100, 'value': 122},
                          {'time_ms': 6200, 'value': 124},
                          {'time_ms': 6300, 'value': 126},
                          {'time_ms': 6400, 'value': 128},
                          {'time_ms': 6500, 'value': 130},
                          {'time_ms': 6600, 'value': 132},
                          {'time_ms': 6700, 'value': 134},
                          {'time_ms': 6800, 'value': 136},
                          {'time_ms': 6900, 'value': 138},
                          {'time_ms': 7000, 'value': 140},
                          {'time_ms': 7100, 'value': 142},
                          {'time_ms': 7200, 'value': 144},
                          {'time_ms': 7300, 'value': 146},
                          {'time_ms': 7400, 'value': 148},
                          {'time_ms': 7500, 'value': 150},
                          {'time_ms': 7600, 'value': 152},
                          {'time_ms': 7700, 'value': 154},
                          {'time_ms': 7800, 'value': 156},
                          {'time_ms': 7900, 'value': 158},
                          {'time_ms': 8000, 'value': 160},
                          {'time_ms': 8100, 'value': 162},
                          {'time_ms': 8200, 'value': 164},
                          {'time_ms': 8300, 'value': 166},
                          {'time_ms': 8400, 'value': 168},
                          {'time_ms': 8500, 'value': 170},
                          {'time_ms': 8600, 'value': 172},
                          {'time_ms': 8700, 'value': 174},
                          {'time_ms': 8800, 'value': 176},
                          {'time_ms': 8900, 'value': 178},
                          {'time_ms': 9000, 'value': 180},
                          {'time_ms': 9100, 'value': 182},
                          {'time_ms': 9200, 'value': 184},
                          {'time_ms': 9300, 'value': 186},
                          {'time_ms': 9400, 'value': 188},
                          {'time_ms': 9500, 'value': 190},
                          {'time_ms': 9600, 'value': 192},
                          {'time_ms': 9700, 'value': 194},
                          {'time_ms': 9800, 'value': 196},
                          {'time_ms': 9900, 'value': 198},
                          {'time_ms': 10000, 'value': 1}],
            'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 1}, {'time_ms': 0, 'value': 2}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'unsorted',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 1, 'value': 1}, {'time_ms': 0, 'value': 2}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'time-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': -1, 'value': 1}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'time-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 1000001, 'value': 1}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'query-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 1}], 'time_ms': -1},
  'oracle': 'sozlesme'},
 {'id': 'query-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 1}], 'time_ms': 1000001},
  'oracle': 'sozlesme'},
 {'id': 'value-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': -1000001}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'value-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 1000001}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': True}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'record-missing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'record-extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 0, 'value': 1, 'x': 1}], 'time_ms': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-keyframes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'time_ms': 125},
  'oracle': 'sozlesme'},
 {'id': 'missing-time_ms',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 100, 'value': 0}, {'time_ms': 200, 'value': 10}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'keyframes': [{'time_ms': 100, 'value': 0}, {'time_ms': 200, 'value': 10}],
            'time_ms': 125,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
