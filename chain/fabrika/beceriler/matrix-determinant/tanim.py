"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'matrix-determinant'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute the exact signed determinant of a square integer matrix.'

GOVDE = ('# matrix-determinant 0.1.0\n'
 'SP03 5.5. Girdi {"matrix": [[integer,...],...]} kare matris 1..6 boyut, değerler -100..100 tam sayı, bool '
 'geçersiz. Başka alan yok. Sonuç {"determinant": integer} işaretli permütasyon toplamının tam sayısı; 1x1 '
 'değer, tekil matris sıfır; kesir/yuvarlama yok. Özgün, standart kitaplık, ValueError.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['matrix'],
 'additionalProperties': False,
 'properties': {'matrix': {'type': 'array',
                           'items': {'type': 'array',
                                     'items': {'type': 'integer', 'minimum': -100, 'maximum': 100},
                                     'minItems': 1,
                                     'maxItems': 6},
                           'minItems': 1,
                           'maxItems': 6}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['determinant'],
 'additionalProperties': False,
 'properties': {'determinant': {'type': 'integer'}}}

BOLUMLER = ['ordinary']

SINIRLAR = ['order', 'values']

UCLAR = ['square', 'singular', 'sign', 'triangular', 'zero']

KAPSAM = {'ordinary': 'Kare matrisin olağan determinantı.',
 'order': '1..6 boyut.',
 'values': '−100..100 değer.',
 'square': 'Kare ve dikdörtgen olmayan satır kuralı.',
 'singular': 'Bağımlı satır.',
 'sign': 'İşaret.',
 'triangular': 'Üçgen.',
 'zero': 'Sıfır.'}

ORNEK_GECERLI = 'two'

ORNEK_GECERSIZ = 'size-zero'

OGRETI = '1×1 hücre, daha büyük matrislerde işaretli permütasyon toplamı.'

KAYNAK = ('Özgün Python standart kitaplığı; determinant işaretli permütasyon tanımı. Küçük vektörler 2×2 çarpım farkı '
 'veya kofaktör açılımı, köşegen ve üçgen vektörleri köşegen çarpımı ile bağımsız hesaplandı.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı; determinant işaretli permütasyon tanımı. Küçük vektörler 2×2 çarpım farkı '
 'veya kofaktör açılımı, köşegen ve üçgen vektörleri köşegen çarpımı ile bağımsız hesaplandı.\n'
 '\n'
 '## two\n'
 '\n'
 '3×6−4×5=−2.\n'
 '\n'
 'Beklenen: {"determinant":-2}\n'
 '\n'
 '## three\n'
 '\n'
 '1×24−2×(−5)+3×(−4)=22.\n'
 '\n'
 'Beklenen: {"determinant":22}\n'
 '\n'
 '## minimum\n'
 '\n'
 'Tek hücre; alt değer.\n'
 '\n'
 'Beklenen: {"determinant":-100}\n'
 '\n'
 '## maximum\n'
 '\n'
 '6×6 köşegen 100; 100^6=10^12.\n'
 '\n'
 'Beklenen: {"determinant":1000000000000}\n'
 '\n'
 '## singular\n'
 '\n'
 '12−12=0; orantılı satırlar.\n'
 '\n'
 'Beklenen: {"determinant":0}\n'
 '\n'
 '## odd-swap\n'
 '\n'
 'Tek satır değişimi işareti ters çevirir.\n'
 '\n'
 'Beklenen: {"determinant":-1}\n'
 '\n'
 '## triangular\n'
 '\n'
 'Alt üçgen sıfır, köşegen −2 altı kez: (−2)^6=64.\n'
 '\n'
 'Beklenen: {"determinant":64}\n'
 '\n'
 '## zero\n'
 '\n'
 'Tek sıfır hücre.\n'
 '\n'
 'Beklenen: {"determinant":0}\n'
 '\n'
 '## negative\n'
 '\n'
 'Üst üçgen köşegeni çarpımı −3×4.\n'
 '\n'
 'Beklenen: {"determinant":-12}\n'
 '\n'
 '## size-zero\n'
 '\n'
 '0 satır.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## size-seven\n'
 '\n'
 '7×7 sınırı aşar.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## col-zero\n'
 '\n'
 '0 sütun.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## col-seven\n'
 '\n'
 '7 sütun.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nonsquare\n'
 '\n'
 'Kare değil.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ragged\n'
 '\n'
 'Satırlar eşit değil.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## below\n'
 '\n'
 'Alt sınır dışı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## above\n'
 '\n'
 'Üst sınır dışı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bool\n'
 '\n'
 'Bool geçersiz.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## fraction\n'
 '\n'
 'Kesir geçersiz.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## type\n'
 '\n'
 'Matris dizi olmalı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## row-type\n'
 '\n'
 'Satır dizi olmalı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing\n'
 '\n'
 'matrix zorunlu.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'two',
  'case': 'typical',
  'covers': ['ordinary', 'square'],
  'input': {'matrix': [[3, 4], [5, 6]]},
  'expected': {'determinant': -2},
  'oracle': 'two'},
 {'id': 'three',
  'case': 'typical',
  'covers': ['ordinary'],
  'input': {'matrix': [[1, 2, 3], [0, 4, 5], [1, 0, 6]]},
  'expected': {'determinant': 22},
  'oracle': 'three'},
 {'id': 'minimum',
  'case': 'boundary',
  'covers': ['order', 'values'],
  'input': {'matrix': [[-100]]},
  'expected': {'determinant': -100},
  'oracle': 'minimum'},
 {'id': 'maximum',
  'case': 'boundary',
  'covers': ['order', 'values'],
  'input': {'matrix': [[100, 0, 0, 0, 0, 0],
                       [0, 100, 0, 0, 0, 0],
                       [0, 0, 100, 0, 0, 0],
                       [0, 0, 0, 100, 0, 0],
                       [0, 0, 0, 0, 100, 0],
                       [0, 0, 0, 0, 0, 100]]},
  'expected': {'determinant': 1000000000000},
  'oracle': 'maximum'},
 {'id': 'singular',
  'case': 'edge',
  'covers': ['singular'],
  'input': {'matrix': [[2, 4], [3, 6]]},
  'expected': {'determinant': 0},
  'oracle': 'singular'},
 {'id': 'odd-swap',
  'case': 'edge',
  'covers': ['sign'],
  'input': {'matrix': [[0, 1], [1, 0]]},
  'expected': {'determinant': -1},
  'oracle': 'odd-swap'},
 {'id': 'triangular',
  'case': 'edge',
  'covers': ['triangular'],
  'input': {'matrix': [[-2, 2, 3, 4, 5, 6],
                       [0, -2, 4, 5, 6, 7],
                       [0, 0, -2, 6, 7, 8],
                       [0, 0, 0, -2, 8, 9],
                       [0, 0, 0, 0, -2, 10],
                       [0, 0, 0, 0, 0, -2]]},
  'expected': {'determinant': 64},
  'oracle': 'triangular'},
 {'id': 'zero',
  'case': 'edge',
  'covers': ['zero'],
  'input': {'matrix': [[0]]},
  'expected': {'determinant': 0},
  'oracle': 'zero'},
 {'id': 'negative',
  'case': 'edge',
  'covers': ['sign'],
  'input': {'matrix': [[-3, 2], [0, 4]]},
  'expected': {'determinant': -12},
  'oracle': 'negative'},
 {'id': 'size-zero', 'case': 'invalid', 'covers': ['order'], 'input': {'matrix': []}, 'oracle': 'sozlesme'},
 {'id': 'size-seven',
  'case': 'invalid',
  'covers': ['order'],
  'input': {'matrix': [[0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0],
                       [0, 0, 0, 0, 0, 0, 0]]},
  'oracle': 'sozlesme'},
 {'id': 'col-zero', 'case': 'invalid', 'covers': ['order'], 'input': {'matrix': [[]]}, 'oracle': 'sozlesme'},
 {'id': 'col-seven',
  'case': 'invalid',
  'covers': ['order'],
  'input': {'matrix': [[0, 0, 0, 0, 0, 0, 0]]},
  'oracle': 'sozlesme'},
 {'id': 'nonsquare',
  'case': 'invalid',
  'covers': ['square'],
  'input': {'matrix': [[1, 2]]},
  'oracle': 'sozlesme'},
 {'id': 'ragged',
  'case': 'invalid',
  'covers': ['square'],
  'input': {'matrix': [[1, 2], [3]]},
  'oracle': 'sozlesme'},
 {'id': 'below',
  'case': 'invalid',
  'covers': ['values'],
  'input': {'matrix': [[-101]]},
  'oracle': 'sozlesme'},
 {'id': 'above', 'case': 'invalid', 'covers': ['values'], 'input': {'matrix': [[101]]}, 'oracle': 'sozlesme'},
 {'id': 'bool', 'case': 'invalid', 'covers': [], 'input': {'matrix': [[True]]}, 'oracle': 'sozlesme'},
 {'id': 'fraction', 'case': 'invalid', 'covers': [], 'input': {'matrix': [[1.5]]}, 'oracle': 'sozlesme'},
 {'id': 'type', 'case': 'invalid', 'covers': [], 'input': {'matrix': 'x'}, 'oracle': 'sozlesme'},
 {'id': 'row-type', 'case': 'invalid', 'covers': [], 'input': {'matrix': [True]}, 'oracle': 'sozlesme'},
 {'id': 'missing', 'case': 'invalid', 'covers': [], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': [],
  'input': {'matrix': [[1]], 'extra': 0},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
