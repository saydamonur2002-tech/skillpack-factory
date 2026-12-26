"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'animation-gif-write'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Animation gif write.'

GOVDE = ('# animation-gif-write 0.1.0\n'
 'SP03 atomic function. {"width":integer,"height":integer,"frames":[string,...],"delay_cs":integer} '
 'dims1..8, frames1..8 each lowercase hex of exactly width*height bytes (only 00 or 01 palette index), '
 'delay0..65535. Return {"gif_hex":string} GIF89a signature, little-endian width/height, packed 0x80 '
 'background0 aspect0, palette black RGB000000 white FFFFFF. For each frame graphic control extension 21 F9 '
 '04 00 delay LE 00 00, image descriptor 2C left/top0 width/height LE packed0, LZW min code size2, 3-bit '
 'stream clear4,index repeated each pixel then end5 (clear before each pixel), pack '
 'least-significant-bit-first into bytes padded last, one sub-block length then bytes then 00, trailer3B. '
 'Exact lowercase hex. No animation loops or extra metadata.\n'
 'All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool '
 'rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only '
 'user-supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['width', 'height', 'frames', 'delay_cs'],
 'additionalProperties': False,
 'properties': {'width': {'type': 'integer', 'minimum': 1, 'maximum': 8},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 8},
                'frames': {'type': 'array',
                           'items': {'type': 'string', 'pattern': '^(?:00|01){1,64}$'},
                           'minItems': 1,
                           'maxItems': 8,
                           'uniqueItems': False},
                'delay_cs': {'type': 'integer', 'minimum': 0, 'maximum': 65535}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['gif_hex'],
 'additionalProperties': False,
 'properties': {'gif_hex': {'type': 'string', 'pattern': '^(?:[0-9a-f]{2})*$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'one-black'

ORNEK_GECERSIZ = 'width-low'

OGRETI = 'Fixed GIF89a header, one-pixel literal LZW bit stream and independently packed code words.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Fixed GIF89a header, one-pixel literal LZW bit stream '
 'and independently packed code words. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Fixed GIF89a header, one-pixel literal LZW bit stream '
 'and independently packed code words. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## one-black\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"gif_hex":"47494638396101000100800000000000ffffff21f90400000000002c00000000010001000002024401003b"}\n'
 '\n'
 '## one-white\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"gif_hex":"47494638396101000100800000000000ffffff21f90400010000002c00000000010001000002024c01003b"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"gif_hex":"47494638396108000800800000000000ffffff21f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c000000000800080000023104433004433004433004433004433004433004433004433004433004433004433004433004433004433004433004433005003b"}\n'
 '\n'
 '## multi\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"gif_hex":"47494638396102000100800000000000ffffff21f90400000100002c000000000200010000020204530021f90400000100002c00000000020001000002020c51003b"}\n'
 '\n'
 '## width-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## height-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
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
 '## index\n'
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
 '## delay-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## delay-high\n'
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
 '## missing-frames\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-delay_cs\n'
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

VEKTORLER = [{'id': 'one-black',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'width': 1, 'height': 1, 'frames': ['00'], 'delay_cs': 0},
  'expected': {'gif_hex': '47494638396101000100800000000000ffffff21f90400000000002c00000000010001000002024401003b'},
  'oracle': 'one-black'},
 {'id': 'one-white',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'width': 1, 'height': 1, 'frames': ['01'], 'delay_cs': 1},
  'expected': {'gif_hex': '47494638396101000100800000000000ffffff21f90400010000002c00000000010001000002024c01003b'},
  'oracle': 'one-white'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'width': 8,
            'height': 8,
            'frames': ['00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001',
                       '00010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001000100010001'],
            'delay_cs': 65535},
  'expected': {'gif_hex': '47494638396108000800800000000000ffffff21f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c0000000008000800000231044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330044330050021f90400ffff00002c000000000800080000023104433004433004433004433004433004433004433004433004433004433004433004433004433004433004433004433005003b'},
  'oracle': 'max'},
 {'id': 'multi',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'width': 2, 'height': 1, 'frames': ['0001', '0100'], 'delay_cs': 256},
  'expected': {'gif_hex': '47494638396102000100800000000000ffffff21f90400000100002c000000000200010000020204530021f90400000100002c00000000020001000002020c51003b'},
  'oracle': 'multi'},
 {'id': 'width-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 0, 'height': 1, 'frames': ['00'], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'height-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 9, 'frames': ['00'], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': [], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1,
            'height': 1,
            'frames': ['00', '00', '00', '00', '00', '00', '00', '00', '00'],
            'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'index',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': ['02'], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'length',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 2, 'height': 1, 'frames': ['00'], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'delay-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': ['00'], 'delay_cs': -1},
  'oracle': 'sozlesme'},
 {'id': 'delay-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': ['00'], 'delay_cs': 65536},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': ['00'], 'delay_cs': True},
  'oracle': 'sozlesme'},
 {'id': 'missing-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'height': 1, 'frames': ['00'], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-height',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'frames': ['00'], 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-frames',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'delay_cs': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-delay_cs',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': ['00']},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'width': 1, 'height': 1, 'frames': ['00'], 'delay_cs': 0, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
