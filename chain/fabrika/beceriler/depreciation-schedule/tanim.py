from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "depreciation-schedule"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build a year-by-year straight-line or declining-balance depreciation schedule for every asset in the "
            "shared table from cost, salvage value, life and method, rounded half-up, as a new table.")
GOVDE = (
    "Her satırı bir varlık olan tablodan, maliyet, hurda değeri, ömür ve yönteme göre yıl yıl doğrusal (`SL`) ya "
    "da azalan bakiyeler (`DB`) amortisman tablosunu yeni tablo olarak üretir. Kaynak: IRS Publication 946 "
    "(doğrusal ve azalan bakiyeler yöntemlerinin genel tanımı) ve FASAB SFFAS 6 (maliyetin hurda değeri düşülerek "
    "faydalı ömre sistematik dağıtımı); ikisi de ABD devlet eseridir. MACRS oran tabloları, yarı yıl/çeyrek ortası "
    "kuralları ve sınıf ömürleri kullanılmaz.\n\n"
    "Girdi: `table`, `asset_column`, `cost_column`, `salvage_column`, `life_column`, `method_column`, `db_factor` "
    "(ondalık metin, 1 ≤ f ≤ 3) ve `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok; beş sütun adı "
    "birbirinden farklıdır. `db_factor` ve `decimals` hiç DB satırı ya da hiç satır olmasa da doğrulanır.\n\n"
    "- Kimlik: boş olamaz, yalnız ASCII boşluklarından (U+0020, U+0009, U+000A, U+000D) oluşamaz; kırpılmaz, "
    "birebir yazılır; kimlikler birebir dizgi eşitliğiyle benzersizdir.\n"
    "- Maliyet C: ondalık metin, C > 0. Hurda S: ondalık metin, 0 ≤ S ≤ C (`-0` sıfırdır).\n"
    "- Ömür L: `^[1-9][0-9]{0,2}$` desenine uyan tam sayı metni, 1 ≤ L ≤ 100 (`05`, `5.0`, `+5`, ` 5`, `0`, "
    "`101` geçersiz).\n"
    "- Yöntem: tam olarak `SL` ya da `DB` (harf duyarlı); bir tabloda ikisi karışık olabilir.\n"
    "- Boş hücre hiçbir hesap sütununda varsayılan değer almaz; geçersizdir. Adı geçmeyen sütunlar denetlenmez ve "
    "taşınmaz.\n\n"
    "Hesap (kesin kesir, kayan nokta yok; `half_up` = `decimals` basamağa tam yarıda sıfırdan uzağa): C_w = "
    "half_up(C), S_w = half_up(S); sonraki her şey C_w ve S_w ile yürür. O_1 = C_w; K_t = O_t − D_t; "
    "O_(t+1) = K_t. Ham tutar: SL için R = (C_w − S_w) / L, DB için R_t = O_t × f / L. t < L için "
    "D_t = min(half_up(R_t), O_t − S_w); son yıl D_L = O_L − S_w (L = 1 ise D_1 = C_w − S_w). Birikmiş A_t = "
    "D_1 + … + D_t. Kıst amortisman, DB'den SL'ye geçiş, VUK oranları, yeniden değerleme ve enflasyon düzeltmesi "
    "kapsam dışıdır.\n\n"
    "Çıkış: sütunlar sırasıyla `asset`, `year`, `opening`, `depreciation`, `accumulated`, `closing`; varlıklar "
    "girdi sırasıyla, her varlıkta `year` 1..L artan. `year` ondalıksız tam sayı metni; diğer dört değer tam "
    "`decimals` kesir basamağıyla (`decimals` 0 ise noktasız), `-0` yazılmaz. Toplam çıkış satırı (L toplamı) en "
    "çok 10.000; yazılan her değer en çok 32 tam basamak; aşan girdi geçersizdir. Satırsız tablo: altı sütunlu "
    "satırsız sonuç.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`; adı geçen beş sütun tabloda var; her "
    "satır başlık genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "asset_column", "cost_column", "salvage_column", "life_column", "method_column",
                 "db_factor", "decimals"],
    "description": "Varlık tablosu, kimlik, maliyet, hurda, ömür ve yöntem sütunlarının adları, azalan bakiye "
                   "katsayısı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "asset_column": SUTUN_ADI, "cost_column": SUTUN_ADI, "salvage_column": SUTUN_ADI,
        "life_column": SUTUN_ADI, "method_column": SUTUN_ADI,
        "db_factor": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["declining-balance", "mixed-methods", "straight-line"]
SINIRLAR = ["cost-positive", "db-factor-range", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "life-range", "no-rows", "salvage-range", "total-rows-max"]
UCLAR = ["asset-id-exact", "decimal-forms", "equal-written-values", "extra-columns", "half-up-tie",
         "input-rounding", "last-year-remainder", "negative-zero", "salvage-cap", "sl-roundup-cap"]
KAPSAM = {
    "straight-line": "Doğrusal yöntem: eşit yıllık tutar (12000/2000/5) ve 900/7 yuvarlamalı tutar, son yıl farkı.",
    "declining-balance": "Azalan bakiyeler: sözleşme Örnek 2a (f = 2) ve 2b (f = 1.5), son yıl kalan farkı.",
    "mixed-methods": "Aynı tabloda SL ve DB satırları (sözleşme Örnek 1); `not` sütunu denetlenmez.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 (satırsız tabloda), -1 ve metin `\"2\"` "
                      "INVALID_INPUT.",
    "life-range": "L = 1 (tek yıl, D = C_w − S_w, DB f = 3 dahil) ve L = 100 geçerli; `0`, `101`, `05`, `5.0` "
                  "INVALID_INPUT.",
    "db-factor-range": "f = `1` ve f = `3` geçerli; `0.99999999` (yalnız SL satırlı tabloda), `3.00000001` "
                       "(satırsız tabloda) ve JSON sayısı `2` INVALID_INPUT.",
    "salvage-range": "S = 0 ve S = C geçerli; S = C + 0.00000001 ve S = -0.00000001 INVALID_INPUT.",
    "cost-positive": "C = 0.00000001 geçerli; C = `0` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı maliyet kesin işlenir; 9 kesir basamaklı maliyet INVALID_INPUT.",
    "integer-digits-max": "`decimals` 0 iken C = 32 dokuz + `.4` → C_w 32 basamak geçerli; `.5` → 33 basamak "
                          "INVALID_INPUT.",
    "total-rows-max": "100 varlık × L = 100 = 10.000 çıkış satırı geçerli; 10.001 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütunlu satırsız sonuç; `db_factor` ve `decimals` yine doğrulanır.",
    "salvage-cap": "DB tutarı hurda sınırına takılır, sonraki yıllar 0 (Örnek 1 B2; f = 3 ile ilk yıllarda).",
    "sl-roundup-cap": "SL'de yukarı yuvarlanan tutar hurda sınırına takılır (sözleşme Örnek 4).",
    "last-year-remainder": "Son yıl D_L = O_L − S_w: tutardan büyük (333.34), küçük (0.09) ya da kalan fark (296.00).",
    "input-rounding": "`decimals`'tan fazla kesir basamaklı C ve S önce yuvarlanır (sözleşme Örnek 3).",
    "equal-written-values": "C_w = S_w (S = C, 100.004/100, 0.004/0): bütün amortismanlar 0.",
    "half-up-tie": "Tam yarılar yukarı: SL 0.125 → 0.13, DB 5.125 → 5.13, C 2.5 → 3, 0.000000005 → 0.00000001.",
    "asset-id-exact": "`A1`, `a1`, `A1 `, ` A1`, U+00A0 ve `é` ayrı, geçerli kimliklerdir; birebir yazılır.",
    "extra-columns": "Adı geçmeyen sütunlar (`asset`, `year`, `not` adlı, boş ya da sayı olmayan hücreli) "
                     "denetlenmez ve taşınmaz.",
    "decimal-forms": "`0100`, `010.0`, `60.00000000`, `1.5` ve `db_factor` `\"2.0\"` sayısal değeriyle okunur.",
    "negative-zero": "Hurda `-0` ve `-0.00` sıfırdır; çıkışta `0.00` yazılır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "salvage-over-cost"
OGRETI = ("Maliyet ve hurda önce istenen kesir basamağına yuvarlanır; sonraki bütün hesap bu yazılmış değerlerle "
          "kesin kesir olarak yürür. Her yılın tutarı yuvarlanır ve kapanışı hurdanın altına düşürmeyecek biçimde "
          "sınırlanır; son yıl kalan farkı alır, böylece son kapanış tam hurda değeridir. Tek bir kurala uymayan "
          "hücre bütün tabloyu geçersiz kılar.")
KAYNAK = ("Yöntem tanımları: IRS Publication 946 (doğrusal ve azalan bakiyeler) ve FASAB SFFAS 6; ikisi de ABD "
          "devlet eseri, kamu malı. Yuvarlama, hurda sınırı ve son yıl kuralı sözleşmenin kuralıdır. Beklenen "
          "tablolar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla satır tutarlılığı (O − D = K, birikmiş toplam, sınır) karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. H(x) = ⌊x·10^d + 1/2⌋ / 10^d (değerler negatif değil). C_w = H(C), S_w = H(S), O_1 = C_w.
t < L: D_t = min(H(R_t), O_t − S_w), SL'de R = (C_w − S_w)/L, DB'de R_t = O_t·f/L. Son yıl D_L = O_L − S_w.
K_t = O_t − D_t, A_t = ΣD. Satırlar: asset, year, opening (O), depreciation (D), accumulated (A), closing (K).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur ve
  girdi geçerli hâle gelir. Yalnız metin `"2"` sınandı.
- C > 0 ve S ≤ C koşulları hücredeki ham değere uygulanır (hücre kuralları); C = 0.004 (`decimals` 2) geçerli
  sayıldı, C_w = S_w = 0.00 olur ve kural 1 gereği bütün tutarlar 0'dır.
- Kimlikte U+000B ve U+000C sınanmadı: sözleşme ASCII boşluğu dört karakterle (U+0020, U+0009, U+000A, U+000D)
  sayıyor, ama "ASCII boşluk" başka tanımlarda U+000C'yi de içerir; nokta belirsiz. U+00A0 listede yok,
  geçerli kimlik sayıldı.
- Kimlik uzunluğu için sözleşmede sınır yok; uzun kimlik vektörü yazılmadı.
- 10.000 satır sınırındaki çıkış, uzun kimlik ve 32 basamaklı değerlerle künyenin 524288 baytlık çıkış sınırını
  aşabilir; sözleşme bu etkileşimde sessiz, sınır vektörü kısa kimlik ve en çok 3 basamaklı değerlerle yazıldı.
- Satırsız tabloda beş sütunun varlığı ve farklılığı sınanmadı (vektörler satırlı tabloda).

## contract-example-1
Sözleşme Örnek 1, d = 2, f = 2. A1 SL: R = 1000/3 = 333.333… → 333.33; K 666.67, 333.34; son yıl 333.34, K 0.00.
B2 DB, f/L = 1/3: 9000 → 3000.00; 6000 → 2000.00; 4000 → R 1333.33 ama O − S_w = 1000.00 → 1000.00 (K 3000.00);
yıl 4, 5: min(1000.00, 0.00) = 0.00; yıl 6 son: 0.00. `not` sütunu denetlenmez, taşınmaz.

## contract-example-2a
K7: C 10000, S 1000, L 5, DB, f = 2 (f/L = 0.4): 4000.00, 2400.00, 1440.00, 864.00; son yıl 1296.00 − 1000.00 =
296.00. A: 4000, 6400, 7840, 8704, 9000.

## contract-example-2b
K8: C 1000, S 100, L 3, DB, f = 1.5 (f/L = 0.5): 500.00, 250.00; son yıl 250.00 − 100.00 = 150.00.

## straight-line
d = 2. M1: C 12000, S 2000, L 5: R = 2000 → 2000.00 her yıl; K 10000, 8000, 6000, 4000; son yıl 4000 − 2000 =
2000.00, K 2000.00.
M2: C 1000, S 100, L 7: R = 900/7 = 128.571428… → 128.57. K: 871.43, 742.86, 614.29, 485.72, 357.15, 228.58
(her yıl O − S_w > 128.57). Son yıl 228.58 − 100.00 = 128.58. A: 128.57, 257.14, 385.71, 514.28, 642.85, 771.42,
900.00.

## decimals-range
d = 0, f = 2. Z1 SL C 1000, S 0, L 3: R = 333.33… → 333; K 667, 334; son 334, K 0.
Z2 DB C 1000, S 0, L 3 (f/L = 2/3): R1 = 666.66… → 667, K 333; R2 = 333·2/3 = 222 → 222, K 111; son 111, K 0.
A 667, 889, 1000.
Z3 SL C `2.5`, S 0, L 1: C_w = H(2.5) = 3 (tam yarı); tek yıl D = 3, K 0.
d = 8, f = 2. E1 SL C 1, S 0, L 3: R = 0.33333333|33… → 0.33333333; K 0.66666667, 0.33333334; son 0.33333334.
E2 DB C 1, S 0, L 3: R1 = 0.66666666|66… → 0.66666667, K 0.33333333; R2 = 0.33333333·2/3 = 0.22222222 (kesin),
K 0.11111111; son 0.11111111. A 0.66666667, 0.88888889, 1.00000000.
E3 SL C 0.00000001, S 0, L 2: R = 0.000000005 → tam yarı → 0.00000001; sınır O − S_w = 0.00000001 → D1 =
0.00000001, K 0; son yıl 0.
`decimals` 9 (satırsız tabloda), -1 ve metin `"2"` → INVALID_INPUT.

## life-range
d = 0, f = 3. H1 SL C 100, S 0, L 100: R = 1 her yıl; t. yıl O = 101 − t, D = 1, A = t, K = 100 − t; son yıl
(t = 100) O 1, D 1, A 100, K 0.
H2 DB C 50, S 5, L 1: tek yıl son yıldır, D = 50 − 5 = 45 (R = 150 kullanılmaz), K 5.
L `0`, `101`, `05`, `5.0` → INVALID_INPUT.

## db-factor-range
f = 1, d = 2, DB C 1000, S 0, L 4 (f/L = 0.25): 250.00 (K 750.00); 187.50 (K 562.50); 140.625 → 140.63 (tam
yarı, K 421.87); son 421.87. A 250.00, 437.50, 578.13, 1000.00.
f = 3, d = 2, DB C 900, S 100, L 4 (f/L = 0.75): R1 = 675 ≤ 800 → 675.00 (K 225.00); R2 = 168.75, sınır 125.00 →
125.00 (K 100.00); yıl 3: R 75, sınır 0 → 0.00; son 0.00. A 675, 800, 800, 800.
f `0.99999999` (yalnız SL satırları), `3.00000001` (satırsız), JSON sayısı 2 → INVALID_INPUT.

## salvage-range
d = 2, f = 2. S0 SL C 300, S 0, L 2: 150.00, K 150.00; son 150.00, K 0.00.
SC DB C 500, S 500, L 2: C_w = S_w; R1 = 500 ama sınır 0 → 0.00; son 0.00; iki yıl O = K = 500.00.
RW SL C 100.004, S 100, L 3: C_w = 100.00 = S_w (ham S < C); her yıl 0.00, O = K = 100.00.
CZ DB C 0.004, S 0, L 2: C_w = 0.00 = S_w; her yıl bütün değerler 0.00.
S = 100.00000001 > C = 100 ve S = -0.00000001 → INVALID_INPUT.

## cost-positive
E3 (decimals-range) C = 0.00000001 geçerli. C `0` → INVALID_INPUT.

## fraction-digits-max
E3 C `0.00000001` (8 kesir basamağı) kesin işlenir. C `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. d = 0, f = 2. G1 SL C `N.4`, S 0, L 1: C_w = N (0.4 < 0.5); D N, A N, K 0.
G2 DB C `N.4`, S 0, L 2 (f/L = 1): R1 = N, sınır N → D N, K 0; son yıl 0. Değerler 32 basamak.
C `N.5`, d = 0 → C_w = 10^32 (33 basamak) → INVALID_INPUT (sözleşme örneği).

## total-rows-max
100 varlık `T00` … `T99`, her biri SL C 100, S 0, L 100, d = 0: t. yıl O 101 − t, D 1, A t, K 100 − t.
Toplam 10.000 satır. Aynı tablo + `T100` (C 1, S 0, L 1) = 10.001 → INVALID_INPUT.

## no-rows
Satırsız tablo, f = 2, d = 2 → altı sütunlu satırsız sonuç.

## sl-roundup-cap
Sözleşme Örnek 4: Z C 0.05, S 0, L 7, SL, d = 2: R = 0.00714… → 0.01; yıl 1–5 0.01 (K 0.04 … 0.00); yıl 6
min(0.01, 0.00) = 0.00; yıl 7 son 0.00.

## input-rounding
Sözleşme Örnek 3: R C 1000.555, S 100.005, L 2, SL, d = 2: C_w = 1000.56, S_w = 100.01 (ikisi de tam yarı);
R = 900.55/2 = 450.275 → 450.28; son yıl 550.28 − 100.01 = 450.27.

## half-up-tie
d = 2, f = 2. Y1 SL C 1, S 0, L 8: R = 0.125 → 0.13 (tam yarı). K 0.87, 0.74, 0.61, 0.48, 0.35, 0.22, 0.09
(yıl 7 O = 0.22 − 0 ≥ 0.13); son yıl 0.09 (tutardan küçük). A 0.13 … 0.91, 1.00.
Y2 DB C 10.25, S 0, L 4 (f/L = 0.5): R1 = 5.125 → 5.13 (tam yarı), K 5.12; R2 = 2.56, K 2.56; R3 = 1.28, K 1.28;
son 1.28. A 5.13, 7.69, 8.97, 10.25.

## asset-id-exact
d = 0, f = 2, her varlık SL C 1, S 0, L 1: satır 1/1/1/1/0. Kimlikler `A1`, `a1`, `A1 `, ` A1`, U+00A0, `é`
ayrı ve geçerli; birebir yazılır. Girdi sütunları `asset`, `year`, `kimlik`, `C`, `S`, `L`, `M`; `asset` ve
`year` hücreleri boş ya da `abc` (denetlenmez, taşınmaz). Kimlik sütunu `kimlik`.

## decimal-forms
d = 2, f `2.0` = 2. F1 DB C `0100` = 100, S `010.0` = 10, L 4 (f/L = 0.5): R1 = 50 ≤ 90 → 50.00 (K 50.00);
R2 = 25 ≤ 40 → 25.00 (K 25.00); R3 = 12.5 ≤ 15 → 12.50 (K 12.50); son 12.50 − 10.00 = 2.50, K 10.00.
A 50.00, 75.00, 87.50, 90.00.
F2 SL C `60.00000000` = 60, S `-0` = 0, L 3: 20.00 her yıl; K 40.00, 20.00, 0.00.
F3 SL C `1.5`, S `-0.00` = 0, L 2: R = 0.75; K 0.75; son 0.75, K 0.00. Çıkışta `-0.00` yazılmaz.

## Geçersiz (sözleşme kuralları)
Yinelenen kimlik `A1`; yalnız boşluktan kimlik `" \\t"`; yöntem `Db`; boş hurda hücresi; tabloda olmayan hurda
sütunu; fazla alan `convention` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
G = lambda tablo, f, ondalik, a="id", c="C", s="S", l="L", m="M": {  # noqa: E731
    "table": tablo, "asset_column": a, "cost_column": c, "salvage_column": s, "life_column": l,
    "method_column": m, "db_factor": f, "decimals": ondalik}
CIKIS = ["asset", "year", "opening", "depreciation", "accumulated", "closing"]
SONUC = lambda satirlar: {"table": T(CIKIS, satirlar)}  # noqa: E731
GS = ["id", "C", "S", "L", "M"]
PLAN = lambda kimlik, satirlar: [[kimlik, str(t + 1)] + list(s) for t, s in enumerate(satirlar)]  # noqa: E731
OR1 = ["arac", "maliyet", "hurda", "omur", "yontem", "not"]
O1 = lambda tablo, f="2": G(tablo, f, 2, "arac", "maliyet", "hurda", "omur", "yontem")  # noqa: E731
N = "9" * 32
YUZ = lambda kimlik: PLAN(kimlik, [(str(101 - t), "1", str(t), str(100 - t)) for t in range(1, 101)])  # noqa: E731
YUZ_VARLIK = [["T%02d" % j, "100", "0", "100", "SL"] for j in range(100)]
KIMLIKLER = ["A1", "a1", "A1 ", " A1", "\u00a0", "é"]
SIFIR2 = ("0.00", "0.00", "0.00", "0.00")
VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical",
     "covers": ["declining-balance", "extra-columns", "last-year-remainder", "mixed-methods", "salvage-cap",
                "straight-line"],
     "oracle": "contract-example-1",
     "input": O1(T(OR1, [["A1", "1000", "0", "3", "SL", "x"], ["B2", "9000", "3000", "6", "DB", ""]])),
     "expected": SONUC(PLAN("A1", [("1000.00", "333.33", "333.33", "666.67"), ("666.67", "333.33", "666.66", "333.34"),
                                   ("333.34", "333.34", "1000.00", "0.00")])
                       + PLAN("B2", [("9000.00", "3000.00", "3000.00", "6000.00"),
                                     ("6000.00", "2000.00", "5000.00", "4000.00"),
                                     ("4000.00", "1000.00", "6000.00", "3000.00")]
                              + [("3000.00", "0.00", "6000.00", "3000.00")] * 3))},
    {"id": "contract-example-2a", "case": "typical", "covers": ["declining-balance", "last-year-remainder"],
     "oracle": "contract-example-2a",
     "input": O1(T(OR1, [["K7", "10000", "1000", "5", "DB", "x"]])),
     "expected": SONUC(PLAN("K7", [("10000.00", "4000.00", "4000.00", "6000.00"),
                                   ("6000.00", "2400.00", "6400.00", "3600.00"),
                                   ("3600.00", "1440.00", "7840.00", "2160.00"),
                                   ("2160.00", "864.00", "8704.00", "1296.00"),
                                   ("1296.00", "296.00", "9000.00", "1000.00")]))},
    {"id": "contract-example-2b", "case": "typical", "covers": ["declining-balance", "last-year-remainder"],
     "oracle": "contract-example-2b",
     "input": O1(T(OR1, [["K8", "1000", "100", "3", "DB", "x"]]), "1.5"),
     "expected": SONUC(PLAN("K8", [("1000.00", "500.00", "500.00", "500.00"), ("500.00", "250.00", "750.00", "250.00"),
                                   ("250.00", "150.00", "900.00", "100.00")]))},
    {"id": "straight-line", "case": "typical", "covers": ["last-year-remainder", "straight-line"],
     "oracle": "straight-line",
     "input": G(T(["demirbas", "bedel", "kalinti", "yil", "usul"],
                  [["M1", "12000", "2000", "5", "SL"], ["M2", "1000", "100", "7", "SL"]]), "2", 2,
                "demirbas", "bedel", "kalinti", "yil", "usul"),
     "expected": SONUC(PLAN("M1", [("12000.00", "2000.00", "2000.00", "10000.00"),
                                   ("10000.00", "2000.00", "4000.00", "8000.00"),
                                   ("8000.00", "2000.00", "6000.00", "6000.00"),
                                   ("6000.00", "2000.00", "8000.00", "4000.00"),
                                   ("4000.00", "2000.00", "10000.00", "2000.00")])
                       + PLAN("M2", [("1000.00", "128.57", "128.57", "871.43"), ("871.43", "128.57", "257.14", "742.86"),
                                     ("742.86", "128.57", "385.71", "614.29"), ("614.29", "128.57", "514.28", "485.72"),
                                     ("485.72", "128.57", "642.85", "357.15"), ("357.15", "128.57", "771.42", "228.58"),
                                     ("228.58", "128.58", "900.00", "100.00")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "life-range"],
     "oracle": "decimals-range",
     "input": G(T(GS, [["Z1", "1000", "0", "3", "SL"], ["Z2", "1000", "0", "3", "DB"], ["Z3", "2.5", "0", "1", "SL"]]),
                "2", 0),
     "expected": SONUC(PLAN("Z1", [("1000", "333", "333", "667"), ("667", "333", "666", "334"),
                                   ("334", "334", "1000", "0")])
                       + PLAN("Z2", [("1000", "667", "667", "333"), ("333", "222", "889", "111"),
                                     ("111", "111", "1000", "0")])
                       + [["Z3", "1", "3", "3", "3", "0"]])},
    {"id": "decimals-eight", "case": "boundary",
     "covers": ["cost-positive", "decimals-range", "fraction-digits-max", "half-up-tie"], "oracle": "decimals-range",
     "input": G(T(GS, [["E1", "1", "0", "3", "SL"], ["E2", "1", "0", "3", "DB"], ["E3", "0.00000001", "0", "2", "SL"]]),
                "2", 8),
     "expected": SONUC(PLAN("E1", [("1.00000000", "0.33333333", "0.33333333", "0.66666667"),
                                   ("0.66666667", "0.33333333", "0.66666666", "0.33333334"),
                                   ("0.33333334", "0.33333334", "1.00000000", "0.00000000")])
                       + PLAN("E2", [("1.00000000", "0.66666667", "0.66666667", "0.33333333"),
                                     ("0.33333333", "0.22222222", "0.88888889", "0.11111111"),
                                     ("0.11111111", "0.11111111", "1.00000000", "0.00000000")])
                       + PLAN("E3", [("0.00000001", "0.00000001", "0.00000001", "0.00000000"),
                                     ("0.00000000", "0.00000000", "0.00000001", "0.00000000")]))},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(GS, []), "2", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "2", "SL"]]), "2", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "2", "SL"]]), "2", "2")},
    {"id": "life-range", "case": "boundary", "covers": ["life-range"], "oracle": "life-range",
     "input": G(T(GS, [["H1", "100", "0", "100", "SL"], ["H2", "50", "5", "1", "DB"]]), "3", 0),
     "expected": SONUC(YUZ("H1") + [["H2", "1", "50", "45", "45", "5"]])},
    {"id": "life-zero", "case": "invalid", "covers": ["life-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "0", "SL"]]), "2", 2)},
    {"id": "life-over", "case": "invalid", "covers": ["life-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "101", "SL"]]), "2", 2)},
    {"id": "life-leading-zero", "case": "invalid", "covers": ["life-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "3", "SL"], ["B", "100", "0", "05", "SL"]]), "2", 2)},
    {"id": "life-decimal-form", "case": "invalid", "covers": ["life-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "5.0", "DB"]]), "2", 2)},
    {"id": "db-factor-one", "case": "boundary", "covers": ["db-factor-range", "half-up-tie"],
     "oracle": "db-factor-range",
     "input": G(T(GS, [["F1", "1000", "0", "4", "DB"]]), "1", 2),
     "expected": SONUC(PLAN("F1", [("1000.00", "250.00", "250.00", "750.00"), ("750.00", "187.50", "437.50", "562.50"),
                                   ("562.50", "140.63", "578.13", "421.87"), ("421.87", "421.87", "1000.00", "0.00")]))},
    {"id": "db-factor-three", "case": "boundary", "covers": ["db-factor-range", "salvage-cap"],
     "oracle": "db-factor-range",
     "input": G(T(GS, [["F3", "900", "100", "4", "DB"]]), "3", 2),
     "expected": SONUC(PLAN("F3", [("900.00", "675.00", "675.00", "225.00"), ("225.00", "125.00", "800.00", "100.00"),
                                   ("100.00", "0.00", "800.00", "100.00"), ("100.00", "0.00", "800.00", "100.00")]))},
    {"id": "db-factor-below-one", "case": "invalid", "covers": ["db-factor-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "2", "SL"]]), "0.99999999", 2)},
    {"id": "db-factor-over-three-no-rows", "case": "invalid", "covers": ["db-factor-range", "no-rows"],
     "oracle": "sozlesme", "input": G(T(GS, []), "3.00000001", 2)},
    {"id": "db-factor-number", "case": "invalid", "covers": ["db-factor-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "0", "2", "DB"]]), 2, 2)},
    {"id": "salvage-range", "case": "boundary", "covers": ["equal-written-values", "salvage-range"],
     "oracle": "salvage-range",
     "input": G(T(GS, [["S0", "300", "0", "2", "SL"], ["SC", "500", "500", "2", "DB"], ["RW", "100.004", "100", "3", "SL"],
                       ["CZ", "0.004", "0", "2", "DB"]]), "2", 2),
     "expected": SONUC(PLAN("S0", [("300.00", "150.00", "150.00", "150.00"), ("150.00", "150.00", "300.00", "0.00")])
                       + PLAN("SC", [("500.00", "0.00", "0.00", "500.00")] * 2)
                       + PLAN("RW", [("100.00", "0.00", "0.00", "100.00")] * 3)
                       + PLAN("CZ", [SIFIR2] * 2))},
    {"id": "salvage-over-cost", "case": "invalid", "covers": ["salvage-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "100.00000001", "2", "SL"]]), "2", 2)},
    {"id": "salvage-negative", "case": "invalid", "covers": ["salvage-range"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "100", "-0.00000001", "2", "SL"]]), "2", 2)},
    {"id": "cost-zero", "case": "invalid", "covers": ["cost-positive"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "0", "0", "2", "SL"]]), "2", 2)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(GS, [["A", "1.000000001", "0", "2", "SL"]]), "2", 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(T(GS, [["G1", N + ".4", "0", "1", "SL"], ["G2", N + ".4", "0", "2", "DB"]]), "2", 0),
     "expected": SONUC([["G1", "1", N, N, N, "0"], ["G2", "1", N, N, N, "0"], ["G2", "2", "0", "0", N, "0"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(GS, [["G", N + ".5", "0", "1", "SL"]]), "2", 0)},
    {"id": "total-rows-max", "case": "boundary", "covers": ["life-range", "total-rows-max"], "oracle": "total-rows-max",
     "input": G(T(GS, YUZ_VARLIK), "2", 0),
     "expected": SONUC([satir for j in range(100) for satir in YUZ("T%02d" % j)])},
    {"id": "total-rows-over", "case": "invalid", "covers": ["total-rows-max"], "oracle": "sozlesme",
     "input": G(T(GS, YUZ_VARLIK + [["T100", "1", "0", "1", "SL"]]), "2", 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(GS, []), "2", 2), "expected": SONUC([])},
    # uçlar
    {"id": "sl-roundup-cap", "case": "edge", "covers": ["last-year-remainder", "sl-roundup-cap"],
     "oracle": "sl-roundup-cap",
     "input": O1(T(OR1, [["Z", "0.05", "0", "7", "SL", "x"]])),
     "expected": SONUC(PLAN("Z", [("0.05", "0.01", "0.01", "0.04"), ("0.04", "0.01", "0.02", "0.03"),
                                  ("0.03", "0.01", "0.03", "0.02"), ("0.02", "0.01", "0.04", "0.01"),
                                  ("0.01", "0.01", "0.05", "0.00"), ("0.00", "0.00", "0.05", "0.00"),
                                  ("0.00", "0.00", "0.05", "0.00")]))},
    {"id": "input-rounding", "case": "edge", "covers": ["half-up-tie", "input-rounding", "last-year-remainder"],
     "oracle": "input-rounding",
     "input": O1(T(OR1, [["R", "1000.555", "100.005", "2", "SL", "x"]])),
     "expected": SONUC(PLAN("R", [("1000.56", "450.28", "450.28", "550.28"),
                                  ("550.28", "450.27", "900.55", "100.01")]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "last-year-remainder"], "oracle": "half-up-tie",
     "input": G(T(GS, [["Y1", "1", "0", "8", "SL"], ["Y2", "10.25", "0", "4", "DB"]]), "2", 2),
     "expected": SONUC(PLAN("Y1", [("1.00", "0.13", "0.13", "0.87"), ("0.87", "0.13", "0.26", "0.74"),
                                   ("0.74", "0.13", "0.39", "0.61"), ("0.61", "0.13", "0.52", "0.48"),
                                   ("0.48", "0.13", "0.65", "0.35"), ("0.35", "0.13", "0.78", "0.22"),
                                   ("0.22", "0.13", "0.91", "0.09"), ("0.09", "0.09", "1.00", "0.00")])
                       + PLAN("Y2", [("10.25", "5.13", "5.13", "5.12"), ("5.12", "2.56", "7.69", "2.56"),
                                     ("2.56", "1.28", "8.97", "1.28"), ("1.28", "1.28", "10.25", "0.00")]))},
    {"id": "asset-id-exact", "case": "edge", "covers": ["asset-id-exact", "extra-columns"], "oracle": "asset-id-exact",
     "input": G(T(["asset", "year", "kimlik", "C", "S", "L", "M"],
                  [["", "abc", k, "1", "0", "1", "SL"] for k in KIMLIKLER]), "2", 0, "kimlik"),
     "expected": SONUC([[k, "1", "1", "1", "1", "0"] for k in KIMLIKLER])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "negative-zero"], "oracle": "decimal-forms",
     "input": G(T(GS, [["F1", "0100", "010.0", "4", "DB"], ["F2", "60.00000000", "-0", "3", "SL"],
                       ["F3", "1.5", "-0.00", "2", "SL"]]), "2.0", 2),
     "expected": SONUC(PLAN("F1", [("100.00", "50.00", "50.00", "50.00"), ("50.00", "25.00", "75.00", "25.00"),
                                   ("25.00", "12.50", "87.50", "12.50"), ("12.50", "2.50", "90.00", "10.00")])
                       + PLAN("F2", [("60.00", "20.00", "20.00", "40.00"), ("40.00", "20.00", "40.00", "20.00"),
                                     ("20.00", "20.00", "60.00", "0.00")])
                       + PLAN("F3", [("1.50", "0.75", "0.75", "0.75"), ("0.75", "0.75", "1.50", "0.00")]))},
    # önkoşullar
    {"id": "duplicate-id", "case": "invalid", "covers": ["asset-id-exact"], "oracle": "sozlesme",
     "input": G(T(GS, [["A1", "100", "0", "1", "SL"], ["A1", "200", "0", "1", "SL"]]), "2", 2)},
    {"id": "id-whitespace-only", "case": "invalid", "covers": ["asset-id-exact"], "oracle": "sozlesme",
     "input": G(T(GS, [["A1", "100", "0", "1", "SL"], [" \t", "100", "0", "1", "SL"]]), "2", 2)},
    {"id": "method-case", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(GS, [["A1", "100", "0", "2", "Db"]]), "2", 2)},
    {"id": "empty-salvage", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(GS, [["A1", "100", "", "2", "SL"]]), "2", 2)},
    {"id": "missing-column", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(GS, [["A1", "100", "0", "2", "SL"]]), "2", 2, s="hurda")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(GS, [["A1", "100", "0", "2", "SL"]]), "2", 2), "convention": "half_year"}},
]
