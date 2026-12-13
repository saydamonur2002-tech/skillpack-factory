from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fertilizer-npk-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the fertilizer product amount per row as the target pure nutrient amount divided by the "
            "fertilizer content ratio, exactly, rounded half-up, appended as a new column of the shared table.")
GOVDE = (
    "Her satırda tek bir besin için hedef saf besin miktarını (H, `nutrient_column`) gübrenin o besin içerik "
    "oranına (r, `content_column`) böler ve gerekli gübre (ticari ürün) miktarını G = H / r olarak "
    "`output_column` adıyla tablonun en sonuna ekler. Kaynak: gübre derecesinin (garanti edilen analiz) genel "
    "tanımı; etiketteki N-P₂O₅-K₂O değerleri ürün ağırlığının yüzdesidir. Kamu malı dayanak: USDA NRCS "
    "Conservation Practice Standard 590 \"Nutrient Management\"; yalnız tanım ve formül alınmıştır. Hiçbir "
    "gübre tavsiye tablosu, bitki ihtiyacı ya da gübre içerik değeri gömülmez.\n\n"
    "Girdi: `table`, `nutrient_column`, `content_column`, `output_column`, `decimals` (0–8 tam sayı); beşi de "
    "zorunlu, başka alan yok; `nutrient_column` ile `content_column` farklıdır.\n\n"
    "- Bir satır = bir besin için bir gübre. Birden çok gübreyle optimizasyon, üç besini birlikte karşılama, yan "
    "besin katkısı ve karışım hesabı yoktur. Alan çarpanı ve birim dönüşümü yoktur; sonuç hedefin birimindedir. "
    "Hedef ile oran aynı biçimde (oksit ya da element) verilmelidir; dönüşüm yapılmaz, besin adı okunmaz.\n"
    "- H: ondalık metin, H ≥ 0 (`0`, `-0` geçerli; sonuç sıfır). Negatif geçersiz.\n"
    "- r: ondalık metin, **oran olarak, yüzde değil** (%46 → `0.46`); 0 < r ≤ 1. `0`, `-0`, negatif ve 1'den "
    "büyük (ör. yüzde yazımı `46`) geçersiz; `1` geçerli; `%` işareti geçersiz.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli; boş, "
    "boşluklu, `+`, `.46`, `46.`, virgül, binlik ayraç, `%` ve üslü gösterim geçersiz; varsayılan yok).\n"
    "- Hesap kesin; G, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman "
    "tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz). Yuvarlanmış sonucun tam "
    "kısmı 32 basamağı aşarsa (≥ 10^32, yuvarlamayla ulaşma dahil) girdi geçersizdir.\n"
    "- Girdi sütunları ve hücreleri değişmeden kalır; satır sırası değişmez; aynı değerli satırlar ayrı ayrı "
    "hesaplanır. Adı geçmeyen sütunlar denetlenmez.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma ve normalleştirme yok; "
    "yalnız boşluktan oluşan ad boş sayılmaz; `\"\"` her alanda geçersiz); iki girdi sütunu tabloda vardır; "
    "`output_column` tabloda yoktur; her satır başlık genişliğindedir. Satırsız tablo: `decimals` ve adlar "
    "denetlenir, yalnız `output_column` adı eklenir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "nutrient_column", "content_column", "output_column", "decimals"],
    "description": "Tablo, hedef saf besin sütunu, içerik oranı sütunu, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "nutrient_column": SUTUN_ADI, "content_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["mixed-nutrients", "single-fertilizer"]
SINIRLAR = ["content-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "target-zero"]
UCLAR = ["column-name-exact", "equal-decimal-forms", "half-up-tie", "negative-zero", "not-a-tie",
         "untouched-columns"]
KAPSAM = {
    "mixed-nutrients": "Dört parsel, üç ayrı besin (N, P2O5, K2O) ve sıfır hedef; her satır kendi oranıyla bölünür.",
    "single-fertilizer": "Aynı gübre (üre, oran 0.46) birkaç parselde farklı hedeflerle; `decimals` 1.",
    "content-range": "Oran `1`, `1.00000000`, `0.99999999` ve `0.00000001` geçerli; `0`, `-0`, `-0.46`, "
                     "`1.00000001` ve yüzde yazımı `46` INVALID_INPUT.",
    "target-zero": "Hedef `0`, `-0`, `-0.0` geçerli ve sonuç sıfır; en küçük pozitif `0.00000001` hesaplanır; "
                   "`-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT, "
                      "9 satırsız tabloda da.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli (büyük hedef, oran 1 ya da 0.00000001); bölmeyle ya da "
                          "yuvarlamayla 10^32'ye ulaşan sonuç INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hedef ve oran kesin bölünür; 9 kesir basamağı hedefte ya da oranda "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` adı eklenir; aynı girdi sütunu adı, bilinmeyen sütun ve "
               "tabloda var olan `output_column` yine INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.25 → `1.3`, 0.005 → `0.01`, 0.025 → `0.03`, 12.5 → `13`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan bölümler (`0.12499999`, `0.12500001`) ve devirli bölümler "
                 "(20/3, 4/3) en yakına.",
    "negative-zero": "Hedef `-0` ve `-0.00000000` sonucu `0.00` yazılır, `-0.00` değil; hücre `-0` kalır.",
    "equal-decimal-forms": "`012`, `0.460`, `06.0`, `00.5` gibi yazımlar sayısal değeriyle bölünür; hücreler "
                           "olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, sayı olmayan ve virgüllü metin taşınır; yinelenen "
                         "parsel satırları ayrı ayrı hesaplanır.",
    "column-name-exact": "Yalnız boşluktan oluşan ad girdi ve çıkış sütunu olarak geçerli; `Oran` ile `oran` ayrı "
                         "addır; harf farkıyla eşleşmeyen ad INVALID_INPUT.",
}
ORNEK_GECERLI = "mixed-nutrients"
ORNEK_GECERSIZ = "content-percent"
OGRETI = ("Gübre derecesi ürün ağırlığındaki besin oranıdır; gereken ürün miktarı hedef saf besin miktarının bu "
          "orana bölümüdür. Oran yüzde değil oran olarak verilir; 1'den büyük oran (yüzde yazımı) ve sıfır oran "
          "geçersizdir. Bölüm kesin kesir olarak hesaplanır ve yalnız sonda bir kez `half_up` ile istenen kesir "
          "basamağına yuvarlanır; tek bir kurala uymayan hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Gübre derecesi tanımı (garanti edilen analiz; ürün miktarı = besin miktarı / içerik oranı) ve kamu malı "
          "dayanak USDA NRCS Conservation Practice Standard 590 \"Nutrient Management\"; yalnız tanım ve formül. "
          "Yuvarlama: IEEE 754-2008 roundTiesToAway tanımı ondalık basamağa uygulanmış. Beklenen sonuçlar beceri "
          "koşusundan önce elle uzun bölmeyle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "kesin bölüm ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin bölüm G = H / r (kesir ya da uzun bölme), sonra `decimals` basamağından sonraki kalan
yarıyla karşılaştırılarak `half_up` yuvarlanır (tam yarıda sıfırdan uzağa). Sonuç tam `decimals` kesir basamağıyla
yazılır; `decimals` 0 ise nokta yok. Çıkış: girdi tablosu aynen + sonda `output_column`.

Varsayımlar ve notlar (sözleşme bu noktalarda vektörle sınanamıyor ya da sessiz):
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı. Metin `"2"` vektörle sınandı.
- JSON'da yinelenen anahtar `INVALID_JSON`'dur (standart §5.2); vektör nesnesiyle ifade edilemediği için yazılmadı.
- Sözleşmede satır sayısı ya da tablo boyutu için ayrı bir sınır yok; yalnız standardın 65536 bayt girdi sınırı
  geçerli. Bu nokta vektörle sınanmadı.

## mixed-nutrients
Sözleşme Örnek 1. decimals 2.
P1 12 / 0.46 = 1200/46 = 600/23 = 26.08695… → 3. basamak 6 ≥ 5 → 26.09.
P2 6 / 0.18 = 600/18 = 100/3 = 33.333… → 33.33.
P3 10 / 0.5 = 20 → 20.00. P4 0 / 0.21 = 0 → 0.00.

## single-fertilizer
Üre oranı 0.46, decimals 1.
A 9.2 / 0.46 = 920/46 = 20 → 20.0. B 23 / 0.46 = 2300/46 = 50 → 50.0. C 4.6 / 0.46 = 10 → 10.0.
D 15 / 0.46 = 1500/46 = 750/23 = 32.6086… → 2. basamak 0 < 5 → 32.6.

## content-range
decimals 2. 25 / 1 = 25 → 25.00. 3 / 1.00000000 = 3 → 3.00. 0.99999999 / 0.99999999 = 1 → 1.00.
0.00000001 / 0.00000001 = 1 → 1.00.
Oran `0`, `-0` (sıfır; 0 < r gerekir), `-0.46` (negatif), `1.00000001` (> 1) ve `46` (yüzde yazımı, > 1) →
INVALID_INPUT. Her geçersiz vektörde diğer satırlar geçerlidir; tek hücre bütün girdiyi düşürür.

## target-zero
decimals 8, oran 0.5. 0 / 0.5 = 0 → 0.00000000. -0 → 0 → 0.00000000. -0.0 → 0 → 0.00000000.
0.00000001 / 0.5 = 0.00000002 → 0.00000002. Hedef `-0.00000001` (negatif, sıfırın hemen altı) →
INVALID_INPUT.

## decimals-range
decimals 0 (Sözleşme Örnek 2): 5 / 0.4 = 12.5 → tam yarı → 13; 3 / 0.33 = 300/33 = 100/11 = 9.0909… → 9;
25 / 1 = 25. Nokta yazılmaz.
decimals 8: 1 / 0.3 = 10/3 = 3.33333333|33… → 3.33333333; 2 / 0.3 = 20/3 = 6.66666666|66… → 6.66666667;
1 / 0.7 = 10/7 = 1.42857142|857… → 9. basamak 8 → 1.42857143.
decimals 9, -1 (şema aralığı dışı) ve metin "2" (JSON tam sayısı değil) → INVALID_INPUT; 9 satırsız
tabloda da INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. decimals 0.
N / 1 = N → N (32 basamak, geçerli).
999999999999999999999999.99999999 (24 dokuz, nokta, 8 dokuz) / 0.00000001 = bu değer × 10^8 = N → N.
1 ve 24 sıfır (10^24) / 0.00000001 = 10^32 → 33 basamak → INVALID_INPUT.
N.5 / 1 = N.5 → half_up → N + 1 = 10^32 → 33 basamak → INVALID_INPUT (yuvarlamayla ulaşma).

## fraction-digits-max
decimals 8. 0.00000001 / 0.00000003 = 1/3 → 0.33333333. 0.12345678 / 1 → 0.12345678.
0.00000003 / 0.00000007 = 3/7 = 0.42857142|857… → 0.42857143.
Hedef `1.000000001` (9 kesir basamağı) ve oran `0.460000001` → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [h, r], rows [], decimals 2, output g → columns [h, r, g], rows [].
Satırsız tabloda nutrient_column = content_column = h, bilinmeyen sütun (x) ve output_column = r (zaten var) →
INVALID_INPUT.

## half-up-tie
decimals 1: 1 / 0.8 = 1.25 → tam yarı → 1.3 (Sözleşme Örnek 2; half_even olsaydı 1.2).
decimals 2: 0.001 / 0.2 = 0.005 → 0.01; 0.0025 / 0.5 = 0.005 → 0.01; 0.0125 / 0.5 = 0.025 → 0.03.
Tamsayıya yarı (12.5 → 13) decimals-range vektöründedir.

## not-a-tie
decimals 2, oran 1: 0.12499999 → yarının altında → 0.12; 0.12500001 → yarının üstünde → 0.13.
2 / 0.3 = 20/3 = 6.666… → 6.67; 1 / 0.75 = 4/3 = 1.333… → 1.33.

## negative-zero
decimals 2. Hedef -0 / 0.46 = 0 → 0.00. -0.00000000 / 1 = 0 → 0.00. Hücreler `-0` ve `-0.00000000` kalır.

## equal-decimal-forms
decimals 2. `012` / `0.460` = 12 / 0.46 = 600/23 → 26.09. `06.0` / `00.5` = 6 / 0.5 = 12 → 12.00.
`7.50` / `0.210` = 7.5 / 0.21 = 750/21 = 250/7 = 35.714… → 35.71. Hücreler olduğu gibi kalır.

## untouched-columns
decimals 2. not sütununda "", "abc", "1,5" denetlenmez ve taşınır. P1 iki kez: 12 / 0.46 → 26.09, ikisi de ayrı
satır. P2 50 / 0.18 = 5000/18 = 2500/9 = 277.777… → 277.78.

## column-name-exact
Tablo [" ", "oran"], nutrient_column " " (yalnız boşluk, tabloda birebir var), output_column "Oran" (tabloda yok,
`oran`'dan farklı ad): 10 / 0.5 = 20 → decimals 0 → 20.
Tablo ["hedef ", "r"], nutrient_column "hedef " (sondaki boşlukla birebir), output_column " " (tabloda yok):
3 / 0.75 = 4 → decimals 1 → 4.0.
Tablo ["Hedef", "oran"] ile nutrient_column "hedef" (harf farkı) → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, hedef="h", oran="r", cikti="g", ondalik=2):
    return {"table": tablo, "nutrient_column": hedef, "content_column": oran, "output_column": cikti,
            "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
HR = ["h", "r"]
HRG = ["h", "r", "g"]
N = "9" * 32
ORNEK1 = [["P1", "N", "12", "0.46"], ["P2", "P2O5", "6", "0.18"], ["P3", "K2O", "10", "0.5"], ["P4", "N", "0", "0.21"]]
URE = [["A", "9.2", "0.46"], ["B", "23", "0.46"], ["C", "4.6", "0.46"], ["D", "15", "0.46"]]
ORAN_SINIR = [["25", "1"], ["3", "1.00000000"], ["0.99999999", "0.99999999"], ["0.00000001", "0.00000001"]]
HEDEF_SIFIR = [["0", "0.5"], ["-0", "0.5"], ["-0.0", "0.5"], ["0.00000001", "0.5"]]
ONDALIK0 = [["5", "0.4"], ["3", "0.33"], ["25", "1"]]
ONDALIK8 = [["1", "0.3"], ["2", "0.3"], ["1", "0.7"]]
BUYUK = [[N, "1"], ["9" * 24 + "." + "9" * 8, "0.00000001"]]
KESIR8 = [["0.00000001", "0.00000003"], ["0.12345678", "1"], ["0.00000003", "0.00000007"]]
YARI = [["0.001", "0.2"], ["0.0025", "0.5"], ["0.0125", "0.5"]]
YARI_DEGIL = [["0.12499999", "1"], ["0.12500001", "1"], ["2", "0.3"], ["1", "0.75"]]
EKSI_SIFIR = [["-0", "0.46"], ["-0.00000000", "1"]]
BICIM = [["012", "0.460"], ["06.0", "00.5"], ["7.50", "0.210"]]
DOKUNMA = [["P1", "", "12", "0.46"], ["P1", "abc", "12", "0.46"], ["P2", "1,5", "50", "0.18"]]
GECERLI_TEK = [["10", "0.5"]]


def KOT(hedef=None, oran=None):
    """Tek hücresi bozuk iki satırlı tablo: ilk satır geçerli, ikinci satırda verilen hedef ya da oran."""
    return T(HR, [["12", "0.46"], [hedef or "10", oran or "0.5"]])


VEKTORLER = [
    # bölümler
    {"id": "mixed-nutrients", "case": "typical", "covers": ["mixed-nutrients"], "oracle": "mixed-nutrients",
     "input": G(T(["parsel", "besin", "hedef", "oran"], ORNEK1), "hedef", "oran", "gubre", 2),
     "expected": SONUC(["parsel", "besin", "hedef", "oran", "gubre"],
                       EK(ORNEK1, ["26.09", "33.33", "20.00", "0.00"]))},
    {"id": "single-fertilizer", "case": "typical", "covers": ["single-fertilizer"], "oracle": "single-fertilizer",
     "input": G(T(["parsel", "n_hedef", "ure_n"], URE), "n_hedef", "ure_n", "ure_kg", 1),
     "expected": SONUC(["parsel", "n_hedef", "ure_n", "ure_kg"], EK(URE, ["20.0", "50.0", "10.0", "32.6"]))},
    # sınırlar: oran
    {"id": "content-range-valid", "case": "boundary", "covers": ["content-range"], "oracle": "content-range",
     "input": G(T(HR, ORAN_SINIR)),
     "expected": SONUC(HRG, EK(ORAN_SINIR, ["25.00", "3.00", "1.00", "1.00"]))},
    {"id": "content-zero", "case": "invalid", "covers": ["content-range"], "oracle": "sozlesme",
     "input": G(KOT(oran="0"))},
    {"id": "content-negative-zero", "case": "invalid", "covers": ["content-range"], "oracle": "sozlesme",
     "input": G(KOT(oran="-0"))},
    {"id": "content-negative", "case": "invalid", "covers": ["content-range"], "oracle": "sozlesme",
     "input": G(KOT(oran="-0.46"))},
    {"id": "content-above-one", "case": "invalid", "covers": ["content-range"], "oracle": "sozlesme",
     "input": G(KOT(oran="1.00000001"))},
    {"id": "content-percent", "case": "invalid", "covers": ["content-range"], "oracle": "sozlesme",
     "input": G(KOT(oran="46"))},
    # sınırlar: hedef
    {"id": "target-zero", "case": "boundary", "covers": ["negative-zero", "target-zero"], "oracle": "target-zero",
     "input": G(T(HR, HEDEF_SIFIR), ondalik=8),
     "expected": SONUC(HRG, EK(HEDEF_SIFIR, ["0.00000000", "0.00000000", "0.00000000", "0.00000002"]))},
    {"id": "target-negative-tiny", "case": "invalid", "covers": ["target-zero"], "oracle": "sozlesme",
     "input": G(KOT(hedef="-0.00000001"))},
    # sınırlar: decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": G(T(HR, ONDALIK0), ondalik=0),
     "expected": SONUC(HRG, EK(ONDALIK0, ["13", "9", "25"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(T(HR, ONDALIK8), ondalik=8),
     "expected": SONUC(HRG, EK(ONDALIK8, ["3.33333333", "6.66666667", "1.42857143"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(HR, GECERLI_TEK), ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(HR, GECERLI_TEK), ondalik=-1)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(HR, []), ondalik=9)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(HR, GECERLI_TEK), ondalik="2")},
    # sınırlar: 32 tam basamak
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(HR, BUYUK), ondalik=0),
     "expected": SONUC(HRG, EK(BUYUK, [N, N]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(HR, [["1" + "0" * 24, "0.00000001"]]), ondalik=0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(T(HR, [[N + ".5", "1"]]), ondalik=0)},
    # sınırlar: 8 kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": G(T(HR, KESIR8), ondalik=8),
     "expected": SONUC(HRG, EK(KESIR8, ["0.33333333", "0.12345678", "0.42857143"]))},
    {"id": "fraction-digits-over-target", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(KOT(hedef="1.000000001"), ondalik=8)},
    {"id": "fraction-digits-over-content", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": G(KOT(oran="0.460000001"), ondalik=8)},
    # sınırlar: satırsız tablo
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(HR, [])), "expected": SONUC(HRG, [])},
    {"id": "no-rows-same-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(HR, []), "h", "h")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(HR, []), "h", "x")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G(T(HR, []), cikti="r")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(HR, [["1", "0.8"]]), ondalik=1), "expected": SONUC(HRG, [["1", "0.8", "1.3"]])},
    {"id": "half-up-tie-hundredths", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(HR, YARI)), "expected": SONUC(HRG, EK(YARI, ["0.01", "0.01", "0.03"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": G(T(HR, YARI_DEGIL)), "expected": SONUC(HRG, EK(YARI_DEGIL, ["0.12", "0.13", "6.67", "1.33"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": G(T(HR, EKSI_SIFIR)), "expected": SONUC(HRG, EK(EKSI_SIFIR, ["0.00", "0.00"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G(T(HR, BICIM)), "expected": SONUC(HRG, EK(BICIM, ["26.09", "12.00", "35.71"]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": G(T(["parsel", "not", "h", "r"], DOKUNMA)),
     "expected": SONUC(["parsel", "not", "h", "r", "g"], EK(DOKUNMA, ["26.09", "26.09", "277.78"]))},
    {"id": "column-name-blank-and-case", "case": "edge", "covers": ["column-name-exact"],
     "oracle": "column-name-exact", "input": G(T([" ", "oran"], GECERLI_TEK), " ", "oran", "Oran", 0),
     "expected": SONUC([" ", "oran", "Oran"], [["10", "0.5", "20"]])},
    {"id": "column-name-trailing-space", "case": "edge", "covers": ["column-name-exact"],
     "oracle": "column-name-exact", "input": G(T(["hedef ", "r"], [["3", "0.75"]]), "hedef ", "r", " ", 1),
     "expected": SONUC(["hedef ", "r", " "], [["3", "0.75", "4.0"]])},
    {"id": "column-name-case-mismatch", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": G(T(["Hedef", "oran"], GECERLI_TEK), "hedef", "oran")},
    # önkoşullar ve şema
    {"id": "content-percent-sign", "case": "invalid", "oracle": "sozlesme", "input": G(KOT(oran="46%"))},
    {"id": "target-empty", "case": "invalid", "oracle": "sozlesme", "input": G(T(HR, [["12", "0.46"], ["", "0.5"]]))},
    {"id": "output-empty-name", "case": "invalid", "oracle": "sozlesme", "input": G(T(HR, GECERLI_TEK), cikti="")},
    {"id": "missing-output", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G(T(HR, GECERLI_TEK)).items() if k != "output_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(HR, GECERLI_TEK)), "area_column": "alan"}},
]
