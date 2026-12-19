from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "uncertainty-budget"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Combine an uncertainty budget per group from the shared table (normal, rectangular, triangular, "
            "u-shaped components with sensitivity coefficients) into combined standard and expanded uncertainty.")
GOVDE = (
    "Her satırı bir belirsizlik bileşeni olan ortak tablodan, grup (ölçüm sonucu) başına bileşenlerin standart "
    "belirsizliklerini dağılım bölenleri ve duyarlılık katsayılarıyla birleştirir; birleşik standart belirsizlik "
    "u_c = √(Σ (c_i·u_i)²) ve genişletilmiş belirsizlik U = k·u_c yazılır. Kaynak: JCGM 100:2008 (GUM) ve NIST "
    "TN 1297 (1994). Serbestlik derecesi, Welch-Satterthwaite, ilintili girdiler, A türü hesap ve Monte Carlo "
    "kapsam dışıdır. Birim dönüşümü yapılmaz; c·a ölçülen büyüklüğün birimindedir.\n\n"
    "Girdi: `table`, `value_column`, `distribution_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; "
    "`coverage_factor_column` (`normal` satırı varsa zorunlu), `sensitivity_column` (yoksa c = 1), `group_column` "
    "(yoksa tek grup), `coverage_factor` (ondalık metin, 1 ≤ k ≤ 10, yoksa `\"2\"`), `per_component` (JSON "
    "boolean, yoksa `false`) isteğe bağlıdır; isteğe bağlı alan `null` olamaz; başka alan yoktur.\n\n"
    "- a (`value_column`): ondalık metin, a ≥ 0 (`0`, `-0` geçerli). `normal` için sertifikadaki U_i; diğer "
    "dağılımlar için yarı genişlik.\n"
    "- Dağılım hücresi tam olarak `normal`, `rectangular`, `triangular` ya da `u-shaped` (harf duyarlı, "
    "kırpmasız). Bölen: `normal` → k_i; `rectangular` → √3; `triangular` → √6; `u-shaped` → √2.\n"
    "- k_i: `normal` satırında ondalık metin, 1 ≤ k_i ≤ 10; diğer satırlarda hücre `\"\"` olmalıdır.\n"
    "- c: ondalık metin; negatif ve sıfır geçerli, yalnız |c| kullanılır.\n"
    "- Hesap: prec 50, ROUND_HALF_EVEN bağlamında u_i = |c_i|·a_i / d_i, q_i = u_i², S = Σ q_i (tablo "
    "sırasıyla), u_c = √S, U = k·u_c, katkı yüzdesi 100·q_i / S. S = 0 olan grup girdiyi geçersiz yapar.\n"
    "- Yazım: değerler `decimals` kesir basamağına yarımda sıfırdan uzağa bir kez yuvarlanır ve tam o kadar "
    "basamakla yazılır; `-0` ve üs gösterimi yazılmaz. `k` sütunu k'nın en kısa yazımıdır (`2.00` → `2`, `02.5` "
    "→ `2.5`); `components` satır sayısıdır. 32 tam basamağı aşan yuvarlanmış değer girdiyi geçersiz yapar.\n"
    "- Özet çıkış (`per_component: false`): `group_column` (verilmişse), `components`, `combined_u`, `k`, "
    "`expanded_u`; grup başına bir satır, ilk görülme sırasıyla. `group_column` bu dört addan biri olamaz.\n"
    "- Bütçe çıkışı (`per_component: true`): girdi sütunları aynen, ardından `standard_u`, `contribution_pct`, "
    "`combined_u`, `expanded_u`; satır sayısı ve sırası değişmez. Bu dört ad girdi tablosunda bulunamaz.\n"
    "- Grup anahtarı birebir dizgi eşitliğidir (`A`, `a`, `A `, `\"\"`, `\" \"` ayrı gruplardır). Satırsız "
    "tablo: yalnız başlık.\n\n"
    "Önkoşullar: adı geçen sütunlar tabloda vardır (satır olmasa da) ve birbirinden farklıdır; her satır başlık "
    "genişliğindedir; ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`. Kurala uymayan tek bir hücre ya da "
    "sıfır toplamlı tek bir grup bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "distribution_column", "decimals"],
    "description": "Bileşen tablosu, değer/dağılım/k_i/duyarlılık/grup sütun adları, kapsam çarpanı, çıkış "
                   "ayrıntısı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "distribution_column": SUTUN_ADI,
        "coverage_factor_column": SUTUN_ADI, "sensitivity_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "coverage_factor": {"type": "string", "pattern": ONDALIK},
        "per_component": {"type": "boolean"},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["budget-table", "grouped", "summary"]
SINIRLAR = ["coverage-factor-range", "decimals-range", "integer-digits-max", "ki-range", "no-rows", "zero-sum",
            "zero-value"]
UCLAR = ["all-distributions", "duplicate-rows", "exact-group-keys", "first-seen-order", "fixed-names-in-table",
         "half-up-tie", "k-format", "negative-sensitivity", "negative-zero", "no-ki-column", "pct-sum-not-100",
         "unreferenced-cells-kept", "zero-sensitivity"]
KAPSAM = {
    "summary": "Grup yok, özet çıkış, varsayılan k = 2; dört dağılım ve eksi c bir arada (sözleşme örneği 1).",
    "budget-table": "`per_component: true`: girdi sütunları aynen, ardından u_i, katkı yüzdesi, u_c, U.",
    "grouped": "İki grup dağınık satırlarla; özet ve bütçe çıkışı, grup başına u_c ve U.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 INVALID_INPUT.",
    "coverage-factor-range": "`coverage_factor` `1.00000000` ve `10.0` geçerli; `0.99999999` ve `10.00000001`, "
                             "satırsız tabloda `11` INVALID_INPUT.",
    "ki-range": "`normal` satırında k_i `1` ve `10` geçerli; `0.99999999` ve `10.00000001` INVALID_INPUT.",
    "zero-value": "a `0`, `-0`, `0.00` geçerli ve u_i = 0 verir; `-0.00000001` INVALID_INPUT.",
    "zero-sum": "Bütün bileşenleri sıfır olan grup (a = 0 ya da c = 0) INVALID_INPUT; tek bileşeni `0.00000001` "
                "olan grup geçerli.",
    "integer-digits-max": "32 tam basamaklı U geçerli; çarpımla 33 basamak ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: özet ve bütçe başlıkları, `rows` boş; k aralığı ve sütun varlığı yine denetlenir.",
    "all-distributions": "Aynı grupta normal, rectangular, triangular ve u-shaped bölenleri.",
    "negative-sensitivity": "Eksi c yalnız mutlak değeriyle kullanılır.",
    "zero-sensitivity": "c = 0 olan bileşen u_i = 0 ve katkı 0 verir; grup başka bileşenle geçerlidir.",
    "k-format": "`k` sütunu en kısa yazım: `2.00` → `2`, `02.50` → `2.5`, `1.00000000` → `1`, `10.0` → `10`.",
    "half-up-tie": "u_c = U = 2.5, `decimals` 0: yarımda sıfırdan uzağa `3`.",
    "negative-zero": "a `-0` satırının u_i ve katkısı `0.000` yazılır, `-0.000` değil.",
    "exact-group-keys": "`A`, `a`, `A `, boş ve tek boşluk beş ayrı grup; dağınık `A` satırları toplanır.",
    "first-seen-order": "Gruplar ilk görüldükleri sırayla (ada göre değil).",
    "duplicate-rows": "Aynı değerleri taşıyan üç satır üç ayrı bileşendir.",
    "pct-sum-not-100": "Üç eşit katkı `33.333` yazılır; toplam 99.999, düzeltme yok.",
    "fixed-names-in-table": "Özet çıkışta girdi tablosundaki `combined_u`, `standard_u`, `k` sütunları sorun "
                            "değildir ve çıkışa geçmez.",
    "no-ki-column": "`normal` satırı yoksa `coverage_factor_column` verilmeyebilir.",
    "unreferenced-cells-kept": "Bütçe çıkışında adı geçmeyen sütunların hücreleri ve değer hücrelerinin yazımı "
                               "(`0.060`, `3.0`) aynen taşınır, denetlenmez.",
}
ORNEK_GECERLI = "summary"
ORNEK_GECERSIZ = "normal-ki-empty"
OGRETI = ("Her bileşenin standart belirsizliği, a'nın dağılım böleniyle (normal için sertifikadaki k_i, "
          "dikdörtgen √3, üçgen √6, U biçimli √2) bölünüp |c| ile çarpılmasıdır. Bileşenler ilintisiz kabul "
          "edilir; varyanslar toplanır, karekökü u_c'dir ve U = k·u_c. Katkı yüzdesi varyans payıdır. Bütün ara "
          "değerler 50 anlamlı basamakla tutulur; yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("JCGM 100:2008 (GUM) ve B. N. Taylor, C. E. Kuyatt, NIST Technical Note 1297 (1994): B türü "
          "değerlendirmede U_i / k_i, dikdörtgen a/√3, üçgen a/√6, ilintisiz girdiler için u_c = √(Σ(c_i·u_i)²), "
          "U = k·u_c; U biçimli dağılımın a/√2 böleni arksinüs dağılımının varyansından (a²/2). Beklenen sonuçlar "
          "beceri koşusundan önce sözleşmedeki hesap yoluyla elle hesaplandı; yalnız aritmetik denetimi için "
          "`decimal` (prec 50) ile ayrı küçük bir hesap yapıldı ve sözleşmenin örnek değerleriyle 50 basamakta "
          "örtüştüğü görüldü (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: u_i = |c|·a / d (d: normal → k_i, rectangular → √3, triangular → √6, u-shaped → √2), q_i = u_i²,
S = Σ q_i, u_c = √S, U = k·u_c, katkı = 100·q_i / S. Ara değerler 50 anlamlı basamakla tutuldu, sonda bir kez
yarımda sıfırdan uzağa yuvarlandı. √3 = 1.73205080…, √6 = 2.44948974…, √2 = 1.41421356….
Yuvarlama sınırına yakın (son basamaktan sonra 4999… ya da 5000… gelen) değer yoktur; bilinçli yarılar
`half-up-tie` bölümündedir.

Varsayımlar (sözleşme açıkça söylemiyor):
- Grup sütunu verilmemiş bütçe çıkışında grup sınaması yoktur; bütün tablo tek gruptur.
- `per_component: true` iken `group_column` sabit özet adlarından (`components`, `k`) biri olursa ne olacağı
  sözleşmede açık değildir; bu nokta sınanmadı.

## summary
Sözleşme örneği 1. p: kalibrasyon 0.010/2 = 0.005 → q 0.000025; cozunurluk 0.0005/√3 = 0.00028867… → q
8.3333…·10⁻⁸ (0.00000025/3); sicaklik 0.00115·2 = 0.0023, /√3 → q 0.00000529…/3 = 0.00000176…; tekrarlanabilirlik
0.003/1 → q 0.000009; referans |−1|·0.002/√2 → q 0.000004/2 = 0.000002; hizalama 0.5·0.004 = 0.002, /√6 → q
0.000004/6 = 6.666…·10⁻⁷. S = 0.00003851…; u_c = √S = 0.00620591… → `0.006206`; U = 2·u_c =
0.01241182… → `0.012412`; components 6, k `2` (varsayılan).

## budget-table
Aynı girdi, `per_component: true`, `decimals` 4. u: 0.005 → `0.0050`; 0.00028867… → `0.0003`; 0.0013279 →
`0.0013`; 0.003 → `0.0030`; 0.0014142 → `0.0014`; 0.00081650 → `0.0008`. Katkı = q/S·100: 0.000025/0.00003851… =
64.91258… → `64.9126`; 0.21637… → `0.2164`; 4.57850… → `4.5785`; 23.36853… → `23.3685`; 5.19300… → `5.1930`;
1.73100… → `1.7310`. Her satırda u_c `0.0062`, U `0.0124`. `bilesen` sütunu aynen taşınır.

## grouped-budget
Sözleşme örneği 2 (k 1.96, `decimals` 3, c sütunu yok → c = 1). X: q = 0.16, 0.25/3 = 0.08333…, 0; S = 0.24333…;
u_c = 0.493288… → `0.493`; U = 1.96·0.493288 = 0.966845… → `0.967`; katkı 0.16/0.24333 = 65.7534… → `65.753`,
34.2465… → `34.247`, `0.000`. Y: 1.2/√2 = 0.848528… → `0.849`, q 0.72; 0.30/1.0 → q 0.09; S 0.81; u_c 0.9 → `0.900`;
U 1.764 → `1.764`; katkı 88.888… → `88.889`, 11.111… → `11.111`. Satır sırası değişmez; X3 (a = 0) `0.000`.

## grouped-summary
lot sütunu, k `2.00`, `decimals` 3. L2 ilk görülür. L2: rectangular 0.3 → q 0.09/3 = 0.03; triangular 0.6 → q
0.36/6 = 0.06; u-shaped a 0.2, c −2 → p 0.4, q 0.16/2 = 0.08; S = 0.17; u_c = √0.17 = 0.4123105… → `0.412`;
U = 0.8246211… → `0.825`; components 3. L1: normal 0.6/2 = 0.3 (q 0.09), normal 0.4/1 (q 0.16); S = 0.25; u_c 0.5
→ `0.500`; U 1 → `1.000`. k `2.00` → `2`.

## decimals-range
`decimals` 0: tek normal bileşen a 2.5, k_i 1, k `1.00000000` → u_c = 2.5 → `3` (yarı, sıfırdan uzağa); U = 2.5 →
`3`; k `1`. `decimals` 8, k `10.0`, örnek 1 tablosu: u_c 0.00620591|116… → `0.00620591`; U = 0.06205911|160… →
`0.06205911`; k `10`. `decimals` 9 → INVALID_INPUT.

## coverage-factor-range
k `1.00000000` (alt sınır) ve `10.0` (üst sınır) yukarıdaki iki vektörde geçerli. `0.99999999`, `10.00000001` ve
satırsız tabloda `11` → INVALID_INPUT.

## ki-range
normal a 5, k_i 10 → u 0.5; normal a 0.5, k_i 1 → u 0.5. S = 0.5; u_c = √0.5 = 0.70710678… → `0.7071`; U = 2·u_c =
1.41421356… → `1.4142`; components 2. k_i `0.99999999` ve `10.00000001` → INVALID_INPUT.

## zero-value
`decimals` 3, bütçe. a `0` (rectangular), `-0` (triangular), `0.00` (u-shaped, c −1) → u = 0, katkı 0 → `0.000`
(`-0.000` değil). normal a 0.3, k_i 1 → u 0.3, S 0.09, katkı 100 → `100.000`; her satırda u_c `0.300`, U `0.600`.
a `-0.00000001` → INVALID_INPUT.

## zero-sum
G2'nin bileşenleri a = 0 (normal) ve c = 0 (rectangular a 0.5) → S = 0 → G1 geçerli olsa da INVALID_INPUT.
Hemen yanı: normal a 0.00000001, k_i 1 ve rectangular a 0 → S = 10⁻¹⁶, u_c = 10⁻⁸ → `0.00000001`, U `0.00000002`.

## integer-digits-max
normal a 3·10³¹ (32 basamak), k_i 1, `decimals` 0: u_c = 3·10³¹; k 3 → U = 9·10³¹ (32 basamak) geçerli. k 4 →
U = 1.2·10³² (33 basamak) → INVALID_INPUT. a 99999999999999999999999999999999.9, k_i 1, k 1: q = a² 50 basamağa
yuvarlanır, u_c = 99999999999999999999999999999999.9000… → `decimals` 0'da 10³² (33 basamak) → INVALID_INPUT.

## no-rows
Grup var, özet: [g, components, combined_u, k, expanded_u], rows []. Grup yok, bütçe: [a, d, ki, standard_u,
contribution_pct, combined_u, expanded_u], rows []. Satırsızken k `11` ya da olmayan dağılım sütunu → INVALID_INPUT.

## zero-sensitivity
`decimals` 3, bütçe. normal a 0.4, k_i 2, c 0 → u 0, katkı `0.000`; normal a 0.4, k_i 2, c 1 → u 0.2 (q 0.04);
rectangular a 0.9, c −0.5 → p 0.45, u 0.2598076… → `0.260`, q 0.2025/3 = 0.0675. S = 0.1075; u_c = 0.3278719… →
`0.328`; U = 0.6557438… → `0.656`; katkı 0.04/0.1075 = 37.2093… → `37.209`, 0.0675/0.1075 = 62.7906… → `62.791`.

## k-format
normal a 0.2, k_i 2 → u_c 0.1 → `0.10`; k `02.50` → U = 0.25 → `0.25`; k sütunu `2.5`.

## exact-group-keys
`decimals` 1, her bileşen normal, k_i 1 (u = a), k 2. Sıra a, A, " ", "A ", "". a: 1 → `1.0`, U `2.0`.
A: 3 ve 4 (dağınık) → S 25, u_c `5.0`, U `10.0`, components 2. " ": 7 → `7.0`, `14.0`. "A ": 2 → `2.0`, `4.0`.
"": 6 → `6.0`, `12.0`.

## duplicate-rows
Üç aynı satır rectangular a 0.3 → her biri u 0.1732050… → `0.173`, q 0.03; S 0.09; u_c 0.3 → `0.300`; U `0.600`;
katkı 33.333… → `33.333` (toplam 99.999).

## fixed-names-in-table
Özet, `decimals` 4. normal a 0.12, k_i 2 → u 0.06, q 0.0036; triangular a 0.05 → q 0.0025/6 = 0.00041666…;
S = 0.0040166…; u_c = 0.0633771… → `0.0634`; U = 0.1267543… → `0.1268`. Tablodaki `combined_u`, `standard_u`, `k`
sütunlarının içeriği (metin) denetlenmez ve çıkışa geçmez.

## no-ki-column
k_i sütunu yok, normal satırı yok, `decimals` 4, k `2.5`. rectangular 0.5 → q 0.25/3 = 0.08333…; u-shaped 0.3 →
q 0.09/2 = 0.045; triangular a 1, c 0.2 → q 0.04/6 = 0.006666…; S = 0.135; u_c = 0.3674234… → `0.3674`; U =
0.9185586… → `0.9186`; components 3, k `2.5`.

## unreferenced-cells-kept
Bütçe, `decimals` 4. normal a `0.060`, k_i `3.0` → u 0.02, q 0.0004; rectangular a 0.04, c 2 → p 0.08, u 0.0461880…
→ `0.0462`, q 0.0064/3 = 0.0021333…; S = 0.0025333…; u_c 0.0503322… → `0.0503`; U 0.1006644… → `0.1007`; katkı
0.0004/0.0025333 = 15.7894… → `15.7895`, 84.2105… → `84.2105`. `not` sütunundaki boş ve `ä x ` hücreleri aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
OZ = ["components", "combined_u", "k", "expanded_u"]
BU = ["standard_u", "contribution_pct", "combined_u", "expanded_u"]


def UB(tablo, dec, deger="a", dagilim="d", ki="ki", c=None, grup=None, **ek):
    girdi = {"table": tablo, "value_column": deger, "distribution_column": dagilim, "decimals": dec}
    if ki is not None:
        girdi["coverage_factor_column"] = ki
    if c is not None:
        girdi["sensitivity_column"] = c
    if grup is not None:
        girdi["group_column"] = grup
    girdi.update(ek)
    return girdi


ADK = ["a", "d", "ki"]
ADKC = ["a", "d", "ki", "c"]
ORN1_S = ["bilesen", "a", "dagilim", "k_i", "c"]
ORN1 = [["kalibrasyon", "0.010", "normal", "2", "1"], ["cozunurluk", "0.0005", "rectangular", "", "1"],
        ["sicaklik", "2", "rectangular", "", "0.00115"], ["tekrarlanabilirlik", "0.003", "normal", "1", "1"],
        ["referans", "0.002", "u-shaped", "", "-1"], ["hizalama", "0.004", "triangular", "", "0.5"]]
ORN1_T = T(ORN1_S, ORN1)
ORN1_G = dict(deger="a", dagilim="dagilim", ki="k_i", c="c")
ORN2_S = ["grup", "bilesen", "a", "dagilim", "k_i"]
ORN2 = [["X", "X1", "0.8", "normal", "2"], ["Y", "Y1", "1.2", "u-shaped", ""], ["X", "X2", "0.5", "rectangular", ""],
        ["Y", "Y2", "0.30", "normal", "1.0"], ["X", "X3", "0", "triangular", ""]]
LOT = [["L2", "0.3", "rectangular", "", "1"], ["L1", "0.6", "normal", "2", "1"], ["L2", "0.6", "triangular", "", "1"],
       ["L1", "0.4", "normal", "1", "1"], ["L2", "0.2", "u-shaped", "", "-2"]]
SIFIR = [["0", "rectangular", "", "1"], ["-0", "triangular", "", "1"], ["0.3", "normal", "1", "1"],
         ["0.00", "u-shaped", "", "-1"]]
CSIFIR = [["0.4", "normal", "2", "0"], ["0.4", "normal", "2", "1"], ["0.9", "rectangular", "", "-0.5"]]
GRUPLAR = [["a", "1", "normal", "1"], ["A", "3", "normal", "1"], [" ", "7", "normal", "1"], ["A ", "2", "normal", "1"],
           ["", "6", "normal", "1"], ["A", "4", "normal", "1"]]
UCLU = [["0.3", "rectangular", ""]] * 3
SABIT_S = ["combined_u", "a", "d", "ki", "standard_u", "k"]
SABIT = [["x", "0.12", "normal", "2", "y", "abc"], ["", "0.05", "triangular", "", "-", "2"]]
TASI_S = ["not", "a", "d", "ki", "c"]
TASI = [["", "0.060", "normal", "3.0", "1"], ["ä x ", "0.04", "rectangular", "", "2"]]
N3 = "30000000000000000000000000000000"
TEK = lambda a, ki="1": T(ADK, [[a, "normal", ki]])  # noqa: E731

VEKTORLER = [
    {"id": "summary", "case": "typical", "covers": ["all-distributions", "negative-sensitivity", "summary"],
     "oracle": "summary", "input": UB(ORN1_T, 6, **ORN1_G),
     "expected": SONUC(OZ, [["6", "0.006206", "2", "0.012412"]])},
    {"id": "budget-table", "case": "typical",
     "covers": ["all-distributions", "budget-table", "negative-sensitivity", "unreferenced-cells-kept"],
     "oracle": "budget-table", "input": UB(ORN1_T, 4, per_component=True, **ORN1_G),
     "expected": SONUC(ORN1_S + BU, EK(ORN1, [
         ["0.0050", "64.9126", "0.0062", "0.0124"], ["0.0003", "0.2164", "0.0062", "0.0124"],
         ["0.0013", "4.5785", "0.0062", "0.0124"], ["0.0030", "23.3685", "0.0062", "0.0124"],
         ["0.0014", "5.1930", "0.0062", "0.0124"], ["0.0008", "1.7310", "0.0062", "0.0124"]]))},
    {"id": "grouped-budget", "case": "typical", "covers": ["budget-table", "first-seen-order", "grouped", "zero-value"],
     "oracle": "grouped-budget",
     "input": UB(T(ORN2_S, ORN2), 3, dagilim="dagilim", ki="k_i", grup="grup", coverage_factor="1.96",
                 per_component=True),
     "expected": SONUC(ORN2_S + BU, EK(ORN2, [
         ["0.400", "65.753", "0.493", "0.967"], ["0.849", "88.889", "0.900", "1.764"],
         ["0.289", "34.247", "0.493", "0.967"], ["0.300", "11.111", "0.900", "1.764"],
         ["0.000", "0.000", "0.493", "0.967"]]))},
    {"id": "grouped-summary", "case": "typical", "covers": ["first-seen-order", "grouped", "k-format", "summary"],
     "oracle": "grouped-summary",
     "input": UB(T(["lot", "a", "d", "ki", "c"], LOT), 3, c="c", grup="lot", coverage_factor="2.00"),
     "expected": SONUC(["lot"] + OZ, [["L2", "3", "0.412", "2", "0.825"], ["L1", "2", "0.500", "2", "1.000"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary",
     "covers": ["coverage-factor-range", "decimals-range", "half-up-tie", "k-format"], "oracle": "decimals-range",
     "input": UB(TEK("2.5"), 0, coverage_factor="1.00000000"), "expected": SONUC(OZ, [["1", "3", "1", "3"]])},
    {"id": "decimals-eight-k-ten", "case": "boundary", "covers": ["coverage-factor-range", "decimals-range", "k-format"],
     "oracle": "decimals-range", "input": UB(ORN1_T, 8, coverage_factor="10.0", **ORN1_G),
     "expected": SONUC(OZ, [["6", "0.00620591", "10", "0.06205911"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": UB(TEK("0.5"), 9)},
    {"id": "coverage-factor-below-one", "case": "invalid", "covers": ["coverage-factor-range"], "oracle": "sozlesme",
     "input": UB(TEK("0.5"), 3, coverage_factor="0.99999999")},
    {"id": "coverage-factor-above-ten", "case": "invalid", "covers": ["coverage-factor-range"], "oracle": "sozlesme",
     "input": UB(TEK("0.5"), 3, coverage_factor="10.00000001")},
    {"id": "ki-limits", "case": "boundary", "covers": ["ki-range"], "oracle": "ki-range",
     "input": UB(T(ADK, [["5", "normal", "10"], ["0.5", "normal", "1"]]), 4),
     "expected": SONUC(OZ, [["2", "0.7071", "2", "1.4142"]])},
    {"id": "ki-below-one", "case": "invalid", "covers": ["ki-range"], "oracle": "sozlesme",
     "input": UB(TEK("0.5", "0.99999999"), 3)},
    {"id": "ki-above-ten", "case": "invalid", "covers": ["ki-range"], "oracle": "sozlesme",
     "input": UB(TEK("0.5", "10.00000001"), 3)},
    {"id": "zero-value", "case": "boundary", "covers": ["negative-sensitivity", "negative-zero", "zero-value"],
     "oracle": "zero-value", "input": UB(T(ADKC, SIFIR), 3, c="c", per_component=True),
     "expected": SONUC(ADKC + BU, EK(SIFIR, [
         ["0.000", "0.000", "0.300", "0.600"], ["0.000", "0.000", "0.300", "0.600"],
         ["0.300", "100.000", "0.300", "0.600"], ["0.000", "0.000", "0.300", "0.600"]]))},
    {"id": "value-tiny-negative", "case": "invalid", "covers": ["zero-value"], "oracle": "sozlesme",
     "input": UB(T(ADK, [["0.3", "normal", "1"], ["-0.00000001", "rectangular", ""]]), 3)},
    {"id": "zero-sum-group", "case": "invalid", "covers": ["zero-sum"], "oracle": "sozlesme",
     "input": UB(T(["g", "a", "d", "ki", "c"], [["G1", "0.3", "normal", "1", "1"], ["G2", "0", "normal", "2", "1"],
                                                ["G2", "0.5", "rectangular", "", "0"]]), 3, c="c", grup="g")},
    {"id": "zero-sum-just-outside", "case": "boundary", "covers": ["zero-sum", "zero-value"], "oracle": "zero-sum",
     "input": UB(T(ADK, [["0.00000001", "normal", "1"], ["0", "rectangular", ""]]), 8),
     "expected": SONUC(OZ, [["2", "0.00000001", "2", "0.00000002"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": UB(TEK(N3), 0, coverage_factor="3"),
     "expected": SONUC(OZ, [["1", N3, "3", "90000000000000000000000000000000"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": UB(TEK(N3), 0, coverage_factor="4")},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": UB(TEK("9" * 32 + ".9"), 0, coverage_factor="1")},
    {"id": "no-rows-summary-grouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": UB(T(["g", "a", "d"], []), 2, ki=None, grup="g"), "expected": SONUC(["g"] + OZ, [])},
    {"id": "no-rows-budget", "case": "boundary", "covers": ["budget-table", "no-rows"], "oracle": "no-rows",
     "input": UB(T(ADK, []), 2, per_component=True), "expected": SONUC(ADK + BU, [])},
    {"id": "no-rows-bad-coverage-factor", "case": "invalid", "covers": ["coverage-factor-range", "no-rows"],
     "oracle": "sozlesme", "input": UB(T(ADK, []), 2, coverage_factor="11")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": UB(T(ADK, []), 2, dagilim="dist")},
    # uçlar
    {"id": "zero-sensitivity", "case": "edge", "covers": ["negative-sensitivity", "zero-sensitivity"],
     "oracle": "zero-sensitivity", "input": UB(T(ADKC, CSIFIR), 3, c="c", per_component=True),
     "expected": SONUC(ADKC + BU, EK(CSIFIR, [
         ["0.000", "0.000", "0.328", "0.656"], ["0.200", "37.209", "0.328", "0.656"],
         ["0.260", "62.791", "0.328", "0.656"]]))},
    {"id": "k-format", "case": "edge", "covers": ["k-format"], "oracle": "k-format",
     "input": UB(TEK("0.2", "2"), 2, coverage_factor="02.50"), "expected": SONUC(OZ, [["1", "0.10", "2.5", "0.25"]])},
    {"id": "exact-group-keys", "case": "edge", "covers": ["exact-group-keys", "first-seen-order"],
     "oracle": "exact-group-keys", "input": UB(T(["g", "a", "d", "ki"], GRUPLAR), 1, grup="g"),
     "expected": SONUC(["g"] + OZ, [["a", "1", "1.0", "2", "2.0"], ["A", "2", "5.0", "2", "10.0"],
                                    [" ", "1", "7.0", "2", "14.0"], ["A ", "1", "2.0", "2", "4.0"],
                                    ["", "1", "6.0", "2", "12.0"]])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "pct-sum-not-100"],
     "oracle": "duplicate-rows", "input": UB(T(ADK, UCLU), 3, per_component=True),
     "expected": SONUC(ADK + BU, EK(UCLU, [["0.173", "33.333", "0.300", "0.600"]] * 3))},
    {"id": "fixed-names-in-table", "case": "edge", "covers": ["fixed-names-in-table", "summary"],
     "oracle": "fixed-names-in-table", "input": UB(T(SABIT_S, SABIT), 4),
     "expected": SONUC(OZ, [["2", "0.0634", "2", "0.1268"]])},
    {"id": "no-ki-column", "case": "edge", "covers": ["k-format", "no-ki-column"], "oracle": "no-ki-column",
     "input": UB(T(["a", "d", "c"], [["0.5", "rectangular", "1"], ["0.3", "u-shaped", "1"],
                                     ["1", "triangular", "0.2"]]), 4, ki=None, c="c", coverage_factor="2.5"),
     "expected": SONUC(OZ, [["3", "0.3674", "2.5", "0.9186"]])},
    {"id": "unreferenced-cells-kept", "case": "edge", "covers": ["budget-table", "unreferenced-cells-kept"],
     "oracle": "unreferenced-cells-kept", "input": UB(T(TASI_S, TASI), 4, c="c", per_component=True),
     "expected": SONUC(TASI_S + BU, EK(TASI, [["0.0200", "15.7895", "0.0503", "0.1007"],
                                              ["0.0462", "84.2105", "0.0503", "0.1007"]]))},
    # geçersiz
    {"id": "distribution-capitalized", "case": "invalid", "oracle": "sozlesme",
     "input": UB(T(ADK, [["0.5", "Normal", "2"]]), 3)},
    {"id": "normal-ki-empty", "case": "invalid", "oracle": "sozlesme",
     "input": UB(T(ADK, [["0.5", "rectangular", ""], ["0.4", "normal", ""]]), 3)},
    {"id": "rectangular-ki-filled", "case": "invalid", "oracle": "sozlesme",
     "input": UB(T(ADK, [["0.4", "normal", "2"], ["0.5", "rectangular", "1.732"]]), 3)},
    {"id": "normal-without-ki-column", "case": "invalid", "oracle": "sozlesme",
     "input": UB(T(["a", "d"], [["0.5", "rectangular"], ["0.4", "normal"]]), 3, ki=None)},
    {"id": "coverage-factor-number", "case": "invalid", "oracle": "sozlesme",
     "input": UB(TEK("0.5"), 3, coverage_factor=2)},
    {"id": "per-component-string", "case": "invalid", "oracle": "sozlesme",
     "input": UB(TEK("0.5"), 3, per_component="true")},
    {"id": "group-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": UB(T(["k", "a", "d", "ki"], [["G", "0.5", "normal", "2"]]), 3, grup="k")},
    {"id": "budget-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": UB(T(["a", "d", "ki", "standard_u"], [["0.5", "normal", "2", ""]]), 3, per_component=True)},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEK("0.5"), "value_column": "a", "distribution_column": "d", "coverage_factor_column": "ki"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": UB(TEK("0.5"), 3, degrees_of_freedom="50")},
]
