from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "sample-size-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the sample size needed to estimate a proportion per scenario row, Cochran n0 with an optional "
            "finite population correction, rounded up exactly, as a new column. Use it for survey planning.")
GOVDE = (
    "Her satırı bir senaryo olan ortak tabloda, z kritik değeri, hata payı e, beklenen oran p ve isteğe bağlı "
    "evren büyüklüğü N sütunlarından oran tahmini için gerekli örneklem sayısını hesaplar ve `output_column` "
    "adıyla tablonun sonuna ekler. Girdi sütunları, satır sırası ve diğer hücreler değişmez. Kaynak: "
    "n0 = z²·p(1−p)/e² ve sonlu evren düzeltmesi n = n0/(1 + (n0 − 1)/N) (Cochran'ın formülü).\n\n"
    "Girdi: `table`, `z_column`, `margin_column`, `proportion_column`, isteğe bağlı `population_column`, "
    "`output_column`; başka alan yoktur; verilen girdi sütun adları birbirinden farklıdır.\n\n"
    "- z hücresi ondalık metin ve > 0; kullanıcının seçtiği güven düzeyinin kritik değeridir; beceri z türetmez.\n"
    "- e hücresi ondalık metin, oran biçiminde ve 0 < e < 1 (`0.03` = ±3 puan).\n"
    "- p hücresi ondalık metin ve 0 ≤ p ≤ 1; varsayılan yoktur, boş hücre geçersizdir.\n"
    "- N hücresi (`population_column` verilmişse): tam olarak `\"\"` sonsuz evrendir; dolu hücre ondalık metin, "
    "tam sayı değerli ve ≥ 1 (`100.0` = 100; `0`, `-4`, `12.4`, `\" \"` geçersiz). Sütun verilmezse bütün "
    "satırlar sonsuz evrendir.\n"
    "- Hesap kesin kesirdir: n0 = z²·p(1−p)/e²; N varsa n = n0·N/(N + n0 − 1), yoksa n = n0. Sonuç ⌈n⌉ (her "
    "zaman yukarı; n tam sayıysa kendisi); N varsa sonuç N'yi aşmaz. p = 0 ya da p = 1 ise n0 = 0, sonuç `1` "
    "ve düzeltme uygulanmaz.\n"
    "- Yazım: ondalıksız tam sayı metni (`1025`). Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Adlar "
    "birebir, harf duyarlı eşleşir, kırpılmaz; `\" \"` geçerli addır. Adı geçen girdi sütunları tabloda vardır; "
    "`output_column` boş değil ve tabloda yoktur. Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır; aynı "
    "senaryo adı iki satırda geçebilir. Satırsız tablo: yalnız `output_column` adı eklenir. Her satır başlık "
    "genişliğindedir; kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: tasarım etkisi, yanıt oranı düzeltmesi, iki oran farkı, güç analizi. Sonuç bilimsel ya da resmî "
    "bir sonuç, karar veya tavsiye değildir; yalnız tanımlanan hesaptır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "z_column", "margin_column", "proportion_column", "output_column"],
    "description": "Senaryo tablosu, z, hata payı, beklenen oran ve isteğe bağlı evren sütunlarının adları, yeni "
                   "sütun adı.",
    "properties": {
        "table": TABLO, "z_column": SUTUN_ADI, "margin_column": SUTUN_ADI, "proportion_column": SUTUN_ADI,
        "population_column": SUTUN_ADI, "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["empty-population-cell", "finite-population", "infinite-population"]
SINIRLAR = ["ceiling", "fraction-digits-max", "integer-digits-max", "margin-range", "no-rows", "population-cell",
            "population-min", "proportion-range", "z-positive"]
UCLAR = ["duplicate-scenarios", "equal-decimal-forms", "exact-names", "intermediate-large", "p-zero-or-one",
         "result-capped-by-population"]
KAPSAM = {
    "infinite-population": "`population_column` yok: n = n0, üç senaryo yukarı yuvarlanır.",
    "finite-population": "Her satırda dolu N: n = n0·N/(N + n0 − 1), sonra tavan.",
    "empty-population-cell": "`\"\"` N hücresi sonsuz evren; aynı sütunda dolu hücreli satır düzeltilir.",
    "ceiling": "n tam sayıysa kendisi (100, sonlu evrende 50); hemen üstü (100.000001, 50.25…) bir üst tam sayı.",
    "margin-range": "e 0.99999999 ve 0.5 geçerli; e `0` ve `1` INVALID_INPUT.",
    "proportion-range": "p `0`, `0.00000001`, `0.99999999`, `1` geçerli; `-0.00000001`, `1.00000001` ve boş "
                        "hücre INVALID_INPUT.",
    "z-positive": "z `0.00000001` geçerli (sonuç 1); `0` ve `-0` INVALID_INPUT.",
    "population-min": "N `1` (sonuç 1) ve `2` geçerli; `0` ve `-4` INVALID_INPUT.",
    "population-cell": "N `0100.0` (= 100) geçerli; `12.4` ve `\" \"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı z ve e geçerli; 9 kesir basamaklı e INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı sonuç geçerli; 10^32 (33 basamak) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız çıkış sütun adı eklenir; adı geçen sütun tabloda yoksa INVALID_INPUT.",
    "p-zero-or-one": "p `0`, `-0`, `1`, `1.0` (N `1` dahil) → `1`, düzeltme uygulanmaz.",
    "result-capped-by-population": "Büyük n0 ile küçük N: sonuç N'yi aşmaz (N 5 → 5, N 10 → 10).",
    "intermediate-large": "n0 = 10^32 (33 basamak) ama N ile düzeltilmiş sonuç 5·10^31 (32 basamak) geçerli.",
    "equal-decimal-forms": "`02`, `0.10`, `0.50`, `0100.0`, `1.960`, `0.050`, `0.5000` sayısal değeriyle; hücreler "
                           "aynen kalır.",
    "duplicate-scenarios": "Aynı senaryo adı iki satırda ayrı hesaplanır; adı geçmeyen sütun aynen kopyalanır.",
    "exact-names": "Harf duyarlı adlar (`Z` ≠ `z`; `z` sütunundaki `abc` denetlenmez) ve `\" \"` çıkış adı geçerli.",
}
ORNEK_GECERLI = "infinite-population"
ORNEK_GECERSIZ = "margin-zero"
OGRETI = ("Gerekli örneklem n0 = z²·p(1−p)/e² kesin kesir olarak hesaplanır; evren büyüklüğü verilmişse "
          "n0·N/(N + n0 − 1) ile küçültülür. Sonuç her zaman yukarı yuvarlanır (tavan), yarıda yuvarlama yoktur. "
          "p 0 ya da 1 ise en az bir gözlem, `1`, yazılır.")
KAYNAK = ("Formül: oran için örneklem büyüklüğü n0 = z²·p(1−p)/e² ve sonlu evren düzeltmesi n = n0/(1 + (n0 − 1)/N) "
          "(Cochran); kamu malı eşdeğer olarak NIST/SEMATECH e-Handbook of Statistical Methods örneklem büyüklüğü "
          "bölümleri (sözleşmedeki atıf, bellekten). Beklenen sonuçlar beceri koşusundan önce elle kesir "
          "hesabıyla bulundu; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ve `math.ceil` ile kesin "
          "değer yeniden hesaplandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: n0 = z²·p(1−p)/e² kesin kesir; N varsa n = n0·N/(N + n0 − 1); sonuç ⌈n⌉. Çıkış sütunları her
vektörde girdi sütunları, sonra `output_column` (`n`).

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- "Sonuç 32 tam basamağı aşarsa" yalnız yazılan ⌈n⌉'ye uygulanır; ara değer n0'ın 32 basamağı aşması, düzeltilmiş
  sonuç sığıyorsa girdiyi geçersiz kılmaz (intermediate-large).
- z ve e için 32 tam basamaklı desen dışında üst sınır yoktur (e < 1 dışında); z'ye üst sınır sınanmadı.
- Satırsız tabloda da adı geçen sütunların tabloda bulunması ve çıkış adının tabloda olmaması kuralı geçerlidir.

## infinite-population
A: z 1.96, e 0.05, p 0.5: n0 = 3.8416·0.25/0.0025 = 384.16 → 385.
B: z 1.645, e 0.04, p 0.3: z² = 2.706025; n0 = 2.706025·0.21/0.0016 = 0.56826525/0.0016 = 355.16578125 → 356.
C: z 2.576, e 0.02, p 0.15: z² = 6.635776; p(1−p) = 0.1275; n0 = 0.84606144/0.0004 = 2115.1536 → 2116.

## finite-population
A: n0 = 384.16, N = 2000: n = 384.16·2000/(2000 + 383.16) = 768320/2383.16 = 322.395… → 323.
B: z 1.96, e 0.03, p 0.4: n0 = 3.8416·0.24/0.0009 = 76832/75 = 1024.4266…; N = 350:
n = (76832/75·350)/(349 + 76832/75) = 26891200/103007 = 261.0618… → 262.
C: z 2.576, e 0.05, p 0.2: n0 = 6.635776·0.16/0.0025 = 424.689664; N = 120:
n = 424.689664·120/(119 + 424.689664) = 50962.75968/543.689664 = 93.7350… → 94.

## empty-population-cell
N `""` → sonsuz: z 1.96, e 0.05, p 0.5 → 385; z 1.645, e 0.05, p 0.5: n0 = 2.706025·0.25/0.0025 = 270.6025 → 271.
Aynı sütunda N 800: n = 270.6025·800/(799 + 270.6025) = 216482/1069.6025 = 202.3948… → 203.

## ceiling
z 2, e 0.1, p 0.5: n0 = 4·0.25/0.01 = 100 tam → 100.
z 2.00000001: z² = 4.0000000400000001; n0 = 100.0000010000000025 → 101.
z 2, e 0.1, p 0.5, N 99: n = 100·99/(99 + 99) = 50 tam → 50. N 100: n = 10000/199 = 50.2512… → 51.

## margin-range
z 1.96, p 0.5. e 0.99999999: e² = 0.9999999800000001; n0 = 0.9604/0.9999999800000001 = 0.96040001… → 1.
e 0.5: n0 = 0.9604/0.25 = 3.8416 → 4. e `0` ve `1` → INVALID_INPUT (0 < e < 1).

## proportion-range
z 1.96, e 0.00000001 (e² = 10^−16). p 0 → n0 = 0 → 1. p 0.00000001: p(1−p) = 10^−8 − 10^−16 = 0.0000000099999999;
n0 = 3.8416·(10^8 − 1) = 384159996.1584 → 384159997. p 0.99999999: aynı p(1−p) → 384159997. p 1 → 1.
p `1.00000001`, `-0.00000001`, `""` → INVALID_INPUT.

## z-positive
z 0.00000001, e 0.5, p 0.5: n0 = 10^−16·0.25/0.25 = 10^−16 > 0 → 1. z `0` ve `-0` → INVALID_INPUT.

## population-min
z 1.96, e 0.03, p 0.5: n0 = 3.8416·0.25/0.0009 = 9604/9 = 1067.11…. N 1: n = n0·1/(1 + n0 − 1) = 1 → 1.
N 2: n = 2·n0/(n0 + 1) = 19208/9613 = 1.9981… → 2. N `0` ve `-4` → INVALID_INPUT (N ≥ 1).

## population-cell
N `12.4` (tam sayı değil) ve `" "` → INVALID_INPUT. N `0100.0` = 100 geçerli (equal-decimal-forms).

## fraction-digits-max
z 2.00000001 (ceiling), z 0.00000001 (z-positive), e 0.00000001 ve 0.99999999: 8 kesir basamağı geçerli.
e `0.000000011` (9 kesir) → INVALID_INPUT.

## integer-digits-max
e 0.00000001, p 0.5: n0 = z²·0.25·10^16. z 199999998: z² = 39999999200000004; n0 = 9999999800000001·10^16 =
99999998000000010000000000000000 (32 basamak, tam) → aynen. z 200000000: z² = 4·10^16, n0 = 10^32 (33 basamak)
→ INVALID_INPUT.

## no-rows
Sütunlar senaryo, z, e, p, N; satır yok → sütunlara `n` eklenir, rows []. p sütunu olmayan satırsız tablo →
INVALID_INPUT.

## p-zero-or-one
z 1.96, e 0.03. p `0` N `1`, p `1` N `1`, p `-0` N `""`, p `1.0` N `50` → n0 = 0 → hepsi `1` (N = 1'de payda
0 olacağından da düzeltme uygulanmaz).

## result-capped-by-population
z 1.96, e 0.01, p 0.5: n0 = 3.8416·0.25/0.0001 = 9604. N 5: n = 48020/9608 = 4.9979… → 5 (= N). N 10:
n = 96040/9613 = 9.9906… → 10 (= N).

## intermediate-large
z 200000000, e 0.00000001, p 0.5: n0 = 10^32. N = 99999999999999999999999999999999 = 10^32 − 1:
n = 10^32·(10^32 − 1)/(10^32 − 1 + 10^32 − 1) = 10^32/2 = 5·10^31 tam → 50000000000000000000000000000000
(32 basamak; geçerli).

## equal-decimal-forms
z `02` = 2, e `0.10` = 0.1, p `0.50` = 0.5, N `0100.0` = 100 → n0 = 100, n = 10000/199 → 51.
z `1.960`, e `0.050`, p `0.5000`, N `""` → 384.16 → 385. Hücreler olduğu gibi kalır.

## duplicate-scenarios
Sütunlar senaryo, not, z, e, p. S iki kez: z 2, e 0.1, p 0.2: n0 = 4·0.16/0.01 = 64 tam → 64 (iki satır).
T: z 2.326, e 0.04, p 0.25: z² = 5.410276; n0 = 5.410276·0.1875/0.0016 = 634.01671875 → 635. not hücreleri
(`abc`, boş, `x`) aynen.

## exact-names
Sütunlar z, Z, e, p; `z_column` "Z"; z sütunundaki `abc` denetlenmez. Z 1.96, e 0.05, p 0.5 → 385; çıkış adı
" ". `z_column` "ZZ" tabloda yok → INVALID_INPUT (z-column-case).

## invalid
Şema ya da sözleşme ihlalleri (oracle sözleşme): e 0 ve 1; p dışı ve boş; z 0 ve -0; N 0, -4, 12.4, " ";
33 basamaklı sonuç; 9 kesir basamağı; çıkış adı tabloda var; z ve e için aynı sütun adı; tabloda olmayan N
sütunu; harf farkıyla bulunmayan z sütunu; satır genişliği; eksik `output_column`; fazladan alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["senaryo", "z", "e", "p"]
S5 = ["senaryo", "z", "e", "p", "N"]


def C(satirlar, sutunlar=S5, evren="N", z="z", e="e", p="p", cikti="n"):
    girdi = {"table": T(sutunlar, satirlar), "z_column": z, "margin_column": e, "proportion_column": p,
             "output_column": cikti}
    if evren is not None:
        girdi["population_column"] = evren
    return girdi


def SONUC(satirlar, sonuclar, sutunlar=S5, cikti="n"):
    return {"table": T(sutunlar + [cikti], [s + [r] for s, r in zip(satirlar, sonuclar)])}


def TEK(z="1.96", e="0.05", p="0.5", n=""):
    return [["S1", z, e, p, n]]


SONSUZ = [["A", "1.96", "0.05", "0.5"], ["B", "1.645", "0.04", "0.3"], ["C", "2.576", "0.02", "0.15"]]
SONLU = [["A", "1.96", "0.05", "0.5", "2000"], ["B", "1.96", "0.03", "0.4", "350"], ["C", "2.576", "0.05", "0.2", "120"]]
BOS = [["A", "1.96", "0.05", "0.5", ""], ["B", "1.645", "0.05", "0.5", ""], ["C", "1.645", "0.05", "0.5", "800"]]
TAVAN = [["A", "2", "0.1", "0.5", ""], ["B", "2.00000001", "0.1", "0.5", ""], ["C", "2", "0.1", "0.5", "99"],
         ["D", "2", "0.1", "0.5", "100"]]
E_SINIR = [["A", "1.96", "0.99999999", "0.5", ""], ["B", "1.96", "0.5", "0.5", ""]]
P_SINIR = [["A", "1.96", "0.00000001", p, ""] for p in ("0", "0.00000001", "0.99999999", "1")]
N_SINIR = [["A", "1.96", "0.03", "0.5", "1"], ["B", "1.96", "0.03", "0.5", "2"]]
P01 = [["A", "1.96", "0.03", "0", "1"], ["B", "1.96", "0.03", "1", "1"], ["C", "1.96", "0.03", "-0", ""],
       ["D", "1.96", "0.03", "1.0", "50"]]
TAVANN = [["A", "1.96", "0.01", "0.5", "5"], ["B", "1.96", "0.01", "0.5", "10"]]
BUYUK = [["A", "200000000", "0.00000001", "0.5", "9" * 32]]
ESIT = [["A", "02", "0.10", "0.50", "0100.0"], ["B", "1.960", "0.050", "0.5000", ""]]
YINELE = [["S", "abc", "2", "0.1", "0.2"], ["S", "", "2", "0.1", "0.2"], ["T", "x", "2.326", "0.04", "0.25"]]
ADLAR = [["abc", "1.96", "0.05", "0.5"]]
VEKTORLER = [
    {"id": "infinite-population", "case": "typical", "covers": ["infinite-population"],
     "oracle": "infinite-population", "input": C(SONSUZ, S4, None),
     "expected": SONUC(SONSUZ, ["385", "356", "2116"], S4)},
    {"id": "finite-population", "case": "typical", "covers": ["finite-population"], "oracle": "finite-population",
     "input": C(SONLU), "expected": SONUC(SONLU, ["323", "262", "94"])},
    {"id": "empty-population-cell", "case": "typical", "covers": ["empty-population-cell", "finite-population"],
     "oracle": "empty-population-cell", "input": C(BOS), "expected": SONUC(BOS, ["385", "271", "203"])},
    # sınırlar
    {"id": "ceiling", "case": "boundary", "covers": ["ceiling", "fraction-digits-max"], "oracle": "ceiling",
     "input": C(TAVAN), "expected": SONUC(TAVAN, ["100", "101", "50", "51"])},
    {"id": "margin-range", "case": "boundary", "covers": ["fraction-digits-max", "margin-range"],
     "oracle": "margin-range", "input": C(E_SINIR), "expected": SONUC(E_SINIR, ["1", "4"])},
    {"id": "margin-zero", "case": "invalid", "covers": ["margin-range"], "oracle": "sozlesme",
     "input": C(TEK(e="0"))},
    {"id": "margin-one", "case": "invalid", "covers": ["margin-range"], "oracle": "sozlesme", "input": C(TEK(e="1"))},
    {"id": "proportion-range", "case": "boundary", "covers": ["p-zero-or-one", "proportion-range"],
     "oracle": "proportion-range", "input": C(P_SINIR),
     "expected": SONUC(P_SINIR, ["1", "384159997", "384159997", "1"])},
    {"id": "proportion-above-one", "case": "invalid", "covers": ["proportion-range"], "oracle": "sozlesme",
     "input": C(TEK(p="1.00000001"))},
    {"id": "proportion-below-zero", "case": "invalid", "covers": ["proportion-range"], "oracle": "sozlesme",
     "input": C(TEK(p="-0.00000001"))},
    {"id": "proportion-empty", "case": "invalid", "covers": ["proportion-range"], "oracle": "sozlesme",
     "input": C(TEK(p=""))},
    {"id": "z-tiny", "case": "boundary", "covers": ["fraction-digits-max", "z-positive"], "oracle": "z-positive",
     "input": C(TEK(z="0.00000001", e="0.5")), "expected": SONUC(TEK(z="0.00000001", e="0.5"), ["1"])},
    {"id": "z-zero", "case": "invalid", "covers": ["z-positive"], "oracle": "sozlesme", "input": C(TEK(z="0"))},
    {"id": "z-negative-zero", "case": "invalid", "covers": ["z-positive"], "oracle": "sozlesme",
     "input": C(TEK(z="-0"))},
    {"id": "population-min", "case": "boundary", "covers": ["population-min"], "oracle": "population-min",
     "input": C(N_SINIR), "expected": SONUC(N_SINIR, ["1", "2"])},
    {"id": "population-zero", "case": "invalid", "covers": ["population-min"], "oracle": "sozlesme",
     "input": C(TEK(n="0"))},
    {"id": "population-negative", "case": "invalid", "covers": ["population-min"], "oracle": "sozlesme",
     "input": C(TEK(n="-4"))},
    {"id": "population-fraction", "case": "invalid", "covers": ["population-cell"], "oracle": "sozlesme",
     "input": C(TEK(n="12.4"))},
    {"id": "population-space", "case": "invalid", "covers": ["population-cell"], "oracle": "sozlesme",
     "input": C(TEK(n=" "))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": C(TEK(e="0.000000011"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": C(TEK(z="199999998", e="0.00000001")),
     "expected": SONUC(TEK(z="199999998", e="0.00000001"), ["99999998000000010000000000000000"])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": C(TEK(z="200000000", e="0.00000001"))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": C([]),
     "expected": SONUC([], [])},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": C([], ["senaryo", "z", "e", "N"])},
    # uçlar
    {"id": "p-zero-or-one", "case": "edge", "covers": ["p-zero-or-one", "population-min"],
     "oracle": "p-zero-or-one", "input": C(P01), "expected": SONUC(P01, ["1", "1", "1", "1"])},
    {"id": "result-capped-by-population", "case": "edge", "covers": ["result-capped-by-population"],
     "oracle": "result-capped-by-population", "input": C(TAVANN), "expected": SONUC(TAVANN, ["5", "10"])},
    {"id": "intermediate-large", "case": "edge", "covers": ["integer-digits-max", "intermediate-large"],
     "oracle": "intermediate-large", "input": C(BUYUK),
     "expected": SONUC(BUYUK, ["50000000000000000000000000000000"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "population-cell"],
     "oracle": "equal-decimal-forms", "input": C(ESIT), "expected": SONUC(ESIT, ["51", "385"])},
    {"id": "duplicate-scenarios", "case": "edge", "covers": ["duplicate-scenarios"],
     "oracle": "duplicate-scenarios", "input": C(YINELE, ["senaryo", "not", "z", "e", "p"], None),
     "expected": SONUC(YINELE, ["64", "64", "635"], ["senaryo", "not", "z", "e", "p"])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": C(ADLAR, ["z", "Z", "e", "p"], None, z="Z", cikti=" "),
     "expected": SONUC(ADLAR, ["385"], ["z", "Z", "e", "p"], " ")},
    {"id": "z-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": C(ADLAR, ["z", "Z", "e", "p"], None, z="ZZ")},
    # adlar ve şema
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": C(TEK(), cikti="senaryo")},
    {"id": "input-names-equal", "case": "invalid", "oracle": "sozlesme", "input": C(TEK(), e="z")},
    {"id": "population-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": C(TEK(), evren="nufus")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": C(TEK() + [["S2", "1.96", "0.05", "0.5"]])},
    {"id": "missing-output", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in C(TEK()).items() if k != "output_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**C(TEK()), "design_effect": "1.5"}},
]
