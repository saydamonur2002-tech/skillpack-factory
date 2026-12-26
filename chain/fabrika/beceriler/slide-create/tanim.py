"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'slide-create'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Slide create.'

GOVDE = ('# slide-create 0.1.0\n'
 'SP03 atomic function. {"name":string} name <=128 valid XML text no forbidden controls. Return '
 '{"slide_xml":string} minimal OOXML slide part exact \'<p:sld '
 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:cSld '
 'name="ESCAPED"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" '
 'name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" '
 'cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" '
 'cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>\' '
 'name html.escape quote=True. Part only, not full PPTX.\n'
 'All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool '
 'rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only '
 'user-supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['name'],
 'additionalProperties': False,
 'properties': {'name': {'type': 'string', 'minLength': 0, 'maxLength': 128}}}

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

ORNEK_GECERSIZ = 'long'

OGRETI = 'Exact literal slide part template, manually escaped name in attribute.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact literal slide part template, manually escaped name '
 'in attribute. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact literal slide part template, manually escaped name '
 'in attribute. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\"><p:cSld '
 'name=\\"SYN\\"><p:spTree><p:nvGrpSpPr><p:cNvPr id=\\"1\\" '
 'name=\\"\\"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x=\\"0\\" y=\\"0\\"/><a:ext '
 'cx=\\"0\\" cy=\\"0\\"/><a:chOff x=\\"0\\" y=\\"0\\"/><a:chExt cx=\\"0\\" '
 'cy=\\"0\\"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\"><p:cSld '
 'name=\\"\\"><p:spTree><p:nvGrpSpPr><p:cNvPr id=\\"1\\" '
 'name=\\"\\"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x=\\"0\\" y=\\"0\\"/><a:ext '
 'cx=\\"0\\" cy=\\"0\\"/><a:chOff x=\\"0\\" y=\\"0\\"/><a:chExt cx=\\"0\\" '
 'cy=\\"0\\"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\"><p:cSld '
 'name=\\"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\\"><p:spTree><p:nvGrpSpPr><p:cNvPr '
 'id=\\"1\\" name=\\"\\"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x=\\"0\\" '
 'y=\\"0\\"/><a:ext cx=\\"0\\" cy=\\"0\\"/><a:chOff x=\\"0\\" y=\\"0\\"/><a:chExt cx=\\"0\\" '
 'cy=\\"0\\"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>"}\n'
 '\n'
 '## escape\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"slide_xml":"<p:sld xmlns:p=\\"http://schemas.openxmlformats.org/presentationml/2006/main\\" '
 'xmlns:a=\\"http://schemas.openxmlformats.org/drawingml/2006/main\\"><p:cSld name=\\"A&amp;B &lt;C&gt; '
 '&quot;&#x27;\\"><p:spTree><p:nvGrpSpPr><p:cNvPr id=\\"1\\" '
 'name=\\"\\"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x=\\"0\\" y=\\"0\\"/><a:ext '
 'cx=\\"0\\" cy=\\"0\\"/><a:chOff x=\\"0\\" y=\\"0\\"/><a:chExt cx=\\"0\\" '
 'cy=\\"0\\"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>"}\n'
 '\n'
 '## long\n'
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
 '## control\n'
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
 '## missing-name\n'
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
  'input': {'name': 'SYN'},
  'expected': {'slide_xml': '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:cSld '
                            'name="SYN"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" '
                            'name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" '
                            'y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" '
                            'cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': ''},
  'expected': {'slide_xml': '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:cSld '
                            'name=""><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" '
                            'name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" '
                            'y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" '
                            'cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'expected': {'slide_xml': '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:cSld '
                            'name="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"><p:spTree><p:nvGrpSpPr><p:cNvPr '
                            'id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off '
                            'x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" '
                            'cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'},
  'oracle': 'max'},
 {'id': 'escape',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'name': 'A&B <C> "\''},
  'expected': {'slide_xml': '<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
                            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:cSld '
                            'name="A&amp;B &lt;C&gt; &quot;&#x27;"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" '
                            'name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" '
                            'y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" '
                            'cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'},
  'oracle': 'escape'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'nul', 'case': 'invalid', 'covers': ['limits'], 'input': {'name': 'x\x00'}, 'oracle': 'sozlesme'},
 {'id': 'control', 'case': 'invalid', 'covers': ['limits'], 'input': {'name': '\x01'}, 'oracle': 'sozlesme'},
 {'id': 'type', 'case': 'invalid', 'covers': ['limits'], 'input': {'name': 1}, 'oracle': 'sozlesme'},
 {'id': 'missing-name', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'name': 'SYN', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
