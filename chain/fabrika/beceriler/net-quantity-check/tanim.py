from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "net-quantity-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check prepackage net weight readings per batch against the nominal quantity with the tolerable "
            "negative error (TNE) table of Directive 76/211/EEC Annex I. Use it for net quantity control reports.")
GOVDE = (
    "Hazır ambalaj net miktar ölçümlerini, grup (parti) başına nominal miktar ve izin verilen eksi hata (TNE) "
    "kurallarıyla denetler. Kaynak: 76/211/EEC Ek I'deki TNE tablosu. Birim gramdır.\n\n"
    "Girdi: `table`, `group_column`, `weight_column` ve `nominal` (ondalık metin); başka alan yoktur.\n\n"
    "- `nominal` (Qn) 5 ≤ Qn ≤ 10000 olmalıdır (satır olmasa da). Ağırlıklar ondalık metindir "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır) ve ≥ 0.\n"
    "- TNE (gram): 5–50: Qn'nin %9'u; 50–100: 4.5; 100–200: Qn'nin %4.5'i; 200–300: 9; 300–500: Qn'nin %3'ü; "
    "500–1000: 15; 1000–10000: Qn'nin %1.5'i. Yüzdeyle bulunan TNE bir üst 0.1 g'a yukarı yuvarlanır (tam 0.1 "
    "katıysa değişmez). Aralık sınırlarında iki kural aynı değeri verir.\n"
    "- Grup başına: `count` ölçüm sayısı; `mean` kesin ortalama, 2 kesir basamağına yarımda sıfırdan uzağa "
    "yuvarlanıp her zaman 2 basamakla yazılır; `tne` 1 kesir basamağıyla yazılır; `t1_count` ağırlık < Qn − TNE "
    "olan ölçüm sayısı; `t2_count` ağırlık < Qn − 2×TNE olan ölçüm sayısı.\n"
    "- `result`: kesin ortalama ≥ Qn ve `t2_count` = 0 ve `t1_count` ≤ ⌊count × 0.025⌋ ise `pass`, değilse `fail`. "
    "Yönergedeki örnekleme planı kabul sayıları modellenmez; yalnız bu oran kuralı uygulanır.\n"
    "- Çıkış sütunları: `group_column`, `count`, `mean`, `tne`, `t1_count`, `t2_count`, `result`; gruplar ilk "
    "görüldükleri sırayla. `group_column` bu sabit adlardan biriyse girdi geçersizdir. Satırsız tablo: satırsız "
    "sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; yeni yazılacak sütunlar "
    "tabloda yoktur ve birbirinden farklıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "group_column", "weight_column", "nominal"],
    "description": "Ölçüm tablosu, grup ve ağırlık sütunlarının adları, gram cinsinden nominal miktar.",
    "properties": {"table": TABLO, "group_column": SUTUN_ADI, "weight_column": SUTUN_ADI,
                   "nominal": {"type": "string", "pattern": ONDALIK}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-group"]
SINIRLAR = ["no-rows", "nominal-range", "t1-allowance", "t1-t2-limits", "tne-band-edges", "tne-round-up",
            "zero-weight"]
UCLAR = ["decimal-forms", "exact-mean", "first-seen-order", "half-up-mean", "t2-any-fails"]
KAPSAM = {
    "multi-group": "Qn 250 g, üç parti araya karışık: geçen parti, ortalaması düşük ve T1 hatalı parti, T2 hatalı "
                   "parti.",
    "nominal-range": "Qn 5 ve 10000 geçerli; 4.99 ve 10000.01 (satırsız tabloda da) INVALID_INPUT.",
    "tne-band-edges": "Bant sınırları 50, 100, 200, 300, 500, 1000 ve hemen içi/dışı (49.99, 50.01, 100.01, 199.99, "
                      "200.01, 300.01, 499.99, 500.01, 1000.01); sabit bantın hemen üstünde yüzde kuralı uygulanmaz.",
    "tne-round-up": "Yüzdeyle bulunan TNE bir üst 0.1 g'a: 0.45 → 0.5, 4.50045 → 4.6, 15.00015 → 15.1; 0.1 katı "
                    "olan 12.0 ve 150.0 değişmez.",
    "t1-t2-limits": "Qn − TNE ve Qn − 2×TNE'ye eşit ağırlık hatalı değil (kesin küçüktür); 0.01 altı hatalı.",
    "t1-allowance": "⌊count × 0.025⌋: 39 ölçümde 0, 40'ta 1, 80'de 2 T1 hatasına izin.",
    "no-rows": "Satırsız tablo: yedi çıkış sütunu, `rows` boş.",
    "zero-weight": "Ağırlık `0` ve `-0` geçerli (T1 ve T2 hatası); -0.01 INVALID_INPUT.",
    "exact-mean": "Karar kesin ortalamayla verilir: 499.995 ve 499.99666… `500.00` yazılır ama `fail`; kesin 500 "
                  "`pass`.",
    "half-up-mean": "Ortalama tam yarıda yukarı: 477.495 → 477.50, 504.475 → 504.48.",
    "t2-any-fails": "Tek T2 hatası, T1 izni içinde ve ortalama yeterli olsa da `fail`.",
    "decimal-forms": "Baştaki ve sondaki sıfırlar değeri değiştirmez (`0500.0`, `0500`, `500.000`).",
    "first-seen-order": "Gruplar ilk görüldükleri sırayla, ada göre sıralanmaz.",
}
ORNEK_GECERLI = "multi-group"
ORNEK_GECERSIZ = "nominal-below-min"
OGRETI = ("TNE, nominal miktarın bandına göre ya sabit gram ya da yüzdedir; yüzdeli TNE bir üst 0.1 g'a yuvarlanır. "
          "Parti, kesin ortalaması Qn'den küçük değilse, hiçbir ölçüm Qn − 2×TNE'nin altında değilse ve Qn − TNE'nin "
          "altındaki ölçüm sayısı ⌊n × 0.025⌋'i aşmıyorsa geçer. Yazılan ortalama yuvarlanmıştır; karar yuvarlanmamış "
          "ortalamayla verilir.")
KAYNAK = ("TNE tablosu: Konsey Yönergesi 76/211/EEC (hazır ambalajlarda ağırlık ya da hacimle doldurma), Ek I: "
          "izin verilen eksi hatalar tablosu ve yüzdeyle verilen değerlerin bir üst 0.1 g'a yuvarlanması; ortalama "
          "ve T1/T2 ölçütleri aynı ekteki ilkelerden. Yönergenin istatistiksel denetimindeki örnekleme planı kabul "
          "sayıları bu paketin dışındadır; yerine sözleşmedeki ⌊n × 0.025⌋ kuralı uygulanır. Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı ve yalnız aritmetik denetimi için ayrı bir kesin kesir hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Sütunlar her vektörde parti, agirlik; çıkış parti, count, mean, tne, t1_count, t2_count, result.
TNE bantları sözleşmedeki 76/211/EEC Ek I tablosudur; yüzdeli değer bir üst 0.1 g'a yuvarlanır.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; sayılar baştaki sıfırsız tam sayı metni.
- Bant sınırları kapalıdır ve sınırda iki kural aynı değeri verdiğinden hangisinin uygulandığı sonucu değiştirmez;
  sınırın hemen üstündeki değer üst bantın kuralıyla hesaplanır (50.01 → sabit 4.5, 100.01 → %4.5).
- "Yeni yazılacak sütunlar tabloda yoktur" maddesi gereği, tabloda `count`, `mean`, `tne`, `t1_count`,
  `t2_count` ya da `result` adlı (grup sütunu olmayan) bir sütun varsa da girdi geçersizdir. Bu, sözleşmede açık
  yazılan "group_column sabit adlardan biriyse" maddesinin dışında, genel maddeden çıkarılan varsayımdır.
- Grup hücresi için kural yoktur; yalnız ağırlık hücreleri denetlenir. Diğer sütunlar düşer.
- `nominal` için baştaki sıfır desene uyar (`0500.0` = 500).

## multi-group
Qn 250 → bant 200–300 → TNE 9 → `9.0`. Qn − TNE = 241, Qn − 2×TNE = 232.
L-12: 252.1, 249.8, 251.0, 250.4, 248.9 → toplam 1252.2, ortalama 250.44; T1 yok → pass (⌊5 × 0.025⌋ = 0).
L-07: 250.0, 240.9, 253.5, 251.0 → 995.4 / 4 = 248.85 < 250; 240.9 < 241 → t1 1; t2 0 → fail.
L-09: 255.0, 231.9, 262.0 → 748.9 / 3 = 249.6333… → 249.63; 231.9 < 241 ve < 232 → t1 1, t2 1 → fail.
Sıra L-12, L-07, L-09 (ilk görülme; ada göre değil).

## nominal-range ve tne-round-up
Her vektörde tek ölçüm = Qn: count 1, mean Qn (2 basamak), t1 0, t2 0, pass (ortalama = Qn).
Qn 5: %9 → 0.45 → yukarı 0.5. Qn 10000: %1.5 → 150 → `150.0` (0.1 katı, değişmez).
Qn 4.99 ve 10000.01 → INVALID_INPUT; satırsız tabloda Qn 4.99 → INVALID_INPUT.

## tne-band-edges
49.99: %9 → 4.4991 → 4.5. 50: %9 = 4.5 = sabit 4.5. 50.01: bant 50–100 sabit 4.5 (yüzde uygulansaydı 4.5009 →
4.6 olurdu). 100: 4.5 = %4.5. 100.01: %4.5 → 4.50045 → 4.6. 199.99: %4.5 → 8.99955 → 9.0. 200: 9 = %4.5.
200.01: sabit 9 → 9.0 (yüzde 9.1 verirdi). 300: 9 = %3. 300.01: %3 → 9.0003 → 9.1. 400: %3 → 12 → `12.0`
(değişmez). 499.99: %3 → 14.9997 → 15.0. 500: 15. 500.01: sabit 15 → 15.0 (yüzde 15.1 verirdi). 1000: 15 = %1.5.
1000.01: %1.5 → 15.00015 → 15.1.

## t1-t2-limits
Qn 500, TNE 15 → 485 ve 470. Ağırlıklar 485 (hatalı değil, eşit), 484.99 (T1), 470 (T1, T2 değil), 469.99 (T1 ve
T2). t1 3, t2 1. Ortalama 1909.98 / 4 = 477.495 → tam yarı → 477.50. fail.

## t1-allowance
Qn 500 (TNE 15, sınır 485). A40: 39 × 505 ve 1 × 484 → t1 1 ≤ ⌊40 × 0.025⌋ = 1; ortalama 20179 / 40 = 504.475 →
504.48 ≥ 500; pass. B39: 38 × 505 ve 1 × 484 → t1 1 > ⌊0.975⌋ = 0 → fail; ortalama 19674 / 39 = 504.4615… →
504.46. C80: 78 × 505 ve 2 × 484 → t1 2 ≤ ⌊2⌋ = 2; 40358 / 80 = 504.475 → 504.48; pass. D80: 77 × 505 ve 3 × 484 →
t1 3 > 2 → fail; 40337 / 80 = 504.2125 → 504.21.

## t2-any-fails
Qn 500. E40: 39 × 505 ve 1 × 469.99 → t1 1 (izin 1), t2 1 → fail; ortalama 20164.99 / 40 = 504.12475 → 504.12.

## exact-mean
Qn 500. M1: 500.00, 499.99 → 499.995 → yazılan 500.00 ama kesin < 500 → fail. M2: 500.01, 499.99 → kesin 500 →
pass. M3: 499.99, 500, 500 → 499.99666… → 500.00, fail. Hiçbirinde T1 yok.

## zero-weight
Qn 5, TNE 0.5 → 4.5 ve 4.0. Z: 0, -0, 5, 4.5, 4 → t1: 0, -0, 4 → 3 (4.5 eşit); t2: 0, -0 → 2 (4 eşit).
Ortalama 13.5 / 5 = 2.70. fail. Ağırlık -0.01 → INVALID_INPUT.

## decimal-forms
nominal `0500.0` = 500 → TNE 15.0. Ağırlıklar `0500`, `500.000` → ortalama 500 → 500.00, pass.

## no-rows
Satır yok, Qn 500 → yedi sütun, rows [].
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S2 = ["parti", "agirlik"]
SO = ["parti", "count", "mean", "tne", "t1_count", "t2_count", "result"]


def NQ(satirlar, nominal="500", sutunlar=S2, grup="parti", agirlik="agirlik"):
    return {"table": T(sutunlar, satirlar), "group_column": grup, "weight_column": agirlik, "nominal": nominal}


def SONUC(satirlar):
    return {"table": T(SO, satirlar)}


def PARTI(ad, agirliklar):
    return [[ad, a] for a in agirliklar]


def TEKQ(qn, ortalama, tne):
    return {"input": NQ([["P", qn]], qn), "expected": SONUC([["P", "1", ortalama, tne, "0", "0", "pass"]])}


def BANT(qn, ortalama, tne, covers):
    return {"id": f"qn-{qn}", "case": "boundary", "covers": covers, "oracle": "tne-band-edges", **TEKQ(qn, ortalama,
                                                                                                         tne)}


KENAR = ["tne-band-edges"]
YUKARI = ["tne-band-edges", "tne-round-up"]
VEKTORLER = [
    {"id": "multi-group", "case": "typical", "covers": ["first-seen-order", "multi-group"], "oracle": "multi-group",
     "input": NQ([["L-12", "252.1"], ["L-07", "250.0"], ["L-12", "249.8"], ["L-09", "255.0"], ["L-12", "251.0"],
                  ["L-07", "240.9"], ["L-12", "250.4"], ["L-09", "231.9"], ["L-07", "253.5"], ["L-12", "248.9"],
                  ["L-07", "251.0"], ["L-09", "262.0"]], "250"),
     "expected": SONUC([["L-12", "5", "250.44", "9.0", "0", "0", "pass"],
                        ["L-07", "4", "248.85", "9.0", "1", "0", "fail"],
                        ["L-09", "3", "249.63", "9.0", "1", "1", "fail"]])},
    # nominal aralığı
    {"id": "qn-5", "case": "boundary", "covers": ["nominal-range", "tne-round-up"], "oracle": "nominal-range",
     **TEKQ("5", "5.00", "0.5")},
    {"id": "qn-10000", "case": "boundary", "covers": ["nominal-range", "tne-round-up"], "oracle": "nominal-range",
     **TEKQ("10000", "10000.00", "150.0")},
    {"id": "nominal-below-min", "case": "invalid", "covers": ["nominal-range"], "oracle": "sozlesme",
     "input": NQ([["P", "5"]], "4.99")},
    {"id": "nominal-above-max", "case": "invalid", "covers": ["nominal-range"], "oracle": "sozlesme",
     "input": NQ([["P", "10000"]], "10000.01")},
    {"id": "nominal-below-min-no-rows", "case": "invalid", "covers": ["nominal-range"], "oracle": "sozlesme",
     "input": NQ([], "4.99")},
    # TNE bant sınırları
    BANT("49.99", "49.99", "4.5", YUKARI),
    BANT("50", "50.00", "4.5", KENAR),
    BANT("50.01", "50.01", "4.5", KENAR),
    BANT("100", "100.00", "4.5", KENAR),
    BANT("100.01", "100.01", "4.6", YUKARI),
    BANT("199.99", "199.99", "9.0", YUKARI),
    BANT("200", "200.00", "9.0", KENAR),
    BANT("200.01", "200.01", "9.0", KENAR),
    BANT("300", "300.00", "9.0", KENAR),
    BANT("300.01", "300.01", "9.1", YUKARI),
    {"id": "qn-400", "case": "boundary", "covers": ["tne-round-up"], "oracle": "tne-round-up",
     **TEKQ("400", "400.00", "12.0")},
    BANT("499.99", "499.99", "15.0", YUKARI),
    BANT("500", "500.00", "15.0", KENAR),
    BANT("500.01", "500.01", "15.0", KENAR),
    BANT("1000", "1000.00", "15.0", KENAR),
    BANT("1000.01", "1000.01", "15.1", YUKARI),
    # T1 / T2
    {"id": "t1-t2-limits", "case": "boundary", "covers": ["half-up-mean", "t1-t2-limits"], "oracle": "t1-t2-limits",
     "input": NQ(PARTI("G", ["485", "484.99", "470", "469.99"])),
     "expected": SONUC([["G", "4", "477.50", "15.0", "3", "1", "fail"]])},
    {"id": "t1-allowance", "case": "boundary", "covers": ["half-up-mean", "t1-allowance"], "oracle": "t1-allowance",
     "input": NQ(PARTI("A40", ["505"] * 20 + ["484"] + ["505"] * 19) + PARTI("B39", ["484"] + ["505"] * 38)
                 + PARTI("C80", ["505"] * 39 + ["484"] + ["505"] * 39 + ["484"])
                 + PARTI("D80", ["484"] * 3 + ["505"] * 77)),
     "expected": SONUC([["A40", "40", "504.48", "15.0", "1", "0", "pass"],
                        ["B39", "39", "504.46", "15.0", "1", "0", "fail"],
                        ["C80", "80", "504.48", "15.0", "2", "0", "pass"],
                        ["D80", "80", "504.21", "15.0", "3", "0", "fail"]])},
    {"id": "t2-any-fails", "case": "edge", "covers": ["t2-any-fails"], "oracle": "t2-any-fails",
     "input": NQ(PARTI("E40", ["505"] * 39 + ["469.99"])),
     "expected": SONUC([["E40", "40", "504.12", "15.0", "1", "1", "fail"]])},
    {"id": "exact-mean", "case": "edge", "covers": ["exact-mean"], "oracle": "exact-mean",
     "input": NQ(PARTI("M1", ["500.00", "499.99"]) + PARTI("M2", ["500.01", "499.99"])
                 + PARTI("M3", ["499.99", "500", "500"])),
     "expected": SONUC([["M1", "2", "500.00", "15.0", "0", "0", "fail"], ["M2", "2", "500.00", "15.0", "0", "0", "pass"],
                        ["M3", "3", "500.00", "15.0", "0", "0", "fail"]])},
    {"id": "zero-weight", "case": "boundary", "covers": ["zero-weight"], "oracle": "zero-weight",
     "input": NQ(PARTI("Z", ["0", "-0", "5", "4.5", "4"]), "5"),
     "expected": SONUC([["Z", "5", "2.70", "0.5", "3", "2", "fail"]])},
    {"id": "negative-weight", "case": "invalid", "covers": ["zero-weight"], "oracle": "sozlesme",
     "input": NQ(PARTI("Z", ["500", "-0.01"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": NQ(PARTI("F", ["0500", "500.000"]), "0500.0"),
     "expected": SONUC([["F", "2", "500.00", "15.0", "0", "0", "pass"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": NQ([]), "expected": SONUC([])},
    # geçersiz
    {"id": "weight-with-unit", "case": "invalid", "oracle": "sozlesme", "input": NQ([["P", "500 g"]])},
    {"id": "weight-empty", "case": "invalid", "oracle": "sozlesme", "input": NQ([["P", "500"], ["P", ""]])},
    {"id": "group-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": NQ([["P", "500"]], sutunlar=["count", "agirlik"], grup="count")},
    {"id": "group-column-result", "case": "invalid", "oracle": "sozlesme",
     "input": NQ([], sutunlar=["result", "agirlik"], grup="result")},
    {"id": "fixed-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": NQ([["P", "500", "x"]], sutunlar=["parti", "agirlik", "mean"])},
    {"id": "unknown-weight-column", "case": "invalid", "oracle": "sozlesme", "input": NQ([["P", "500"]], agirlik="net")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": NQ([["P", "500"], ["P"]])},
    {"id": "nominal-comma", "case": "invalid", "oracle": "sozlesme", "input": NQ([["P", "500"]], "500,0")},
    {"id": "nominal-number", "case": "invalid", "oracle": "sozlesme", "input": {**NQ([["P", "500"]]), "nominal": 500}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**NQ([]), "unit": "g"}},
]
