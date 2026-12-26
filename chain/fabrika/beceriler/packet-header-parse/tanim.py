"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'packet-header-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Decode a synthetic fixed IPv4 base header.'

GOVDE = ('# packet-header-parse 0.1.0\n'
 'SP03 atomic function. {"header_hex":string} exact lowercase 40 hex chars (20 bytes IPv4 base header); '
 'first byte version 4 IHL 5, total length >=20. Return '
 '{"version":4,"header_bytes":20,"total_length":integer,"protocol":integer,"source":string,"destination":string} '
 'protocol byte9, IPv4 addresses byte12..15 and16..19 dotted decimal. No checksum verification.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['header_hex'],
 'additionalProperties': False,
 'properties': {'header_hex': {'type': 'string', 'pattern': '^[0-9a-f]{40}$'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['version', 'header_bytes', 'total_length', 'protocol', 'source', 'destination'],
 'additionalProperties': False,
 'properties': {'version': {'const': 4},
                'header_bytes': {'const': 20},
                'total_length': {'type': 'integer', 'minimum': 20, 'maximum': 65535},
                'protocol': {'type': 'integer', 'minimum': 0, 'maximum': 255},
                'source': {'type': 'string'},
                'destination': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'short'

OGRETI = ('Byte offsets from standard base header: total big-endian, byte 9 protocol, dotted decimal byte groups; all '
 'addresses documentation or synthetic.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Byte offsets from standard base header: total '
 'big-endian, byte 9 protocol, dotted decimal byte groups; all addresses documentation or synthetic. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Byte offsets from standard base header: total '
 'big-endian, byte 9 protocol, dotted decimal byte groups; all addresses documentation or synthetic. '
 'Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"version":4,"header_bytes":20,"total_length":20,"protocol":6,"source":"192.0.2.1","destination":"198.51.100.2"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"version":4,"header_bytes":20,"total_length":20,"protocol":0,"source":"0.0.0.0","destination":"0.0.0.0"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"version":4,"header_bytes":20,"total_length":65535,"protocol":255,"source":"255.255.255.255","destination":"255.255.255.255"}\n'
 '\n'
 '## no-checksum\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"version":4,"header_bytes":20,"total_length":256,"protocol":17,"source":"203.0.113.9","destination":"192.0.2.10"}\n'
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
 '## upper\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## hex-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## version\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ihl\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## type\n'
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

VEKTORLER = [{'id': 'ordinary',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'header_hex': '450000140000000040060000c0000201c6336402'},
  'expected': {'version': 4,
               'header_bytes': 20,
               'total_length': 20,
               'protocol': 6,
               'source': '192.0.2.1',
               'destination': '198.51.100.2'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'header_hex': '4500001400000000000000000000000000000000'},
  'expected': {'version': 4,
               'header_bytes': 20,
               'total_length': 20,
               'protocol': 0,
               'source': '0.0.0.0',
               'destination': '0.0.0.0'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'header_hex': '4500ffff00000000ffff0000ffffffffffffffff'},
  'expected': {'version': 4,
               'header_bytes': 20,
               'total_length': 65535,
               'protocol': 255,
               'source': '255.255.255.255',
               'destination': '255.255.255.255'},
  'oracle': 'max'},
 {'id': 'no-checksum',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'header_hex': '45000100000000004011abcdcb007109c000020a'},
  'expected': {'version': 4,
               'header_bytes': 20,
               'total_length': 256,
               'protocol': 17,
               'source': '203.0.113.9',
               'destination': '192.0.2.10'},
  'oracle': 'no-checksum'},
 {'id': 'short',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '450000140000000040060000c0000201c63364'},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '450000140000000040060000c0000201c633640200'},
  'oracle': 'sozlesme'},
 {'id': 'upper',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '450000140000000040060000C0000201C6336402'},
  'oracle': 'sozlesme'},
 {'id': 'hex-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '450000140000000040060000c0000201c633640x'},
  'oracle': 'sozlesme'},
 {'id': 'version',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '650000140000000040060000c0000201c6336402'},
  'oracle': 'sozlesme'},
 {'id': 'ihl',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '460000140000000040060000c0000201c6336402'},
  'oracle': 'sozlesme'},
 {'id': 'length-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '450000130000000040060000c0000201c6336402'},
  'oracle': 'sozlesme'},
 {'id': 'type', 'case': 'invalid', 'covers': ['limits'], 'input': {'header_hex': 123}, 'oracle': 'sozlesme'},
 {'id': 'missing-header_hex', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'header_hex': '450000140000000040060000c0000201c6336402', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
