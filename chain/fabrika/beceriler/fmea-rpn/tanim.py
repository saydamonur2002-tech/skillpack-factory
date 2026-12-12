from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fmea-rpn"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the FMEA risk priority number RPN = severity x occurrence x detection from integer 1-10 "
            "ratings in each row of the shared table and append it as a new column. Use it for FMEA worksheets.")
GOVDE = (
    "Her satırda şiddet (S), olasılık (O) ve saptanabilirlik (D) puanlarından risk öncelik sayısını "
    "RPN = S × O × D hesaplar ve `output_column` adıyla tek yeni sütun olarak tablonun en sonuna ekler. Kaynak: "
    "AIAG FMEA el kitabı 4. baskı RPN tanımı; AIAG-VDA 2019 Eylem Önceliği (AP) tablosu kapsam dışıdır.\n\n"
    "Girdi: `table`, `severity_column`, `occurrence_column`, `detection_column` ve `output_column`; başka alan "
    "yoktur; üç puan sütunu birbirinden farklıdır.\n\n"
    "- Puan 1–10 arası tam sayıdır (1 ve 10 dahil), desen `^(10|[1-9])$`. `0`, `11`, `07`, `7.0`, `-1`, `+7` ve "
    "boş hücre geçersizdir: genel ondalık desenine uysa da `7.0` bu becerede kabul edilmez.\n"
    "- RPN tam çarpımdır, 1–1000 arası, ondalıksız tam sayı metni olarak yazılır (`252`); `-0` olmaz.\n"
    "- Sıralama yapılmaz; satır sırası korunur (sıralama table-sort-rows'un işidir).\n"
    "- Satırsız tablo: yalnız sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda "
    "yoktur. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "severity_column", "occurrence_column", "detection_column", "output_column"],
    "description": "Tablo, şiddet, olasılık ve saptanabilirlik sütunlarının adları ve eklenecek RPN sütununun adı.",
    "properties": {"table": TABLO, "severity_column": SUTUN_ADI, "occurrence_column": SUTUN_ADI,
                   "detection_column": SUTUN_ADI, "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["rpn"]
SINIRLAR = ["no-rows", "rpn-range", "score-range"]
UCLAR = ["column-position", "equal-rpn", "row-order-kept", "strict-score-format"]
KAPSAM = {
    "rpn": "Dört süreç adımlı FMEA formu: 8×4×6 = 192, 5×3×4 = 60, 7×2×9 = 126, 9×7×4 = 252.",
    "score-range": "Puan 1 ve 10 geçerli; her puan sütununda 0 ya da 11 INVALID_INPUT.",
    "rpn-range": "En küçük RPN 1×1×1 = `1`, en büyük 10×10×10 = `1000`; 10 ve 100 ara değerler.",
    "no-rows": "Satırsız tablo: yalnız RPN sütun adı eklenir; aynı puan sütunu iki kez verilmişse ya da "
               "`output_column` tabloda varsa satırsız da INVALID_INPUT.",
    "row-order-kept": "Satırlar RPN'ye göre sıralanmaz; girdi sırası korunur.",
    "equal-rpn": "Farklı puan üçlüleri aynı RPN'yi verir (2×3×5, 5×3×2, 1×6×5, 10×3×1, 6×5×1, 3×10×1 → 30).",
    "column-position": "Puan sütunları tabloda farklı sırada (D, S, O) ve arada başka sütunla; RPN yine en sona.",
    "strict-score-format": "`07`, `7.0`, `10.0`, `+7`, `-1`, boş, ` 7`, `7\\n` ve tam genişlik `７` INVALID_INPUT; "
                           "tek bir hatalı hücre bütün girdiyi reddeder.",
}
ORNEK_GECERLI = "rpn"
ORNEK_GECERSIZ = "severity-zero"
OGRETI = ("RPN üç puanın tam çarpımıdır; puanlar yalnız `1`–`10` yazımlarıyla kabul edilir, sıfır, 11, baştaki "
          "sıfır, ondalık nokta ya da işaret taşıyan tek hücre bütün girdiyi reddeder. Sonuç 1 ile 1000 arasında "
          "tam sayı metnidir. Beceri sıralamaz; aynı RPN farklı risk profillerinden gelebilir.")
KAYNAK = ("RPN tanımı: AIAG Potential Failure Mode and Effects Analysis (FMEA) Reference Manual, 4. baskı (2008), "
          "RPN = S × O × D, her puan 1–10. AIAG-VDA FMEA (2019) Eylem Önceliği kapsam dışı. Beklenen çarpımlar "
          "beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrıca çarpıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda S × O × D.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; yeni sütun en sona eklenir.
- Desen yalnız üç puan sütununun hücrelerine uygulanır; diğer sütunlar denetlenmeden olduğu gibi kalır
  (vektörlerde diğer sütunlar sıradan metindir).
- `^(10|[1-9])$` tam eşleşmedir: `7\\n` ve ` 7` geçersizdir; `[1-9]` yalnız ASCII rakamlarıdır (`７` geçersiz).

## rpn
Kaynak/Eksik nüfuziyet 8 × 4 × 6 = 192; Boya/Kabarcık 5 × 3 × 4 = 60; Montaj/Vida eksik 7 × 2 × 9 = 126;
Test/Yanlış kalibrasyon 9 × 7 × 4 = 252. Sıra korunur (192, 60, 126, 252; sıralı değil).

## score-range ve rpn-range
1 × 1 × 1 = 1; 10 × 10 × 10 = 1000; 1 × 10 × 1 = 10; 10 × 1 × 10 = 100.
Hemen dışı: S `0`, O `11`, D `0`, D `11` → INVALID_INPUT (her biri tek hatalı hücreyle).

## no-rows
columns [adim, S, O, D], rows [] → columns [adim, S, O, D, RPN], rows []. Satırsızken S ve O aynı sütun → INVALID_INPUT;
`output_column` `D` → INVALID_INPUT.

## row-order-kept
252, 1, 1000, 60 sırası korunur.

## equal-rpn
2×3×5 = 5×3×2 = 1×6×5 = 10×3×1 = 6×5×1 = 3×10×1 = 30. (Toplam S+O+D sırasıyla 10, 10, 12, 14, 12, 14 olurdu.)

## column-position
Tablo sütunları [D, not, S, kod, O]; S=4, O=5, D=3 → 60; S=10, O=2, D=7 → 140. RPN sütunu en sonda.

## strict-score-format
Her biri tek hatalı hücre: `07`, `7.0`, `10.0`, `+7`, `-1`, boş, ` 7`, `7\\n`, `７` → INVALID_INPUT.
İlk satırlar geçerli olsa da son satırdaki `07` bütün girdiyi geçersiz yapar.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SOD = ["adim", "S", "O", "D"]


def R(satirlar, sutunlar=SOD, s="S", o="O", d="D", cikti="RPN"):
    return {"table": T(sutunlar, satirlar), "severity_column": s, "occurrence_column": o, "detection_column": d,
            "output_column": cikti}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SODR = SOD + ["RPN"]
FORM = [["Kaynak", "Eksik nufuziyet", "8", "4", "6"], ["Boya", "Kabarcik", "5", "3", "4"],
        ["Montaj", "Vida eksik", "7", "2", "9"], ["Test", "Yanlis kalibrasyon", "9", "7", "4"]]
UC = [["A1", "1", "1", "1"], ["A2", "10", "10", "10"], ["A3", "1", "10", "1"], ["A4", "10", "1", "10"]]
SIRA = [["B1", "9", "7", "4"], ["B2", "1", "1", "1"], ["B3", "10", "10", "10"], ["B4", "5", "3", "4"]]
OTUZ = [["C1", "2", "3", "5"], ["C2", "5", "3", "2"], ["C3", "1", "6", "5"], ["C4", "10", "3", "1"],
        ["C5", "6", "5", "1"], ["C6", "3", "10", "1"]]
KONUM = [["3", "ilk", "4", "K-1", "5"], ["7", "ikinci", "10", "K-2", "2"]]


def BOZUK(kimlik, sutun, deger, covers):
    satir = {"S": "5", "O": "5", "D": "5"}
    satir[sutun] = deger
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme",
            "input": R([["X1", "8", "4", "6"], ["X2", satir["S"], satir["O"], satir["D"]]])}


SR = ["score-range"]
SF = ["strict-score-format"]
VEKTORLER = [
    {"id": "rpn", "case": "typical", "covers": ["row-order-kept", "rpn"], "oracle": "rpn",
     "input": R(FORM, ["adim", "hata_turu", "S", "O", "D"]),
     "expected": SONUC(["adim", "hata_turu", "S", "O", "D", "RPN"], EK(FORM, ["192", "60", "126", "252"]))},
    # sınırlar
    {"id": "score-range", "case": "boundary", "covers": ["rpn-range", "score-range"], "oracle": "score-range",
     "input": R(UC), "expected": SONUC(SODR, EK(UC, ["1", "1000", "10", "100"]))},
    {"id": "rpn-extremes", "case": "boundary", "covers": ["rpn-range"], "oracle": "score-range",
     "input": R([["E1", "1", "1", "1"], ["E2", "10", "10", "10"]], cikti="risk"),
     "expected": SONUC(SOD + ["risk"], [["E1", "1", "1", "1", "1"], ["E2", "10", "10", "10", "1000"]])},
    BOZUK("severity-zero", "S", "0", SR),
    BOZUK("occurrence-eleven", "O", "11", SR),
    BOZUK("detection-zero", "D", "0", SR),
    BOZUK("detection-eleven", "D", "11", SR),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": R([]), "expected": SONUC(SODR, [])},
    {"id": "no-rows-same-score-columns", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R([], o="S")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": R([], cikti="D")},
    # uçlar
    {"id": "row-order-kept", "case": "edge", "covers": ["row-order-kept"], "oracle": "row-order-kept",
     "input": R(SIRA), "expected": SONUC(SODR, EK(SIRA, ["252", "1", "1000", "60"]))},
    {"id": "equal-rpn", "case": "edge", "covers": ["equal-rpn"], "oracle": "equal-rpn",
     "input": R(OTUZ), "expected": SONUC(SODR, EK(OTUZ, ["30"] * 6))},
    {"id": "column-position", "case": "edge", "covers": ["column-position"], "oracle": "column-position",
     "input": R(KONUM, ["D", "not", "S", "kod", "O"]),
     "expected": SONUC(["D", "not", "S", "kod", "O", "RPN"], EK(KONUM, ["60", "140"]))},
    BOZUK("leading-zero", "S", "07", SF),
    BOZUK("decimal-point", "O", "7.0", SF),
    BOZUK("ten-decimal", "D", "10.0", SF),
    BOZUK("plus-sign", "S", "+7", SF),
    BOZUK("minus-one", "O", "-1", SF),
    BOZUK("empty-score", "D", "", SF),
    BOZUK("leading-space", "S", " 7", SF),
    BOZUK("trailing-newline", "O", "7\n", SF),
    BOZUK("fullwidth-digit", "D", "７", SF),
    {"id": "bad-last-row", "case": "invalid", "covers": ["strict-score-format"], "oracle": "sozlesme",
     "input": R([["X1", "8", "4", "6"], ["X2", "5", "3", "4"], ["X3", "07", "2", "2"]])},
    # önkoşullar ve şema
    {"id": "same-severity-detection", "case": "invalid", "oracle": "sozlesme",
     "input": R([["X1", "8", "4", "6"]], d="S")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": R([["X1", "8", "4", "6"]], cikti="adim")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": R([["X1", "8", "4", "6"]], o="olasilik")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": R([["X1", "8", "4", "6"], ["X2", "5", "3"]])},
    {"id": "missing-detection-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in R([["X1", "8", "4", "6"]]).items() if k != "detection_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**R([["X1", "8", "4", "6"]]), "sort": "desc"}},
    {"id": "score-number-type", "case": "invalid", "oracle": "sozlesme",
     "input": R([["X1", 8, "4", "6"]])},
]
