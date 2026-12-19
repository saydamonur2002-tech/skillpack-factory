from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ab-test-proportions"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compare the conversion rates of two named groups of the shared table with an exact two-proportion z "
            "statistic, Wald interval and a user-given critical value. Use it for A/B test summaries.")
GOVDE = (
    "Grup başına bir satır taşıyan ortak tablodan `control_group` (1) ve `treatment_group` (2) gruplarının dönüşüm "
    "oranlarını, iki oran z istatistiğini, oran farkının Wald güven aralığını ve |z|'nin `critical_value` ile "
    "karşılaştırmasını tek satırlık yeni bir tablo olarak döndürür. p değeri hesaplanmaz; kritik değeri kullanıcı "
    "ondalık metin olarak verir (ör. iki yönlü %5 için `\"1.96\"`).\n\n"
    "Girdi: `table`, `group_column`, `trials_column`, `conversions_column`, `control_group`, `treatment_group`, "
    "`critical_value`, `decimals` (0–8 JSON tam sayı), `significant_label`, `not_significant_label`; on alanın hepsi "
    "zorunlu, başka alan yok.\n\n"
    "- Bir satır = bir grup; `trials_column` deneme sayısı n, `conversions_column` dönüşüm sayısı x. Sütun ve grup "
    "adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli ad, `\"\"` geçersiz). Üç "
    "sütun tabloda vardır ve birbirinden farklıdır; adı geçmeyen sütunlar denetlenmez.\n"
    "- Bütün satırlar denetlenir: grup hücresi boş olmayan metin, grup adları tabloda benzersiz; n ve x ondalık metin "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`), tam sayı değerli, ≥ 0 (`120.0` = 120, `-0` = 0); n > 0 ve x ≤ n. "
    "`control_group` ve `treatment_group` boş olmayan, birbirinden farklı ve tabloda geçen adlardır; başka gruplar "
    "denetlenir ama kullanılmaz. Satırsız tablo geçersizdir.\n"
    "- `critical_value` c > 0 ondalık metin; iki etiket boş olmayan, birbirinden farklı metinler, hücreye birebir "
    "yazılır.\n"
    "- Hesap kesin kesirle: p1 = x1/n1, p2 = x2/n2, D = p2 − p1; p = (x1 + x2)/(n1 + n2); "
    "V = p(1 − p)(1/n1 + 1/n2); z = D/√V. p = 0 ya da p = 1 ise V = 0 ve girdi geçersizdir. "
    "W = p1(1 − p1)/n1 + p2(1 − p2)/n2; L = D − c·√W, U = D + c·√W, kırpılmaz; W = 0 geçerlidir (L = U = D).\n"
    "- Karar: D² ≥ c²·V (kesin; |z| = c anlamlıdır) ise `significant_label`, değilse `not_significant_label`; "
    "yuvarlanmış z ile karşılaştırma yapılmaz.\n"
    "- Yazım: her sayı kesin gerçek değerin `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanmışıdır; ara yuvarlama yok, karekök kayan noktasız kesin yuvarlanır; tam `decimals` kesir basamağı "
    "(0 ise nokta yok); `-0` yazılmaz. Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış tek satır, sütunlar sırasıyla `p_control`, `p_treatment`, `difference`, `z`, `ci_lower`, `ci_upper`, "
    "`decision`; bu adların girdi tablosunda bulunması sorun değildir. Sonuç satır sırasına bağlı değildir.\n\n"
    "Kapsam: grup toplama, örneklem planlama, ardışık izleme, çoklu karşılaştırma düzeltmesi ve p değeri yoktur. "
    "\"Anlamlı\" etiketi mekanik bir karşılaştırmadır; reklam bütçesi kararı, istatistik danışmanlığı ya da yatırım "
    "tavsiyesi değildir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
METIN = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "group_column", "trials_column", "conversions_column", "control_group", "treatment_group",
                 "critical_value", "decimals", "significant_label", "not_significant_label"],
    "description": "Grup tablosu, grup/deneme/dönüşüm sütun adları, kontrol ve deney grup adları, kritik değer, "
                   "kesir basamağı ve iki karar etiketi.",
    "properties": {
        "table": TABLO, "group_column": SUTUN_ADI, "trials_column": SUTUN_ADI, "conversions_column": SUTUN_ADI,
        "control_group": METIN, "treatment_group": METIN,
        "critical_value": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "significant_label": METIN, "not_significant_label": METIN,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["not-significant", "significant"]
SINIRLAR = ["conversions-at-most-trials", "critical-value-positive", "decimals-range", "decision-equality",
            "integer-digits-max", "pooled-rate-extremes", "trials-positive"]
UCLAR = ["decimal-forms", "equal-rates", "exact-names", "fixed-output-names", "half-up-tie", "large-counts",
         "near-critical", "negative-difference", "negative-zero", "row-order", "unused-groups",
         "zero-width-interval"]
KAPSAM = {
    "significant": "Deney oranı belirgin yüksek: |z| > c, `significant_label`, aralık sıfırı içermez.",
    "not-significant": "Küçük fark: |z| < c, `not_significant_label`, alt sınır negatif.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "critical-value-positive": "`critical_value` `0.00000001` geçerli; `0` INVALID_INPUT.",
    "trials-positive": "Deneme `1` geçerli; kullanılmayan bir grupta bile deneme `0` INVALID_INPUT.",
    "conversions-at-most-trials": "Dönüşüm = deneme geçerli (oran 1); kullanılmayan grupta bile dönüşüm > deneme "
                                  "INVALID_INPUT.",
    "pooled-rate-extremes": "Birleşik oran 0 ya da 1 (V = 0) INVALID_INPUT; hemen yanı (iki grupta toplam bir "
                            "dönüşüm ya da bir eksik) geçerli.",
    "decision-equality": "Kesin |z| = c = 2.25 anlamlı (eşitlik dahil); c = 2.25000001 anlamsız.",
    "integer-digits-max": "c 32 dokuz, W = 1/4: sınırlar tam yarıda ±5·10^31 olur, 32 tam basamak, geçerli.",
    "equal-rates": "p1 = p2: fark ve z `0.000`, aralık sıfıra göre simetrik.",
    "negative-difference": "Deney kontrolden kötü: fark, z ve iki sınır negatif.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: kesin z = -2.25 → `-2.3`; oranlar 0.125 → `0.13`, 0.625 → `0.63`.",
    "negative-zero": "Sıfıra yuvarlanan negatif değer (üst sınır ≈ -0.027, `decimals` 1) ve sıfır fark `-0` "
                     "değil `0` yazılır.",
    "near-critical": "Yazılan z `2.80056017` kritik değerle aynı görünür ama kesin z daha küçüktür: anlamsız.",
    "row-order": "Satırlar ters sırada, deney grubu önce: sonuç değişmez.",
    "unused-groups": "Üçüncü grup denetlenir ama hesaba girmez.",
    "decimal-forms": "`1000.0`, `01000`, `0100`, `130.00000000`, `-0` hücreleri ve `01.960` kritik değeri sayısal "
                     "değeriyle kullanılır.",
    "zero-width-interval": "p1 = 0, p2 = 1: W = 0, L = U = D = `1.000`, V > 0.",
    "exact-names": "`Kontrol`, `kontrol`, `kontrol ` ve `\" \"` ayrı gruplardır; birebir eşleşme, kırpma yok.",
    "fixed-output-names": "Girdi sütunları `z`, `decision`, `p_control`, `ci_lower` adlı; etiketler boşluklarıyla "
                          "birebir yazılır.",
    "large-counts": "Deneme 3·10^15 ve 8·10^15: kesin hesap, z yedi tam basamaklı.",
}
ORNEK_GECERLI = "significant"
ORNEK_GECERSIZ = "pooled-zero"
OGRETI = ("Oranlar, fark, birleşik varyans ve Wald varyansı kesin kesirdir; z ve güven sınırları karekök içerdiği "
          "için kayan nokta olmadan, kesin değerin yuvarlanmışı olarak yazılır. Karar yuvarlanmış z ile değil "
          "D² ≥ c²·V kesin karşılaştırmasıyla verilir; |z| tam c ise anlamlıdır. İki grupta birlikte hiç dönüşüm "
          "yoksa ya da her deneme dönüşmüşse z tanımsızdır ve girdi geçersizdir.")
KAYNAK = ("İki oranın karşılaştırılması için normal yaklaşımlı z testi ve birleşik olmayan Wald aralığı; kamu malı "
          "eşdeğer NIST/SEMATECH e-Handbook of Statistical Methods, iki oranın karşılaştırılması bölümü (atıf "
          "bellekten). Beklenen değerler beceri koşusundan önce elle kesin kesirle hesaplandı; karekök yuvarlaması "
          "ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile, yuvarlama sınırının kare karşılaştırmasıyla "
          "(ikili arama) denetlendi (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Kontrol 1, deney 2: p1 = x1/n1, p2 = x2/n2, D = p2 − p1, p = (x1 + x2)/(n1 + n2),
V = p(1 − p)(1/n1 + 1/n2), X = D²/V (z² kesin), W = p1(1 − p1)/n1 + p2(1 − p2)/n2, Q = c²·W.
z = işaret(D)·√X, L = D − √Q, U = D + √Q. Her değer kesin gerçek değerden `decimals` basamağına `half_up`
yuvarlandı: bir değerin N·10^−d'ye yuvarlanması, kesin değerin (N ± 1/2)·10^−d sınırlarıyla kare
karşılaştırmasıyla (kayan nokta olmadan) doğrulandı. Karar D² ≥ c²·V, yani X ≥ c².

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir.
- 32 tam basamak sınırının aşılması geçerli girdiyle oluşamıyor: √W ≤ 1/2 (en çok n = 2, x = 1 iki grupta) ve
  c < 10^32 olduğundan |L|, |U| ≤ 1 + c/2 < 10^32; z ise deneme sayıları 32 basamakla sınırlıyken ~10^16
  mertebesini aşmaz. Bu yüzden bu sınırı aşan geçersiz vektör yazılmadı; yalnız 32 basamaklı geçerli sonuç sınandı.
- Yalnız boşluktan oluşan etiket (`" "`): sözleşme etiketler için yalnız "boş olmayan" der, boşluk-yalnız ad
  kuralını sütun ve grup adları için koyar; vektör yazılmadı.
- `decimals` için JSON `2.0` değeri sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `2.0`, `2`
  olur; bu yüzden vektörü yazılmadı.
- `critical_value` JSON sayısı (`1.96`) şema düzeyinde reddedilir; vektör sayısı sınırı için ayrıca yazılmadı.

## significant
kontrol n1 = 1000, x1 = 100; varyant n2 = 1000, x2 = 130; c = 1.96; decimals 4.
p1 = 1/10 → 0.1000; p2 = 13/100 → 0.1300; D = 3/100 → 0.0300.
p = 230/2000 = 23/200; V = (23/200)(177/200)(2/1000) = 4071/20000000; X = (9/10000)/(4071/20000000) = 6000/1357.
√X = 2.10274060… → 2.1027. X = 4.4215… ≥ c² = 3.8416 → `anlamli`.
W = (9/100)/1000 + (1131/10000)/1000 = 2031/10000000; Q = 3.8416·W = 4876431/6250000000; √Q = 0.02793257…
L = 0.03 − 0.02793257… = 0.00206742… → 0.0021; U = 0.05793257… → 0.0579.

## not-significant
n1 = 500, x1 = 50; n2 = 480, x2 = 55; c = 1.645; decimals 3.
p1 = 1/10 → 0.100; p2 = 55/480 = 11/96 = 0.114583… → 0.115; D = 11/96 − 1/10 = 7/480 = 0.0145833… → 0.015.
p = 105/980 = 3/28; V = (3/28)(25/28)(1/500 + 1/480) = (75/784)(49/12000) = 1/2560; X = (49/230400)·2560 = 49/90.
√X = 0.73786… → 0.738. X = 0.5444 < c² = 2.706025 → `anlamli_degil`.
W = (9/100)/500 + (11/96)(85/96)/480 = 1082039/2764800000 ≈ 0.000391362; c·√W = 1.645·0.0197829… = 0.0325429…
L = 0.0145833 − 0.0325429 = −0.0179595… → −0.018; U = 0.0471262… → 0.047.

## significant-extra-group
Sözleşme örnek 1 girdisi, kendi hesabımla yeniden: A 200/20, B 200/40, C 100/9 (denetlenir, kullanılmaz); c 1.96;
decimals 2. p1 = 0.10, p2 = 0.20, D = 0.10. p = 3/20, V = 51/40000, X = 400/51, √X = 2.800560… → 2.80;
X = 7.84 ≥ 3.8416 → `anlamli`. W = 1/800, Q = 2401/500000, √Q = 0.0692964…; L = 0.0307035… → 0.03;
U = 0.1692964… → 0.17.

## decimals-range
decimals 0: n1 = 50, x1 = 10; n2 = 50, x2 = 20; c 1.96. p1 = 1/5 = 0.2 → 0; p2 = 2/5 = 0.4 → 0; D = 1/5 → 0.
p = 3/10, V = (3/10)(7/10)(2/50) = 21/2500, X = (1/25)(2500/21) = 100/21, √X = 2.1821… → 2. X = 4.76 ≥ 3.8416 →
`anlamli`. W = (4/25)/50 + (6/25)/50 = 1/125; Q = 3.8416/125 = 2401/78125; √Q = 0.175307…; L = 0.024692… → 0;
U = 0.375307… → 0. Ondalık nokta yazılmaz.
decimals 8: n1 = 300, x1 = 45; n2 = 310, x2 = 62; c 2.576. p1 = 3/20 → 0.15000000; p2 = 1/5 → 0.20000000;
D = 1/20 → 0.05000000. p = 107/610; V = (107/610)(503/610)(1/300 + 1/310) = 53821/56730000;
X = (1/400)/V = 141825/53821 = 2.635124…; √X = 1.62330645|17… → 1.62330645. c² = 6.635776 > X → `anlamli_degil`.
W = (3/20)(17/20)/300 + (1/5)(4/5)/310 = 1167/1240000; Q = 2.576²·W = 30249807/4843750000; √Q = 0.07902608|07…
L = 0.05 − √Q = −0.02902608|07… → −0.02902608; U = 0.12902608|07… → 0.12902608.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT.

## critical-value-positive
c = 0.00000001 (desenin en küçük pozitif değeri); n1 = 1000, x1 = 500; n2 = 1000, x2 = 501; decimals 3.
p1 = 0.5 → 0.500; p2 = 0.501 → 0.501; D = 1/1000 → 0.001. p = 1001/2000; V = (1001/2000)(999/2000)(2/1000) =
999999/2000000000; X = (1/10^6)/V = 2000/999999; √X = 0.0447213… → 0.045. X = 0.002 ≥ c² = 10^−16 → `anlamli`.
W = 499999/10^9; c·√W = 10^−8·0.0223606… ≈ 2.2·10^−10; L ≈ 0.00099999978 → 0.001; U ≈ 0.00100000022 → 0.001.
c = 0 → INVALID_INPUT.

## trials-positive
n1 = 1, x1 = 1 (deneme 1, dönüşüm = deneme); n2 = 4, x2 = 1; c 1.96; decimals 3.
p1 = 1 → 1.000; p2 = 1/4 → 0.250; D = −3/4 → −0.750. p = 2/5; V = (2/5)(3/5)(1 + 1/4) = 3/10;
X = (9/16)/(3/10) = 15/8 = 1.875; √X = 1.369306… → z = −1.369. X < 3.8416 → `anlamli_degil`.
W = 0/1 + (1/4)(3/4)/4 = 3/64; Q = 3.8416·3/64 = 7203/40000; √Q = 0.42435244…; L = −1.17435244… → −1.174;
U = −0.32564755… → −0.326 (aralık [−1, 1]'e kırpılmaz).
Kullanılmayan C satırında deneme `0` → INVALID_INPUT.

## conversions-at-most-trials
Dönüşüm = deneme hemen içi trials-positive vektöründe (1/1). Kullanılmayan C satırında 11 > 10 → INVALID_INPUT.

## pooled-rate-extremes
Hemen içi, p = 1/200: n1 = 100, x1 = 0; n2 = 100, x2 = 1; c 1.96; decimals 4. p1 = 0 → 0.0000; p2 = 0.01 →
0.0100; D = 0.01 → 0.0100. V = (1/200)(199/200)(2/100) = 199/2000000; X = (1/10000)/V = 200/199;
√X = 1.0025094… → 1.0025. X ≈ 1.005 < 3.8416 → `anlamli_degil`. W = 0 + (1/100)(99/100)/100 = 99/1000000;
Q = 237699/625000000; √Q = 0.0195017537…; L = −0.0095017537… → −0.0095; U = 0.0295017537… → 0.0295.
Hemen içi, p = 9/10: n1 = 5, x1 = 5; n2 = 5, x2 = 4; c 1.96; decimals 2. p1 = 1 → 1.00; p2 = 0.8 → 0.80;
D = −0.2 → −0.20. V = (9/10)(1/10)(2/5) = 9/250; X = (1/25)(250/9) = 10/9; √X = 1.05409… → −1.05.
`anlamli_degil`. W = 0 + (4/25)/5 = 4/125; Q = 9604/78125; √Q = 0.3506154…; L = −0.5506154… → −0.55;
U = 0.1506154… → 0.15.
Dışı: 10/0 ve 12/0 (p = 0) → INVALID_INPUT; 7/7 ve 3/3 (p = 1) → INVALID_INPUT.

## decision-equality
n1 = n2 = 36, x1 = 1, x2 = 7; decimals 3. p1 = 1/36 = 0.02777… → 0.028; p2 = 7/36 = 0.19444… → 0.194;
D = 1/6 = 0.16666… → 0.167. p = 1/9; V = (1/9)(8/9)(2/36) = 4/729; X = (1/36)(729/4) = 81/16, √X = 9/4 = 2.25
kesin → 2.250. c = 2.25: c² = 81/16 = X → eşitlik dahil `anlamli`.
W = (1/36)(35/36)/36 + (7/36)(29/36)/36 = 238/46656 = 119/23328; Q = (81/16)W = 119/4608; √Q = 0.16070050…;
L = 0.00596616… → 0.006; U = 0.32736717… → 0.327.
c = 2.25000001: c² = 5.0625000450000001 > 81/16 → `anlamli_degil`; √Q = c√W = 0.16070051… ;
L = 0.00596615… → 0.006, U = 0.32736717… → 0.327 (yuvarlanmış değerler aynı).

## integer-digits-max
n1 = n2 = 2, x1 = x2 = 1; c = 99999999999999999999999999999999 (32 dokuz, M); decimals 0.
p1 = p2 = 1/2 → tam yarı → 1; D = 0 → 0; z = 0 → 0; D² = 0 < c²V → `anlamli_degil`.
W = (1/4)/2 + (1/4)/2 = 1/4, √W = 1/2 kesin; c√W = M/2 = 49999999999999999999999999999999.5 kesin.
L = −M/2 → tam yarı, sıfırdan uzağa → −50000000000000000000000000000000 (32 tam basamak);
U = 50000000000000000000000000000000. Geçerli.

## equal-rates
n1 = 250, x1 = 50; n2 = 150, x2 = 30; c 1.96; decimals 3. p1 = p2 = 1/5 → 0.200; D = 0 → 0.000; z = 0 → 0.000
(`-0.000` değil); karar `anlamli_degil` (0 < c²V). V = W = (1/5)(4/5)(1/250 + 1/150) = 16/9375;
Q = 3.8416·16/9375 = 38416/5859375; √Q = 0.0809711718…; L = −0.0809711… → −0.081; U = 0.081.

## negative-difference
n1 = 800, x1 = 120; n2 = 820, x2 = 90; c 1.96; decimals 4. p1 = 3/20 → 0.1500; p2 = 9/82 = 0.1097560… →
0.1098; D = 9/82 − 3/20 = −33/820 = −0.0402439… → −0.0402. p = 210/1620 = 7/54;
V = (7/54)(47/54)(1/800 + 1/820) = 329/1180800; X = (1089/672400)(1180800/329) = 78408/13489 = 5.81273…;
√X = 2.4109616… → −2.4110. X ≥ 3.8416 → `anlamli`.
W = (3/20)(17/20)/800 + (9/82)(73/82)/820 = 0.000159375 + 0.00011916… ≈ 0.00027853…; Q = 3.8416·W; √Q = 0.03271103…;
L = −0.07295495… → −0.0730; U = −0.00753284… → −0.0075.

## half-up-tie
z tam yarı: decision-equality grupları yer değiştirmiş (kontrol 7/36, deney 1/36); c 1.96; decimals 1.
p1 = 0.1944… → 0.2; p2 = 0.0277… → 0.0; D = −1/6 → −0.2; z = −9/4 = −2.25 kesin → tam yarı, sıfırdan uzağa →
−2.3. X = 81/16 ≥ 3.8416 → `anlamli`. Q = 3.8416·119/23328 = 285719/14580000; √Q = 0.13998799…;
L = −0.30665466… → −0.3; U = −0.02667867… → −0.0 → `0.0` (negatif sıfır yazılmaz).
Oranlar tam yarı: n1 = 8, x1 = 1; n2 = 8, x2 = 5; c 1.96; decimals 2. p1 = 0.125 → 0.13; p2 = 0.625 → 0.63;
D = 0.5 → 0.50. p = 6/16 = 3/8; V = (3/8)(5/8)(1/4) = 15/256; X = (1/4)(256/15) = 64/15; √X = 2.0655911… → 2.07;
X = 4.2667 ≥ 3.8416 → `anlamli`. W = (7/64)/8 + (15/64)/8 = 22/512 = 11/256; Q = 26411/160000;
√Q = 0.40628653…; L = 0.09371346… → 0.09; U = 0.90628653… → 0.91.

## negative-zero
equal-rates (D = 0, z = 0 → `0.000`) ve half-up-tie (U ≈ −0.0267, decimals 1 → `0.0`) vektörleri.

## near-critical
significant-extra-group tablosu, c = 2.80056017, decimals 8. Kesin z = √(400/51) = 2.80056016|8056… → 8 basamakta
2.80056017 (9. basamak 8). Karar: c² = 78431372657904289/10^16 = 7.8431372657904289 > 400/51 = 7.8431372549… →
`anlamli_degil`, oysa yazılan z kritik değerle aynı dizgidir. Oranlar 0.10000000, 0.20000000, 0.10000000.
Q = c²/800; √Q = 0.09901475|43…; L = 0.00098524|56… → 0.00098525; U = 0.19901475|43… → 0.19901475.

## row-order
decimal-forms vektöründe satırlar ters sırada (önce kullanılmayan C, sonra varyant, sonra kontrol): sonuç
significant ile aynı.

## unused-groups
significant-extra-group (C 100/9), decimal-forms (C `0050`/`-0`), exact-names (`Kontrol` 10/9, `kontrol ` 10/1):
kullanılmayan gruplar denetlenir, hesaba girmez.

## decimal-forms
significant ile aynı sayılar, farklı yazımlar: kontrol `1000.0`/`0100`, varyant `01000`/`130.00000000`, C
`0050`/`-0` (dönüşüm 0 ≤ 50, geçerli), c `01.960` = 1.96, decimals 4. Sonuç significant ile aynı:
0.1000, 0.1300, 0.0300, 2.1027, 0.0021, 0.0579, `anlamli`.

## zero-width-interval
n1 = 10, x1 = 0; n2 = 4, x2 = 4; c 1.96; decimals 3. p1 = 0 → 0.000; p2 = 1 → 1.000; D = 1 → 1.000.
p = 4/14 = 2/7; V = (2/7)(5/7)(1/10 + 1/4) = (10/49)(7/20) = 1/14; X = 14; √14 = 3.7416573… → 3.742; `anlamli`.
W = 0 + 0 = 0 → L = U = D = 1.000.

## exact-names
Gruplar `Kontrol` 10/9, `kontrol` 60/21, ` ` (tek boşluk) 40/6, `kontrol ` 10/1; control_group ` `,
treatment_group `kontrol`; c 1.96; decimals 2. p1 = 6/40 = 0.15 → 0.15; p2 = 21/60 = 0.35 → 0.35; D = 0.2 → 0.20.
p = 27/100; V = (27/100)(73/100)(1/40 + 1/60) = 657/80000; X = (1/25)(80000/657) = 3200/657 = 4.8706;
√X = 2.2069490… → 2.21; `anlamli`. W = (0.1275)/40 + (0.2275)/60 = 67/9600; Q = 3.8416·67/9600 = 160867/6000000;
√Q = 0.16374115…; L = 0.03625884… → 0.04; U = 0.36374115… → 0.36.

## fixed-output-names
Girdi sütunları `z` (grup), `decision` (deneme), `p_control` (dönüşüm), `ci_lower` (denetlenmez, `-`);
gruplar g1 90/9 (kontrol), g2 110/22 (deney); c 1.645; decimals 2; etiketler ` Evet ` ve `evet` (farklı,
kırpılmaz). p1 = 0.1 → 0.10; p2 = 0.2 → 0.20; D = 0.1 → 0.10. p = 31/200; V = (31/200)(169/200)(1/90 + 1/110) =
5239/1980000; X = (1/100)(1980000/5239) = 19800/5239 = 3.77935…; √X = 1.94405… → 1.94. c² = 2.706025 ≤ X →
` Evet `. W = (0.09)/90 + (0.16)/110 = 27/11000; Q = 2.706025·27/11000 = 2922507/440000000; √Q = 0.08149884…;
L = 0.01850115… → 0.02; U = 0.18149884… → 0.18. Çıkış sütun adları sabit; girdi tablosundakilerle çakışma sorun
değil.

## large-counts
n1 = 3000000000000000 (3·10^15), x1 = 300000000000000; n2 = 8000000000000000 (8·10^15),
x2 = 880000000000000; c 1.96; decimals 6. p1 = 1/10 → 0.100000; p2 = 11/100 → 0.110000; D = 1/100 → 0.010000.
p = 1180000000000000/11000000000000000 = 59/550; V = (59/550)(491/550)(1/(3·10^15) + 1/(8·10^15)) =
28969/(6.6·10^20); X = 10^−4/V = 66000000000000000/28969; √X = 1509403.02451690… → 1509403.024517; `anlamli`.
W = (9/100)/(3·10^15) + (979/10000)/(8·10^15) = 3379/(8·10^19); √Q = 1.96·√W = 1.2738…·10^−8;
L = 0.0099999872… → 0.010000; U = 0.0100000127… → 0.010000.
"""

T = lambda satirlar, sutunlar=("grup", "ziyaret", "donusum"): {"columns": list(sutunlar), "rows": satirlar}  # noqa: E731


def B(tablo, kontrol, deney, c, ondalik, grup="grup", deneme="ziyaret", donusum="donusum", evet="anlamli",
      hayir="anlamli_degil"):
    return {"table": tablo, "group_column": grup, "trials_column": deneme, "conversions_column": donusum,
            "control_group": kontrol, "treatment_group": deney, "critical_value": c, "decimals": ondalik,
            "significant_label": evet, "not_significant_label": hayir}


CIKIS = ["p_control", "p_treatment", "difference", "z", "ci_lower", "ci_upper", "decision"]
SONUC = lambda *hucreler: {"table": {"columns": CIKIS, "rows": [list(hucreler)]}}  # noqa: E731
M = "9" * 32
SIG = [["kontrol", "1000", "100"], ["varyant", "1000", "130"]]
ABC = [["A", "200", "20"], ["B", "200", "40"], ["C", "100", "9"]]
ABC_K = [["A", "200", "20", "KMP-7"], ["B", "200", "40", "KMP-7"], ["C", "100", "9", "KMP-8"]]
T4 = lambda satirlar: T(satirlar, ("grup", "ziyaret", "donusum", "kampanya"))  # noqa: E731
Y36 = [["A", "36", "1"], ["B", "36", "7"]]
GECERSIZ = lambda **ek: {**B(T(ABC), "A", "B", "1.96", 2), **ek}  # noqa: E731
VEKTORLER = [
    {"id": "significant", "case": "typical", "covers": ["significant"], "oracle": "significant",
     "input": B(T(SIG), "kontrol", "varyant", "1.96", 4),
     "expected": SONUC("0.1000", "0.1300", "0.0300", "2.1027", "0.0021", "0.0579", "anlamli")},
    {"id": "not-significant", "case": "typical", "covers": ["not-significant"], "oracle": "not-significant",
     "input": B(T([["eski", "500", "50"], ["yeni", "480", "55"]]), "eski", "yeni", "1.645", 3),
     "expected": SONUC("0.100", "0.115", "0.015", "0.738", "-0.018", "0.047", "anlamli_degil")},
    {"id": "significant-extra-group", "case": "typical", "covers": ["significant", "unused-groups"],
     "oracle": "significant-extra-group", "input": B(T4(ABC_K), "A", "B", "1.96", 2),
     "expected": SONUC("0.10", "0.20", "0.10", "2.80", "0.03", "0.17", "anlamli")},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T([["A", "50", "10"], ["B", "50", "20"]]), "A", "B", "1.96", 0),
     "expected": SONUC("0", "0", "0", "2", "0", "0", "anlamli")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T([["A", "300", "45"], ["B", "310", "62"]]), "A", "B", "2.576", 8),
     "expected": SONUC("0.15000000", "0.20000000", "0.05000000", "1.62330645", "-0.02902608", "0.12902608",
                       "anlamli_degil")},
    {"id": "critical-value-min", "case": "boundary", "covers": ["critical-value-positive"],
     "oracle": "critical-value-positive",
     "input": B(T([["A", "1000", "500"], ["B", "1000", "501"]]), "A", "B", "0.00000001", 3),
     "expected": SONUC("0.500", "0.501", "0.001", "0.045", "0.001", "0.001", "anlamli")},
    {"id": "trials-one-all-converted", "case": "boundary",
     "covers": ["conversions-at-most-trials", "negative-difference", "trials-positive"], "oracle": "trials-positive",
     "input": B(T([["A", "1", "1"], ["B", "4", "1"]]), "A", "B", "1.96", 3),
     "expected": SONUC("1.000", "0.250", "-0.750", "-1.369", "-1.174", "-0.326", "anlamli_degil")},
    {"id": "pooled-near-zero", "case": "boundary", "covers": ["pooled-rate-extremes"],
     "oracle": "pooled-rate-extremes",
     "input": B(T([["A", "100", "0"], ["B", "100", "1"]]), "A", "B", "1.96", 4),
     "expected": SONUC("0.0000", "0.0100", "0.0100", "1.0025", "-0.0095", "0.0295", "anlamli_degil")},
    {"id": "pooled-near-one", "case": "boundary", "covers": ["conversions-at-most-trials", "pooled-rate-extremes"],
     "oracle": "pooled-rate-extremes",
     "input": B(T([["A", "5", "5"], ["B", "5", "4"]]), "A", "B", "1.96", 2),
     "expected": SONUC("1.00", "0.80", "-0.20", "-1.05", "-0.55", "0.15", "anlamli_degil")},
    {"id": "decision-equal", "case": "boundary", "covers": ["decision-equality"], "oracle": "decision-equality",
     "input": B(T(Y36), "A", "B", "2.25", 3),
     "expected": SONUC("0.028", "0.194", "0.167", "2.250", "0.006", "0.327", "anlamli")},
    {"id": "decision-just-above", "case": "boundary", "covers": ["decision-equality"],
     "oracle": "decision-equality", "input": B(T(Y36), "A", "B", "2.25000001", 3),
     "expected": SONUC("0.028", "0.194", "0.167", "2.250", "0.006", "0.327", "anlamli_degil")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T([["A", "2", "1"], ["B", "2", "1"]]), "A", "B", M, 0),
     "expected": SONUC("1", "1", "0", "0", "-5" + "0" * 31, "5" + "0" * 31, "anlamli_degil")},
    # uçlar
    {"id": "equal-rates", "case": "edge", "covers": ["equal-rates", "negative-zero"], "oracle": "equal-rates",
     "input": B(T([["A", "250", "50"], ["B", "150", "30"]]), "A", "B", "1.96", 3),
     "expected": SONUC("0.200", "0.200", "0.000", "0.000", "-0.081", "0.081", "anlamli_degil")},
    {"id": "negative-difference", "case": "edge", "covers": ["negative-difference"],
     "oracle": "negative-difference",
     "input": B(T([["A", "800", "120"], ["B", "820", "90"]]), "A", "B", "1.96", 4),
     "expected": SONUC("0.1500", "0.1098", "-0.0402", "-2.4110", "-0.0730", "-0.0075", "anlamli")},
    {"id": "half-up-tie-z", "case": "edge", "covers": ["half-up-tie", "negative-difference", "negative-zero"],
     "oracle": "half-up-tie", "input": B(T(Y36), "B", "A", "1.96", 1),
     "expected": SONUC("0.2", "0.0", "-0.2", "-2.3", "-0.3", "0.0", "anlamli")},
    {"id": "half-up-tie-rates", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T([["A", "8", "1"], ["B", "8", "5"]]), "A", "B", "1.96", 2),
     "expected": SONUC("0.13", "0.63", "0.50", "2.07", "0.09", "0.91", "anlamli")},
    {"id": "near-critical", "case": "edge", "covers": ["near-critical", "unused-groups"], "oracle": "near-critical",
     "input": B(T4(ABC_K), "A", "B", "2.80056017", 8),
     "expected": SONUC("0.10000000", "0.20000000", "0.10000000", "2.80056017", "0.00098525", "0.19901475",
                       "anlamli_degil")},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "row-order", "unused-groups"],
     "oracle": "decimal-forms",
     "input": B(T([["C", "0050", "-0"], ["varyant", "01000", "130.00000000"], ["kontrol", "1000.0", "0100"]]),
                "kontrol", "varyant", "01.960", 4),
     "expected": SONUC("0.1000", "0.1300", "0.0300", "2.1027", "0.0021", "0.0579", "anlamli")},
    {"id": "zero-width-interval", "case": "edge", "covers": ["zero-width-interval"], "oracle": "zero-width-interval",
     "input": B(T([["A", "10", "0"], ["B", "4", "4"]]), "A", "B", "1.96", 3),
     "expected": SONUC("0.000", "1.000", "1.000", "3.742", "1.000", "1.000", "anlamli")},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unused-groups"], "oracle": "exact-names",
     "input": B(T([["Kontrol", "10", "9"], ["kontrol", "60", "21"], [" ", "40", "6"], ["kontrol ", "10", "1"]]),
                " ", "kontrol", "1.96", 2),
     "expected": SONUC("0.15", "0.35", "0.20", "2.21", "0.04", "0.36", "anlamli")},
    {"id": "fixed-output-names", "case": "edge", "covers": ["fixed-output-names"], "oracle": "fixed-output-names",
     "input": B(T([["g1", "90", "9", "-"], ["g2", "110", "22", "-"]], ("z", "decision", "p_control", "ci_lower")),
                "g1", "g2", "1.645", 2, grup="z", deneme="decision", donusum="p_control", evet=" Evet ",
                hayir="evet"),
     "expected": SONUC("0.10", "0.20", "0.10", "1.94", "0.02", "0.18", " Evet ")},
    {"id": "large-counts", "case": "edge", "covers": ["large-counts"], "oracle": "large-counts",
     "input": B(T([["A", "3000000000000000", "300000000000000"], ["B", "8000000000000000", "880000000000000"]]),
                "A", "B", "1.96", 6),
     "expected": SONUC("0.100000", "0.110000", "0.010000", "1509403.024517", "0.010000", "0.010000", "anlamli")},
    # geçersizler
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GECERSIZ(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GECERSIZ(decimals=-1)},
    {"id": "critical-value-zero", "case": "invalid", "covers": ["critical-value-positive"], "oracle": "sozlesme",
     "input": GECERSIZ(critical_value="0")},
    {"id": "trials-zero-unused", "case": "invalid", "covers": ["trials-positive"], "oracle": "sozlesme",
     "input": GECERSIZ(table=T([["A", "200", "20"], ["B", "200", "40"], ["C", "0", "0"]]))},
    {"id": "conversions-over-trials-unused", "case": "invalid", "covers": ["conversions-at-most-trials"],
     "oracle": "sozlesme",
     "input": GECERSIZ(table=T([["A", "200", "20"], ["B", "200", "40"], ["C", "10", "11"]]))},
    {"id": "pooled-zero", "case": "invalid", "covers": ["pooled-rate-extremes"], "oracle": "sozlesme",
     "input": GECERSIZ(table=T([["A", "10", "0"], ["B", "12", "0"]]))},
    {"id": "pooled-one", "case": "invalid", "covers": ["pooled-rate-extremes"], "oracle": "sozlesme",
     "input": GECERSIZ(table=T([["A", "7", "7"], ["B", "3", "3"]]))},
    {"id": "trials-fraction", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ(table=T([["A", "12.5", "2"], ["B", "200", "40"]]))},
    {"id": "empty-group-cell", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ(table=T([["A", "200", "20"], ["B", "200", "40"], ["", "100", "9"]]))},
    {"id": "duplicate-group-unused", "case": "invalid", "covers": ["unused-groups"], "oracle": "sozlesme",
     "input": GECERSIZ(table=T(ABC + [["C", "50", "5"]]))},
    {"id": "treatment-missing", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(treatment_group="D")},
    {"id": "group-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": GECERSIZ(control_group="a")},
    {"id": "same-groups", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(treatment_group="A")},
    {"id": "no-rows", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(table=T([]))},
    {"id": "same-labels", "case": "invalid", "oracle": "sozlesme",
     "input": GECERSIZ(not_significant_label="anlamli")},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(conversions_column="ziyaret")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(mode="two-sided")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in GECERSIZ().items() if k != "not_significant_label"}},
]
