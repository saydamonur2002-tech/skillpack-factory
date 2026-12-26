"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'peripheral-descriptor-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Peripheral descriptor parse.'

GOVDE = ('# peripheral-descriptor-parse 0.1.0\n'
 'SP03 atomic function. {"descriptor":string} <=256 exact "VID:PID:SERIAL", VID/PID exactly4 ASCII hex '
 'case-insensitive, serial ASCII [A-Za-z0-9_-]{1,64}. Return {"vendor_id":lowercase '
 'hex,"product_id":lowercase hex,"serial":string}.\n'
 'All stated fields required, no extra fields (including nested records). Invalid input raises ValueError. '
 'Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic '
 'Python stdlib, no filesystem/network/clock.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['descriptor'],
 'additionalProperties': False,
 'properties': {'descriptor': {'type': 'string', 'minLength': 0, 'maxLength': 256}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['vendor_id', 'product_id', 'serial'],
 'additionalProperties': False,
 'properties': {'vendor_id': {'type': 'string', 'pattern': '^[0-9a-f]{4}$'},
                'product_id': {'type': 'string', 'pattern': '^[0-9a-f]{4}$'},
                'serial': {'type': 'string', 'pattern': '^[A-Za-z0-9_-]{1,64}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'short-vid'

OGRETI = 'Exact colon-separated lexical format, lower hexadecimal fields only.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact colon-separated lexical format, lower hexadecimal '
 'fields only. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact colon-separated lexical format, lower hexadecimal '
 'fields only. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"vendor_id":"abcd","product_id":"0ff0","serial":"SYN-1"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"vendor_id":"0000","product_id":"0000","serial":"x"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"vendor_id":"ffff","product_id":"ffff","serial":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}\n'
 '\n'
 '## case-serial\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"vendor_id":"abcd","product_id":"ef01","serial":"X_y"}\n'
 '\n'
 '## short-vid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## hex\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## serial-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## serial-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra-colon\n'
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
 '## missing-descriptor\n'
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
  'input': {'descriptor': 'ABcd:0Ff0:SYN-1'},
  'expected': {'vendor_id': 'abcd', 'product_id': '0ff0', 'serial': 'SYN-1'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'descriptor': '0000:0000:x'},
  'expected': {'vendor_id': '0000', 'product_id': '0000', 'serial': 'x'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'descriptor': 'FFFF:FFFF:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'expected': {'vendor_id': 'ffff',
               'product_id': 'ffff',
               'serial': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'max'},
 {'id': 'case-serial',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'descriptor': 'aBcD:eF01:X_y'},
  'expected': {'vendor_id': 'abcd', 'product_id': 'ef01', 'serial': 'X_y'},
  'oracle': 'case-serial'},
 {'id': 'short-vid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': '000:0000:x'},
  'oracle': 'sozlesme'},
 {'id': 'hex',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': '000G:0000:x'},
  'oracle': 'sozlesme'},
 {'id': 'serial-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': '0000:0000:'},
  'oracle': 'sozlesme'},
 {'id': 'serial-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': '0000:0000:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'extra-colon',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': '0000:0000:x:y'},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'missing-descriptor', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'ABcd:0Ff0:SYN-1', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
