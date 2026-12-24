import base64
import io
import re
import sys
import zipfile
from pathlib import Path

# Paketin içinde taşınan kitaplık (vendor/): openpyxl 3.1.5 ve et_xmlfile 2.0.0, değiştirilmemiş. Ortama kurulmaz.
if "__file__" in globals():
    _VENDOR = Path(__file__).resolve().parent.parent / "vendor"
    if _VENDOR.is_dir() and str(_VENDOR) not in sys.path:
        sys.path.insert(0, str(_VENDOR))

XLSX_SINIR = 65500          # Base64 karakter; bir sonraki paketin isteği 65.536 baytı geçemez
XLSX_HUCRE_SINIRI = 65536   # bir çağrıda dokunulan en çok hücre
_SABIT_AN = "1980-01-01T00:00:00Z"
# openpyxl'in yeniden yazarken taşımadığı ve bilinerek bırakılan parçalar (SKILL.md'de yazılıdır):
_BIRAKILAN = re.compile(r"^(xl/calcChain\.xml|xl/printerSettings/.*|xl/worksheets/_rels/.*|xl/_rels/.*|_rels/.*|"
                        r"\[Content_Types\]\.xml|docProps/.*)$")


def xlsx_ac(metin):
    """Base64 XLSX -> (çalışma kitabı, ham baytlar). Açılamayan girdi ValueError."""
    import openpyxl
    try:
        ham = base64.b64decode(metin, validate=True)
        kitap = openpyxl.load_workbook(io.BytesIO(ham))
    except Exception as hata:  # noqa: BLE001  (bozuk Base64, ZIP ya da XLSX: hepsi geçersiz girdi)
        raise ValueError("xlsx acilamadi") from hata
    return kitap, ham


def xlsx_sayfa(kitap, ad):
    if ad not in kitap.sheetnames:
        raise ValueError("sayfa yok")
    sayfa = kitap[ad]
    if sayfa.__class__.__name__ != "Worksheet":
        raise ValueError("calisma sayfasi degil")
    return sayfa


def xlsx_aralik(aralik):
    """A1 ya da A1:B2 -> (ilk sütun, ilk satır, son sütun, son satır); hücre sınırını aşan aralık ValueError."""
    from openpyxl.utils.cell import range_boundaries
    c1, r1, c2, r2 = range_boundaries(aralik)
    if c1 > c2 or r1 > r2 or c2 > 16384 or r2 > 1048576:
        raise ValueError("aralik gecersiz")
    if (c2 - c1 + 1) * (r2 - r1 + 1) > XLSX_HUCRE_SINIRI:
        raise ValueError("hucre siniri")
    return c1, r1, c2, r2


def xlsx_kaydet(kitap, ham):
    """Çalışma kitabı -> Base64. Belirlenimli: değişiklik anı ve ZIP tarihleri sabit, üyeler Deflate düzey 9.
    Girdide olup çıktıda olmayan parça varsa (openpyxl taşımadıysa) dosya sessizce verilmez: ValueError.
    65.500 karakteri aşan çıktı ValueError."""
    ara = io.BytesIO()
    kitap.save(ara)
    eski = zipfile.ZipFile(io.BytesIO(ham))
    yeni = zipfile.ZipFile(io.BytesIO(ara.getvalue()))
    kayip = sorted(ad for ad in set(eski.namelist()) - set(yeni.namelist()) if not _BIRAKILAN.match(ad))
    if kayip:
        raise ValueError("tasinamayan parca: " + ", ".join(kayip))
    cekirdek_vardi = "docProps/core.xml" in eski.namelist()
    hedef = io.BytesIO()
    with zipfile.ZipFile(hedef, "w") as arsiv:
        for bilgi in yeni.infolist():
            veri = yeni.read(bilgi.filename)
            if bilgi.filename == "docProps/core.xml":
                veri = re.sub(rb"(<dcterms:modified[^>]*>)[^<]*(</dcterms:modified>)", rb"\g<1>" + _SABIT_AN.encode() + rb"\g<2>", veri)
                if not cekirdek_vardi:
                    veri = re.sub(rb"(<dcterms:created[^>]*>)[^<]*(</dcterms:created>)", rb"\g<1>" + _SABIT_AN.encode() + rb"\g<2>", veri)
            uye = zipfile.ZipInfo(bilgi.filename, date_time=(1980, 1, 1, 0, 0, 0))
            uye.compress_type = zipfile.ZIP_DEFLATED
            uye.create_system = 3
            uye.external_attr = 0o100644 << 16
            arsiv.writestr(uye, veri, compresslevel=9)
    metin = base64.b64encode(hedef.getvalue()).decode("ascii")
    if len(metin) > XLSX_SINIR:
        raise ValueError("cikti siniri")
    return metin
