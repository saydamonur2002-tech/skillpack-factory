"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'device-descriptor-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Parse ordered descriptor fields.'

GOVDE = ('# device-descriptor-parse 0.1.0\n'
 'SP03 atomic function. {"descriptor":string} <=2048, exact format "id=<id>;type=<type>;version=<version>" '
 'where id/type ASCII [A-Za-z0-9_-]{1,64}, version [0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}, no spaces. Return '
 '{"id":string,"type":string,"version":string}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['descriptor'],
 'additionalProperties': False,
 'properties': {'descriptor': {'type': 'string', 'minLength': 0, 'maxLength': 2048}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['id', 'type', 'version'],
 'additionalProperties': False,
 'properties': {'id': {'type': 'string', 'pattern': '^[A-Za-z0-9_-]{1,64}$'},
                'type': {'type': 'string', 'pattern': '^[A-Za-z0-9_-]{1,64}$'},
                'version': {'type': 'string', 'pattern': '^[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Fixed order; retain lexical version fields and leading zeroes.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Fixed order; retain lexical version fields and leading '
 'zeroes. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Fixed order; retain lexical version fields and leading '
 'zeroes. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"id":"SYN_1","type":"unit","version":"1.2.3"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"id":"x","type":"y","version":"0.0.0"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"id":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx","type":"yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy","version":"999.999.999"}\n'
 '\n'
 '## leading-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"id":"A-1","type":"_","version":"001.01.0"}\n'
 '\n'
 '## empty\n'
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
 '## field-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## space\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## order\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## version-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## version-missing\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## suffix\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## non-ascii\n'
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
  'input': {'descriptor': 'id=SYN_1;type=unit;version=1.2.3'},
  'expected': {'id': 'SYN_1', 'type': 'unit', 'version': '1.2.3'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'descriptor': 'id=x;type=y;version=0.0.0'},
  'expected': {'id': 'x', 'type': 'y', 'version': '0.0.0'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'descriptor': 'id=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx;type=yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy;version=999.999.999'},
  'expected': {'id': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
               'type': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy',
               'version': '999.999.999'},
  'oracle': 'max'},
 {'id': 'leading-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'descriptor': 'id=A-1;type=_;version=001.01.0'},
  'expected': {'id': 'A-1', 'type': '_', 'version': '001.01.0'},
  'oracle': 'leading-zero'},
 {'id': 'empty', 'case': 'invalid', 'covers': ['limits'], 'input': {'descriptor': ''}, 'oracle': 'sozlesme'},
 {'id': 'too-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'field-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx;type=y;version=0.0.0'},
  'oracle': 'sozlesme'},
 {'id': 'space',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=x ;type=y;version=0.0.0'},
  'oracle': 'sozlesme'},
 {'id': 'order',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'type=y;id=x;version=0.0.0'},
  'oracle': 'sozlesme'},
 {'id': 'version-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=x;type=y;version=1000.0.0'},
  'oracle': 'sozlesme'},
 {'id': 'version-missing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=x;type=y;version=0.0'},
  'oracle': 'sozlesme'},
 {'id': 'suffix',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=x;type=y;version=0.0.0\n'},
  'oracle': 'sozlesme'},
 {'id': 'non-ascii',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=ä;type=y;version=0.0.0'},
  'oracle': 'sozlesme'},
 {'id': 'missing-descriptor', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'descriptor': 'id=SYN_1;type=unit;version=1.2.3', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
