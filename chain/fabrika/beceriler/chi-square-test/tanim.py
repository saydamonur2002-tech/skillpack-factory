from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "chi-square-test"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build the contingency table of two categorical columns of the shared table and compute the exact "
            "Pearson chi-square statistic, degrees of freedom and smallest expected count against a given "
            "critical value. Use it for independence tests on survey or count data.")
GOVDE = (
    "Satırları tek tek gözlemler (ya da `weight_column` ile sayılı gözlem grupları) olan ortak tablodan iki "
    "kategorik değişkenin çapraz tablosunu kurar; Pearson ki-kare bağımsızlık istatistiğini, serbestlik "
    "derecesini ve en küçük beklenen frekansı hesaplar ve istatistiği kullanıcının verdiği kritik değerle "
    "karşılaştırır. Kaynak: Pearson, K. (1900), Philosophical Magazine, Seri 5, Cilt 50 (kamu malı; atıf "
    "bellekten, doğrulanmadı). p değeri hesaplanmaz; kritik değeri kullanıcı verir.\n\n"
    "Girdi: `table`, `row_column`, `column_column`, `weight_column` (isteğe bağlı; yoksa her satır 1 gözlem), "
    "`critical_value` (ondalık metin), `decimals` (0–8 JSON tam sayısı), `significant_label`, "
    "`not_significant_label`; başka alan yoktur. Verilen sütun adları birbirinden farklıdır ve tabloda vardır.\n\n"
    "- Kategori hücreleri birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlı, kırpma yok; yalnız boşluktan "
    "oluşan değer ayrı bir kategoridir; boş hücre (`\"\"`) geçersizdir.\n"
    "- Ağırlık hücresi ondalık metin, tam sayı değerli ve ≥ 0 (`4.0` = 4, `-0` = 0; `2.5`, `-1`, `\"\"` "
    "geçersiz). Aynı (satır, sütun) çifti birden çok satırda geçebilir; ağırlıkları toplanır. Ağırlığı 0 olan "
    "satır geçerlidir ve bir şey eklemez.\n"
    "- r ve c tabloda görülen farklı satır ve sütun kategorisi sayısıdır; r < 2 ya da c < 2 (satırsız tablo dahil) "
    "geçersizdir. Toplam ağırlığı 0 olan kategori geçersizdir. Hiç görülmeyen çiftin gözlenen frekansı 0'dır.\n"
    "- Hesap kesin kesirle: B_ij = R_i·C_j/T; χ² = Σ (G_ij − B_ij)²/B_ij; sd = (r − 1)(c − 1); en küçük beklenen "
    "frekans = min B_ij.\n"
    "- Karar: kesin (yuvarlanmamış) χ² ≥ `critical_value` (eşitlik dahil) ise `significant_label`, değilse "
    "`not_significant_label`. `critical_value` > 0; iki etiket boş olmayan, birbirinden farklı metinlerdir ve "
    "hücreye birebir yazılır.\n"
    "- Yazım: `chi_square` ve `min_expected` `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok); `df` ondalıksız tam sayı "
    "metnidir. Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış yeni, tek satırlı tablodur; sütunlar sırasıyla `chi_square`, `df`, `min_expected`, `decision`. Sabit "
    "adların girdi tablosunda bulunması sorun değildir. Adı geçmeyen sütunlar denetlenmez.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Her satır "
    "başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Sonuç kategori "
    "sırasına bağlı değildir; kayan nokta yoktur.\n\n"
    "Kapsam dışı: p değeri, Yates düzeltmesi, Fisher kesin testi, küçük beklenen frekans uyarısı, Cramér V ve artık "
    "analizi. \"Anlamlı\" etiketi yalnız mekanik bir karşılaştırmadır; bilimsel ya da resmî bir sonuç, karar veya "
    "tavsiye değildir.")
_ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "row_column", "column_column", "critical_value", "decimals", "significant_label",
                 "not_significant_label"],
    "description": "Gözlem tablosu, satır ve sütun değişkeni sütunları, isteğe bağlı ağırlık sütunu, kritik değer, "
                   "kesir basamağı ve iki karar etiketi.",
    "properties": {
        "table": TABLO, "row_column": SUTUN_ADI, "column_column": SUTUN_ADI, "weight_column": SUTUN_ADI,
        "critical_value": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "significant_label": _ETIKET, "not_significant_label": _ETIKET,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["rectangular-table", "unweighted", "weighted"]
SINIRLAR = ["category-count-min", "critical-equality", "critical-positive", "decimals-range", "integer-digits-max",
            "weight-integer", "zero-weight"]
UCLAR = ["duplicate-pairs", "exact-categories", "exact-comparison", "fixed-output-names", "half-up-tie",
         "order-independent", "unseen-pair-zero", "weight-decimal-forms"]
KAPSAM = {
    "weighted": "Ağırlık sütunlu 2×2 (sözleşme Örnek 1): yinelenen çift toplanır, χ² = 16/3.",
    "unweighted": "Ağırlıksız tek tek gözlemler, 2×3 (sözleşme Örnek 2): χ² = 23/15, sd 2.",
    "rectangular-table": "3×3 ağırlıklı tablo: sd 4, beklenen frekanslar 20/3, χ² = 15/2.",
    "category-count-min": "r = c = 2 geçerli; tek satır kategorisi, tek sütun kategorisi ve satırsız tablo "
                          "INVALID_INPUT.",
    "critical-equality": "χ² = 4 ile kritik `4` eşit → anlamlı; `3.99999999` anlamlı, `4.00000001` anlamlı değil.",
    "critical-positive": "Kritik `0.00000001` geçerli (χ² = 0 ondan küçük); `0`, `-0` ve `-3.841` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "zero-weight": "Ağırlığı `0` ya da `-0` olan satır bir şey eklemez; toplamı 0 olan satır ya da sütun kategorisi "
                   "INVALID_INPUT.",
    "weight-integer": "`2.00000000` ve `0006.000` tam sayı değerli, geçerli; `2.00000001`, `2.5`, `-1` ve `\"\"` "
                      "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı χ² ve en küçük beklenen frekans geçerli; 33 basamaklı χ² INVALID_INPUT.",
    "duplicate-pairs": "Aynı (satır, sütun) çiftinin ağırlıkları toplanır.",
    "unseen-pair-zero": "Hiç görülmeyen çiftin gözlenen frekansı 0 olarak hesaba katılır (köşegen tablo).",
    "exact-categories": "`A` ile `a`, `Evet` ile `evet` ayrı kategoriler; yalnız boşluktan oluşan `\" \"` ayrı "
                        "bir kategori.",
    "order-independent": "Satırların sırası ve kategorilerin ilk görülme sırası sonucu değiştirmez.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 3/2 → `2`, en küçük beklenen 3/2 → `2`, 5/16 → `0.313`.",
    "exact-comparison": "Karar yuvarlanmamış χ² ile: 1110/289 = 3.84083… `3.841` yazılır ama kritik `3.841`'den "
                        "küçük → anlamlı değil.",
    "fixed-output-names": "Girdi tablosunda `chi_square`, `df`, `decision`, `min_expected` adlı sütunlar bulunabilir; "
                          "adı geçmeyen sütunlar denetlenmez.",
    "weight-decimal-forms": "`006`, `2.0`, `2.00000000`, `0006.000` sayısal değeriyle toplanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "one-row-category"
OGRETI = ("Beklenen frekans, satır toplamı çarpı sütun toplamı bölü genel toplamdır; χ² her hücrede (gözlenen − "
          "beklenen)² / beklenen terimlerinin toplamıdır. Hesap kesin kesirle yapılır, yalnız yazımda bir kez "
          "`half_up` ile yuvarlanır; karar yuvarlanmamış χ² ile kritik değerin kesin karşılaştırmasıdır (eşitlik "
          "anlamlı sayılır). Görülmeyen çift 0 gözlemdir; toplamı 0 olan kategori ya da tek kategorili değişken "
          "girdiyi geçersiz kılar.")
KAYNAK = ("Formül: Pearson, K. (1900), \"On the criterion that a given system of deviations...\", Philosophical "
          "Magazine, Seri 5, Cilt 50 (kamu malı; atıf bellekten, doğrulanmadı): B = R·C/T, χ² = Σ (G − B)²/B, "
          "sd = (r − 1)(c − 1). Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (2×2 için ayrıca "
          "χ² = T(ad − bc)²/(R₁R₂C₁C₂) kısa yoluyla çapraz denetlendi); yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle hesaplanmış "
          "örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

N3 = "3" + "0" * 31  # 3·10^31, 32 basamak
N5 = "5" + "0" * 31  # 5·10^31, 32 basamak

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her vektörde gözlenen tablo G kuruldu (ağırlıksızsa satır başına 1), satır toplamları R, sütun
toplamları C, genel toplam T; B = R·C/T; χ² = Σ (G − B)²/B kesin kesirle. 2×2 tablolarda ayrıca
χ² = T(ad − bc)²/(R₁R₂C₁C₂) ile çapraz denetlendi. Yazım `half_up`, tam `decimals` basamak. Çıkış sütunları
chi_square, df, min_expected, decision; tek satır. Etiketler aksi yazılmadıkça `anlamli` / `anlamli_degil`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir (sözleşme örnekleri).
- χ² = 0 için yazım `0.00` biçimindedir (`decimals` 2); χ² ≥ 0 olduğundan `-0` sorunu yoktur.
- "Sonuç 32 tam basamağı aşarsa" yazılacak `chi_square` ve `min_expected` değerine uygulandı. Ara toplamların
  (R, C, T) 32 basamağı aşması sözleşmede ayrıca düzenlenmediği için bunu sınayan vektör yazılmadı; büyük sayı
  vektörlerinde T de 32 basamağı aşmaz (geçerli vektörde T = 6·10^31), aşan vektör zaten sonuçtan geçersizdir.
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi.

## contract-example-1
Sözleşme Örnek 1 aynen. G1-Evet 20 + 10 = 30, G1-Hayir 10, G2-Evet 20, G2-Hayir 20. R 40, 40; C 50, 30; T 80.
B 25, 15, 25, 15. Terimler: (30 − 25)²/25 = 1, (10 − 15)²/15 = 5/3, (20 − 25)²/25 = 1,
(20 − 15)²/15 = 5/3 → 16/3 = 5.3333… → `5.333`. Kısa yol: 80·(30·20 − 10·20)²/(40·40·50·30) = 80·160000/2400000
= 16/3. sd 1; min B 15 → `15.000`; 16/3 ≥ 3.841 → anlamli.

## contract-example-2
Sözleşme Örnek 2 aynen. G1 (X 2, Y 1, Z 3), G2 (X 1, Y 3, Z 2). R 6, 6; C 3, 4, 5; T 12; B her satırda
(3/2, 2, 5/2). Terimler: 1/6, 1/2, 1/10 (her satırda) → χ² = 2·(5/30 + 15/30 + 3/30) = 46/30 = 23/15 =
1.5333… → `1.533`; sd 2; min 3/2 → `1.500`; 23/15 < 5.991 → anlamli_degil. `kod` sütunu denetlenmez.

## contract-example-3
Sözleşme Örnek 3 aynen. G (6, 2; 2, 6); R = C = 8, 8; T 16; B hep 4. χ² = 4·(2²/4) = 4 → `4.00`; sd 1;
min `4.00`; kritik `4` ile eşit → anlamli.

## three-by-three
Satırlar A, B, C; sütunlar X, Y, Z; ağırlıklar A (10, 5, 5), B (5, 10, 5), C (5, 5, 10); satırlar karışık sırada,
A-X iki satıra bölünmüş (6 + 4). R = C = 20; T 60; B hep 400/60 = 20/3. G = 10 terimi (10/3)²/(20/3) = 5/3;
G = 5 terimi (5/3)²/(20/3) = 5/12. Satır başına 5/3 + 5/12 + 5/12 = 5/2; χ² = 15/2 = 7.5 → `7.50`;
sd (3 − 1)(3 − 1) = 4; min 20/3 = 6.666… → `6.67`; 7.5 < 9.488 → anlamli_degil.

## critical-just-above
Örnek 3 tablosu, χ² = 4. Kritik `4.00000001` → 4 < kritik → anlamli_degil. Yazım `4.00`, `1`, `4.00`.

## critical-just-below
Örnek 3 tablosu, χ² = 4. Kritik `3.99999999` → 4 ≥ kritik → anlamli. Yazım `4.00`, `1`, `4.00`.

## critical-tiny
Bağımsız tablo G (2, 2; 2, 2): B hep 2, bütün terimler 0 → χ² = 0 → `0.00`; sd 1; min `2.00`. Kritik
`0.00000001` > 0 → 0 < kritik → anlamli_degil.

## decimals-zero
Örnek 1 tablosu, decimals 0: 16/3 = 5.33… → `5`; min 15 → `15`; anlamli.

## decimals-eight
Örnek 2 tablosu, decimals 8: 23/15 = 1.53333333|33… → `1.53333333`; min `1.50000000`; anlamli_degil.

## zero-weight-rows
Örnek 3 tablosu + (G2, Evet, `0`) ve (G1, Hayir, `-0`): toplamlar değişmez → `4.00`, `1`, `4.00`, anlamli.

## weight-integer-forms
Örnek 3 tablosu, ağırlıklar `006`, `2.0`, `2.00000000`, `0006.000` (6, 2, 2, 6) → `4.00`, `1`, `4.00`, anlamli
(kritik `4`).

## integer-digits-max
Köşegen tablo: G1-X a, G2-Y a, a = 3·10^31 (32 basamak). R = C = a, a; T = 2a = 6·10^31; B hep a/2. Her terim
(a/2)²/(a/2) = a/2 → χ² = 2a = 6·10^31 (32 basamak) → `60000000000000000000000000000000.00`; sd 1;
min a/2 = 1.5·10^31 → `15000000000000000000000000000000.00`; anlamli.
Geçersiz (integer-digits-over): a = 5·10^31 → χ² = 10^32 (33 basamak) → INVALID_INPUT.

## unseen-pair-zero
G1-X 5, G2-Y 5; G1-Y ve G2-X hiç yok (0). R = C = 5, 5; T 10; B hep 2.5. Terimler 2.5²/2.5 = 2.5 dört kez →
χ² = 10 → `10.00`; sd 1; min `2.50`; 10 ≥ 3.841 → anlamli. Kısa yol: 10·(25 − 0)²/(5·5·5·5) = 10.

## exact-categories
Ağırlıksız 8 satır. Satır değişkeni `A`, `a`; sütun değişkeni `Evet`, `evet`, `" "`. A: Evet 2, evet 1, " " 1;
a: Evet 1, evet 2, " " 1. R 4, 4; C 3, 3, 2; T 8; B her satırda (1.5, 1.5, 1). A terimleri (0.5)²/1.5 = 1/6,
1/6, 0; a aynı → χ² = 4/6 = 2/3 → `0.667`; sd (2 − 1)(3 − 1) = 2; min `1.000`; 2/3 < 5.991 → anlamli_degil.

## order-independent
Örnek 2'nin 12 gözlemi ters ve karışık sırada (önce G2, önce Z): aynı G → `1.533`, `2`, `1.500`, anlamli_degil.

## half-up-tie-integer
G (3, 3; 1, 5); R 6, 6; C 4, 8; T 12; B her satırda (2, 4). Terimler 1/2, 1/4, 1/2, 1/4 → χ² = 3/2. Kısa yol:
12·(15 − 3)²/(6·6·4·8) = 1728/1152 = 3/2. decimals 0: 1.5 tam yarı → `2`; sd 1; min 2 → `2`;
3/2 < 3.841 → anlamli_degil (yuvarlanmış 2 de küçük).

## half-up-tie-min
Örnek 2 tablosu, decimals 0: 23/15 = 1.53… → `2`; min 3/2 tam yarı → `2`; anlamli_degil.

## half-up-tie-three
G (0, 1; 1, 3): G1-X hiç yok. R 1, 4; C 1, 4; T 5; B (1/5, 4/5; 4/5, 16/5). Terimler 1/5, 1/20, 1/20, 1/80 →
χ² = 25/80 = 5/16 = 0.3125. Kısa yol: 5·(0 − 1)²/(1·4·1·4) = 5/16. decimals 3: tam yarı → `0.313`; sd 1;
min 1/5 → `0.200`; anlamli_degil.

## exact-comparison
G (0, 3; 20, 14) ağırlıkla; G1-X satırı ağırlık `0`. R 3, 34; C 20, 17; T 37. Kısa yol:
37·(0·14 − 3·20)²/(3·34·20·17) = 37·3600/34680 = 133200/34680 = 1110/289 = 3.84083… decimals 3 → `3.841`
(dördüncü basamak 8). Kesin 1110/289 < 3841/1000 (1110·1000 = 1110000 < 3841·289 = 1110049) →
anlamli_degil, yazılan değer kritikle aynı olsa da. min B = 3·17/37 = 51/37 = 1.3783… → `1.378`.

## fixed-output-names
Sütunlar `df`, `decision`, `chi_square`, `min_expected`; `row_column` = `df`, `column_column` = `decision`,
`weight_column` = `chi_square`; `min_expected` sütunu denetlenmez (`""`, `x`). Değerler Örnek 3 → `4.00`, `1`,
`4.00`, etiket `EVET` (kritik `4`, eşit). Çıkış sütun adları sabit.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, kritik, ondalik, satir="grup", sutun="cevap", agirlik="adet", evet="anlamli", hayir="anlamli_degil"):
    girdi = {"table": tablo, "row_column": satir, "column_column": sutun}
    if agirlik is not None:
        girdi["weight_column"] = agirlik
    girdi.update({"critical_value": kritik, "decimals": ondalik, "significant_label": evet,
                  "not_significant_label": hayir})
    return girdi


CIKIS = ["chi_square", "df", "min_expected", "decision"]
SONUC = lambda *hucre: {"table": T(CIKIS, [list(hucre)])}  # noqa: E731
GCA = ["grup", "cevap", "adet"]
ORNEK1 = [["G1", "Evet", "20"], ["G1", "Hayir", "10"], ["G2", "Evet", "20"], ["G2", "Hayir", "20"],
          ["G1", "Evet", "10"]]
ORNEK2 = [["KT-1", "G1", "X"], ["KT-2", "G1", "X"], ["KT-3", "G1", "Y"], ["KT-4", "G1", "Z"], ["KT-6", "G1", "Z"],
          ["KT-7", "G1", "Z"], ["KT-8", "G2", "X"], ["KT-9", "G2", "Y"], ["KT-11", "G2", "Y"], ["KT-12", "G2", "Y"],
          ["KT-13", "G2", "Z"], ["KT-14", "G2", "Z"]]
ORNEK2_KARISIK = [ORNEK2[i] for i in (11, 9, 0, 3, 7, 10, 5, 1, 8, 2, 4, 6)]
ORNEK3 = [["G1", "Evet", "6"], ["G1", "Hayir", "2"], ["G2", "Evet", "2"], ["G2", "Hayir", "6"]]
UCUC = [["B", "Y", "10"], ["A", "X", "6"], ["C", "Z", "10"], ["A", "Y", "5"], ["B", "X", "5"], ["A", "Z", "5"],
        ["C", "X", "5"], ["B", "Z", "5"], ["C", "Y", "5"], ["A", "X", "4"]]
KOSEGEN = lambda a: [["G1", "X", a], ["G2", "Y", a]]  # noqa: E731
HARF = [["A", "Evet"], ["a", "evet"], ["A", " "], ["a", "Evet"], ["A", "evet"], ["a", " "], ["A", "Evet"],
        ["a", "evet"]]
ESIK = [["G1", "X", "0"], ["G1", "Y", "3"], ["G2", "X", "20"], ["G2", "Y", "14"]]
ADLAR = [["G1", "Evet", "6", ""], ["G1", "Hayir", "2", "x"], ["G2", "Evet", "2", ""], ["G2", "Hayir", "6", "x"]]
O2 = dict(satir="grup", sutun="tercih", agirlik=None)

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["duplicate-pairs", "weighted"],
     "oracle": "contract-example-1", "input": B(T(GCA, ORNEK1), "3.841", 3),
     "expected": SONUC("5.333", "1", "15.000", "anlamli")},
    {"id": "contract-example-2", "case": "typical", "covers": ["unweighted"],
     "oracle": "contract-example-2", "input": B(T(["kod", "grup", "tercih"], ORNEK2), "5.991", 3, **O2),
     "expected": SONUC("1.533", "2", "1.500", "anlamli_degil")},
    {"id": "three-by-three", "case": "typical", "covers": ["duplicate-pairs", "rectangular-table", "weighted"],
     "oracle": "three-by-three",
     "input": B(T(["satir", "sutun", "n"], UCUC), "9.488", 2, satir="satir", sutun="sutun", agirlik="n"),
     "expected": SONUC("7.50", "4", "6.67", "anlamli_degil")},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "covers": ["category-count-min", "critical-equality"],
     "oracle": "contract-example-3", "input": B(T(GCA, ORNEK3), "4", 2),
     "expected": SONUC("4.00", "1", "4.00", "anlamli")},
    {"id": "critical-just-above", "case": "boundary", "covers": ["critical-equality"],
     "oracle": "critical-just-above", "input": B(T(GCA, ORNEK3), "4.00000001", 2),
     "expected": SONUC("4.00", "1", "4.00", "anlamli_degil")},
    {"id": "critical-just-below", "case": "boundary", "covers": ["critical-equality"],
     "oracle": "critical-just-below", "input": B(T(GCA, ORNEK3), "3.99999999", 2),
     "expected": SONUC("4.00", "1", "4.00", "anlamli")},
    {"id": "critical-tiny", "case": "boundary", "covers": ["critical-positive"], "oracle": "critical-tiny",
     "input": B(T(GCA, [["G1", "Evet", "2"], ["G1", "Hayir", "2"], ["G2", "Evet", "2"], ["G2", "Hayir", "2"]]),
                "0.00000001", 2),
     "expected": SONUC("0.00", "1", "2.00", "anlamli_degil")},
    {"id": "critical-zero", "case": "invalid", "covers": ["critical-positive"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3), "0", 2)},
    {"id": "critical-negative-zero", "case": "invalid", "covers": ["critical-positive"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3), "-0", 2)},
    {"id": "critical-negative", "case": "invalid", "covers": ["critical-positive"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3), "-3.841", 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": B(T(GCA, ORNEK1), "3.841", 0), "expected": SONUC("5", "1", "15", "anlamli")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": B(T(["kod", "grup", "tercih"], ORNEK2), "5.991", 8, **O2),
     "expected": SONUC("1.53333333", "2", "1.50000000", "anlamli_degil")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3), "4", 9)},
    {"id": "one-row-category", "case": "invalid", "covers": ["category-count-min"], "oracle": "sozlesme",
     "input": B(T(GCA, [["G1", "Evet", "6"], ["G1", "Hayir", "2"]]), "3.841", 2)},
    {"id": "one-column-category", "case": "invalid", "covers": ["category-count-min"], "oracle": "sozlesme",
     "input": B(T(GCA, [["G1", "Evet", "6"], ["G2", "Evet", "2"]]), "3.841", 2)},
    {"id": "no-rows", "case": "invalid", "covers": ["category-count-min"], "oracle": "sozlesme",
     "input": B(T(GCA, []), "3.841", 2)},
    {"id": "zero-weight-rows", "case": "boundary", "covers": ["weight-decimal-forms", "zero-weight"],
     "oracle": "zero-weight-rows",
     "input": B(T(GCA, ORNEK3 + [["G2", "Evet", "0"], ["G1", "Hayir", "-0"]]), "4", 2),
     "expected": SONUC("4.00", "1", "4.00", "anlamli")},
    {"id": "zero-total-row-category", "case": "invalid", "covers": ["zero-weight"], "oracle": "sozlesme",
     "input": B(T(GCA, [["G1", "Evet", "6"], ["G1", "Hayir", "2"], ["G2", "Evet", "0"], ["G2", "Hayir", "0"]]),
                "4", 2)},
    {"id": "zero-total-column-category", "case": "invalid", "covers": ["zero-weight"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3 + [["G1", "Belki", "0"]]), "4", 2)},
    {"id": "weight-integer-forms", "case": "boundary", "covers": ["weight-decimal-forms", "weight-integer"],
     "oracle": "weight-integer-forms",
     "input": B(T(GCA, [["G1", "Evet", "006"], ["G1", "Hayir", "2.0"], ["G2", "Evet", "2.00000000"],
                        ["G2", "Hayir", "0006.000"]]), "4", 2),
     "expected": SONUC("4.00", "1", "4.00", "anlamli")},
    {"id": "weight-just-fractional", "case": "invalid", "covers": ["weight-integer"], "oracle": "sozlesme",
     "input": B(T(GCA, [["G1", "Evet", "6"], ["G1", "Hayir", "2.00000001"], ["G2", "Evet", "2"],
                        ["G2", "Hayir", "6"]]), "4", 2)},
    {"id": "weight-half", "case": "invalid", "covers": ["weight-integer"], "oracle": "sozlesme",
     "input": B(T(GCA, [["G1", "Evet", "6"], ["G1", "Hayir", "2.5"], ["G2", "Evet", "2"], ["G2", "Hayir", "6"]]),
                "4", 2)},
    {"id": "weight-negative", "case": "invalid", "covers": ["weight-integer"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3 + [["G1", "Evet", "-1"]]), "4", 2)},
    {"id": "weight-empty", "case": "invalid", "covers": ["weight-integer"], "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3 + [["G1", "Evet", ""]]), "4", 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "unseen-pair-zero"],
     "oracle": "integer-digits-max", "input": B(T(["grup", "cevap", "adet"], KOSEGEN(N3)), "3.841", 2),
     "expected": SONUC("6" + "0" * 31 + ".00", "1", "15" + "0" * 30 + ".00", "anlamli")},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(["grup", "cevap", "adet"], KOSEGEN(N5)), "3.841", 2)},
    # uçlar
    {"id": "unseen-pair-zero", "case": "edge", "covers": ["unseen-pair-zero"], "oracle": "unseen-pair-zero",
     "input": B(T(GCA, KOSEGEN("5")), "3.841", 2),
     "expected": SONUC("10.00", "1", "2.50", "anlamli")},
    {"id": "exact-categories", "case": "edge", "covers": ["exact-categories", "unweighted"],
     "oracle": "exact-categories", "input": B(T(["grup", "cevap"], HARF), "5.991", 3, agirlik=None),
     "expected": SONUC("0.667", "2", "1.000", "anlamli_degil")},
    {"id": "order-independent", "case": "edge", "covers": ["order-independent"], "oracle": "order-independent",
     "input": B(T(["kod", "grup", "tercih"], ORNEK2_KARISIK), "5.991", 3, **O2),
     "expected": SONUC("1.533", "2", "1.500", "anlamli_degil")},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie-integer",
     "input": B(T(GCA, [["G1", "Evet", "3"], ["G1", "Hayir", "3"], ["G2", "Evet", "1"], ["G2", "Hayir", "5"]]),
                "3.841", 0),
     "expected": SONUC("2", "1", "2", "anlamli_degil")},
    {"id": "half-up-tie-min", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie-min",
     "input": B(T(["kod", "grup", "tercih"], ORNEK2), "5.991", 0, **O2),
     "expected": SONUC("2", "2", "2", "anlamli_degil")},
    {"id": "half-up-tie-three", "case": "edge", "covers": ["half-up-tie", "unseen-pair-zero"],
     "oracle": "half-up-tie-three",
     "input": B(T(["grup", "cevap", "adet"], [["G1", "Y", "1"], ["G2", "X", "1"], ["G2", "Y", "3"]]), "3.841", 3),
     "expected": SONUC("0.313", "1", "0.200", "anlamli_degil")},
    {"id": "exact-comparison", "case": "edge", "covers": ["exact-comparison", "zero-weight"],
     "oracle": "exact-comparison", "input": B(T(GCA, ESIK), "3.841", 3),
     "expected": SONUC("3.841", "1", "1.378", "anlamli_degil")},
    {"id": "fixed-output-names", "case": "edge", "covers": ["fixed-output-names"], "oracle": "fixed-output-names",
     "input": B(T(["df", "decision", "chi_square", "min_expected"], ADLAR), "4", 2, satir="df", sutun="decision",
                agirlik="chi_square", evet="EVET", hayir="HAYIR"),
     "expected": SONUC("4.00", "1", "4.00", "EVET")},
    # önkoşullar ve şema
    {"id": "empty-category-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3 + [["", "Evet", "1"]]), "4", 2)},
    {"id": "same-labels", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3), "4", 2, evet="sonuc", hayir="sonuc")},
    {"id": "same-row-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(GCA, ORNEK3), "4", 2, satir="grup", sutun="grup")},
    {"id": "weight-same-as-row", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["grup", "cevap"], [["1", "Evet"], ["2", "Hayir"], ["1", "Hayir"], ["2", "Evet"]]), "4", 2,
                agirlik="grup")},
    {"id": "unknown-weight-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["grup", "cevap"], [["G1", "Evet"], ["G1", "Hayir"], ["G2", "Evet"], ["G2", "Hayir"]]), "4", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(GCA, ORNEK3), "4", 2), "yates": True}},
]
