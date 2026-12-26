"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'password-policy-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Check password length and ASCII character categories.'

GOVDE = ('# password-policy-validate 0.1.0\n'
 'SP03 atomic function. {"password":string,"min_length":integer} password <=128 Unicode codepoints, '
 'min_length 1..128. Return {"valid":boolean,"missing":[string,...]} fixed order length, uppercase ASCII, '
 'lowercase ASCII, digit ASCII, symbol ASCII punctuation (ASCII 33-47,58-64,91-96,123-126); include '
 'criterion if absent. No bool.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['password', 'min_length'],
 'additionalProperties': False,
 'properties': {'password': {'type': 'string', 'minLength': 0, 'maxLength': 128},
                'min_length': {'type': 'integer', 'minimum': 1, 'maximum': 128}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['valid', 'missing'],
 'additionalProperties': False,
 'properties': {'valid': {'type': 'boolean'},
                'missing': {'type': 'array',
                            'items': {'enum': ['length', 'uppercase', 'lowercase', 'digit', 'symbol']},
                            'minItems': 0,
                            'maxItems': 5,
                            'uniqueItems': True}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'valid'

ORNEK_GECERSIZ = 'too-long'

OGRETI = ('Dizi sırası length, uppercase, lowercase, digit, symbol. ASCII aralıkları dışında karakterler bu '
 'kategorilere katkı vermez.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Dizi sırası length, uppercase, lowercase, digit, symbol. '
 'ASCII aralıkları dışında karakterler bu kategorilere katkı vermez. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Dizi sırası length, uppercase, lowercase, digit, symbol. '
 'ASCII aralıkları dışında karakterler bu kategorilere katkı vermez. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.\n'
 '\n'
 '## valid\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":true,"missing":[]}\n'
 '\n'
 '## mixed\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":false,"missing":["length","uppercase","digit","symbol"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false,"missing":["length","uppercase","lowercase","digit","symbol"]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"missing":[]}\n'
 '\n'
 '## unicode-not-ascii\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false,"missing":["uppercase","lowercase","digit","symbol"]}\n'
 '\n'
 '## space-not-symbol\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false,"missing":["symbol"]}\n'
 '\n'
 '## punctuation\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true,"missing":[]}\n'
 '\n'
 '## uppercase-only\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false,"missing":["lowercase","digit","symbol"]}\n'
 '\n'
 '## length-only\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false,"missing":["length"]}\n'
 '\n'
 '## too-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## min-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## min-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## min-bool\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## min-fraction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## password-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-password\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-min_length\n'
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

VEKTORLER = [{'id': 'valid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'password': 'Ab1!', 'min_length': 4},
  'expected': {'valid': True, 'missing': []},
  'oracle': 'valid'},
 {'id': 'mixed',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'password': 'abc', 'min_length': 8},
  'expected': {'valid': False, 'missing': ['length', 'uppercase', 'digit', 'symbol']},
  'oracle': 'mixed'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'password': '', 'min_length': 1},
  'expected': {'valid': False, 'missing': ['length', 'uppercase', 'lowercase', 'digit', 'symbol']},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'password': 'Aa0!xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'min_length': 128},
  'expected': {'valid': True, 'missing': []},
  'oracle': 'max'},
 {'id': 'unicode-not-ascii',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'password': 'Äé١✓', 'min_length': 4},
  'expected': {'valid': False, 'missing': ['uppercase', 'lowercase', 'digit', 'symbol']},
  'oracle': 'unicode-not-ascii'},
 {'id': 'space-not-symbol',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'password': 'Aa1 ', 'min_length': 4},
  'expected': {'valid': False, 'missing': ['symbol']},
  'oracle': 'space-not-symbol'},
 {'id': 'punctuation',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'password': 'aA1~', 'min_length': 4},
  'expected': {'valid': True, 'missing': []},
  'oracle': 'punctuation'},
 {'id': 'uppercase-only',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'password': 'AAAA', 'min_length': 1},
  'expected': {'valid': False, 'missing': ['lowercase', 'digit', 'symbol']},
  'oracle': 'uppercase-only'},
 {'id': 'length-only',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'password': 'Ab1!', 'min_length': 5},
  'expected': {'valid': False, 'missing': ['length']},
  'oracle': 'length-only'},
 {'id': 'too-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': '!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!',
            'min_length': 1},
  'oracle': 'sozlesme'},
 {'id': 'min-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 'x', 'min_length': 0},
  'oracle': 'sozlesme'},
 {'id': 'min-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 'x', 'min_length': 129},
  'oracle': 'sozlesme'},
 {'id': 'min-bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 'x', 'min_length': True},
  'oracle': 'sozlesme'},
 {'id': 'min-fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 'x', 'min_length': 1.5},
  'oracle': 'sozlesme'},
 {'id': 'password-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 1, 'min_length': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-password',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'min_length': 4},
  'oracle': 'sozlesme'},
 {'id': 'missing-min_length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 'Ab1!'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'password': 'Ab1!', 'min_length': 4, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
