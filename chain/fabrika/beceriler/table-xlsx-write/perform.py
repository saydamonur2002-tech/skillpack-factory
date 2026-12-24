import base64
import io
import re
import zipfile

_KONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f￾￿]")
_NS = "http://schemas.openxmlformats.org/"
_BAS = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'


def _kacis(metin, nitelik=False):
    if _KONTROL.search(metin):
        raise ValueError("xml disi karakter")
    metin = metin.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return metin.replace('"', "&quot;") if nitelik else metin


def _harf(sira):
    ad = ""
    sira += 1
    while sira:
        sira, kalan = divmod(sira - 1, 26)
        ad = chr(65 + kalan) + ad
    return ad


def _sayi_hucresi(metin):
    ondalik(metin)
    rakamlar = metin.lstrip("-").replace(".", "")
    if len(rakamlar.strip("0")) > 15:
        raise ValueError("15 anlamli basamak siniri")
    return metin


def _satir(no, degerler, sayisal):
    hucreler = []
    for sira, deger in enumerate(degerler):
        ref = f"{_harf(sira)}{no}"
        if sira in sayisal:
            hucreler.append(f'<c r="{ref}"><v>{_sayi_hucresi(deger)}</v></c>')
        else:
            hucreler.append(f'<c r="{ref}" t="inlineStr"><is><t xml:space="preserve">{_kacis(deger)}</t></is></c>')
    return f'<row r="{no}">{"".join(hucreler)}</row>'


def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    sayisal = {sutun_yeri(sutunlar, ad) for ad in request.get("number_columns", [])}
    sayfa = "".join([_satir(1, sutunlar, set())] + [_satir(no, satir, sayisal)
                                                    for no, satir in enumerate(satirlar, 2)])
    parcalar = [
        ("[Content_Types].xml",
         f'{_BAS}<Types xmlns="{_NS}package/2006/content-types">'
         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
         '<Default Extension="xml" ContentType="application/xml"/>'
         '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.'
         'spreadsheetml.sheet.main+xml"/>'
         '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-'
         'officedocument.spreadsheetml.worksheet+xml"/></Types>'),
        ("_rels/.rels",
         f'{_BAS}<Relationships xmlns="{_NS}package/2006/relationships">'
         f'<Relationship Id="rId1" Type="{_NS}officeDocument/2006/relationships/officeDocument" '
         'Target="xl/workbook.xml"/></Relationships>'),
        ("xl/workbook.xml",
         f'{_BAS}<workbook xmlns="{_NS}spreadsheetml/2006/main" xmlns:r="{_NS}officeDocument/2006/relationships">'
         f'<sheets><sheet name="{_kacis(request["sheet_name"], True)}" sheetId="1" r:id="rId1"/></sheets>'
         '</workbook>'),
        ("xl/_rels/workbook.xml.rels",
         f'{_BAS}<Relationships xmlns="{_NS}package/2006/relationships">'
         f'<Relationship Id="rId1" Type="{_NS}officeDocument/2006/relationships/worksheet" '
         'Target="worksheets/sheet1.xml"/></Relationships>'),
        ("xl/worksheets/sheet1.xml",
         f'{_BAS}<worksheet xmlns="{_NS}spreadsheetml/2006/main"><sheetData>{sayfa}</sheetData></worksheet>'),
    ]
    hedef = io.BytesIO()
    with zipfile.ZipFile(hedef, "w", zipfile.ZIP_STORED) as arsiv:
        for ad, metin in parcalar:
            bilgi = zipfile.ZipInfo(ad, date_time=(1980, 1, 1, 0, 0, 0))
            bilgi.create_system = 3
            if request.get("compression") == "deflate":   # 0.3.0: istenirse üyeler sıkıştırılır (zlib, düzey 9)
                bilgi.compress_type = zipfile.ZIP_DEFLATED
            bilgi.external_attr = 0o100644 << 16
            arsiv.writestr(bilgi, metin.encode("utf-8"), compresslevel=9)
    metin = base64.b64encode(hedef.getvalue()).decode("ascii")
    if len(metin) > 65500:
        # Bir sonraki paketin isteği 65.536 baytı geçemez; daha büyük çalışma kitabı sessizce verilmez, reddedilir.
        raise ValueError("cikti siniri")
    return {"xlsx_base64": metin}
