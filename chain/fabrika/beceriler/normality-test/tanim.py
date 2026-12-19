from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "normality-test"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Test a decimal column per group for normality with the Anderson-Darling statistic (mean and standard "
            "deviation estimated), writing A2, small-sample A*2, an approximate p-value and an optional decision.")
GOVDE = (
    "Bir sayı sütununun değerlerinin, grup başına, ortalaması ve standart sapması örneklemden kestirilen normal "
    "dağılıma uyumunu Anderson-Darling testiyle sınar. Kaynak: Anderson ve Darling (1952, 1954); NIST/SEMATECH "
    "e-Handbook 1.3.5.14; düzeltme A*² = A²·(1 + 0.75/n + 2.25/n²) ve parçalı p yaklaşımı D'Agostino ve Stephens "
    "(1986); erf/erfc Abramowitz ve Stegun (1964). Shapiro-Wilk, Kolmogorov-Smirnov, bilinen μ/σ ile test, başka "
    "dağılımlar ve veri dönüşümü kapsam dışıdır.\n\n"
    "Girdi: `table`, `value_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; `group_column` (yoksa tek grup) ve "
    "`alpha` (ondalık metin, 0 < alpha < 1; yoksa karar sütunu yazılmaz) isteğe bağlıdır; isteğe bağlı alan "
    "`null` olamaz; başka alan yoktur.\n\n"
    "- Değer hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`); negatif ve sıfır geçerli. Grup başına "
    "8 ≤ n ≤ 5000. Bir grubun bütün değerleri sayısal değerce eşitse girdi geçersizdir.\n"
    "- Hesap (prec 50, ROUND_HALF_EVEN): μ ve V kesin kesir; s = √V; z_i = (x_i − μ)/s artan sırada; Φ, erfc'nin "
    "w < 3 için pozitif terimli serisi, w ≥ 3 için 500 terimli sürekli kesriyle; ln Φ alt kuyruktan alınır. "
    "A² = −n − (1/n)·Σ (2i − 1)·[ln Φ(z_i) + ln Φ(−z_(n+1−i))]; A*² = A²·(4n² + 3n + 9)/(4n²).\n"
    "- p (a = A*²): a ≥ 10 → 0; 0.6 ≤ a < 10 → exp(1.2937 − 5.709a + 0.0186a²); 0.34 ≤ a < 0.6 → "
    "exp(0.9177 − 4.279a − 1.38a²); 0.2 ≤ a < 0.34 → 1 − exp(−8.318 + 42.796a − 59.938a²); a < 0.2 → "
    "1 − exp(−13.436 + 101.14a − 223.73a²). Karar: yuvarlanmamış p > alpha ise `yes`, değilse `no`.\n"
    "- Yazım: `mean`, `stdev`, `a2`, `a2_star`, `p_value` `decimals` kesir basamağına yarımda sıfırdan uzağa bir kez "
    "yuvarlanır, tam o kadar basamakla yazılır; `-0` ve üs gösterimi yazılmaz; `n` tam sayı metni. 32 tam "
    "basamağı aşan yuvarlanmış değer girdiyi geçersiz yapar.\n"
    "- Çıkış sütunları: `group_column` (verilmişse), `n`, `mean`, `stdev`, `a2`, `a2_star`, `p_value`, `normal` "
    "(yalnız `alpha` verilmişse). Grup başına bir satır, ilk görülme sırasıyla; grup anahtarı birebir dizgi "
    "eşitliğidir. `group_column` bu yedi addan biri olamaz. Satırsız tablo: yalnız başlık.\n\n"
    "Önkoşullar: `value_column` ve `group_column` tabloda vardır (satır olmasa da) ve farklıdır; her satır başlık "
    "genişliğindedir; diğer sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da tek bir geçersiz grup bütün "
    "girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "value_column", "decimals"],
    "description": "Gözlem tablosu, değer ve grup sütun adları, anlamlılık düzeyi ve kesir basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "alpha": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-group", "single-group"]
SINIRLAR = ["all-equal", "alpha-range", "decimals-range", "integer-digits-max", "n-range", "no-rows", "p-intervals",
            "p-zero-cut"]
UCLAR = ["equal-decimal-forms", "exact-group-keys", "first-seen-order", "fixed-names-in-table", "half-up-tie",
         "negative-values", "negative-zero", "unrounded-decision"]
KAPSAM = {
    "single-group": "Grup yok, n = 10, `alpha` 0.05: simetrik veri, a < 0.2 kolu, `yes` (sözleşme örneği 1).",
    "multi-group": "İki ya da üç grup dağınık satırlarla; `alpha` yok (sözleşme örneği 2) ve `alpha` 0.05 ile "
                   "`yes`/`no` kararları.",
    "n-range": "n = 8 ve n = 5000 geçerli; n = 7 (tek grupta ya da ikinci grupta) ve n = 5001 INVALID_INPUT.",
    "alpha-range": "`alpha` `0.00000001` ve `0.99999999` geçerli; `0`, `1` (satırsız tabloda da) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 INVALID_INPUT.",
    "all-equal": "Bütün değerleri sayısal değerce eşit grup (`5`, `5.0`, `05`) INVALID_INPUT; tek değeri "
                 "`5.00000001` olan grup geçerli.",
    "integer-digits-max": "32 tam basamaklı ortalama geçerli; yuvarlamayla 10^32'ye ulaşan ortalama ve 33 "
                          "basamaklı standart sapma INVALID_INPUT.",
    "p-intervals": "p formülünün dört kolu: a < 0.2, 0.2 ≤ a < 0.34, 0.34 ≤ a < 0.6, 0.6 ≤ a < 10.",
    "p-zero-cut": "a ≥ 10 → p = 0: a = 9.83 (formül) ve 10.22 (kesim) yan yana; a = 386, formülün 1'i aştığı "
                  "bölgede p = 0.",
    "no-rows": "Satırsız tablo: başlık grup ve `alpha` durumuna göre; `alpha` ve sütun varlığı yine denetlenir.",
    "unrounded-decision": "Karar yuvarlanmamış p ile: p = 0.977341180…, `alpha` 0.97734118 → `yes`, 0.97734119 → "
                          "`no`; ikisinde de `p_value` `0.9773`.",
    "half-up-tie": "Ortalama tam yarıda sıfırdan uzağa: 0.125 → `0.13`, −0.125 → `-0.13`, 3.375 → `3.38`, "
                   "10.0625 → `10.063`.",
    "negative-zero": "Ortalama −0.001, `decimals` 2: `0.00` yazılır, `-0.00` değil.",
    "negative-values": "Bütün değerleri eksi grup.",
    "equal-decimal-forms": "`10`, `010.0`, `9.50`, `12.000` sayısal değerleriyle sıralanır ve hesaplanır.",
    "exact-group-keys": "`A`, `a`, `A `, boş ve tek boşluk beş ayrı grup (her biri n = 8).",
    "first-seen-order": "Gruplar ilk görüldükleri sırayla (`hat-2`, `hat-10`, `hat-1`; ada göre değil).",
    "fixed-names-in-table": "Girdi tablosundaki `n`, `p_value` sütunları sorun değildir; diğer sütunların "
                            "hücreleri denetlenmez ve çıkışa geçmez.",
}
ORNEK_GECERLI = "single-group"
ORNEK_GECERSIZ = "n-seven"
OGRETI = ("Anderson-Darling istatistiği, standartlaştırılmış sıralı değerlerin normal dağılım fonksiyonundaki "
          "konumlarının iki kuyruğunu birlikte ağırlıklandırır; A² büyüdükçe normallikten sapma artar. Küçük "
          "örneklem düzeltmesi A*² ile dört parçalı bir formül yaklaşık p verir; A*² ≥ 10'da p = 0 alınır. Karar "
          "yuvarlanmamış p ile verilir. Bütün ara değerler 50 anlamlı basamakla tutulur ve yalnız sonda bir kez "
          "yuvarlanır.")
KAYNAK = ("A² tanımı: Anderson ve Darling (1952, 1954), NIST/SEMATECH e-Handbook 1.3.5.14. A*² düzeltmesi ve "
          "parçalı p katsayıları: D'Agostino ve Stephens (1986), sözleşmede yazıldığı biçimiyle. erf serisi ve "
          "erfc sürekli kesri: Abramowitz ve Stegun (1964) Bölüm 7. Beklenen sonuçlar beceri koşusundan önce "
          "sözleşmedeki hesap yoluyla hesaplandı; yalnız aritmetik denetimi için `decimal` (prec 50) ve "
          "`fractions` ile ayrı küçük bir hesap yapıldı, sözleşmenin üç örneğiyle 50 basamakta örtüştüğü görüldü; "
          "A² değerleri ayrıca kayan noktalı `math.erfc` hesabıyla 13–15 basamakta karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Hesap yolu sözleşmedeki gibidir: μ ve V kesin kesir, s = √V, z_i = (x_i − μ)/s, L(t) = ln Φ(t) (erfc serisi ya da
500 terimli sürekli kesir), T = Σ (2i − 1)(L(z_i) + L(−z_(n+1−i))), A² = −n − T/n, A*² = A²·(4n² + 3n + 9)/(4n²), p
parçalı formülden. Değerler 50 anlamlı basamakla tutuldu, sonda bir kez yarımda sıfırdan uzağa yuvarlandı. A²
değerleri kayan noktalı bağımsız hesapla 13–15 basamakta örtüşür. Yuvarlama sınırına yakın (son basamaktan sonra
4999… ya da 5000… gelen) değer yoktur; bilinçli yarılar `half-up-tie` bölümündedir (kesin kesir ortalamalar).

Varsayımlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Aralık sınırları (A*² = 0.2, 0.34, 0.6, 10) kesin olarak tutturulamaz; her sınırın iki yanından değer sınandı.
- p = alpha eşitliği sonlu ondalık alpha ile tutturulamaz; karar sınırı yuvarlanmış p'nin iki yanındaki alpha ile
  sınandı.

## single-group
Sözleşme örneği 1. μ = 10, V = 0.6/9 = 1/15, s = 0.25819888… → `0.2582`; T = −101.24641876…; A² =
0.12464187… → `0.1246`; A*² = A²·(400 + 30 + 9)/400 = 0.13679445… → `0.1368` (a < 0.2); e = −13.436 +
101.14a − 223.73a² = −3.78720612…; p = 1 − eᵉ = 0.97734118… → `0.9773` > 0.05 → `yes`.

## multi-group
Sözleşme örneği 2 (alpha yok, `decimals` 3). H1 (1,1,1,2,2,3,5,12): μ 27/8 = 3.375 → `3.375`; V 783/56; s 3.7392703…
→ `3.739`; A² 1.04458826… → `1.045`; A*² 1.17924222… → `1.179` (0.6 kolu); p = exp(1.2937 − 5.709a + 0.0186a²) =
0.0044594… → `0.004`. H2 (9 değer): μ 1813/90 = 20.1444… → `20.144`; s 0.3908679… → `0.391`; A² 0.16981664… →
`0.170`; A*² 0.18868516… → `0.189`; p 0.9014940… → `0.901`.

## multi-group-alpha
`alpha` 0.05, `decimals` 3. Gruplar ilk görülme sırasıyla hat-2, hat-10, hat-1.
- hat-2 (1,2,3,4,4,4,6,6,7,9; n 10): μ 46/10 = 4.6 → `4.600`; V = 52.4/9; s 2.41292814… → `2.413`; T =
  −102.27854194…; A² 0.22785419… → `0.228`; A*² = A²·439/400 = 0.25006997… → `0.250` (0.2 ≤ a < 0.34); e =
  −8.318 + 42.796a − 59.938a² = −1.36422768…; p = 1 − eᵉ = 0.74442201… → `0.744` > 0.05 → `yes`.
- hat-10: H1 verisi → `8`, `3.375`, `3.739`, `1.045`, `1.179`, `0.004`; 0.0045 ≤ 0.05 → `no`.
- hat-1 (1,1,2,2,3,3,4,4; n 8): μ 2.5 → `2.500`; V = 10/7; s 1.19522860… → `1.195`; T = −66.78025258…; A²
  0.34753157… → `0.348`; A*² = A²·289/256 = 0.39233056… → `0.392` (0.34 ≤ a < 0.6); e = 0.9177 − 4.279a − 1.38a² =
  −0.97349660…; p = eᵉ = 0.37775985… → `0.378` → `yes`.

## n-range
n = 8: P (yedi `0`, bir `1`) ve N (yedi `0`, bir `-1`), `decimals` 2. μ = ±1/8 = ±0.125 → `0.13` / `-0.13`; V =
(7/64 + 49/64)/7 = 1/8; s = 0.35355339… → `0.35`; A² = 2.40250035… → `2.40` (iki grupta aynı: z aynalanır);
A*² = A²·289/256 = 2.71219767… → `2.71` (0.6 kolu); p = exp(−14.0534146) = 7.88·10⁻⁷ → `0.00`.
n = 5000: 2500 `0` ve 2500 `1` sırayla, `decimals` 4. μ 0.5 → `0.5000`; V = 1250/4999; s = 0.50005000… → `0.5001`;
z = ±0.99990…; T = −29490209.43489…; A² = 898.04188697… → `898.0419`; A*² = 898.17667408… → `898.1767`; a ≥ 10 →
p `0.0000`. n = 7 (tek grup ya da ikinci grup) ve n = 5001 → INVALID_INPUT.

## alpha-range
`alpha` 0.00000001 (alt uç), n = 1000 (999 `0`, bir `1`), `decimals` 4: μ 1/1000 → `0.0010`; V = 0.999/999 =
1/1000; s = 0.03162277… → `0.0316`; en büyük z = 0.999/s = 31.59…, w = z/√2 ≈ 22.3 ≥ 3 → sürekli kesir; T =
−1385996.99918875…; A² = 385.99699918… → `385.9970`; A*² = 386.28736543… → `386.2874` ≥ 10 → p = 0 → `0.0000`;
0 ≤ 1e-8 → `no`. Formül uygulansaydı üs 1.2937 − 5.709a + 0.0186a² ≈ +571 olur, p 1'i aşardı.
`alpha` 0.99999999 (üst uç), örnek 1 verisi, `decimals` 8: μ `10.00000000`; s `0.25819889`; A² 0.12464187|69… →
`0.12464188`; A*² 0.13679445|99… → `0.13679446`; p 0.97734118|05… → `0.97734118`; p < 0.99999999 → `no`.
`alpha` `0` ve satırsız tabloda `1` → INVALID_INPUT.

## decimals-range
`decimals` 0, örnek 1 verisi, `alpha` yok: μ `10`; s 0.258 → `0`; A² 0.125 → `0`; A*² 0.137 → `0`; p 0.977 → `1`.
`decimals` 8 alpha-range bölümünde. `decimals` 9 → INVALID_INPUT.

## all-equal
`5`, `5.0`, `05`, `5`, `5.00`, `005`, `5`, `5` → hepsi 5 → s = 0 → INVALID_INPUT.
Hemen yanı: yedi `5`, bir `5.00000001`, `decimals` 8. μ = 5 + 10⁻⁸/8 = 5 + 1.25·10⁻⁹ → `5.00000000`; s = 10⁻⁸·√(1/8)
= 3.5355·10⁻⁹ → `0.00000000`. z değerleri n-range'deki P grubuyla aynı (ölçek değişmez): A² 2.40250035|83… →
`2.40250036`; A*² 2.71219767|01… → `2.71219767`; p = 7.8827833·10⁻⁷ → `0.00000079`.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). Yedi `N.9`, bir `N.8`: μ = N + 0.8875 (kesin); `decimals` 1 →
`N.9` (32 tam basamak, geçerli); s = 0.1·√(1/8) = 0.0353553… → `0.0`; z değerleri P grubuyla aynı: A² `2.4`, A*²
`2.7`, p `0.0`. Aynı veri `decimals` 0 → μ N.8875 → 10³² (33 basamak) → INVALID_INPUT. Dört `-N`, dört `N`: μ 0,
s = N·√(8/7) ≈ 1.069·10³² (33 tam basamak) → INVALID_INPUT.

## p-zero-cut
`decimals` 8. G26 (25 `0`, bir `1`): μ 1/26 = 0.0384615|38… → `0.03846154`; s = √(1/26) = 0.19611613|51… →
`0.19611614`; A² 9.52792430|00… → `9.52792430`; A*² = A²·(2704 + 78 + 9)/2704 = 9.83448103|60… → `9.83448104` (< 10,
formül: e = −53.05, p = 9.1·10⁻²⁴) → `0.00000000`. G27 (26 `0`, bir `1`): μ 1/27 → `0.03703704`; s √(1/27) =
0.19245008|97… → `0.19245009`; A² 9.91879859|54… → `9.91879860`; A*² = A²·2925/2916 = 10.22493435|45… →
`10.22493435` ≥ 10 → p = 0 → `0.00000000`.

## no-rows
Grup ve `alpha` var: [g, n, mean, stdev, a2, a2_star, p_value, normal], rows []. İkisi de yok: [n, mean, stdev,
a2, a2_star, p_value], rows []. Satırsızken `alpha` `1` ya da tabloda olmayan `value_column` → INVALID_INPUT.

## unrounded-decision
Örnek 1 verisi, `decimals` 4, p = 0.97734118…. `alpha` 0.97734118 → p > alpha → `yes`; `alpha` 0.97734119 →
p < alpha → `no`. İkisinde de satır `10`, `10.0000`, `0.2582`, `0.1246`, `0.1368`, `0.9773`.

## negative-zero
0.01, −0.01, 0.01, −0.01, 0.01, −0.01, 0, −0.008; `decimals` 2. Toplam −0.008, μ = −0.001 → `0.00`; s =
0.0096806… → `0.01`; A² 0.82010586… → `0.82`; A*² 0.92582263… → `0.93`; p = exp(−3.97587848) = 0.01876281… → `0.02`.

## equal-decimal-forms
`10`, `9.50`, `010.0`, `9.5`, `11`, `10.50`, `8`, `12.000` = 10, 9.5, 10, 9.5, 11, 10.5, 8, 12; `decimals` 3. Toplam
80.5, μ = 161/16 = 10.0625 → yarı → `10.063`; s 1.17830083… → `1.178`; A² 0.23721574… → `0.237`; A*² 0.26779433… →
`0.268` (0.2 kolu); p = 1 − exp(−1.15585577) = 0.68521196… → `0.685`.

## negative-values
−3.2, −1.5, −2.8, −4.1, −0.6, −2.2, −3.9, −1.1, −2.5; `decimals` 3. μ = −21.9/9 = −73/30 = −2.4333… → `-2.433`;
s 1.21037184… → `1.210`; A² 0.15671986… → `0.157`; A*² 0.17413318… → `0.174` (a < 0.2); p 0.92633242… → `0.926`.

## exact-group-keys
`decimals` 2, satırlar karışık; sıra A, a, "A ", "", " ".
A (1…8): μ 4.5 → `4.50`; s √6 = 2.4494897… → `2.45`; A² 0.13400045… → `0.13`; A*² 0.15127395… → `0.15`; p
0.96145569… → `0.96`. a (1,1,2,2,3,3,4,4): `2.50`, `1.20`, `0.35`, `0.39`, `0.38`. "A " (yedi `0`, bir `1`): `0.13`,
`0.35`, `2.40`, `2.71`, `0.00`. "" (1,2,2,3,3,3,4,9): μ 27/8 = 3.375 → yarı → `3.38`; s 2.44584195… → `2.45`; A²
0.88245799… → `0.88`; A*² 0.99621234… → `1.00`; p 0.01258541… → `0.01`. " " (2,3,3,4,4,5,6,9): μ 4.5 → `4.50`; s
2.20389266… → `2.20`; A² 0.39503473… → `0.40`; A*² 0.44595718… → `0.45`; p 0.28223869… → `0.28`.

## fixed-names-in-table
Sütunlar n, x, p_value, g; değer x, grup g (tek grup G), örnek 1 verisi, `decimals` 4, `alpha` yok: G, `10`,
`10.0000`, `0.2582`, `0.1246`, `0.1368`, `0.9773`. n ve p_value hücrelerindeki `abc`, boş, `-` denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
CK = ["n", "mean", "stdev", "a2", "a2_star", "p_value"]
CKA = CK + ["normal"]


def NT(tablo, dec, deger="x", grup=None, alpha=None, **ek):
    girdi = {"table": tablo, "value_column": deger, "decimals": dec}
    if grup is not None:
        girdi["group_column"] = grup
    if alpha is not None:
        girdi["alpha"] = alpha
    girdi.update(ek)
    return girdi


TEKS = lambda degerler: T(["x"], [[d] for d in degerler])  # noqa: E731
GRS = lambda *gruplar: [[g, d] for g, ds in gruplar for d in ds]  # noqa: E731


def KARIS(*gruplar):
    """Grupların satırlarını sırayla birer birer karıştırır (dağınık satırlar)."""
    satirlar, en = [], max(len(ds) for _, ds in gruplar)
    for i in range(en):
        for g, ds in gruplar:
            if i < len(ds):
                satirlar.append([g, ds[i]])
    return satirlar


EX1 = ["9.8", "10.1", "10.0", "9.9", "10.3", "10.2", "9.7", "10.0", "10.4", "9.6"]
EX1_T = T(["parca", "cap"], [[f"P{i + 1}", d] for i, d in enumerate(EX1)])
EX1_S = ["10", "10.0000", "0.2582", "0.1246", "0.1368", "0.9773"]
EX2 = [["H1", "12"], ["H2", "20.5"], ["H1", "1"], ["H2", "19.8"], ["H1", "2"], ["H2", "20.1"], ["H1", "1"],
       ["H2", "20.9"], ["H1", "5"], ["H2", "19.6"], ["H1", "3"], ["H2", "20.3"], ["H1", "1"], ["H2", "20.0"],
       ["H1", "2"], ["H2", "19.9"], ["H2", "20.2"]]
VB = ["1", "2", "3", "4", "4", "4", "6", "6", "7", "9"]
VC = ["1", "1", "2", "2", "3", "3", "4", "4"]
VH1 = ["12", "1", "2", "1", "5", "3", "1", "2"]
SEKIZ = ["0"] * 7 + ["1"]
N = "9" * 32
NEGSIFIR = ["0.01", "-0.01", "0.01", "-0.01", "0.01", "-0.01", "0", "-0.008"]
BICIM = ["10", "9.50", "010.0", "9.5", "11", "10.50", "8", "12.000"]
EKSI = ["-3.2", "-1.5", "-2.8", "-4.1", "-0.6", "-2.2", "-3.9", "-1.1", "-2.5"]
ANAHTAR = KARIS(("A", ["1", "2", "3", "4", "5", "6", "7", "8"]), ("a", VC), ("A ", SEKIZ),
                ("", ["1", "2", "2", "3", "3", "3", "4", "9"]), (" ", ["2", "3", "3", "4", "4", "5", "6", "9"]))
SABIT = [["abc", d, "" if i % 2 else "-", "G"] for i, d in enumerate(EX1)]

VEKTORLER = [
    {"id": "single-group", "case": "typical", "covers": ["p-intervals", "single-group"], "oracle": "single-group",
     "input": NT(EX1_T, 4, deger="cap", alpha="0.05"), "expected": SONUC(CKA, [EX1_S + ["yes"]])},
    {"id": "multi-group", "case": "typical", "covers": ["first-seen-order", "multi-group", "p-intervals"],
     "oracle": "multi-group", "input": NT(T(["hat", "olcum"], EX2), 3, deger="olcum", grup="hat"),
     "expected": SONUC(["hat"] + CK, [["H1", "8", "3.375", "3.739", "1.045", "1.179", "0.004"],
                                      ["H2", "9", "20.144", "0.391", "0.170", "0.189", "0.901"]])},
    {"id": "multi-group-alpha", "case": "typical", "covers": ["first-seen-order", "multi-group", "p-intervals"],
     "oracle": "multi-group-alpha",
     "input": NT(T(["hat", "x"], KARIS(("hat-2", VB), ("hat-10", VH1), ("hat-1", VC))), 3, grup="hat",
                 alpha="0.05"),
     "expected": SONUC(["hat"] + CKA, [["hat-2", "10", "4.600", "2.413", "0.228", "0.250", "0.744", "yes"],
                                       ["hat-10", "8", "3.375", "3.739", "1.045", "1.179", "0.004", "no"],
                                       ["hat-1", "8", "2.500", "1.195", "0.348", "0.392", "0.378", "yes"]])},
    # sınırlar
    {"id": "n-eight", "case": "boundary", "covers": ["half-up-tie", "n-range"], "oracle": "n-range",
     "input": NT(T(["g", "x"], GRS(("P", SEKIZ), ("N", ["0"] * 7 + ["-1"]))), 2, grup="g"),
     "expected": SONUC(["g"] + CK, [["P", "8", "0.13", "0.35", "2.40", "2.71", "0.00"],
                                    ["N", "8", "-0.13", "0.35", "2.40", "2.71", "0.00"]])},
    {"id": "n-seven", "case": "invalid", "covers": ["n-range"], "oracle": "sozlesme",
     "input": NT(TEKS(["0"] * 6 + ["1"]), 2)},
    {"id": "n-seven-second-group", "case": "invalid", "covers": ["n-range"], "oracle": "sozlesme",
     "input": NT(T(["g", "x"], GRS(("P", SEKIZ), ("Q", ["0"] * 6 + ["1"]))), 2, grup="g")},
    {"id": "n-five-thousand", "case": "boundary", "covers": ["n-range", "p-zero-cut"], "oracle": "n-range",
     "input": NT(TEKS(["0", "1"] * 2500), 4),
     "expected": SONUC(CK, [["5000", "0.5000", "0.5001", "898.0419", "898.1767", "0.0000"]])},
    {"id": "n-five-thousand-one", "case": "invalid", "covers": ["n-range"], "oracle": "sozlesme",
     "input": NT(TEKS(["0", "1"] * 2500 + ["0"]), 4)},
    {"id": "alpha-min-n-thousand", "case": "boundary", "covers": ["alpha-range", "p-zero-cut"],
     "oracle": "alpha-range", "input": NT(TEKS(["0"] * 999 + ["1"]), 4, alpha="0.00000001"),
     "expected": SONUC(CKA, [["1000", "0.0010", "0.0316", "385.9970", "386.2874", "0.0000", "no"]])},
    {"id": "alpha-max-decimals-eight", "case": "boundary", "covers": ["alpha-range", "decimals-range"],
     "oracle": "alpha-range", "input": NT(EX1_T, 8, deger="cap", alpha="0.99999999"),
     "expected": SONUC(CKA, [["10", "10.00000000", "0.25819889", "0.12464188", "0.13679446", "0.97734118", "no"]])},
    {"id": "alpha-zero", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": NT(EX1_T, 4, deger="cap", alpha="0")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": NT(EX1_T, 0, deger="cap"), "expected": SONUC(CK, [["10", "10", "0", "0", "0", "1"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NT(EX1_T, 9, deger="cap")},
    {"id": "all-equal", "case": "invalid", "covers": ["all-equal"], "oracle": "sozlesme",
     "input": NT(TEKS(["5", "5.0", "05", "5", "5.00", "005", "5", "5"]), 2)},
    {"id": "all-equal-just-outside", "case": "boundary", "covers": ["all-equal"], "oracle": "all-equal",
     "input": NT(TEKS(["5"] * 7 + ["5.00000001"]), 8),
     "expected": SONUC(CK, [["8", "5.00000000", "0.00000000", "2.40250036", "2.71219767", "0.00000079"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": NT(TEKS([N + ".9"] * 7 + [N + ".8"]), 1),
     "expected": SONUC(CK, [["8", N + ".9", "0.0", "2.4", "2.7", "0.0"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": NT(TEKS([N + ".9"] * 7 + [N + ".8"]), 0)},
    {"id": "integer-digits-over-stdev", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": NT(TEKS(["-" + N] * 4 + [N] * 4), 0)},
    {"id": "p-zero-cut-edge", "case": "boundary", "covers": ["p-intervals", "p-zero-cut"], "oracle": "p-zero-cut",
     "input": NT(T(["g", "x"], GRS(("G26", ["0"] * 25 + ["1"]), ("G27", ["0"] * 26 + ["1"]))), 8, grup="g"),
     "expected": SONUC(["g"] + CK, [
         ["G26", "26", "0.03846154", "0.19611614", "9.52792430", "9.83448104", "0.00000000"],
         ["G27", "27", "0.03703704", "0.19245009", "9.91879860", "10.22493435", "0.00000000"]])},
    {"id": "no-rows-group-alpha", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": NT(T(["g", "x"], []), 2, grup="g", alpha="0.05"), "expected": SONUC(["g"] + CKA, [])},
    {"id": "no-rows-plain", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": NT(T(["x"], []), 2), "expected": SONUC(CK, [])},
    {"id": "no-rows-alpha-one", "case": "invalid", "covers": ["alpha-range", "no-rows"], "oracle": "sozlesme",
     "input": NT(T(["x"], []), 2, alpha="1")},
    {"id": "no-rows-unknown-value-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": NT(T(["g", "x"], []), 2, deger="y", grup="g")},
    # uçlar
    {"id": "unrounded-decision-yes", "case": "edge", "covers": ["unrounded-decision"], "oracle": "unrounded-decision",
     "input": NT(EX1_T, 4, deger="cap", alpha="0.97734118"), "expected": SONUC(CKA, [EX1_S + ["yes"]])},
    {"id": "unrounded-decision-no", "case": "edge", "covers": ["unrounded-decision"], "oracle": "unrounded-decision",
     "input": NT(EX1_T, 4, deger="cap", alpha="0.97734119"), "expected": SONUC(CKA, [EX1_S + ["no"]])},
    {"id": "negative-zero-mean", "case": "edge", "covers": ["negative-values", "negative-zero"],
     "oracle": "negative-zero", "input": NT(TEKS(NEGSIFIR), 2),
     "expected": SONUC(CK, [["8", "0.00", "0.01", "0.82", "0.93", "0.02"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "half-up-tie"],
     "oracle": "equal-decimal-forms", "input": NT(TEKS(BICIM), 3),
     "expected": SONUC(CK, [["8", "10.063", "1.178", "0.237", "0.268", "0.685"]])},
    {"id": "negative-values", "case": "edge", "covers": ["negative-values"], "oracle": "negative-values",
     "input": NT(TEKS(EKSI), 3), "expected": SONUC(CK, [["9", "-2.433", "1.210", "0.157", "0.174", "0.926"]])},
    {"id": "exact-group-keys", "case": "edge", "covers": ["exact-group-keys", "first-seen-order", "half-up-tie"],
     "oracle": "exact-group-keys", "input": NT(T(["g", "x"], ANAHTAR), 2, grup="g"),
     "expected": SONUC(["g"] + CK, [["A", "8", "4.50", "2.45", "0.13", "0.15", "0.96"],
                                    ["a", "8", "2.50", "1.20", "0.35", "0.39", "0.38"],
                                    ["A ", "8", "0.13", "0.35", "2.40", "2.71", "0.00"],
                                    ["", "8", "3.38", "2.45", "0.88", "1.00", "0.01"],
                                    [" ", "8", "4.50", "2.20", "0.40", "0.45", "0.28"]])},
    {"id": "fixed-names-in-table", "case": "edge", "covers": ["fixed-names-in-table"],
     "oracle": "fixed-names-in-table", "input": NT(T(["n", "x", "p_value", "g"], SABIT), 4, grup="g"),
     "expected": SONUC(["g"] + CK, [["G"] + EX1_S])},
    # geçersiz
    {"id": "value-empty", "case": "invalid", "oracle": "sozlesme", "input": NT(TEKS(VC[:7] + [""]), 2)},
    {"id": "value-nan", "case": "invalid", "oracle": "sozlesme", "input": NT(TEKS(VC[:7] + ["NaN"]), 2)},
    {"id": "alpha-number", "case": "invalid", "oracle": "sozlesme",
     "input": NT(EX1_T, 4, deger="cap", alpha=0.05)},
    {"id": "alpha-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**NT(EX1_T, 4, deger="cap"), "alpha": None}},
    {"id": "decimals-string", "case": "invalid", "oracle": "sozlesme", "input": NT(EX1_T, "4", deger="cap")},
    {"id": "group-column-p-value", "case": "invalid", "oracle": "sozlesme",
     "input": NT(T(["p_value", "x"], GRS(("G", VC))), 2, grup="p_value")},
    {"id": "group-column-normal-without-alpha", "case": "invalid", "oracle": "sozlesme",
     "input": NT(T(["normal", "x"], GRS(("G", VC))), 2, grup="normal")},
    {"id": "value-equals-group-column", "case": "invalid", "oracle": "sozlesme",
     "input": NT(TEKS(VC), 2, grup="x")},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": TEKS(VC), "value_column": "x"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": NT(TEKS(VC), 2, method="shapiro")},
]
