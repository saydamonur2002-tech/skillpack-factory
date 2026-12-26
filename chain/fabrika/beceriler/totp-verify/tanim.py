"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'totp-verify'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Totp verify.'

GOVDE = ('# totp-verify 0.1.0\n'
 'SP03 atomic function. {"secret_base32":string,"timestamp":integer,"code":string} secret canonical '
 'uppercase RFC4648 Base32 without padding, decode by necessary padding then re-encode strip padding '
 'equality, decoded 10..64 bytes, timestamp0..4102444800, code exactly6 ASCII digits. RFC6238 HMAC-SHA1 with '
 'counter=floor(timestamp/30) unsigned 8-byte big endian, dynamic truncation per RFC4226, code modulo1e6 '
 'padded6. Return {"valid":boolean} constant-time comparison, only supplied timestamp (no clock), synthetic '
 'public test key examples.\n'
 'All stated fields required, no extra fields. Invalid input ValueError; mathematical JSON integers '
 'accepted, booleans rejected for numeric fields. Original deterministic Python stdlib, no '
 'filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['secret_base32', 'timestamp', 'code'],
 'additionalProperties': False,
 'properties': {'secret_base32': {'type': 'string', 'minLength': 16, 'maxLength': 103},
                'timestamp': {'type': 'integer', 'minimum': 0, 'maximum': 4102444800},
                'code': {'type': 'string', 'pattern': '^[0-9]{6}$'}}}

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

ORNEK_GECERLI = 'rfc-time59'

ORNEK_GECERSIZ = 'lowercase'

OGRETI = ('Public RFC6238 time59 test vector truncated to six digits; other keys invented independently, HMAC digest '
 'dynamic truncation.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Public RFC6238 time59 test vector truncated to six '
 'digits; other keys invented independently, HMAC digest dynamic truncation. Beklenen vektörler üretim '
 'koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Public RFC6238 time59 test vector truncated to six '
 'digits; other keys invented independently, HMAC digest dynamic truncation. Beklenen vektörler üretim '
 'koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## rfc-time59\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## wrong-code\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## min-key-time\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## max-key-time\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## same-window\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## next-window\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## lowercase\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## padded\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## short\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-code\n'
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
 '## bool\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-secret_base32\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-timestamp\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-code\n'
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

VEKTORLER = [{'id': 'rfc-time59',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 59, 'code': '287082'},
  'expected': {'valid': True},
  'oracle': 'rfc-time59'},
 {'id': 'wrong-code',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 59, 'code': '287083'},
  'expected': {'valid': False},
  'oracle': 'wrong-code'},
 {'id': 'min-key-time',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'secret_base32': 'GAYTEMZUGU3DOOBZ', 'timestamp': 0, 'code': '755640'},
  'expected': {'valid': True},
  'oracle': 'min-key-time'},
 {'id': 'max-key-time',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'secret_base32': 'LBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWCYLBMFQWA',
            'timestamp': 4102444800,
            'code': '592444'},
  'expected': {'valid': True},
  'oracle': 'max-key-time'},
 {'id': 'same-window',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 30, 'code': '287082'},
  'expected': {'valid': True},
  'oracle': 'same-window'},
 {'id': 'next-window',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 60, 'code': '287082'},
  'expected': {'valid': False},
  'oracle': 'next-window'},
 {'id': 'lowercase',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'gezdgnbvgy3tqojqgezdgnbvgy3tqojq', 'timestamp': 59, 'code': '287082'},
  'oracle': 'sozlesme'},
 {'id': 'padded',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GAYTEMZUGU3DOOBZ=', 'timestamp': 0, 'code': '000000'},
  'oracle': 'sozlesme'},
 {'id': 'short',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'AA', 'timestamp': 0, 'code': '000000'},
  'oracle': 'sozlesme'},
 {'id': 'bad-code',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 0, 'code': '00000x'},
  'oracle': 'sozlesme'},
 {'id': 'time-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': -1, 'code': '000000'},
  'oracle': 'sozlesme'},
 {'id': 'time-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 4102444801, 'code': '000000'},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': True, 'code': '000000'},
  'oracle': 'sozlesme'},
 {'id': 'missing-secret_base32',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'timestamp': 59, 'code': '287082'},
  'oracle': 'sozlesme'},
 {'id': 'missing-timestamp',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'code': '287082'},
  'oracle': 'sozlesme'},
 {'id': 'missing-code',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 'timestamp': 59},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'secret_base32': 'GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ',
            'timestamp': 59,
            'code': '287082',
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
