from fabrika.sema import TABLO_SONUC

AD = "csv-table-read"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Read a UTF-8 CSV text into the shared table shape (header names plus text rows). Use it as the first "
            "step when a chain starts from CSV.")
GOVDE = (
    "CSV metnini ortak tablo biçimine çevirir: `columns` ilk satırdaki başlık adları, `rows` sonraki satırlar. "
    "Bütün hücreler metin olarak kalır; sayı, tarih ya da boşluk dönüştürmesi yapılmaz (`2,5` olduğu gibi kalır).\n\n"
    "Önkoşullar: ayraç açıkça verilir (`,`, `;` ya da sekme). Tırnak işareti `\"`, tırnak içinde `\"\"` bir "
    "tırnaktır. İlk satır başlıktır; başlık adları boş olamaz ve benzersizdir. Her satır başlıkla aynı sayıda "
    "alan taşır; boş ara satır da genişlik hatasıdır. Satır sonu LF ya da CRLF olabilir, son satır sonu "
    "isteğe bağlıdır. Metnin başındaki U+FEFF (BOM) atılır. Kapanmamış tırnak ve boş metin geçersizdir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["csv_text", "delimiter"],
    "description": "UTF-8 CSV metni ve açık ayraç.",
    "properties": {"csv_text": {"type": "string"}, "delimiter": {"enum": [",", ";", "\t"]}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["comma", "semicolon", "tab"]
SINIRLAR = ["header-only"]
UCLAR = ["bom", "crlf", "quoted-field"]
KAPSAM = {
    "comma": "Virgül ayraçlı CSV.",
    "semicolon": "Noktalı virgül ayraçlı CSV (virgüllü ondalık metin olarak kalır).",
    "tab": "Sekme ayraçlı CSV (baştaki sıfır korunur).",
    "header-only": "Yalnız başlık satırı: `rows` boş dizi. Hemen dışı boş metindir ve geçersizdir.",
    "bom": "Metnin başındaki U+FEFF atılır, ilk başlık adına girmez.",
    "crlf": "CRLF satır sonları LF gibi okunur.",
    "quoted-field": "Tırnaklı alan ayraç ve `\"\"` kaçışı taşıyabilir.",
}
ORNEK_GECERLI = "comma"
ORNEK_GECERSIZ = "duplicate-header"
OGRETI = ("CSV metni değiştirilmeden tabloya çevrilir: başlık satırı sütun adları, diğer satırlar metin hücreleri. "
          "Ayraç tahmin edilmez, girdide verilir. Geçersiz CSV düzeltilmez, reddedilir.")
KAYNAK = "CSV okuma: CPython standart kütüphanesi `csv` modülü (strict kip), çalışma ortamının Python'u ile gelir."

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı (RFC 4180 kuralları: ayraç, tırnak, `""` kaçışı; başlık satırı). Her vektörün beklenen tablosu
girdideki metin satır satır okunarak yazıldı.

## comma
`hat,tarih,planlanan_dk` / `H1,2026-12-01,480` / `H2,2026-12-01,450` → columns [hat, tarih, planlanan_dk],
rows [[H1, 2026-12-01, 480], [H2, 2026-12-01, 450]].

## semicolon
`urun;miktar` / `A;10` / `B;2,5` → rows [[A, 10], [B, 2,5]]; `2,5` tek alan, metin.

## tab
`kod<TAB>ad` / `01<TAB>vida` → rows [[01, vida]]; baştaki sıfır korunur.

## header-only
`a,b` ve satır sonu → columns [a, b], rows [].

## bom
U+FEFF + `a,b` / `1,2` → columns [a, b] (BOM ad içinde değil), rows [[1, 2]].

## crlf
`a,b` CRLF `1,2` CRLF → rows [[1, 2]]; CR hücreye girmez.

## quoted-field
`ad,not` / `"Demir, Ali","dedi ki ""tamam"""` → rows [["Demir, Ali", "dedi ki \"tamam\""]] (JSON gösterimi): ilk alan
virgül içerir, ikinci alandaki `""` tek tırnağa döner.

## Geçersizler
Boş metin; yinelenen başlık `a,a`; boş başlık `,b`; eksik alan `a,b` / `1`; boş ara satır; kapanmamış tırnak
`"1,2`; ayraç `|` → INVALID_INPUT.
'''

TABLO = lambda sutunlar, satirlar: {"table": {"columns": sutunlar, "rows": satirlar}}  # noqa: E731
VEKTORLER = [
    {"id": "comma", "case": "typical", "covers": ["comma"], "oracle": "comma",
     "input": {"csv_text": "hat,tarih,planlanan_dk\nH1,2026-12-01,480\nH2,2026-12-01,450", "delimiter": ","},
     "expected": TABLO(["hat", "tarih", "planlanan_dk"], [["H1", "2026-12-01", "480"], ["H2", "2026-12-01", "450"]])},
    {"id": "semicolon", "case": "typical", "covers": ["semicolon"], "oracle": "semicolon",
     "input": {"csv_text": "urun;miktar\nA;10\nB;2,5", "delimiter": ";"},
     "expected": TABLO(["urun", "miktar"], [["A", "10"], ["B", "2,5"]])},
    {"id": "tab", "case": "typical", "covers": ["tab"], "oracle": "tab",
     "input": {"csv_text": "kod\tad\n01\tvida", "delimiter": "\t"},
     "expected": TABLO(["kod", "ad"], [["01", "vida"]])},
    {"id": "header-only", "case": "boundary", "covers": ["header-only"], "oracle": "header-only",
     "input": {"csv_text": "a,b\n", "delimiter": ","}, "expected": TABLO(["a", "b"], [])},
    {"id": "bom", "case": "edge", "covers": ["bom"], "oracle": "bom",
     "input": {"csv_text": "﻿a,b\n1,2", "delimiter": ","}, "expected": TABLO(["a", "b"], [["1", "2"]])},
    {"id": "crlf", "case": "edge", "covers": ["crlf"], "oracle": "crlf",
     "input": {"csv_text": "a,b\r\n1,2\r\n", "delimiter": ","}, "expected": TABLO(["a", "b"], [["1", "2"]])},
    {"id": "quoted-field", "case": "edge", "covers": ["quoted-field"], "oracle": "quoted-field",
     "input": {"csv_text": "ad,not\n\"Demir, Ali\",\"dedi ki \"\"tamam\"\"\"\n", "delimiter": ","},
     "expected": TABLO(["ad", "not"], [["Demir, Ali", "dedi ki \"tamam\""]])},
    {"id": "empty-text", "case": "invalid", "oracle": "sozlesme", "input": {"csv_text": "", "delimiter": ","}},
    {"id": "duplicate-header", "case": "invalid", "oracle": "sozlesme",
     "input": {"csv_text": "a,a\n1,2", "delimiter": ","}},
    {"id": "empty-header", "case": "invalid", "oracle": "sozlesme", "input": {"csv_text": ",b\n1,2", "delimiter": ","}},
    {"id": "ragged-row", "case": "invalid", "oracle": "sozlesme", "input": {"csv_text": "a,b\n1", "delimiter": ","}},
    {"id": "blank-line", "case": "invalid", "oracle": "sozlesme",
     "input": {"csv_text": "a,b\n1,2\n\n3,4", "delimiter": ","}},
    {"id": "unclosed-quote", "case": "invalid", "oracle": "sozlesme",
     "input": {"csv_text": "a,b\n\"1,2", "delimiter": ","}},
    {"id": "bad-delimiter", "case": "invalid", "oracle": "sozlesme", "input": {"csv_text": "a|b\n1|2", "delimiter": "|"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"csv_text": "a\n1", "delimiter": ",", "header": True}},
]
