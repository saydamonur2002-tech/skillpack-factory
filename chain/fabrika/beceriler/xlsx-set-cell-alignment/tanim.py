import sys
from pathlib import Path

_KOK = Path(__file__).resolve().parent.parent.parent / "kaynaklar" / "openpyxl-3.1.5"
if str(_KOK) not in sys.path:
    sys.path.insert(0, str(_KOK))

AD = "xlsx-set-cell-alignment"
SURUM = "0.1.0"
GOMULU = ["xlsx_ortak.py"]
TASINAN = [
    {"ad": "openpyxl", "surum": "3.1.5", "dagitim": "openpyxl-3.1.5-py2.py3-none-any.whl",
     "sha256": "5282c12b107bffeef825f4617dc029afaf41d0ea60823bbb665ef3079dc79de2", "spdx": "MIT", "etkin_spdx": ["MIT"],
     "hak_sahibi": "openpyxl katkıcıları", "lisans_dosyalari": ["openpyxl-3.1.5-LICENCE.rst"],
     "kok": "kaynaklar/openpyxl-3.1.5", "dizin": "openpyxl"},
    {"ad": "et_xmlfile", "surum": "2.0.0", "dagitim": "et_xmlfile-2.0.0-py3-none-any.whl",
     "sha256": "7a91720bc756843502c3b7504c77b8fe44217c85c537d85037f0f536151b2caa", "spdx": "MIT AND PSF-2.0",
     "etkin_spdx": ["MIT", "PSF-2.0"], "hak_sahibi": "openpyxl katkıcıları; Python Software Foundation",
     "lisans_dosyalari": ["et_xmlfile-2.0.0-LICENCE.rst", "et_xmlfile-2.0.0-LICENCE.python"],
     "kok": "kaynaklar/openpyxl-3.1.5", "dizin": "et_xmlfile"},
]
DOGRULUK = "kismi"
ACIKLAMA = ("Set horizontal alignment, vertical alignment and text wrapping for a cell range on one XLSX worksheet "
            "and return the new workbook as Base64. Unset options keep their current value.")
GOVDE = (
    "Adı verilen sayfanın `range` aralığındaki hücrelerin hizasını ayarlar: `horizontal` (`general`, `left`, `center`, "
    "`right`, `justify`), `vertical` (`top`, `center`, `bottom`) ve `wrap_text` (metni kaydır). Üçünden en az biri "
    "verilmelidir; verilmeyen özellik hücrede olduğu gibi kalır. Değerler, öteki hücreler ve öteki sayfalar değişmez. "
    "Birleşik hücrelerde biçim çapa hücresine yazılır.\n\n"
    "Sınırlar: `xlsx_base64` girdisi ve çıktısı en çok 65.500 karakterdir (bir sonraki paketin isteği 65.536 baytı "
    "geçemez); aralık en çok 65.536 hücredir. Sınırı aşan çıktı kesilmez, girdi `INVALID_INPUT` ile reddedilir.\n\n"
    "Dosya openpyxl 3.1.5 ile okunur ve baştan yazılır (kitaplık paketin içinde, `vendor/` altında taşınır; ortama "
    "kurulmaz). openpyxl'in taşımadığı bir parça girdide varsa (grafik, çizim, görüntü gibi) dosya sessizce eksik "
    "verilmez: girdi `INVALID_INPUT` ile reddedilir. Bilerek bırakılan parçalar: hesap zinciri (`xl/calcChain.xml`, "
    "Excel açılışta yeniden kurar) ve yazıcı ayar dosyaları (`xl/printerSettings/`).\n\n"
    "Belirlenimlilik: değişiklik anı ve ZIP tarihleri sabit yazılır (1980-01-01), üyeler Deflate düzey 9 ile "
    "sıkıştırılır. Aynı girdi aynı zlib sürümünde bayt bayt aynı dosyayı verir; baytlar zlib sürümüne bağlıdır.")
ARALIK = "^[A-Z]{1,3}[1-9][0-9]{0,6}(:[A-Z]{1,3}[1-9][0-9]{0,6})?$"
XLSX = {"type": "string", "minLength": 4, "maxLength": 65500}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["xlsx_base64", "sheet", "range"],
    "description": "Çalışma kitabı, sayfa adı, aralık ve ayarlanacak hiza özellikleri (en az biri).",
    "anyOf": [{"required": ["horizontal"]}, {"required": ["vertical"]}, {"required": ["wrap_text"]}],
    "properties": {
        "xlsx_base64": XLSX,
        "sheet": {"type": "string", "minLength": 1, "maxLength": 31},
        "range": {"type": "string", "pattern": ARALIK},
        "horizontal": {"enum": ["general", "left", "center", "right", "justify"]},
        "vertical": {"enum": ["top", "center", "bottom"]},
        "wrap_text": {"type": "boolean"},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["xlsx_base64"],
                "properties": {"xlsx_base64": XLSX}}
BOLUMLER = ["horizontal", "vertical-wrap"]
SINIRLAR = ["cell-limit", "single-cell"]
UCLAR = ["existing-alignment"]
KAPSAM = {
    "horizontal": "Bir aralığın yatay hizası ayarlanır.",
    "vertical-wrap": "Dikey hiza ve metin kaydırma birlikte ayarlanır.",
    "single-cell": "Tek hücrelik aralık geçerlidir.",
    "cell-limit": "65.536 hücreyi aşan aralık INVALID_INPUT.",
    "existing-alignment": "Hücrede önceden bulunan yatay hiza ve girinti, yalnız dikey hiza verildiğinde korunur.",
}
ORNEK_GECERLI = "horizontal-center"
ORNEK_GECERSIZ = "missing-sheet"
OGRETI = ("Yalnız istenen hiza özelliği yazılır, ötekiler hücrede olduğu gibi kalır. Dosyada openpyxl'in taşımadığı bir "
          "parça varsa paket eksik dosya vermek yerine reddeder.")
KAYNAK = (
    "İşlev openpyxl 3.1.5 (MIT) üzerine kuruludur: `openpyxl.load_workbook`, `openpyxl.styles.Alignment`, "
    "`Workbook.save`. Kitaplık PyPI dağıtımından (wheel, SHA-256 künyede) değiştirilmeden alındı ve paketin içinde "
    "taşınır. Paketin kendi kodu: aralıktaki hücrelere hizayı yazmak, taşınamayan parçayı reddetmek ve dosyayı "
    "belirlenimli yeniden paketlemek.\n\n"
    "Kaynak kıyası: başarı vektörlerinin beklenen baytları paket koşusundan önce `references/upstream-oracle.py` ile, "
    "openpyxl doğrudan çağrılarak alındı. Betik paketin kodundan ayrı yazıldı ama aynı kitaplığı ve aynı yeniden "
    "paketleme adımlarını kullanır; bu yüzden bağımsızlık kısmidir (`truth_level: kismi`).")

ORACLE_BETIK = r'''"""Kaynak kıyası: beklenen çıktılar openpyxl doğrudan çağrılarak kurulur (paketin tool/main.py'si çağrılmaz).
Çalıştırma: openpyxl 3.1.5 ve et_xmlfile 2.0.0 içe aktarılabilir bir ortamda içe aktarılır; girdi(ad) ve beklenen(ad)."""
import base64
import io
import re
import zipfile

import openpyxl
from openpyxl.styles import Alignment

AN = b"1980-01-01T00:00:00Z"


def paketle(kitap, cekirdek_vardi):
    ara = io.BytesIO()
    kitap.save(ara)
    kaynak = zipfile.ZipFile(io.BytesIO(ara.getvalue()))
    hedef = io.BytesIO()
    with zipfile.ZipFile(hedef, "w") as z:
        for b in kaynak.infolist():
            veri = kaynak.read(b.filename)
            if b.filename == "docProps/core.xml":
                veri = re.sub(rb"(<dcterms:modified[^>]*>)[^<]*(</dcterms:modified>)", rb"\g<1>" + AN + rb"\g<2>", veri)
                if not cekirdek_vardi:
                    veri = re.sub(rb"(<dcterms:created[^>]*>)[^<]*(</dcterms:created>)", rb"\g<1>" + AN + rb"\g<2>", veri)
            u = zipfile.ZipInfo(b.filename, date_time=(1980, 1, 1, 0, 0, 0))
            u.compress_type = zipfile.ZIP_DEFLATED
            u.create_system = 3
            u.external_attr = 0o100644 << 16
            z.writestr(u, veri, compresslevel=9)
    return base64.b64encode(hedef.getvalue()).decode("ascii")


def girdi(ad):
    kitap = openpyxl.Workbook()
    s = kitap.active
    s.title = "Veri"
    for satir in (["ad", "tutar"], ["Ali", 12.5], ["Veli", 7]):
        s.append(satir)
    if ad == "hizali":   # A2 önceden sağa hizalı ve 2 girintili
        s["A2"].alignment = Alignment(horizontal="right", indent=2)
    return paketle(kitap, False)


ISLER = {
    "horizontal-center": ("duz", "A1:B1", {"horizontal": "center"}),
    "vertical-wrap": ("duz", "A2:B3", {"vertical": "top", "wrap_text": True}),
    "single-cell": ("duz", "B2", {"horizontal": "right"}),
    "existing-alignment": ("hizali", "A2", {"vertical": "bottom"}),
}


def beklenen(kimlik):
    kaynak, aralik, ayar = ISLER[kimlik]
    kitap = openpyxl.load_workbook(io.BytesIO(base64.b64decode(girdi(kaynak))))
    s = kitap["Veri"]
    hucreler = s[aralik]
    if not isinstance(hucreler, tuple):
        hucreler = ((hucreler,),)
    for satir in hucreler:
        for h in satir:
            e = h.alignment
            h.alignment = Alignment(horizontal=ayar.get("horizontal", e.horizontal), vertical=ayar.get("vertical", e.vertical),
                                    wrap_text=ayar.get("wrap_text", e.wrap_text), indent=e.indent)
    return {"xlsx_base64": paketle(kitap, True)}
'''
_o = {}
exec(compile(ORACLE_BETIK, "upstream-oracle.py", "exec"), _o)
girdi, beklenen, ISLER = _o["girdi"], _o["beklenen"], _o["ISLER"]

BEKLENEN_MD = "\n".join([
    "# Önceden belirlenmiş beklenen sonuçlar", "",
    "Beklenen XLSX baytları `references/upstream-oracle.py` ile kurulur: girdi çalışma kitabı (sayfa `Veri`; A1 `ad`, B1 "
    "`tutar`, A2 `Ali`, B2 12.5, A3 `Veli`, B3 7) openpyxl ile yazılır, istenen hiza openpyxl ile doğrudan uygulanır, dosya "
    "sabit tarihle ve Deflate düzey 9 ile yeniden paketlenir.", "",
    "| Vektör | Girdi kitabı | Aralık | Ayar |", "|---|---|---|---|",
    *[f"| {k} | {v[0]} | {v[1]} | {v[2]} |" for k, v in ISLER.items()], "",
    "`hizali` girdisinde A2 önceden sağa hizalı ve 2 girintilidir; `existing-alignment` sonrası yatay hiza ve girinti durur.", "",
    "## Geçersizler", "",
    "Olmayan sayfa, hiçbir hiza özelliği verilmemiş istek, bozuk Base64, XLSX olmayan veri, biçimi bozuk aralık, "
    "65.536 hücreyi aşan aralık → INVALID_INPUT.", ""])


def _v(kimlik, case, covers):
    kaynak, aralik, ayar = ISLER[kimlik]
    return {"id": kimlik, "case": case, "covers": covers, "oracle": "upstream:" + kimlik,
            "input": {"xlsx_base64": girdi(kaynak), "sheet": "Veri", "range": aralik, **ayar}, "expected": beklenen(kimlik)}


_G = girdi("duz")
VEKTORLER = [
    _v("horizontal-center", "typical", ["horizontal"]),
    _v("vertical-wrap", "typical", ["vertical-wrap"]),
    _v("single-cell", "boundary", ["single-cell"]),
    _v("existing-alignment", "edge", ["existing-alignment"]),
    {"id": "cell-limit-over", "case": "invalid", "covers": ["cell-limit"], "oracle": "sozlesme",
     "input": {"xlsx_base64": _G, "sheet": "Veri", "range": "A1:Z2521", "horizontal": "left"}},
    {"id": "missing-sheet", "case": "invalid", "oracle": "sozlesme",
     "input": {"xlsx_base64": _G, "sheet": "Yok", "range": "A1", "horizontal": "left"}},
    {"id": "no-option", "case": "invalid", "oracle": "sozlesme", "input": {"xlsx_base64": _G, "sheet": "Veri", "range": "A1"}},
    {"id": "bad-base64", "case": "invalid", "oracle": "sozlesme",
     "input": {"xlsx_base64": "!!!!", "sheet": "Veri", "range": "A1", "horizontal": "left"}},
    {"id": "not-xlsx", "case": "invalid", "oracle": "sozlesme",
     "input": {"xlsx_base64": "QUJDRA==", "sheet": "Veri", "range": "A1", "horizontal": "left"}},
    {"id": "bad-range", "case": "invalid", "oracle": "sozlesme",
     "input": {"xlsx_base64": _G, "sheet": "Veri", "range": "1A", "horizontal": "left"}},
    {"id": "bad-horizontal", "case": "invalid", "oracle": "sozlesme",
     "input": {"xlsx_base64": _G, "sheet": "Veri", "range": "A1", "horizontal": "middle"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
]
