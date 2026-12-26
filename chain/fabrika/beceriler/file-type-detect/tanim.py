"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'file-type-detect'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Classify known file header magic signatures.'

GOVDE = ('# file-type-detect 0.1.0\n'
 'SP03 atomic function. {"header_hex":string} lowercase even-length hex 0..128 chars. Recognize bytes '
 'prefixes PNG 89504e470d0a1a0a, JPEG ffd8ff, PDF 255044462d, ZIP 504b0304, GIF87a 474946383761 or GIF89a '
 '474946383961, gzip 1f8b; else "unknown". Return {"type":string} exactly '
 'png/jpeg/pdf/zip/gif/gzip/unknown.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['header_hex'],
 'additionalProperties': False,
 'properties': {'header_hex': {'type': 'string', 'maxLength': 128, 'pattern': '^(?:[0-9a-f]{2})*$'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['type'],
 'additionalProperties': False,
 'properties': {'type': {'enum': ['png', 'jpeg', 'pdf', 'zip', 'gif', 'gzip', 'unknown']}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'signature-0'

ORNEK_GECERSIZ = 'odd-length'

OGRETI = 'İlk baytları sabit sihirli imzalarla karşılaştır; eşleşme yoksa unknown.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. İlk baytları sabit sihirli imzalarla karşılaştır; '
 'eşleşme yoksa unknown. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. İlk baytları sabit sihirli imzalarla karşılaştır; '
 'eşleşme yoksa unknown. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## signature-0\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"png"}\n'
 '\n'
 '## signature-1\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"jpeg"}\n'
 '\n'
 '## signature-2\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"pdf"}\n'
 '\n'
 '## signature-3\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"zip"}\n'
 '\n'
 '## signature-4\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"gif"}\n'
 '\n'
 '## signature-5\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"gif"}\n'
 '\n'
 '## signature-6\n'
 '\n'
 'Tam imza başlangıçta.\n'
 '\n'
 'Beklenen: {"type":"gzip"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"type":"unknown"}\n'
 '\n'
 '## maximum\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"type":"png"}\n'
 '\n'
 '## partial\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"type":"unknown"}\n'
 '\n'
 '## offset\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"type":"unknown"}\n'
 '\n'
 '## unknown\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"type":"unknown"}\n'
 '\n'
 '## odd-length\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## too-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## uppercase\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-hex\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## whitespace\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## wrong-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-header_hex\n'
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

VEKTORLER = [{'id': 'signature-0',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '89504e470d0a1a0a00'},
  'expected': {'type': 'png'},
  'oracle': 'signature-0'},
 {'id': 'signature-1',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': 'ffd8ff00'},
  'expected': {'type': 'jpeg'},
  'oracle': 'signature-1'},
 {'id': 'signature-2',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '255044462d00'},
  'expected': {'type': 'pdf'},
  'oracle': 'signature-2'},
 {'id': 'signature-3',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '504b030400'},
  'expected': {'type': 'zip'},
  'oracle': 'signature-3'},
 {'id': 'signature-4',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '47494638376100'},
  'expected': {'type': 'gif'},
  'oracle': 'signature-4'},
 {'id': 'signature-5',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '47494638396100'},
  'expected': {'type': 'gif'},
  'oracle': 'signature-5'},
 {'id': 'signature-6',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '1f8b00'},
  'expected': {'type': 'gzip'},
  'oracle': 'signature-6'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'header_hex': ''},
  'expected': {'type': 'unknown'},
  'oracle': 'empty'},
 {'id': 'maximum',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'header_hex': '89504e470d0a1a0a0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'},
  'expected': {'type': 'png'},
  'oracle': 'maximum'},
 {'id': 'partial',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'header_hex': '89504e47'},
  'expected': {'type': 'unknown'},
  'oracle': 'partial'},
 {'id': 'offset',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'header_hex': '001f8b'},
  'expected': {'type': 'unknown'},
  'oracle': 'offset'},
 {'id': 'unknown',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'header_hex': '0000'},
  'expected': {'type': 'unknown'},
  'oracle': 'unknown'},
 {'id': 'odd-length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': 'a'},
  'oracle': 'sozlesme'},
 {'id': 'too-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'},
  'oracle': 'sozlesme'},
 {'id': 'uppercase',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': 'FFD8FF'},
  'oracle': 'sozlesme'},
 {'id': 'bad-hex',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': 'gg'},
  'oracle': 'sozlesme'},
 {'id': 'whitespace',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '  '},
  'oracle': 'sozlesme'},
 {'id': 'wrong-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-header_hex', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '89504e470d0a1a0a00', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
