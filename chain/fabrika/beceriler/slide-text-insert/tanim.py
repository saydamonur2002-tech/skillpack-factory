"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'slide-text-insert'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Slide text insert.'

GOVDE = ('# slide-text-insert 0.1.0\n'
 'SP03 atomic function. '
 '{"slide_xml":string,"text":string,"x":integer,"y":integer,"width":integer,"height":integer,"shape_id":integer} '
 'slide XML <=8192 valid p:sld with exactly one p:cSld/p:spTree; reject DTD/entity, x/y0..10000000 '
 'width/height1..10000000, shape_id2..65535 not already used by p:cNvPr id, text<=256 valid XML chars. '
 'Append p:sp with p:nvSpPr (p:cNvPr id=shape_id name="Text ID", p:cNvSpPr txBox="1", p:nvPr), p:spPr with '
 'a:xfrm a:off/a:ext and a:prstGeom prst="rect" a:avLst, p:txBody with a:bodyPr,a:lstStyle,a:p/a:r/a:t. '
 'Register p,a,r prefixes, ET tostring unicode short_empty_elements=True. Return {"slide_xml":string}.\n'
 'All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool '
 'rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only '
 'user-supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['slide_xml', 'x', 'y', 'width', 'height', 'shape_id', 'text'],
 'additionalProperties': False,
 'properties': {'slide_xml': {'type': 'string', 'minLength': 0, 'maxLength': 8192},
                'x': {'type': 'integer', 'minimum': 0, 'maximum': 10000000},
                'y': {'type': 'integer', 'minimum': 0, 'maximum': 10000000},
                'width': {'type': 'integer', 'minimum': 1, 'maximum': 10000000},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 10000000},
                'shape_id': {'type': 'integer', 'minimum': 2, 'maximum': 65535},
                'text': {'type': 'string', 'minLength': 0, 'maxLength': 256}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['slide_xml'],
 'additionalProperties': False,
 'properties': {'slide_xml': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'duplicate-id'

OGRETI = ('Manual XML shape template, canonical ElementTree namespace order and short empties; preserve prior shape '
 'order.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual XML shape template, canonical ElementTree '
 'namespace order and short empties; preserve prior shape order. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual XML shape template, canonical ElementTree '
 'namespace order and short empties; preserve prior shape order. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
 'id=\\"2\\" name=\\"Text 2\\" /><p:cNvSpPr txBox=\\"1\\" /><p:nvPr /></p:nvSpPr><p:spPr><a:xfrm><a:off '
 'x=\\"1\\" y=\\"2\\" /><a:ext cx=\\"3\\" cy=\\"4\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
 '/><a:p><a:r><a:t>Demo</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
 'id=\\"2\\" name=\\"Text 2\\" /><p:cNvSpPr txBox=\\"1\\" /><p:nvPr /></p:nvSpPr><p:spPr><a:xfrm><a:off '
 'x=\\"0\\" y=\\"0\\" /><a:ext cx=\\"1\\" cy=\\"1\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle /><a:p><a:r><a:t '
 '/></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
 'id=\\"65535\\" name=\\"Text 65535\\" /><p:cNvSpPr txBox=\\"1\\" /><p:nvPr '
 '/></p:nvSpPr><p:spPr><a:xfrm><a:off x=\\"10000000\\" y=\\"10000000\\" /><a:ext cx=\\"10000000\\" '
 'cy=\\"10000000\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
 '/><a:p><a:r><a:t>xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## existing\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
 'id=\\"2\\" name=\\"Text 2\\" /><p:cNvSpPr txBox=\\"1\\" /><p:nvPr /></p:nvSpPr><p:spPr><a:xfrm><a:off '
 'x=\\"0\\" y=\\"0\\" /><a:ext cx=\\"1\\" cy=\\"1\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
 '/><a:p><a:r><a:t>old</a:t></a:r></a:p></p:txBody></p:sp><p:sp><p:nvSpPr><p:cNvPr id=\\"3\\" name=\\"Text '
 '3\\" /><p:cNvSpPr txBox=\\"1\\" /><p:nvPr /></p:nvSpPr><p:spPr><a:xfrm><a:off x=\\"3\\" y=\\"4\\" /><a:ext '
 'cx=\\"5\\" cy=\\"6\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
 '/><a:p><a:r><a:t>A&lt;&amp;</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## duplicate-id\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## shape-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## x-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## text-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## text-control\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-root\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## doctype\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-tree\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-slide_xml\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-text\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-x\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-y\n'
 '\n'
 'Zorunlu alan eksik.\n'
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
 '## missing-shape_id\n'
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
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'x': 1,
            'y': 2,
            'width': 3,
            'height': 4,
            'shape_id': 2},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                            'id="2" name="Text 2" /><p:cNvSpPr txBox="1" /><p:nvPr '
                            '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="1" y="2" /><a:ext cx="3" cy="4" '
                            '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                            '/><a:p><a:r><a:t>Demo</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': '',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                            'id="2" name="Text 2" /><p:cNvSpPr txBox="1" /><p:nvPr '
                            '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="1" cy="1" '
                            '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle /><a:p><a:r><a:t '
                            '/></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'x': 10000000,
            'y': 10000000,
            'width': 10000000,
            'height': 10000000,
            'shape_id': 65535},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                            'id="65535" name="Text 65535" /><p:cNvSpPr txBox="1" /><p:nvPr '
                            '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="10000000" y="10000000" /><a:ext '
                            'cx="10000000" cy="10000000" /></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                            '/><a:p><a:r><a:t>xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>'},
  'oracle': 'max'},
 {'id': 'existing',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                         'id="2" name="Text 2" /><p:cNvSpPr txBox="1" /><p:nvPr '
                         '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="1" cy="1" '
                         '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                         '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                         '/><a:p><a:r><a:t>old</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>',
            'text': 'A<&',
            'x': 3,
            'y': 4,
            'width': 5,
            'height': 6,
            'shape_id': 3},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                            'id="2" name="Text 2" /><p:cNvSpPr txBox="1" /><p:nvPr '
                            '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="1" cy="1" '
                            '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                            '/><a:p><a:r><a:t>old</a:t></a:r></a:p></p:txBody></p:sp><p:sp><p:nvSpPr><p:cNvPr '
                            'id="3" name="Text 3" /><p:cNvSpPr txBox="1" /><p:nvPr '
                            '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="3" y="4" /><a:ext cx="5" cy="6" '
                            '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                            '/><a:p><a:r><a:t>A&lt;&amp;</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>'},
  'oracle': 'existing'},
 {'id': 'duplicate-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                         'id="2" name="Text 2" /><p:cNvSpPr txBox="1" /><p:nvPr '
                         '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="1" cy="1" '
                         '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                         '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                         '/><a:p><a:r><a:t>old</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld></p:sld>',
            'text': 'x',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'shape-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'x',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 1},
  'oracle': 'sozlesme'},
 {'id': 'x-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'x',
            'x': -1,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'width-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'x',
            'x': 0,
            'y': 0,
            'width': 0,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'text-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'text-control',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': '\x00',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'bad-root',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<x/>', 'text': 'x', 'x': 0, 'y': 0, 'width': 1, 'height': 1, 'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'doctype',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<!DOCTYPE p:sld><p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'x',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-tree',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld '
                         '/></p:sld>',
            'text': 'x',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-slide_xml',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'Demo', 'x': 1, 'y': 2, 'width': 3, 'height': 4, 'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'x': 1,
            'y': 2,
            'width': 3,
            'height': 4,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-x',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'y': 2,
            'width': 3,
            'height': 4,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-y',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'x': 1,
            'width': 3,
            'height': 4,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-width',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'x': 1,
            'y': 2,
            'height': 4,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-height',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'x': 1,
            'y': 2,
            'width': 3,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-shape_id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'x': 1,
            'y': 2,
            'width': 3,
            'height': 4},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'text': 'Demo',
            'x': 1,
            'y': 2,
            'width': 3,
            'height': 4,
            'shape_id': 2,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
