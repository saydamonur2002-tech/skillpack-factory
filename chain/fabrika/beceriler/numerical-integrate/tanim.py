"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'numerical-integrate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute exact trapezoid sum for ordered samples.'

GOVDE = ('# numerical-integrate 0.1.0\n'
 'SP03 atomic function. {"xs":[integer,...],"ys":[integer,...]} same length 2..100, xs strictly increasing, '
 'both values -10000..10000. Trapezoid sum (x2-x1)*(y1+y2)/2 exactly, return {"integral":string} fixed 1 '
 'decimal (negative zero normalized).\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['xs', 'ys'],
 'additionalProperties': False,
 'properties': {'xs': {'type': 'array',
                       'items': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                       'minItems': 2,
                       'maxItems': 100,
                       'uniqueItems': False},
                'ys': {'type': 'array',
                       'items': {'type': 'integer', 'minimum': -10000, 'maximum': 10000},
                       'minItems': 2,
                       'maxItems': 100,
                       'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['integral'],
 'additionalProperties': False,
 'properties': {'integral': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{1}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'short'

OGRETI = 'Her trapez genişlik*uç yükseklikleri ortalaması; yarım tam sayı kesin.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Her trapez genişlik*uç yükseklikleri ortalaması; yarım '
 'tam sayı kesin. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Her trapez genişlik*uç yükseklikleri ortalaması; yarım '
 'tam sayı kesin. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 '1*(0+2)/2 + 2*(2+4)/2=7.\n'
 '\n'
 'Beklenen: {"integral":"7.0"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"integral":"200000000.0"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"integral":"99.0"}\n'
 '\n'
 '## half\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"integral":"0.5"}\n'
 '\n'
 '## negative\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"integral":"-0.5"}\n'
 '\n'
 '## cancel\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"integral":"0.0"}\n'
 '\n'
 '## short\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## mismatch\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## equal-xs\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## descending\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y-high\n'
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
 '## fraction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-xs\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-ys\n'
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
  'input': {'xs': [0, 1, 3], 'ys': [0, 2, 4]},
  'expected': {'integral': '7.0'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'xs': [-10000, 10000], 'ys': [10000, 10000]},
  'expected': {'integral': '200000000.0'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'xs': [0,
                   1,
                   2,
                   3,
                   4,
                   5,
                   6,
                   7,
                   8,
                   9,
                   10,
                   11,
                   12,
                   13,
                   14,
                   15,
                   16,
                   17,
                   18,
                   19,
                   20,
                   21,
                   22,
                   23,
                   24,
                   25,
                   26,
                   27,
                   28,
                   29,
                   30,
                   31,
                   32,
                   33,
                   34,
                   35,
                   36,
                   37,
                   38,
                   39,
                   40,
                   41,
                   42,
                   43,
                   44,
                   45,
                   46,
                   47,
                   48,
                   49,
                   50,
                   51,
                   52,
                   53,
                   54,
                   55,
                   56,
                   57,
                   58,
                   59,
                   60,
                   61,
                   62,
                   63,
                   64,
                   65,
                   66,
                   67,
                   68,
                   69,
                   70,
                   71,
                   72,
                   73,
                   74,
                   75,
                   76,
                   77,
                   78,
                   79,
                   80,
                   81,
                   82,
                   83,
                   84,
                   85,
                   86,
                   87,
                   88,
                   89,
                   90,
                   91,
                   92,
                   93,
                   94,
                   95,
                   96,
                   97,
                   98,
                   99],
            'ys': [1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1,
                   1]},
  'expected': {'integral': '99.0'},
  'oracle': 'max'},
 {'id': 'half',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'xs': [0, 1], 'ys': [0, 1]},
  'expected': {'integral': '0.5'},
  'oracle': 'half'},
 {'id': 'negative',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'xs': [0, 1], 'ys': [-1, 0]},
  'expected': {'integral': '-0.5'},
  'oracle': 'negative'},
 {'id': 'cancel',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'xs': [0, 1, 2], 'ys': [-2, 0, 2]},
  'expected': {'integral': '0.0'},
  'oracle': 'cancel'},
 {'id': 'short',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0], 'ys': [0]},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0,
                   1,
                   2,
                   3,
                   4,
                   5,
                   6,
                   7,
                   8,
                   9,
                   10,
                   11,
                   12,
                   13,
                   14,
                   15,
                   16,
                   17,
                   18,
                   19,
                   20,
                   21,
                   22,
                   23,
                   24,
                   25,
                   26,
                   27,
                   28,
                   29,
                   30,
                   31,
                   32,
                   33,
                   34,
                   35,
                   36,
                   37,
                   38,
                   39,
                   40,
                   41,
                   42,
                   43,
                   44,
                   45,
                   46,
                   47,
                   48,
                   49,
                   50,
                   51,
                   52,
                   53,
                   54,
                   55,
                   56,
                   57,
                   58,
                   59,
                   60,
                   61,
                   62,
                   63,
                   64,
                   65,
                   66,
                   67,
                   68,
                   69,
                   70,
                   71,
                   72,
                   73,
                   74,
                   75,
                   76,
                   77,
                   78,
                   79,
                   80,
                   81,
                   82,
                   83,
                   84,
                   85,
                   86,
                   87,
                   88,
                   89,
                   90,
                   91,
                   92,
                   93,
                   94,
                   95,
                   96,
                   97,
                   98,
                   99,
                   100],
            'ys': [0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0,
                   0]},
  'oracle': 'sozlesme'},
 {'id': 'mismatch',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 1], 'ys': [0, 1, 2]},
  'oracle': 'sozlesme'},
 {'id': 'equal-xs',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [1, 1], 'ys': [0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'descending',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [2, 1], 'ys': [0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'x-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [-10001, 0], 'ys': [0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'x-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 10001], 'ys': [0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'y-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 1], 'ys': [-10001, 0]},
  'oracle': 'sozlesme'},
 {'id': 'y-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 1], 'ys': [10001, 0]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, True], 'ys': [0, 0]},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 1], 'ys': [0, 1.5]},
  'oracle': 'sozlesme'},
 {'id': 'missing-xs',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'ys': [0, 2, 4]},
  'oracle': 'sozlesme'},
 {'id': 'missing-ys',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 1, 3]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'xs': [0, 1, 3], 'ys': [0, 2, 4], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
