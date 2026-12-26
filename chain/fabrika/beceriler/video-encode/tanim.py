"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'video-encode'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Video encode.'

GOVDE = ('# video-encode 0.1.0\n'
 'SP03 atomic function. {"width":integer,"height":integer,"fps":integer,"frames":[string,...]} dims1..8 '
 'fps1..60 frames1..20 exact RGB lower hex. Return {"y4m_hex":string} valid YUV4MPEG2 raw 4:4:4 stream: '
 'ASCII header "YUV4MPEG2 Ww Hh Ffps:1 Ip A1:1 C444\\n"; each frame ASCII "FRAME\\n" followed by Y plane, U '
 'plane, V plane. Full-range integer transform Y=(77R+150G+29B+128)//256, '
 'U=clamp(128+(-43R-85G+128B+128)//256), V=clamp(128+(128R-107G-21B+128)//256), clamp 0..255. Planes '
 'row-major. Lower hex.\n'
 'All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool '
 'rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only '
 'user-supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['width', 'height', 'fps', 'frames'],
 'additionalProperties': False,
 'properties': {'width': {'type': 'integer', 'minimum': 1, 'maximum': 8},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 8},
                'fps': {'type': 'integer', 'minimum': 1, 'maximum': 60},
                'frames': {'type': 'array',
                           'items': {'type': 'string', 'pattern': '^(?:[0-9a-f]{6}){1,64}$'},
                           'minItems': 1,
                           'maxItems': 20,
                           'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['y4m_hex'],
 'additionalProperties': False,
 'properties': {'y4m_hex': {'type': 'string', 'pattern': '^(?:[0-9a-f]{2})*$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'primaries'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Manually evaluate primary colors and gray planes; separate Y, U, V order.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manually evaluate primary colors and gray planes; '
 'separate Y, U, V order. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manually evaluate primary colors and gray planes; '
 'separate Y, U, V order. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## primaries\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"y4m_hex":"595556344d50454732205733204831204633303a312049702041313a3120433434340a4652414d450a4d951d552bffff156b"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"y4m_hex":"595556344d504547322057312048312046313a312049702041313a3120433434340a4652414d450a008080"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"y4m_hex":"595556344d50454732205738204838204636303a312049702041313a3120433434340a4652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff8080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080"}\n'
 '\n'
 '## rows\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"y4m_hex":"595556344d504547322057312048322046313a312049702041313a3120433434340a4652414d450a00ff808080804652414d450aff0080808080"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length\n'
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
 '## fps\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-width\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-height\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-fps\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-frames\n'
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

VEKTORLER = [{'id': 'primaries',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'width': 3, 'height': 1, 'fps': 30, 'frames': ['ff000000ff000000ff']},
  'expected': {'y4m_hex': '595556344d50454732205733204831204633303a312049702041313a3120433434340a4652414d450a4d951d552bffff156b'},
  'oracle': 'primaries'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'fps': 1, 'frames': ['000000']},
  'expected': {'y4m_hex': '595556344d504547322057312048312046313a312049702041313a3120433434340a4652414d450a008080'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 8,
            'height': 8,
            'fps': 60,
            'frames': ['ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff',
                       'ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff']},
  'expected': {'y4m_hex': '595556344d50454732205738204838204636303a312049702041313a3120433434340a4652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff80808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080804652414d450affffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff8080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080808080'},
  'oracle': 'max'},
 {'id': 'rows',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'width': 1, 'height': 2, 'fps': 1, 'frames': ['000000ffffff', 'ffffff000000']},
  'expected': {'y4m_hex': '595556344d504547322057312048322046313a312049702041313a3120433434340a4652414d450a00ff808080804652414d450aff0080808080'},
  'oracle': 'rows'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'fps': 1, 'frames': []},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1,
            'height': 1,
            'fps': 1,
            'frames': ['000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000',
                       '000000']},
  'oracle': 'sozlesme'},
 {'id': 'length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2, 'height': 1, 'fps': 1, 'frames': ['000000']},
  'oracle': 'sozlesme'},
 {'id': 'upper',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'fps': 1, 'frames': ['FFFFFF']},
  'oracle': 'sozlesme'},
 {'id': 'fps',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'fps': 61, 'frames': ['000000']},
  'oracle': 'sozlesme'},
 {'id': 'width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 0, 'height': 1, 'fps': 1, 'frames': ['000000']},
  'oracle': 'sozlesme'},
 {'id': 'missing-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'height': 1, 'fps': 30, 'frames': ['ff000000ff000000ff']},
  'oracle': 'sozlesme'},
 {'id': 'missing-height',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 3, 'fps': 30, 'frames': ['ff000000ff000000ff']},
  'oracle': 'sozlesme'},
 {'id': 'missing-fps',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 3, 'height': 1, 'frames': ['ff000000ff000000ff']},
  'oracle': 'sozlesme'},
 {'id': 'missing-frames',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 3, 'height': 1, 'fps': 30},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 3, 'height': 1, 'fps': 30, 'frames': ['ff000000ff000000ff'], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
