"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'slide-image-insert'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Slide image insert.'

GOVDE = ('# slide-image-insert 0.1.0\n'
 'SP03 atomic function. '
 '{"slide_xml":string,"relationship_id":string,"x":integer,"y":integer,"width":integer,"height":integer,"shape_id":integer} '
 'same XML validation and bounds as slide-text-insert, relationship_id ASCII rId[1-9][0-9]{0,5}; append '
 'p:pic with p:nvPicPr p:cNvPr id=name "Image ID", p:cNvPicPr,p:nvPr; p:blipFill a:blip '
 'r:embed=relationship_id,a:stretch/a:fillRect; p:spPr a:xfrm off/ext,a:prstGeom prst rect/a:avLst. Register '
 'p=http://schemas.openxmlformats.org/presentationml/2006/main,a=http://schemas.openxmlformats.org/drawingml/2006/main,r=http://schemas.openxmlformats.org/officeDocument/2006/relationships, '
 'ET tostring unicode short_empty_elements=True. Return {"slide_xml":string}. Relationship/media supplied '
 'separately.\n'
 'All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool '
 'rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only '
 'user-supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['slide_xml', 'x', 'y', 'width', 'height', 'shape_id', 'relationship_id'],
 'additionalProperties': False,
 'properties': {'slide_xml': {'type': 'string', 'minLength': 0, 'maxLength': 8192},
                'x': {'type': 'integer', 'minimum': 0, 'maximum': 10000000},
                'y': {'type': 'integer', 'minimum': 0, 'maximum': 10000000},
                'width': {'type': 'integer', 'minimum': 1, 'maximum': 10000000},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 10000000},
                'shape_id': {'type': 'integer', 'minimum': 2, 'maximum': 65535},
                'relationship_id': {'type': 'string', 'pattern': '^rId[1-9][0-9]{0,5}$'}}}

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

OGRETI = 'Manual picture element XML with r namespace and exact relationship identifier; no image assets synthesized.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual picture element XML with r namespace and exact '
 'relationship identifier; no image assets synthesized. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual picture element XML with r namespace and exact '
 'relationship identifier; no image assets synthesized. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:r=\\"http://schemas.openxmlformats.org/officeDocument/2006/relationships\\"><p:cSld><p:spTree><p:pic><p:nvPicPr><p:cNvPr '
 'id=\\"2\\" name=\\"Image 2\\" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip r:embed=\\"rId2\\" '
 '/><a:stretch><a:fillRect /></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x=\\"1\\" y=\\"2\\" /><a:ext '
 'cx=\\"3\\" cy=\\"4\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:r=\\"http://schemas.openxmlformats.org/officeDocument/2006/relationships\\"><p:cSld><p:spTree><p:pic><p:nvPicPr><p:cNvPr '
 'id=\\"2\\" name=\\"Image 2\\" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip r:embed=\\"rId1\\" '
 '/><a:stretch><a:fillRect /></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x=\\"0\\" y=\\"0\\" /><a:ext '
 'cx=\\"1\\" cy=\\"1\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:r=\\"http://schemas.openxmlformats.org/officeDocument/2006/relationships\\"><p:cSld><p:spTree><p:pic><p:nvPicPr><p:cNvPr '
 'id=\\"65535\\" name=\\"Image 65535\\" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip '
 'r:embed=\\"rId999999\\" /><a:stretch><a:fillRect /></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off '
 'x=\\"10000000\\" y=\\"10000000\\" /><a:ext cx=\\"10000000\\" cy=\\"10000000\\" /></a:xfrm><a:prstGeom '
 'prst=\\"rect\\"><a:avLst /></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## existing\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\" '
 'xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:r=\\"http://schemas.openxmlformats.org/officeDocument/2006/relationships\\"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
 'id=\\"2\\" name=\\"Text 2\\" /><p:cNvSpPr txBox=\\"1\\" /><p:nvPr /></p:nvSpPr><p:spPr><a:xfrm><a:off '
 'x=\\"0\\" y=\\"0\\" /><a:ext cx=\\"1\\" cy=\\"1\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
 '/><a:p><a:r><a:t>old</a:t></a:r></a:p></p:txBody></p:sp><p:pic><p:nvPicPr><p:cNvPr id=\\"3\\" '
 'name=\\"Image 3\\" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip r:embed=\\"rId1\\" '
 '/><a:stretch><a:fillRect /></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x=\\"3\\" y=\\"4\\" /><a:ext '
 'cx=\\"5\\" cy=\\"6\\" /></a:xfrm><a:prstGeom prst=\\"rect\\"><a:avLst '
 '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>"}\n'
 '\n'
 '## duplicate-id\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rid-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rid-leadingzero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## rid-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## shape-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## width-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## y-out\n'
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
 '## missing-slide_xml\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-relationship_id\n'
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
            'relationship_id': 'rId2',
            'x': 1,
            'y': 2,
            'width': 3,
            'height': 4,
            'shape_id': 2},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:cSld><p:spTree><p:pic><p:nvPicPr><p:cNvPr '
                            'id="2" name="Image 2" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip '
                            'r:embed="rId2" /><a:stretch><a:fillRect '
                            '/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="1" y="2" /><a:ext cx="3" '
                            'cy="4" /></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>'},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId1',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:cSld><p:spTree><p:pic><p:nvPicPr><p:cNvPr '
                            'id="2" name="Image 2" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip '
                            'r:embed="rId1" /><a:stretch><a:fillRect '
                            '/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="1" '
                            'cy="1" /></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId999999',
            'x': 10000000,
            'y': 10000000,
            'width': 10000000,
            'height': 10000000,
            'shape_id': 65535},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:cSld><p:spTree><p:pic><p:nvPicPr><p:cNvPr '
                            'id="65535" name="Image 65535" /><p:cNvPicPr /><p:nvPr '
                            '/></p:nvPicPr><p:blipFill><a:blip r:embed="rId999999" /><a:stretch><a:fillRect '
                            '/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="10000000" y="10000000" '
                            '/><a:ext cx="10000000" cy="10000000" /></a:xfrm><a:prstGeom '
                            'prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>'},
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
            'relationship_id': 'rId1',
            'x': 3,
            'y': 4,
            'width': 5,
            'height': 6,
            'shape_id': 3},
  'expected': {'slide_xml': '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:cSld><p:spTree><p:sp><p:nvSpPr><p:cNvPr '
                            'id="2" name="Text 2" /><p:cNvSpPr txBox="1" /><p:nvPr '
                            '/></p:nvSpPr><p:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="1" cy="1" '
                            '/></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr><p:txBody><a:bodyPr /><a:lstStyle '
                            '/><a:p><a:r><a:t>old</a:t></a:r></a:p></p:txBody></p:sp><p:pic><p:nvPicPr><p:cNvPr '
                            'id="3" name="Image 3" /><p:cNvPicPr /><p:nvPr /></p:nvPicPr><p:blipFill><a:blip '
                            'r:embed="rId1" /><a:stretch><a:fillRect '
                            '/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="3" y="4" /><a:ext cx="5" '
                            'cy="6" /></a:xfrm><a:prstGeom prst="rect"><a:avLst '
                            '/></a:prstGeom></p:spPr></p:pic></p:spTree></p:cSld></p:sld>'},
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
            'relationship_id': 'rId1',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'rid-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId0',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'rid-leadingzero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId01',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'rid-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId1000000',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'shape-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId1',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 65536},
  'oracle': 'sozlesme'},
 {'id': 'width-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId1',
            'x': 0,
            'y': 0,
            'width': 0,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'y-out',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId1',
            'x': 0,
            'y': 10000001,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'bad-root',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<x/>',
            'relationship_id': 'rId1',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'doctype',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'slide_xml': '<!DOCTYPE p:sld><p:sld '
                         'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree '
                         '/></p:cSld></p:sld>',
            'relationship_id': 'rId1',
            'x': 0,
            'y': 0,
            'width': 1,
            'height': 1,
            'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-slide_xml',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'relationship_id': 'rId2', 'x': 1, 'y': 2, 'width': 3, 'height': 4, 'shape_id': 2},
  'oracle': 'sozlesme'},
 {'id': 'missing-relationship_id',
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
            'relationship_id': 'rId2',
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
            'relationship_id': 'rId2',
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
            'relationship_id': 'rId2',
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
            'relationship_id': 'rId2',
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
            'relationship_id': 'rId2',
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
            'relationship_id': 'rId2',
            'x': 1,
            'y': 2,
            'width': 3,
            'height': 4,
            'shape_id': 2,
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
