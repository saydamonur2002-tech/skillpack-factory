"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'font-metrics-measure'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Font metrics measure.'

GOVDE = ('# font-metrics-measure 0.1.0\n'
 'SP03 atomic function. {"text":string,"advances":object,"default_advance":integer} text <=1024 Unicode '
 'codepoints, mapping <=100 keys exactly one Unicode codepoint to integer 0..10000, default 0..10000. Return '
 '{"advance":integer} sum given widths or default.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['text', 'advances', 'default_advance'],
 'additionalProperties': False,
 'properties': {'text': {'type': 'string', 'minLength': 0, 'maxLength': 1024},
                'advances': {'type': 'object',
                             'maxProperties': 100,
                             'propertyNames': {'type': 'string', 'minLength': 1, 'maxLength': 1},
                             'additionalProperties': {'type': 'integer', 'minimum': 0, 'maximum': 10000}},
                'default_advance': {'type': 'integer', 'minimum': 0, 'maximum': 10000}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['advance'],
 'additionalProperties': False,
 'properties': {'advance': {'type': 'integer', 'minimum': 0, 'maximum': 10240000}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'text-long'

OGRETI = 'Add codepoint advances independently and use default for absent keys.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Add codepoint advances independently and use default for '
 'absent keys. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Add codepoint advances independently and use default for '
 'absent keys. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"advance":15}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"advance":0}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"advance":10240000}\n'
 '\n'
 '## codepoints\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"advance":10}\n'
 '\n'
 '## zero-width\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"advance":5}\n'
 '\n'
 '## text-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## key-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## key-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## map-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## default-low\n'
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
 '## missing-text\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-advances\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-default_advance\n'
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
  'input': {'text': 'aba?', 'advances': {'a': 3, 'b': 7}, 'default_advance': 2},
  'expected': {'advance': 15},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'text': '', 'advances': {}, 'default_advance': 0},
  'expected': {'advance': 0},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'advances': {},
            'default_advance': 10000},
  'expected': {'advance': 10240000},
  'oracle': 'max'},
 {'id': 'codepoints',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'é😀é', 'advances': {'é': 1, '😀': 2, 'e': 3, '́': 4}, 'default_advance': 0},
  'expected': {'advance': 10},
  'oracle': 'codepoints'},
 {'id': 'zero-width',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'xxy', 'advances': {'x': 0}, 'default_advance': 5},
  'expected': {'advance': 5},
  'oracle': 'zero-width'},
 {'id': 'text-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'advances': {},
            'default_advance': 0},
  'oracle': 'sozlesme'},
 {'id': 'key-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': '', 'advances': {'ab': 1}, 'default_advance': 0},
  'oracle': 'sozlesme'},
 {'id': 'key-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': '', 'advances': {'': 1}, 'default_advance': 0},
  'oracle': 'sozlesme'},
 {'id': 'map-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': '',
            'advances': {'Ѐ': 1,
                         'Ё': 1,
                         'Ђ': 1,
                         'Ѓ': 1,
                         'Є': 1,
                         'Ѕ': 1,
                         'І': 1,
                         'Ї': 1,
                         'Ј': 1,
                         'Љ': 1,
                         'Њ': 1,
                         'Ћ': 1,
                         'Ќ': 1,
                         'Ѝ': 1,
                         'Ў': 1,
                         'Џ': 1,
                         'А': 1,
                         'Б': 1,
                         'В': 1,
                         'Г': 1,
                         'Д': 1,
                         'Е': 1,
                         'Ж': 1,
                         'З': 1,
                         'И': 1,
                         'Й': 1,
                         'К': 1,
                         'Л': 1,
                         'М': 1,
                         'Н': 1,
                         'О': 1,
                         'П': 1,
                         'Р': 1,
                         'С': 1,
                         'Т': 1,
                         'У': 1,
                         'Ф': 1,
                         'Х': 1,
                         'Ц': 1,
                         'Ч': 1,
                         'Ш': 1,
                         'Щ': 1,
                         'Ъ': 1,
                         'Ы': 1,
                         'Ь': 1,
                         'Э': 1,
                         'Ю': 1,
                         'Я': 1,
                         'а': 1,
                         'б': 1,
                         'в': 1,
                         'г': 1,
                         'д': 1,
                         'е': 1,
                         'ж': 1,
                         'з': 1,
                         'и': 1,
                         'й': 1,
                         'к': 1,
                         'л': 1,
                         'м': 1,
                         'н': 1,
                         'о': 1,
                         'п': 1,
                         'р': 1,
                         'с': 1,
                         'т': 1,
                         'у': 1,
                         'ф': 1,
                         'х': 1,
                         'ц': 1,
                         'ч': 1,
                         'ш': 1,
                         'щ': 1,
                         'ъ': 1,
                         'ы': 1,
                         'ь': 1,
                         'э': 1,
                         'ю': 1,
                         'я': 1,
                         'ѐ': 1,
                         'ё': 1,
                         'ђ': 1,
                         'ѓ': 1,
                         'є': 1,
                         'ѕ': 1,
                         'і': 1,
                         'ї': 1,
                         'ј': 1,
                         'љ': 1,
                         'њ': 1,
                         'ћ': 1,
                         'ќ': 1,
                         'ѝ': 1,
                         'ў': 1,
                         'џ': 1,
                         'Ѡ': 1,
                         'ѡ': 1,
                         'Ѣ': 1,
                         'ѣ': 1,
                         'Ѥ': 1},
            'default_advance': 0},
  'oracle': 'sozlesme'},
 {'id': 'width-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': '', 'advances': {'a': 10001}, 'default_advance': 0},
  'oracle': 'sozlesme'},
 {'id': 'default-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': '', 'advances': {}, 'default_advance': -1},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': '', 'advances': {}, 'default_advance': True},
  'oracle': 'sozlesme'},
 {'id': 'missing-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'advances': {'a': 3, 'b': 7}, 'default_advance': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-advances',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'aba?', 'default_advance': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-default_advance',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'aba?', 'advances': {'a': 3, 'b': 7}},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'aba?', 'advances': {'a': 3, 'b': 7}, 'default_advance': 2, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
