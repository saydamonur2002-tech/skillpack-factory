from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "rebalance-trades"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each asset's target value, rebalancing trade amount and side (buy, sell, hold) from current "
            "values, target weights and a cash contribution, exactly, as three new columns of the shared table.")
GOVDE = (
    "Her satır bir varlıktır. Mevcut değerler, hedef ağırlıklar ve eklenen ya da çekilen paradan (`contribution`) "
    "her varlığın hedef değerini, yeniden dengeleme işlem tutarını ve işlem yönünü hesaplar; "
    "`target_value_column`, `trade_column` ve `side_column` adlı üç yeni sütunu tablonun sonuna ekler. Diğer "
    "sütunlar, hücreler ve satır sırası değişmez. Kaynak: genel portföy aritmetiği.\n\n"
    "Girdi: `table`, `asset_column`, `value_column`, `weight_column`, `contribution` (ondalık metin), "
    "`target_value_column`, `trade_column`, `side_column`, `decimals` (0–8 JSON tam sayısı); dokuz alan da "
    "zorunludur, başka alan yoktur.\n\n"
    "- T = Σ mevcut değer + `contribution`; hedefᵢ = wᵢ × T; işlemᵢ = hedefᵢ − mevcutᵢ. Eksi `contribution` "
    "çekiştir. Değerler tek para biriminde; kur çevirisi yoktur. İşlem tutarı para birimi cinsindendir, adet "
    "değildir.\n"
    "- Hesap kesin kesirle yapılır. Hedef ve işlem, kesin değerlerinden ayrı ayrı `decimals` kesir basamağına "
    "`half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar basamakla yazılır (`decimals` 0 ise nokta "
    "yok); `-0` yazılmaz. İşlem, yuvarlanmış hedeften çıkarılarak bulunmaz.\n"
    "- Yön yazılan işlemden belirlenir: > 0 `al`, < 0 `sat`, = 0 `tut`. Yuvarlama farkı dağıtılmaz ve "
    "düzeltilmez.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Adlar "
    "birebir dizgidir (kırpma yok, harf duyarlı). Üç girdi sütunu tabloda vardır ve birbirinden farklıdır; üç yeni "
    "sütun tabloda yoktur ve birbirinden farklıdır. Bütün hücreler metindir; her satır başlık genişliğindedir. "
    "Varlık kimliği `\"\"` olamaz ve kimlikler birbirinden farklıdır. Mevcut değer ≥ 0. Ağırlık kesir olarak "
    "0 ≤ w ≤ 1 ve ağırlıkların kesin toplamı tam 1'dir (normalleştirme yok). T > 0. Satırsız tablo geçersizdir. "
    "Yazılacak bir değer 32 tam basamağı aşarsa bütün girdi geçersizdir. Kurala uymayan tek bir hücre ya da alan "
    "bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: komisyon, vergi, kayma, en küçük işlem eşiği, tolerans bandı, lot büyüklüğü, fiyat ve adet, "
    "kesirli pay, nakit tamponu, açığa satış, işlem sıralaması. Beceri yalnız tutar hesaplar; emir vermez, hiçbir "
    "sisteme bağlanmaz. Yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; hedef "
    "ağırlıkları kullanıcı belirler.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "asset_column", "value_column", "weight_column", "contribution", "target_value_column",
                 "trade_column", "side_column", "decimals"],
    "description": "Tablo, varlık, mevcut değer ve hedef ağırlık sütunları, eklenen ya da çekilen para, üç yeni "
                   "sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "asset_column": SUTUN_ADI, "value_column": SUTUN_ADI, "weight_column": SUTUN_ADI,
        "contribution": _ONDALIK,
        "target_value_column": SUTUN_ADI, "trade_column": SUTUN_ADI, "side_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["contribution-negative", "contribution-positive", "contribution-zero"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "row-count", "total-positive",
            "value-non-negative", "weight-range", "weights-sum-one"]
UCLAR = ["equal-decimal-forms", "exact-names", "half-up-tie", "independent-rounding", "rounded-zero-hold",
         "rounding-drift", "unchecked-columns"]
KAPSAM = {
    "contribution-positive": "Yeni para eklenir (T = Σ değer + katkı); boş portföye ilk yatırımda bütün "
                             "işlemler `al`.",
    "contribution-negative": "Para çekilir (eksi katkı); çekiş birden çok varlıkta satışla karşılanır.",
    "contribution-zero": "Katkı `0`: yalnız ağırlık düzeltmesi, işlemler toplamı sıfır.",
    "weights-sum-one": "`0.33333333`, `0.33333333`, `0.33333334` kesin 1 ve geçerli; toplam `0.99999999` ve "
                       "`1.00000001` INVALID_INPUT.",
    "weight-range": "Ağırlık `0` ve `1` geçerli; `-0.00000001` ve `1.00000001` (toplam 1 kalsa da) INVALID_INPUT.",
    "total-positive": "T = 0.00000001 geçerli; T = 0 ve T = -0.00000001 INVALID_INPUT.",
    "value-non-negative": "Mevcut değer `0`, `-0` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı hedef ve işlem (eksi de) geçerli; 33 basamaklı T yazılmadığı için "
                          "sınırlanmaz; toplamayla ya da `half_up` yuvarlamayla 33 basamaklı hedef INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer, ağırlık ve katkı kesin hesaplanır; 9 kesir basamaklı değer ya "
                           "da katkı INVALID_INPUT.",
    "row-count": "Tek satır (ağırlık `1`) geçerli; satırsız tablo INVALID_INPUT.",
    "half-up-tie": "Hedef ve işlem tam yarıda sıfırdan uzağa: 2.125 → 2.13, 1.125 → 1.13, -1.125 → -1.13, "
                   "-50.75 → -50.8, 15.5 → 16, -4.5 → -5.",
    "independent-rounding": "İşlem kesin işlemden yuvarlanır: hedef 0.01, değer 0.005 → işlem `0.01` `al` "
                            "(yuvarlanmış hedef − yuvarlanmış değer `0.00` verirdi).",
    "rounded-zero-hold": "Kesin işlem ±0.004 → `0.00` `tut` (eksi sıfır yazılmaz); ±0.005 → `±0.01`.",
    "rounding-drift": "Dört varlığın her biri 1/2 → `1`: yazılan işlemler toplamı 4, katkı 2; fark düzeltilmez.",
    "exact-names": "Yalnız boşluktan oluşan sütun adı ve kimlik geçerli; `Deger` ≠ `deger`, `a` ≠ `A`, `deger ` ≠ "
                   "`deger`.",
    "equal-decimal-forms": "`0100.50`, `-0`, `0.50`, `00.5` ve katkı `-0` sayısal değeriyle hesaplanır; hücreler "
                           "aynen kalır.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki `abc`, `-`, boş metin denetlenmez, aynen kopyalanır.",
}
ORNEK_GECERLI = "deposit"
ORNEK_GECERSIZ = "weights-sum-below"
OGRETI = ("Toplam değer mevcut değerler toplamına katkı eklenerek bulunur; her varlığın hedefi ağırlığı ile toplamın "
          "kesin çarpımıdır, işlem hedef ile mevcut değerin kesin farkıdır. Hedef ve işlem ayrı ayrı, yalnız sonda "
          "yuvarlanır; yön yazılan işlemin işaretidir. Ağırlıklar tam 1 etmiyorsa beceri normalleştirmez, girdiyi "
          "reddeder. Beceri emir vermez, yalnız tutar hesaplar.")
KAYNAK = ("Genel portföy aritmetiği (kamuya açık tanım): toplam = Σ mevcut değer + katkı, hedef = ağırlık × toplam, "
          "işlem = hedef − mevcut. Yuvarlama: IEEE 754-2008 roundTiesToAway tanımı ondalık basamağa uygulanmış. "
          "Beklenen değerler beceri koşusundan önce elle hesaplandı; ayrıca yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile kesin toplam, çarpım ve fark karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce ağırlıkların kesin toplamı (1 mi), sonra T = Σ değer + katkı, hedef = w × T, işlem =
hedef − değer, hepsi kesin. Sonra hedef ve işlem ayrı ayrı `decimals` basamağında kesilen kısım yarıyla
karşılaştırılarak `half_up` yuvarlandı (tam yarıda sıfırdan uzağa). Yön yazılan işlemin işaretidir.
Her vektörde yeni sütunlar en sona hedef, işlem, yön sırasıyla eklenir.

Varsayımlar ve notlar (sözleşmenin sessiz kaldığı noktalara vektör yazılmadı):
- T yazılmayan bir ara değerdir; 32 tam basamak sınırı yalnız yazılan hedef ve işleme uygulanır
  ("yazılacak herhangi bir değer"). `total-over-32-unwritten` vektörü buna dayanır.
- 1'den büyük bir ağırlık tek başına sınanamaz: diğer ağırlıklar ≥ 0 iken toplam 1'i aşar. `weight-above-one`
  vektöründe `1.00000001` ile `-0.00000001` toplamı 1'dir; girdi her iki ağırlık yüzünden de geçersizdir.
- Yeni sütun adı olarak `""` sözleşmede açıkça yasaklanmıyor (ortak tablo adları boş olmayan metindir); şema
  `minLength` 1 ister; vektör yazılmadı.
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazılır ve `2.0` → `2` olur,
  girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir.

## deposit
Ağırlık 0.55 + 0.35 + 0.10 = 1. Σ değer 45000.50 + 30000 + 4999.50 = 80000; T = 85000.
HISSE-TR: hedef 0.55 × 85000 = 46750 → 46750.00; işlem 46750 − 45000.50 = 1749.50 → al.
TAHVIL: hedef 0.35 × 85000 = 29750 → 29750.00; işlem 29750 − 30000 = −250 → -250.00 sat.
ALTIN: hedef 0.10 × 85000 = 8500 → 8500.00; işlem 8500 − 4999.50 = 3500.50 → al.
İşlemler toplamı 1749.50 − 250 + 3500.50 = 5000 = katkı. `not` sütunu (`x`, boş, `-`) aynen kalır.

## new-portfolio
Değerler 0, 0; katkı 1000; T = 1000. decimals 0: F1 hedef 700, işlem 700 al; F2 hedef 300, işlem 300 al.

## withdrawal
Ağırlık 0.5 + 0.3 + 0.2 = 1. T = 6000 + 3000 + 1000 − 2000 = 8000.
A: 4000 − 6000 = −2000 sat. B: 2400 − 3000 = −600 sat. C: 1600 − 1000 = 600 al. Toplam −2000 = katkı.

## zero-contribution
T = 1234.56 + 765.44 = 2000. K1: 0.6 × 2000 = 1200; 1200 − 1234.56 = −34.56 sat.
K2: 0.4 × 2000 = 800; 800 − 765.44 = 34.56 al.

## weights-sum-exact
Ağırlık 0.33333333 + 0.33333333 + 0.33333334 = 1 (kesin). T = 100 + 200 + 300 + 0 = 600. decimals 4.
Hedefler 0.33333333 × 600 = 199.999998 (kalan 98 ≥ yarı) → 200.0000; 0.33333334 × 600 = 200.000004 → 200.0000.
İşlemler: 199.999998 − 100 = 99.999998 → 100.0000 al; 199.999998 − 200 = −0.000002 → 0.0000 tut;
200.000004 − 300 = −99.999996 → -100.0000 sat.
Geçersiz: 3 × 0.33333333 = 0.99999999; 0.33333333 + 0.33333333 + 0.33333335 = 1.00000001.

## weight-zero-and-one
Ağırlık 1, 0, 0. T = 500 + 300 + 0 + 200 = 1000. A: hedef 1000.00, işlem 500.00 al. B: hedef 0.00, işlem
-300.00 sat. C: hedef 0.00, işlem 0 → 0.00 tut.
Geçersiz: −0.00000001 + 0.5 + 0.50000001 = 1 ama bir ağırlık eksi. 1.00000001 + (−0.00000001) = 1 ama
ağırlıklar [0, 1] dışında.

## total-minimum
Σ değer 150; katkı −149.99999999; T = 0.00000001. decimals 8.
Hedef 0.5 × 0.00000001 = 0.000000005 (9. basamak tam 5) → 0.00000001.
A işlem 0.000000005 − 100 = −99.999999995 → sıfırdan uzağa -100.00000000 sat.
B işlem 0.000000005 − 50 = −49.999999995 → -50.00000000 sat.
Geçersiz: katkı −150 (T = 0), −150.00000001 (T = −0.00000001).

## value-zero-forms
Değerler 0, −0, 0.00000001; katkı 100; T = 100.00000001. decimals 8.
A: hedef 0.5 × T = 50.000000005 → 50.00000001; işlem aynı → 50.00000001 al.
B: hedef 0.25 × T = 25.0000000025 → 25.00000000; işlem 25.0000000025 − 0 → 25.00000000 al.
C: hedef 25.00000000; işlem 25.0000000025 − 0.00000001 = 24.9999999925 → 24.99999999 al.
Geçersiz: değer −0.00000001.

## decimals-zero
T = 10 + 20 + 1 = 31. Hedef 0.5 × 31 = 15.5 → 16 (iki satır). A işlem 15.5 − 10 = 5.5 → 6 al.
B işlem 15.5 − 20 = −4.5 → -5 sat. Nokta yazılmaz.
Geçersiz: decimals 9 ve −1.

## integer-digits-32
N = 32 tane 9. Ağırlık A 0, B 1; T = N + 0 + 0 = N. decimals 2.
A: hedef 0.00; işlem −N → -N.00 sat. B: hedef N.00; işlem N.00 al. 32 tam basamak sığar.

## total-over-32-unwritten
Değerler N, 0; katkı N; T = 2N (33 basamak, yazılmaz). Ağırlık 0.5, 0.5: hedefler N. decimals 0.
A: hedef N, işlem 0 tut. B: hedef N, işlem N al.

## integer-digits-over
Değer N, ağırlık 1, katkı 1: hedef 10^32 (33 basamak) → INVALID_INPUT.
Değer N.5, ağırlık 1, katkı 0, decimals 0: hedef N.5 → half_up → 10^32 → INVALID_INPUT (işlem 0 olsa da).

## fraction-digits-eight
Değerler 0.00000001, 0.00000003; ağırlıklar 0.50000001 + 0.49999999 = 1; katkı 0.00000002;
T = 0.00000006. decimals 8.
A: hedef 0.50000001 × 6×10⁻⁸ = 3×10⁻⁸ + 6×10⁻¹⁶ → 0.00000003; işlem 2×10⁻⁸ + 6×10⁻¹⁶ → 0.00000002 al.
B: hedef 0.49999999 × 6×10⁻⁸ = 3×10⁻⁸ − 6×10⁻¹⁶ → 0.00000003; işlem −6×10⁻¹⁶ → 0.00000000 tut
(kesin işlem sıfır değil ama yuvarlanmışı sıfır; eksi sıfır yazılmaz).
Geçersiz: değer 1.000000001; katkı 0.000000001 (9 kesir basamağı).

## single-row
Tek satır, ağırlık 1. T = 250.75 − 50.75 = 200. decimals 1. Hedef 200.0.
İşlem 200 − 250.75 = −50.75 → 1. basamakta kalan tam yarı → sıfırdan uzağa -50.8 sat.
Geçersiz: satırsız tablo.

## half-up-tie
T = 1 + 3.25 = 4.25. Hedef 0.5 × 4.25 = 2.125 → 2.13 (iki satır).
A işlem 2.125 − 1 = 1.125 → 1.13 al. B işlem 2.125 − 3.25 = −1.125 → -1.13 sat.

## independent-rounding
T = 0.005 + 0.015 = 0.02. Hedef 0.5 × 0.02 = 0.01 → 0.01.
A işlem 0.01 − 0.005 = 0.005 → 0.01 al. (Yuvarlanmış hedef 0.01 − yuvarlanmış değer 0.01 = 0.00 tut olurdu; yanlış.)
B işlem 0.01 − 0.015 = −0.005 → -0.01 sat.

## rounded-zero-hold
T = 10.004 + 9.996 + 10.005 + 9.995 = 40. Hedef 0.25 × 40 = 10 → 10.00.
A: −0.004 → 0.00 tut. B: 0.004 → 0.00 tut. C: −0.005 → -0.01 sat. D: 0.005 → 0.01 al.

## rounding-drift
Dört varlık, değer 0, ağırlık 0.25; katkı 2; T = 2. Her hedef 0.5 → 1; her işlem 0.5 → 1 al.
Yazılan işlemler toplamı 4, katkı 2 (fark 2 = 4 × ½ × 10⁰, izin verilen en büyük fark). Yazılan hedefler
toplamı 4, T = 2. Beceri düzeltmez.

## exact-names
Sütunlar ` ` (tek boşluk, kimlik), `Deger` (adı geçmez), `deger` (değer), `w`. Yeni sütunlar `DEGER`,
`deger ` (sonda boşluk; `deger`'den farklı), `Yon`. Kimlikler ` `, `a`, `A` birbirinden farklı.
T = 100 + 300 + 0 = 400. decimals 0.
` `: hedef 0.5 × 400 = 200; işlem 100 al. `a`: hedef 100; işlem −200 sat. `A`: hedef 100; işlem 100 al.
`Deger` sütunundaki `abc`, `-`, boş metin denetlenmez.

## equal-decimal-forms
Değerler `0100.50` = 100.5, `-0` = 0; ağırlıklar `0.50` + `00.5` = 1; katkı `-0` = 0. T = 100.5. decimals 1.
Hedef 0.5 × 100.5 = 50.25 → 50.3. A işlem 50.25 − 100.5 = −50.25 → -50.3 sat. B işlem 50.25 → 50.3 al.

## Diğer geçersizler
Yinelenen kimlik `A`; kimlik `""`; `side_column` tabloda var; `trade_column` = `side_column`;
`value_column` = `weight_column` (hücreler hem değer hem ağırlık olarak geçerli olsa da); adı geçmeyen sütunda
metin olmayan hücre (JSON sayısı 5); fazladan alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, katki, ondalik, varlik="k", deger="v", agirlik="w", hedef="hedef", islem="islem", yon="yon": {  # noqa: E731
    "table": tablo, "asset_column": varlik, "value_column": deger, "weight_column": agirlik,
    "contribution": katki, "target_value_column": hedef, "trade_column": islem, "side_column": yon,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
KVW = ["k", "v", "w"]
KVWS = ["k", "v", "w", "hedef", "islem", "yon"]
N = "9" * 32

YATIRIM = [["HISSE-TR", "45000.50", "0.55", "x"], ["TAHVIL", "30000", "0.35", ""], ["ALTIN", "4999.50", "0.10", "-"]]
YENI = [["F1", "0", "0.7"], ["F2", "0", "0.3"]]
CEKIS = [["A", "6000", "0.5"], ["B", "3000", "0.3"], ["C", "1000", "0.2"]]
SIFIR = [["K1", "1234.56", "0.6"], ["K2", "765.44", "0.4"]]
UCTE = [["A", "100", "0.33333333"], ["B", "200", "0.33333333"], ["C", "300", "0.33333334"]]
UC_UCLAR = [["A", "500", "1"], ["B", "300", "0"], ["C", "0", "0"]]
EN_AZ = [["A", "100", "0.5"], ["B", "50", "0.5"]]
SIFIR_DEGER = [["A", "0", "0.5"], ["B", "-0", "0.25"], ["C", "0.00000001", "0.25"]]
ONDALIK_SIFIR = [["A", "10", "0.5"], ["B", "20", "0.5"]]
TAM32 = [["A", N, "0"], ["B", "0", "1"]]
TAM32_T = [["A", N, "0.5"], ["B", "0", "0.5"]]
KESIR8 = [["A", "0.00000001", "0.50000001"], ["B", "0.00000003", "0.49999999"]]
TEK = [["TEK", "250.75", "1"]]
YARI = [["A", "1", "0.5"], ["B", "3.25", "0.5"]]
AYRI = [["A", "0.005", "0.5"], ["B", "0.015", "0.5"]]
TUT = [["A", "10.004", "0.25"], ["B", "9.996", "0.25"], ["C", "10.005", "0.25"], ["D", "9.995", "0.25"]]
KAYMA = [["A", "0", "0.25"], ["B", "0", "0.25"], ["C", "0", "0.25"], ["D", "0", "0.25"]]
ADLAR = [[" ", "abc", "100", "0.5"], ["a", "-", "300", "0.25"], ["A", "", "0", "0.25"]]
BICIM = [["A", "0100.50", "0.50"], ["B", "-0", "00.5"]]
GECERLI2 = [["A", "10", "0.5"], ["B", "20", "0.5"]]

VEKTORLER = [
    # bölümler
    {"id": "deposit", "case": "typical", "covers": ["contribution-positive", "unchecked-columns"],
     "oracle": "deposit",
     "input": B(T(["fon", "piyasa_degeri", "agirlik", "not"], YATIRIM), "5000", 2, "fon", "piyasa_degeri",
                "agirlik", "hedef_deger", "islem", "yon"),
     "expected": SONUC(["fon", "piyasa_degeri", "agirlik", "not", "hedef_deger", "islem", "yon"],
                       EK(YATIRIM, [["46750.00", "1749.50", "al"], ["29750.00", "-250.00", "sat"],
                                    ["8500.00", "3500.50", "al"]]))},
    {"id": "new-portfolio", "case": "typical", "covers": ["contribution-positive", "value-non-negative"],
     "oracle": "new-portfolio", "input": B(T(KVW, YENI), "1000", 0),
     "expected": SONUC(KVWS, EK(YENI, [["700", "700", "al"], ["300", "300", "al"]]))},
    {"id": "withdrawal", "case": "typical", "covers": ["contribution-negative"], "oracle": "withdrawal",
     "input": B(T(KVW, CEKIS), "-2000", 2),
     "expected": SONUC(KVWS, EK(CEKIS, [["4000.00", "-2000.00", "sat"], ["2400.00", "-600.00", "sat"],
                                        ["1600.00", "600.00", "al"]]))},
    {"id": "zero-contribution", "case": "typical", "covers": ["contribution-zero"], "oracle": "zero-contribution",
     "input": B(T(KVW, SIFIR), "0", 2),
     "expected": SONUC(KVWS, EK(SIFIR, [["1200.00", "-34.56", "sat"], ["800.00", "34.56", "al"]]))},
    # sınırlar
    {"id": "weights-sum-exact", "case": "boundary", "covers": ["rounded-zero-hold", "weights-sum-one"],
     "oracle": "weights-sum-exact", "input": B(T(KVW, UCTE), "0", 4),
     "expected": SONUC(KVWS, EK(UCTE, [["200.0000", "100.0000", "al"], ["200.0000", "0.0000", "tut"],
                                       ["200.0000", "-100.0000", "sat"]]))},
    {"id": "weights-sum-below", "case": "invalid", "covers": ["weights-sum-one"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "100", "0.33333333"], ["B", "200", "0.33333333"], ["C", "300", "0.33333333"]]),
                "0", 4)},
    {"id": "weights-sum-above", "case": "invalid", "covers": ["weights-sum-one"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "100", "0.33333333"], ["B", "200", "0.33333333"], ["C", "300", "0.33333335"]]),
                "0", 4)},
    {"id": "weight-zero-and-one", "case": "boundary", "covers": ["weight-range"], "oracle": "weight-zero-and-one",
     "input": B(T(KVW, UC_UCLAR), "200", 2),
     "expected": SONUC(KVWS, EK(UC_UCLAR, [["1000.00", "500.00", "al"], ["0.00", "-300.00", "sat"],
                                           ["0.00", "0.00", "tut"]]))},
    {"id": "weight-negative", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "1", "-0.00000001"], ["B", "1", "0.5"], ["C", "1", "0.50000001"]]), "0", 2)},
    {"id": "weight-above-one", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "1", "1.00000001"], ["B", "1", "-0.00000001"]]), "0", 2)},
    {"id": "total-minimum", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "total-positive"],
     "oracle": "total-minimum", "input": B(T(KVW, EN_AZ), "-149.99999999", 8),
     "expected": SONUC(KVWS, EK(EN_AZ, [["0.00000001", "-100.00000000", "sat"],
                                        ["0.00000001", "-50.00000000", "sat"]]))},
    {"id": "total-zero", "case": "invalid", "covers": ["total-positive"], "oracle": "sozlesme",
     "input": B(T(KVW, EN_AZ), "-150", 8)},
    {"id": "total-negative", "case": "invalid", "covers": ["total-positive"], "oracle": "sozlesme",
     "input": B(T(KVW, EN_AZ), "-150.00000001", 8)},
    {"id": "value-zero-forms", "case": "boundary", "covers": ["value-non-negative"], "oracle": "value-zero-forms",
     "input": B(T(KVW, SIFIR_DEGER), "100", 8),
     "expected": SONUC(KVWS, EK(SIFIR_DEGER, [["50.00000001", "50.00000001", "al"],
                                              ["25.00000000", "25.00000000", "al"],
                                              ["25.00000000", "24.99999999", "al"]]))},
    {"id": "value-negative", "case": "invalid", "covers": ["value-non-negative"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "10", "0.5"], ["B", "-0.00000001", "0.5"]]), "0", 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-zero", "input": B(T(KVW, ONDALIK_SIFIR), "1", 0),
     "expected": SONUC(KVWS, EK(ONDALIK_SIFIR, [["16", "6", "al"], ["16", "-5", "sat"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KVW, GECERLI2), "0", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KVW, GECERLI2), "0", -1)},
    {"id": "integer-digits-32", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-32",
     "input": B(T(KVW, TAM32), "0", 2),
     "expected": SONUC(KVWS, EK(TAM32, [["0.00", "-" + N + ".00", "sat"], [N + ".00", N + ".00", "al"]]))},
    {"id": "total-over-32-unwritten", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "total-over-32-unwritten", "input": B(T(KVW, TAM32_T), N, 0),
     "expected": SONUC(KVWS, EK(TAM32_T, [[N, "0", "tut"], [N, N, "al"]]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", N, "1"]]), "1", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(KVW, [["A", N + ".5", "1"]]), "0", 0)},
    {"id": "fraction-digits-eight", "case": "boundary",
     "covers": ["decimals-range", "fraction-digits-max", "rounded-zero-hold"], "oracle": "fraction-digits-eight",
     "input": B(T(KVW, KESIR8), "0.00000002", 8),
     "expected": SONUC(KVWS, EK(KESIR8, [["0.00000003", "0.00000002", "al"], ["0.00000003", "0.00000000", "tut"]]))},
    {"id": "fraction-digits-nine-value", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "1.000000001", "0.5"], ["B", "1", "0.5"]]), "0", 8)},
    {"id": "fraction-digits-nine-contribution", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": B(T(KVW, GECERLI2), "0.000000001", 8)},
    {"id": "single-row", "case": "boundary", "covers": ["contribution-negative", "half-up-tie", "row-count"],
     "oracle": "single-row", "input": B(T(KVW, TEK), "-50.75", 1),
     "expected": SONUC(KVWS, EK(TEK, [["200.0", "-50.8", "sat"]]))},
    {"id": "no-rows", "case": "invalid", "covers": ["row-count"], "oracle": "sozlesme",
     "input": B(T(KVW, []), "100", 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(KVW, YARI), "0", 2),
     "expected": SONUC(KVWS, EK(YARI, [["2.13", "1.13", "al"], ["2.13", "-1.13", "sat"]]))},
    {"id": "independent-rounding", "case": "edge", "covers": ["independent-rounding"],
     "oracle": "independent-rounding", "input": B(T(KVW, AYRI), "0", 2),
     "expected": SONUC(KVWS, EK(AYRI, [["0.01", "0.01", "al"], ["0.01", "-0.01", "sat"]]))},
    {"id": "rounded-zero-hold", "case": "edge", "covers": ["rounded-zero-hold"], "oracle": "rounded-zero-hold",
     "input": B(T(KVW, TUT), "0", 2),
     "expected": SONUC(KVWS, EK(TUT, [["10.00", "0.00", "tut"], ["10.00", "0.00", "tut"],
                                      ["10.00", "-0.01", "sat"], ["10.00", "0.01", "al"]]))},
    {"id": "rounding-drift", "case": "edge", "covers": ["half-up-tie", "rounding-drift"], "oracle": "rounding-drift",
     "input": B(T(KVW, KAYMA), "2", 0),
     "expected": SONUC(KVWS, EK(KAYMA, [["1", "1", "al"]] * 4))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": B(T([" ", "Deger", "deger", "w"], ADLAR), "0", 0, " ", "deger", "w", "DEGER", "deger ", "Yon"),
     "expected": SONUC([" ", "Deger", "deger", "w", "DEGER", "deger ", "Yon"],
                       EK(ADLAR, [["200", "100", "al"], ["100", "-200", "sat"], ["100", "100", "al"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "half-up-tie"],
     "oracle": "equal-decimal-forms", "input": B(T(KVW, BICIM), "-0", 1),
     "expected": SONUC(KVWS, EK(BICIM, [["50.3", "-50.3", "sat"], ["50.3", "50.3", "al"]]))},
    # önkoşullar ve şema
    {"id": "duplicate-id", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "10", "0.5"], ["A", "20", "0.5"]]), "0", 2)},
    {"id": "empty-id", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KVW, [["", "10", "0.5"], ["B", "20", "0.5"]]), "0", 2)},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["k", "v", "w", "yon"], [["A", "10", "0.5", "x"], ["B", "20", "0.5", "y"]]), "0", 2)},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KVW, GECERLI2), "0", 2, yon="islem")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KVW, [["A", "0.5", "0.5"], ["B", "0.5", "0.5"]]), "0", 2, deger="w")},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["k", "v", "w", "not"], [["A", "10", "0.5", 5], ["B", "20", "0.5", "x"]]), "0", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(KVW, GECERLI2), "0", 2), "normalize": True}},
]
