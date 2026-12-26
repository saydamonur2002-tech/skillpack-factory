"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'combinations-count'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Count unordered selections without replacement.'

GOVDE = ('# combinations-count 0.1.0\n'
 'SP03 5.8. Girdi {"n": integer, "k": integer}, ikisi 0..100, k<=n, bool geçersiz, başka alan yok. Sırasız '
 'tekrarsız k seçim sayısı n!/(k!(n-k)!), 0! = 1. Sonuç {"count": string} ondalık basamakları, öncü sıfır '
 'yok. Özgün paket, Python standart kitaplığı, harici bağımlılık yok. Geçersiz girdi ValueError. '
 'Deterministik.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['n', 'k'],
 'additionalProperties': False,
 'properties': {'n': {'type': 'integer', 'minimum': 0, 'maximum': 100},
                'k': {'type': 'integer', 'minimum': 0, 'maximum': 100}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['count'],
 'additionalProperties': False,
 'properties': {'count': {'type': 'string', 'pattern': '^(0|[1-9][0-9]*)$'}}}

BOLUMLER = ['selection']

SINIRLAR = ['n-limit', 'k-limit']

UCLAR = ['large-result', 'full-selection', 'single']

KAPSAM = {'selection': 'Olağan seçim hesabı.',
 'n-limit': 'n 0..100.',
 'k-limit': 'k 0..100 ve k≤n.',
 'large-result': 'Büyük kesin tam sayı.',
 'full-selection': 'Bütün elemanlar.',
 'single': 'Bir eleman.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'n-negative'

OGRETI = 'Pascal üçgeni: C(n,k)=C(n-1,k-1)+C(n-1,k), dış kenarlar 1.'

KAYNAK = ('Özgün Python standart kitaplığı. Bağımsız temel sayma ilkesi ve Pascal üçgeni: C(n,k)=C(n-1,k-1)+C(n-1,k), '
 'dış kenarlar 1. Beklentiler beceri çalıştırılmadan sabitlenmiştir.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı. Bağımsız temel sayma ilkesi ve Pascal üçgeni: C(n,k)=C(n-1,k-1)+C(n-1,k), '
 'dış kenarlar 1. Beklentiler beceri çalıştırılmadan sabitlenmiştir.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'ABCDE içinden üçlü seçim 10 küme; sıralı üçlü seçimde 5×4×3=60.\n'
 '\n'
 'Beklenen: {"count":"10"}\n'
 '\n'
 '## zero-zero\n'
 '\n'
 'Boş seçim tek sonuç.\n'
 '\n'
 'Beklenen: {"count":"1"}\n'
 '\n'
 '## n-max-k-zero\n'
 '\n'
 '100 elemandan boş seçim 1.\n'
 '\n'
 'Beklenen: {"count":"1"}\n'
 '\n'
 '## n-max-k-max\n'
 '\n'
 'Bütün elemanları seçme: bir küme veya 100! sıralama.\n'
 '\n'
 'Beklenen: {"count":"1"}\n'
 '\n'
 '## middle-max\n'
 '\n'
 'Pascal üçgeni: C(n,k)=C(n-1,k-1)+C(n-1,k), dış kenarlar 1. Büyük tam sayı bağımsız aritmetikten '
 'sabitlendi.\n'
 '\n'
 'Beklenen: {"count":"100891344545564193334812497256"}\n'
 '\n'
 '## same\n'
 '\n'
 'ABC tek küme veya ABC/ACB/BAC/BCA/CAB/CBA olmak üzere 6 sıra.\n'
 '\n'
 'Beklenen: {"count":"1"}\n'
 '\n'
 '## single\n'
 '\n'
 'Bir eleman 100 farklı şekilde seçilir.\n'
 '\n'
 'Beklenen: {"count":"100"}\n'
 '\n'
 '## n-negative\n'
 '\n'
 'n alt sınır dışı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## n-too-large\n'
 '\n'
 'n üst sınır dışı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## k-negative\n'
 '\n'
 'k alt sınır dışı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## k-too-large\n'
 '\n'
 'k üst sınır dışı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## k-gt-n\n'
 '\n'
 'Seçim adedi mevcut adetten fazla.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-k\n'
 '\n'
 'k zorunlu.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-n\n'
 '\n'
 'n zorunlu.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bool-n\n'
 '\n'
 'Bool tam sayı alanına uygun değil.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bool-k\n'
 '\n'
 'Bool tam sayı alanına uygun değil.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## float-n\n'
 '\n'
 'Kesirli sayı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## float-k\n'
 '\n'
 'Kesirli sayı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## string\n'
 '\n'
 'Dize değil tam sayı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'ordinary',
  'case': 'typical',
  'covers': ['selection'],
  'input': {'n': 5, 'k': 3},
  'expected': {'count': '10'},
  'oracle': 'ordinary'},
 {'id': 'zero-zero',
  'case': 'boundary',
  'covers': ['n-limit', 'k-limit'],
  'input': {'n': 0, 'k': 0},
  'expected': {'count': '1'},
  'oracle': 'zero-zero'},
 {'id': 'n-max-k-zero',
  'case': 'boundary',
  'covers': ['n-limit', 'k-limit'],
  'input': {'n': 100, 'k': 0},
  'expected': {'count': '1'},
  'oracle': 'n-max-k-zero'},
 {'id': 'n-max-k-max',
  'case': 'boundary',
  'covers': ['n-limit', 'k-limit'],
  'input': {'n': 100, 'k': 100},
  'expected': {'count': '1'},
  'oracle': 'n-max-k-max'},
 {'id': 'middle-max',
  'case': 'edge',
  'covers': ['large-result'],
  'input': {'n': 100, 'k': 50},
  'expected': {'count': '100891344545564193334812497256'},
  'oracle': 'middle-max'},
 {'id': 'same',
  'case': 'edge',
  'covers': ['full-selection'],
  'input': {'n': 3, 'k': 3},
  'expected': {'count': '1'},
  'oracle': 'same'},
 {'id': 'single',
  'case': 'edge',
  'covers': ['single'],
  'input': {'n': 100, 'k': 1},
  'expected': {'count': '100'},
  'oracle': 'single'},
 {'id': 'n-negative',
  'case': 'invalid',
  'covers': ['n-limit'],
  'input': {'n': -1, 'k': 0},
  'oracle': 'sozlesme'},
 {'id': 'n-too-large',
  'case': 'invalid',
  'covers': ['n-limit'],
  'input': {'n': 101, 'k': 0},
  'oracle': 'sozlesme'},
 {'id': 'k-negative',
  'case': 'invalid',
  'covers': ['k-limit'],
  'input': {'n': 1, 'k': -1},
  'oracle': 'sozlesme'},
 {'id': 'k-too-large',
  'case': 'invalid',
  'covers': ['k-limit'],
  'input': {'n': 100, 'k': 101},
  'oracle': 'sozlesme'},
 {'id': 'k-gt-n', 'case': 'invalid', 'covers': ['k-limit'], 'input': {'n': 3, 'k': 4}, 'oracle': 'sozlesme'},
 {'id': 'missing-k', 'case': 'invalid', 'covers': [], 'input': {'n': 2}, 'oracle': 'sozlesme'},
 {'id': 'missing-n', 'case': 'invalid', 'covers': [], 'input': {'k': 2}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': [],
  'input': {'n': 2, 'k': 1, 'other': 0},
  'oracle': 'sozlesme'},
 {'id': 'bool-n', 'case': 'invalid', 'covers': [], 'input': {'n': True, 'k': 1}, 'oracle': 'sozlesme'},
 {'id': 'bool-k', 'case': 'invalid', 'covers': [], 'input': {'n': 1, 'k': False}, 'oracle': 'sozlesme'},
 {'id': 'float-n', 'case': 'invalid', 'covers': [], 'input': {'n': 2.5, 'k': 1}, 'oracle': 'sozlesme'},
 {'id': 'float-k', 'case': 'invalid', 'covers': [], 'input': {'n': 2, 'k': 0.5}, 'oracle': 'sozlesme'},
 {'id': 'string', 'case': 'invalid', 'covers': [], 'input': {'n': '5', 'k': 3}, 'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
