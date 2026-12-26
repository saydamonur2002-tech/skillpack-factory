"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'vcard-contact-write'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Vcard contact write.'

GOVDE = ('# vcard-contact-write 0.1.0\n'
 'SP03 atomic function. {"name":string,"email":string} nonempty <=256 each, no CR/LF/NUL; escape backslash, '
 'semicolon, comma with backslash. Return {"vcard":string} '
 '"BEGIN:VCARD\\r\\nVERSION:3.0\\r\\nFN:"+escaped(name)+"\\r\\nEMAIL:"+escaped(email)+"\\r\\nEND:VCARD\\r\\n". '
 'No email syntax validation.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['name', 'email'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'minLength': 1, 'maxLength': 256},
                'email': {'type': 'string', 'minLength': 1, 'maxLength': 256}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['vcard'],
 'additionalProperties': False,
 'properties': {'vcard': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'synthetic'

ORNEK_GECERSIZ = 'empty-name'

OGRETI = 'Synthetic contact data only; literal vCard lines and escaped comma/semicolon/backslash.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic contact data only; literal vCard lines and '
 'escaped comma/semicolon/backslash. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Synthetic contact data only; literal vCard lines and '
 'escaped comma/semicolon/backslash. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## synthetic\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"vcard":"BEGIN:VCARD\\r\\nVERSION:3.0\\r\\nFN:Synthetic '
 'Name\\r\\nEMAIL:demo.invalid\\r\\nEND:VCARD\\r\\n"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"vcard":"BEGIN:VCARD\\r\\nVERSION:3.0\\r\\nFN:x\\r\\nEMAIL:y\\r\\nEND:VCARD\\r\\n"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"vcard":"BEGIN:VCARD\\r\\nVERSION:3.0\\r\\nFN:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\\r\\nEMAIL:yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\\r\\nEND:VCARD\\r\\n"}\n'
 '\n'
 '## escape\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"vcard":"BEGIN:VCARD\\r\\nVERSION:3.0\\r\\nFN:A\\\\,B\\\\;C\\\\\\\\D\\r\\nEMAIL:E\\\\;F\\\\,G\\\\\\\\H\\r\\nEND:VCARD\\r\\n"}\n'
 '\n'
 '## empty-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-email\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## email-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## cr\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## lf\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nul\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-name\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-email\n'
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

VEKTORLER = [{'id': 'synthetic',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'name': 'Synthetic Name', 'email': 'demo.invalid'},
  'expected': {'vcard': 'BEGIN:VCARD\r\n'
                        'VERSION:3.0\r\n'
                        'FN:Synthetic Name\r\n'
                        'EMAIL:demo.invalid\r\n'
                        'END:VCARD\r\n'},
  'oracle': 'synthetic'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'x', 'email': 'y'},
  'expected': {'vcard': 'BEGIN:VCARD\r\nVERSION:3.0\r\nFN:x\r\nEMAIL:y\r\nEND:VCARD\r\n'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'email': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy'},
  'expected': {'vcard': 'BEGIN:VCARD\r\n'
                        'VERSION:3.0\r\n'
                        'FN:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\r\n'
                        'EMAIL:yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\r\n'
                        'END:VCARD\r\n'},
  'oracle': 'max'},
 {'id': 'escape',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'name': 'A,B;C\\D', 'email': 'E;F,G\\H'},
  'expected': {'vcard': 'BEGIN:VCARD\r\n'
                        'VERSION:3.0\r\n'
                        'FN:A\\,B\\;C\\\\D\r\n'
                        'EMAIL:E\\;F\\,G\\\\H\r\n'
                        'END:VCARD\r\n'},
  'oracle': 'escape'},
 {'id': 'empty-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': '', 'email': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'empty-email',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'email': ''},
  'oracle': 'sozlesme'},
 {'id': 'name-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'email': 'y'},
  'oracle': 'sozlesme'},
 {'id': 'email-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x',
            'email': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy'},
  'oracle': 'sozlesme'},
 {'id': 'cr',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x\ry', 'email': 'z'},
  'oracle': 'sozlesme'},
 {'id': 'lf',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'email': 'y\nz'},
  'oracle': 'sozlesme'},
 {'id': 'nul',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'x', 'email': 'y\x00z'},
  'oracle': 'sozlesme'},
 {'id': 'missing-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'email': 'demo.invalid'},
  'oracle': 'sozlesme'},
 {'id': 'missing-email',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'Synthetic Name'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'Synthetic Name', 'email': 'demo.invalid', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
