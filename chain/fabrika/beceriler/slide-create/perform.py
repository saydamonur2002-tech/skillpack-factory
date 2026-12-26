import html


def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _xml_text(value, maximum):
    text = _string(value, maximum)
    if not all(code in (9, 10, 13) or 32 <= code <= 0xD7FF
               or 0xE000 <= code <= 0xFFFD or 0x10000 <= code <= 0x10FFFF
               for code in map(ord, text)):
        raise ValueError("invalid XML characters")
    return text


def perform(request):
    _fields(request, ("name",))
    name = html.escape(_xml_text(request["name"], 128), quote=True)
    xml = ('<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
           'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
           f'<p:cSld name="{name}"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/>'
           '<p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/>'
           '<a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>'
           '</a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr>'
           '<a:masterClrMapping/></p:clrMapOvr></p:sld>')
    return {"slide_xml": xml}
