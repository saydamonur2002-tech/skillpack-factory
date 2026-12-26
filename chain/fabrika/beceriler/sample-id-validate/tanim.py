"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'sample-id-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Validate exact ASCII sample identifier format.'

GOVDE = ('# sample-id-validate 0.1.0\n'
 'SP03 atomic function. {"id":string} <=128 chars. Return {"valid":boolean} full ASCII regex '
 '[A-Z]{2}-[0-9]{6} exact, no newline.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['id'],
 'additionalProperties': False,
 'properties': {'id': {'type': 'string', 'minLength': 0, 'maxLength': 128}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['valid'],
 'additionalProperties': False,
 'properties': {'valid': {'type': 'boolean'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'valid'

ORNEK_GECERSIZ = 'length-over'

OGRETI = 'Tam ASCII iki büyük harf, tire, altı ASCII rakam. Biçimi bozuk dize geçerli girdi ve false.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Tam ASCII iki büyük harf, tire, altı ASCII rakam. Biçimi '
 'bozuk dize geçerli girdi ve false. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Tam ASCII iki büyük harf, tire, altı ASCII rakam. Biçimi '
 'bozuk dize geçerli girdi ve false. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## valid\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## invalid-format\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## digit-min\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## digit-max\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## newline\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## unicode-digits\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## unicode-letters\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## extra-digit\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## wrong-separator\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## length-over\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## number\n'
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
 '## missing-id\n'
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
  'input': {'id': 'AB-123456'},
  'expected': {'valid': True},
  'oracle': 'valid'},
 {'id': 'invalid-format',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'id': 'Ab-123456'},
  'expected': {'valid': False},
  'oracle': 'invalid-format'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'id': ''},
  'expected': {'valid': False},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'id': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'expected': {'valid': False},
  'oracle': 'max'},
 {'id': 'digit-min',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'AA-000000'},
  'expected': {'valid': True},
  'oracle': 'digit-min'},
 {'id': 'digit-max',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'ZZ-999999'},
  'expected': {'valid': True},
  'oracle': 'digit-max'},
 {'id': 'newline',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'AB-123456\n'},
  'expected': {'valid': False},
  'oracle': 'newline'},
 {'id': 'unicode-digits',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'AB-１２３４５６'},
  'expected': {'valid': False},
  'oracle': 'unicode-digits'},
 {'id': 'unicode-letters',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'ÉB-123456'},
  'expected': {'valid': False},
  'oracle': 'unicode-letters'},
 {'id': 'extra-digit',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'AB-1234567'},
  'expected': {'valid': False},
  'oracle': 'extra-digit'},
 {'id': 'wrong-separator',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'id': 'AB_123456'},
  'expected': {'valid': False},
  'oracle': 'wrong-separator'},
 {'id': 'length-over',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'id': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'number', 'case': 'invalid', 'covers': ['limits'], 'input': {'id': 123456}, 'oracle': 'sozlesme'},
 {'id': 'bool', 'case': 'invalid', 'covers': ['limits'], 'input': {'id': True}, 'oracle': 'sozlesme'},
 {'id': 'missing-id', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'id': 'AB-123456', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
