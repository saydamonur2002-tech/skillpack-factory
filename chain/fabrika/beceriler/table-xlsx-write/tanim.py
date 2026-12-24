import base64
import struct
import zlib

from fabrika.sema import SUTUN_ADI, TABLO

AD = "table-xlsx-write"
SURUM = "0.3.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Write the shared table to a new one-sheet XLSX workbook and return it as Base64. Use it as the last "
            "step when a chain result should open in Excel or LibreOffice.")
GOVDE = (
    "Tabloyu tek sayfalık yeni bir XLSX çalışma kitabına yazar: 1. satır başlıklar, sonraki satırlar tablo "
    "satırları, sütun sırası aynı. Sonuç `xlsx_base64` alanında Base64 metnidir.\n\n"
    "Hücreler metin hücresidir (inline string, boşluklar korunur). `number_columns` içinde adı geçen sütunların "
    "değerleri sayı hücresi olarak yazılır; bu değerler ondalık metin olmalı "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) ve en çok 15 anlamlı basamak taşımalıdır (Excel sayı duyarlığı). Başlık "
    "satırı her zaman metindir.\n\n"
    "Sayfa adı 1–31 karakter, `[ ] : * ? / \\` içermez ve kesme işaretiyle başlayıp bitmez. XML'de yazılamayan "
    "denetim karakterleri (sekme, LF, CR dışındaki U+0000–U+001F) geçersizdir.\n\n"
    "Belirlenimlilik: ZIP üyeleri sabit sırada, sıkıştırmasız (stored), tarih 1980-01-01 ve sistem alanı Unix "
    "yazılır. Aynı girdi her işletim sisteminde bayt bayt aynı dosyayı verir. Stil, biçim ve formül yazılmaz.\n\n"
    "Çıktı sınırı (0.2.0): `xlsx_base64` en çok 65.500 karakterdir, çünkü bir sonraki paketin isteği 65.536 baytı "
    "geçemez. Daha büyük çalışma kitabı kesilmez ve verilmez; girdi `INVALID_INPUT` ile reddedilir.\n\n"
    "Sıkıştırma (0.3.0): `compression` verilmezse ya da `stored` ise üyeler sıkıştırmasız yazılır (yukarıdaki bayt bayt "
    "aynılık bu kip içindir). `deflate` ise üyeler zlib ile (Deflate, düzey 9) sıkıştırılır; dosya küçülür ve sınıra "
    "daha büyük tablolar sığar. Bu kipte baytlar zlib sürümüne bağlıdır: aynı zlib sürümünde aynı girdi aynı dosyayı "
    "verir, farklı sürümde içerik aynı kalır ama baytlar değişebilir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "sheet_name"],
    "description": "Tablo, sayfa adı ve isteğe bağlı sayı sütunları.",
    "properties": {
        "table": TABLO,
        "sheet_name": {"type": "string", "pattern": "^[^\\[\\]:*?/\\\\'](?:[^\\[\\]:*?/\\\\]{0,29}[^\\[\\]:*?/\\\\'])?$"},
        "number_columns": {"type": "array", "uniqueItems": True, "items": SUTUN_ADI},
        "compression": {"enum": ["stored", "deflate"]},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["xlsx_base64"],
                "properties": {"xlsx_base64": {"type": "string", "pattern": "^[A-Za-z0-9+/]*={0,2}$",
                                               "minLength": 4, "maxLength": 65500}}}
BOLUMLER = ["deflate", "number-columns", "text-cells"]
SINIRLAR = ["no-rows", "output-size", "sheet-name-max", "significant-digits-max"]
UCLAR = ["column-letters", "xml-escape"]
KAPSAM = {
    "text-cells": "Bütün hücreler metin.",
    "number-columns": "Seçilen sütunlar sayı hücresi, eksi ve kesirli değerlerle.",
    "deflate": "`compression: deflate`: üyeler sıkıştırılır; sıkıştırmasız kipte sınırı aşan 700 satırlık tablo sığar.",
    "no-rows": "Satırsız tablo: yalnız başlık satırı yazılır.",
    "sheet-name-max": "31 karakterlik sayfa adı geçerli; 32 karakter INVALID_INPUT.",
    "significant-digits-max": "15 anlamlı basamaklı sayı geçerli; 16 basamak INVALID_INPUT.",
    "output-size": "Base64 çıktısı 65.500 karakteri aşan tablo INVALID_INPUT.",
    "column-letters": "27. sütunun hücre adresi `AA` harfleriyle yazılır.",
    "xml-escape": "`&`, `<`, `>` metinde, `&` sayfa adında kaçışlanır; baştaki boşluk korunur.",
}
ORNEK_GECERLI = "text-cells"
ORNEK_GECERSIZ = "bad-sheet-char"
OGRETI = ("Tablo olduğu gibi tek sayfaya yazılır; yalnız istenen sütunlar sayıdır. Excel'in 15 basamak duyarlığını "
          "aşacak sayı yazılmaz, reddedilir; metin olarak kalması istenirse sütun `number_columns` dışında bırakılır.")
KAYNAK = (
    "Biçim referansı: ECMA-376 Office Open XML (SpreadsheetML, inline string hücreler). ZIP ve XML için CPython "
    "standart kütüphanesi (`zipfile`) kullanılır; üçüncü taraf kütüphane yok.\n\n"
    "Bağımsız kıyas: beklenen XLSX baytları paketten ayrı bir uygulamayla kurulur. Beş XML parçasının metni "
    "references/expected-results.md içinde elle yazıldı; ZIP kabı üreticinin `tanim.py` dosyasındaki ayrı yazıcıyla "
    "(`struct` ve `zlib.crc32`, `zipfile` değil) PKWARE APPNOTE yerel başlık, merkez dizin ve dizin sonu "
    "kayıtlarından kurulur. Paket XML'i kod ile üretir ve kabı `zipfile` ile yazar.")

_BAS = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
SABIT = {
    "[Content_Types].xml": _BAS + (
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>'),
    "_rels/.rels": _BAS + (
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
        'Target="xl/workbook.xml"/></Relationships>'),
    "xl/_rels/workbook.xml.rels": _BAS + (
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" '
        'Target="worksheets/sheet1.xml"/></Relationships>'),
}
KITAP = _BAS + ('<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                '<sheets><sheet name="{ad}" sheetId="1" r:id="rId1"/></sheets></workbook>')
SAYFA = _BAS + ('<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                '<sheetData>{satirlar}</sheetData></worksheet>')
SIRA = ["[Content_Types].xml", "_rels/.rels", "xl/workbook.xml", "xl/_rels/workbook.xml.rels",
        "xl/worksheets/sheet1.xml"]

# Beklenen sayfa içerikleri: elle yazıldı (sayfa adı XML'de kaçışlanmış biçimiyle).
METIN = '<c r="{r}" t="inlineStr"><is><t xml:space="preserve">{m}</t></is></c>'
HARFLER = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U",
           "V", "W", "X", "Y", "Z", "AA"]
BEKLENEN_XML = {
    "text-cells": ("Rapor",
                   '<row r="1">' + METIN.format(r="A1", m="hat") + METIN.format(r="B1", m="durum") + '</row>'
                   '<row r="2">' + METIN.format(r="A2", m="H1") + METIN.format(r="B2", m="calisiyor") + '</row>'),
    "number-columns": ("OEE",
                       '<row r="1">' + METIN.format(r="A1", m="hat") + METIN.format(r="B1", m="oee") + '</row>'
                       '<row r="2">' + METIN.format(r="A2", m="H1") + '<c r="B2"><v>72.92</v></c></row>'
                       '<row r="3">' + METIN.format(r="A3", m="H2") + '<c r="B3"><v>-0.5</v></c></row>'),
    "no-rows": ("S", '<row r="1">' + METIN.format(r="A1", m="a") + '</row>'),
    "sheet-name-max": ("Hat bazinda OEE 2026 Aralik rpr", '<row r="1">' + METIN.format(r="A1", m="a") + '</row>'),
    "significant-digits-max": ("S",
                               '<row r="1">' + METIN.format(r="A1", m="n") + '</row>'
                               '<row r="2"><c r="A2"><v>123456789012345</v></c></row>'),
    "column-letters": ("S", '<row r="1">' + "".join(METIN.format(r=f"{h}1", m=f"c{i}")
                                                     for i, h in enumerate(HARFLER, 1)) + '</row>'),
    # 0.3.0: 700 satırlık tek sütunlu tablo; başlık "a", her satır "x". Satırlar 2..701.
    "deflate-700": ("S", '<row r="1">' + METIN.format(r="A1", m="a") + '</row>'
                    + "".join(f'<row r="{n}">' + METIN.format(r=f"A{n}", m="x") + '</row>' for n in range(2, 702))),
    "xml-escape": ("Ar&amp;Ge",
                   '<row r="1">' + METIN.format(r="A1", m="not") + '</row>'
                   '<row r="2">' + METIN.format(r="A2", m=' A &amp; B &lt;x&gt; "q"') + '</row>'),
}


def bagimsiz_zip(parcalar, sikistir=False):
    """PKWARE APPNOTE 4.3: DOS tarih 1980-01-01 00:00 (saat 0, tarih 33), sürüm 2.0, Unix sistem. Üyeler stored
    (yöntem 0) ya da sikistir ise ham Deflate (yöntem 8; zlib düzey 9, pencere 15, başlıksız)."""
    yerel, merkez = b"", b""
    for ad, veri in parcalar:
        adb = ad.encode("ascii")
        crc = zlib.crc32(veri) & 0xFFFFFFFF
        ofset = len(yerel)
        govde, yontem = veri, 0
        if sikistir:
            c = zlib.compressobj(9, zlib.DEFLATED, -15)
            govde, yontem = c.compress(veri) + c.flush(), 8
        yerel += struct.pack("<4sBBHHHHLLLHH", b"PK\x03\x04", 20, 0, 0, yontem, 0, 33, crc, len(govde), len(veri),
                             len(adb), 0) + adb + govde
        merkez += struct.pack("<4sBBBBHHHHLLLHHHHHLL", b"PK\x01\x02", 20, 3, 20, 0, 0, yontem, 0, 33, crc, len(govde),
                              len(veri), len(adb), 0, 0, 0, 0, 0o100644 << 16, ofset) + adb
    son = struct.pack("<4sHHHHLLH", b"PK\x05\x06", 0, 0, len(parcalar), len(parcalar), len(merkez), len(yerel), 0)
    return yerel + merkez + son


def beklenen(kimlik, sikistir=False):
    ad, satirlar = BEKLENEN_XML[kimlik]
    metin = {**SABIT, "xl/workbook.xml": KITAP.format(ad=ad), "xl/worksheets/sheet1.xml": SAYFA.format(satirlar=satirlar)}
    veri = bagimsiz_zip([(yol, metin[yol].encode("utf-8")) for yol in SIRA], sikistir)
    return {"xlsx_base64": base64.b64encode(veri).decode("ascii")}


def _md():
    satirlar = ["# Önceden belirlenmiş beklenen sonuçlar", "",
                "Beklenen XLSX = aşağıdaki beş XML parçası bu sırayla, ZIP stored, DOS tarih 1980-01-01 00:00, "
                "sürüm 2.0, sistem Unix (3), dış nitelik 0o100644 << 16. Kap ayrı yazıcıyla kurulur (SOURCE.md).",
                "", "Üye sırası: " + ", ".join(SIRA), ""]
    for yol in ("[Content_Types].xml", "_rels/.rels", "xl/_rels/workbook.xml.rels"):
        satirlar += [f"## {yol}", "", "```xml", SABIT[yol], "```", ""]
    satirlar += ["## xl/workbook.xml (şablon, {ad} yerine sayfa adı)", "", "```xml", KITAP, "```", "",
                 "## xl/worksheets/sheet1.xml (şablon, {satirlar} yerine satırlar)", "", "```xml", SAYFA, "```", ""]
    for kimlik, (ad, sayfa) in BEKLENEN_XML.items():
        satirlar += [f"## {kimlik}", "", f"Sayfa adı: `{ad}`", "", "```xml", sayfa, "```", ""]
    satirlar += ["## Geçersizler", "", "Sayfa adında `/`, 32 karakterlik ad, kesme işaretiyle başlayan ad, sayı "
                 "sütununda `1,5`, 16 anlamlı basamak, U+0001 içeren hücre, tabloda olmayan sayı sütunu → "
                 "INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
VEKTORLER = [
    {"id": "text-cells", "case": "typical", "covers": ["text-cells"], "oracle": "text-cells",
     "input": {"table": T(["hat", "durum"], [["H1", "calisiyor"]]), "sheet_name": "Rapor"},
     "expected": beklenen("text-cells")},
    {"id": "number-columns", "case": "typical", "covers": ["number-columns"], "oracle": "number-columns",
     "input": {"table": T(["hat", "oee"], [["H1", "72.92"], ["H2", "-0.5"]]), "sheet_name": "OEE",
               "number_columns": ["oee"]},
     "expected": beklenen("number-columns")},
    # 0.3.0 sıkıştırma: beklenen baytlar aynı elle yazılmış XML'den, ayrı ZIP yazıcının Deflate koluyla kurulur.
    # Paket zipfile ile, beklenen struct + zlib.compressobj ile yazar; ikisi de aynı zlib'i kullanır (bağımsızlık kısmi).
    {"id": "deflate-cells", "case": "typical", "covers": ["deflate"], "oracle": "text-cells",
     "input": {"table": T(["hat", "durum"], [["H1", "calisiyor"]]), "sheet_name": "Rapor", "compression": "deflate"},
     "expected": beklenen("text-cells", True)},
    {"id": "deflate-700", "case": "typical", "covers": ["deflate", "output-size"], "oracle": "deflate-700",
     "input": {"table": T(["a"], [["x"]] * 700), "sheet_name": "S", "compression": "deflate"},
     "expected": beklenen("deflate-700", True)},
    {"id": "stored-explicit", "case": "typical", "covers": ["text-cells"], "oracle": "text-cells",
     "input": {"table": T(["hat", "durum"], [["H1", "calisiyor"]]), "sheet_name": "Rapor", "compression": "stored"},
     "expected": beklenen("text-cells")},
    {"id": "bad-compression", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["a"], []), "sheet_name": "S", "compression": "gzip"}},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": {"table": T(["a"], []), "sheet_name": "S"}, "expected": beklenen("no-rows")},
    {"id": "sheet-name-max", "case": "boundary", "covers": ["sheet-name-max"], "oracle": "sheet-name-max",
     "input": {"table": T(["a"], []), "sheet_name": "Hat bazinda OEE 2026 Aralik rpr"},
     "expected": beklenen("sheet-name-max")},
    {"id": "sheet-name-over", "case": "invalid", "covers": ["sheet-name-max"], "oracle": "sozlesme",
     "input": {"table": T(["a"], []), "sheet_name": "Hat bazinda OEE 2026 Aralik rpr2"}},
    {"id": "significant-digits-max", "case": "boundary", "covers": ["significant-digits-max"],
     "oracle": "significant-digits-max",
     "input": {"table": T(["n"], [["123456789012345"]]), "sheet_name": "S", "number_columns": ["n"]},
     "expected": beklenen("significant-digits-max")},
    {"id": "significant-digits-over", "case": "invalid", "covers": ["significant-digits-max"], "oracle": "sozlesme",
     "input": {"table": T(["n"], [["1234567890123456"]]), "sheet_name": "S", "number_columns": ["n"]}},
    {"id": "column-letters", "case": "edge", "covers": ["column-letters"], "oracle": "column-letters",
     "input": {"table": T([f"c{i}" for i in range(1, 28)], []), "sheet_name": "S"},
     "expected": beklenen("column-letters")},
    {"id": "xml-escape", "case": "edge", "covers": ["xml-escape"], "oracle": "xml-escape",
     "input": {"table": T(["not"], [[' A & B <x> "q"']]), "sheet_name": "Ar&Ge"}, "expected": beklenen("xml-escape")},
    {"id": "bad-sheet-char", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["a"], []), "sheet_name": "OEE/Aralik"}},
    {"id": "sheet-apostrophe", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["a"], []), "sheet_name": "'OEE"}},
    {"id": "number-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["n"], [["1,5"]]), "sheet_name": "S", "number_columns": ["n"]}},
    {"id": "control-char", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["a"], [["x\u0001"]]), "sheet_name": "S"}},
    {"id": "unknown-number-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["a"], []), "sheet_name": "S", "number_columns": ["b"]}},
    # 0.2.0: 700 satırlık tek sütunlu tablo; sayfa XML'i satır başına en az 80 bayt, toplam 56.000 baytı geçer,
    # Base64'ü 65.500 karakteri aşar (56.000 * 4 / 3 = 74.666). Beklenen sözleşmeden: INVALID_INPUT.
    {"id": "output-size-over", "case": "invalid", "covers": ["output-size"], "oracle": "sozlesme",
     "input": {"table": T(["a"], [["x"]] * 700), "sheet_name": "S"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["a"], []), "sheet_name": "S", "style": "bold"}},
]
