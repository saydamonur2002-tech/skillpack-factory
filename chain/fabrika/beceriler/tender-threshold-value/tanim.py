from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tender-threshold-value"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the abnormally low tender threshold value (SD) of a works tender exactly from the bids, the "
            "estimated cost and request coefficients, and append SD and a below-threshold flag to every row.")
GOVDE = (
    "Her satırı bir teklif olan tablodan yapım işi ihalesinin aşırı düşük teklif sınır değerini (SD) kesin kesirle "
    "hesaplar; her satırın sonuna `threshold_column` (SD'nin yazımı) ve `flag_column` (teklif kesin SD'nin "
    "altındaysa `low_label`, değilse `other_label`) sütunlarını ekler. Diğer sütunlar ve satır sırası değişmez. "
    "Kaynak: Türkiye'de yapım işleri ihalelerinde kamu ihale mevzuatıyla belirlenen aşırı düşük teklif sınır "
    "değeri yöntemi; atıf bellekten, doğrulanmadı; yürürlükteki mevzuatla karşılaştırılmalı. Çıktı resmî ihale "
    "kararı, hukuki görüş ya da teklif tavsiyesi değildir.\n\n"
    "Girdi: `table`, `bid_column`, `estimated_cost` (YM), `lower_ratio` (a), `upper_ratio` (b), `n_coefficient` "
    "(N), `k_rule` (tam olarak `c_lower`, `c_upper`, `p`, `q`, `r`), `decimals` (0–8 JSON tam sayısı), "
    "`threshold_column`, `flag_column`, `low_label`, `other_label`; on iki alanın hepsi zorunlu, başka alan yok. "
    "Bütün katsayılar istekte verilir, beceride gömülü değildir.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); katsayılara ve teklif "
    "hücrelerine uygulanır. YM > 0; a > 0; b > a; N > 0; c1 > 0; c2 > c1; p, q, r ≥ 0 (satır olmasa da). "
    "Teklif hücresi > 0; boş ya da geçersiz tek bir teklif bütün girdiyi geçersiz yapar.\n"
    "- Geçerli teklifler a × YM ≤ T ≤ b × YM (sınırlar dahil); sayıları n ≥ 2 olmalı. Tort1 ortalama, "
    "di = Ti − Tort1, S = Σ di², V = S / (n − 1). σ kümesi (n − 1) × di² ≤ S olan teklifler (karekök "
    "alınmaz; eşitlik dahil); Tort2 kümenin ortalaması. Aynı tutarlı teklifler ayrı sayılır.\n"
    "- C = Tort2 / YM. C < c1 ise K = C; c1 ≤ C ≤ c2 ise K = (p × C − C² − q) / (C + r); C > c2 ise K = 1. "
    "K ≤ 0 ise girdi geçersizdir. SD = K × Tort2 / (C × N) = K × YM / N.\n"
    "- SD `decimals` basamağa `half_up` yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise "
    "nokta yok); yazılan değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir. Her satıra aynı değer yazılır.\n"
    "- İşaret her satır için (aralık dışındakiler dahil) kesin SD ile verilir: T < SD ise `low_label`, değilse "
    "`other_label`.\n\n"
    "Önkoşullar: `bid_column` tabloda var; `threshold_column` ve `flag_column` tabloda yok ve birbirinden "
    "farklı; istekteki adlar ve etiketler boş ya da yalnız boşluk olamaz; `low_label` ≠ `other_label`; eşleşme "
    "harf duyarlı birebir dizgi eşitliğidir. Adı geçmeyen sütunlar denetlenmez. Satırsız tablo geçersizdir.\n\n"
    "Kapsam dışı: yerli malı fiyat avantajı, ekonomik açıdan en avantajlı teklif puanlaması, hizmet alımı "
    "formülü, teklif geçerliliği denetimi, açıklama isteme ve değerlendirme, istekli sıralaması.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
_ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "bid_column", "estimated_cost", "lower_ratio", "upper_ratio", "n_coefficient", "k_rule",
                 "decimals", "threshold_column", "flag_column", "low_label", "other_label"],
    "description": "Teklif tablosu, teklif sütunu, yaklaşık maliyet, geçerlik oranları, N katsayısı, K kuralı "
                   "katsayıları, SD kesir basamağı, iki yeni sütun adı ve iki etiket.",
    "properties": {
        "table": TABLO, "bid_column": SUTUN_ADI,
        "estimated_cost": _ONDALIK, "lower_ratio": _ONDALIK, "upper_ratio": _ONDALIK, "n_coefficient": _ONDALIK,
        "k_rule": {"type": "object", "additionalProperties": False,
                   "required": ["c_lower", "c_upper", "p", "q", "r"],
                   "properties": {"c_lower": _ONDALIK, "c_upper": _ONDALIK, "p": _ONDALIK, "q": _ONDALIK,
                                  "r": _ONDALIK}},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "threshold_column": SUTUN_ADI, "flag_column": SUTUN_ADI,
        "low_label": _ETIKET, "other_label": _ETIKET,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["k-above-c2", "k-below-c1", "k-middle"]
SINIRLAR = ["bid-positive", "c-piece-bounds", "coefficient-ranges", "decimals-range", "flag-equal-sd",
            "fraction-digits-max", "integer-digits-max", "k-positive", "sigma-boundary", "valid-count-min",
            "validity-bounds"]
UCLAR = ["duplicate-bids", "equal-bids", "equal-decimal-forms", "exact-names", "flag-exact-sd", "half-up-tie",
         "passthrough-columns", "zero-rounded-sd"]
KAPSAM = {
    "k-below-c1": "C < c1: K = C, SD = Tort2 / N (sözleşme Örnek 1; σ kümesinden çıkan teklif).",
    "k-middle": "c1 ≤ C ≤ c2: K = (p × C − C² − q) / (C + r) (sözleşme Örnek 2; r = 0 ve N = 2 ile ayrı vektör).",
    "k-above-c2": "C > c2: K = 1, SD = YM / N (sözleşme Örnek 3, N = 1.20).",
    "validity-bounds": "a × YM ve b × YM'ye eşit teklif geçerli; 0.00000001 dışındaki teklif hesaba girmez ama "
                       "işaretlenir.",
    "sigma-boundary": "di² = V olan teklif σ kümesinde; di² V'yi 4·10^-6 aşan teklif dışarıda.",
    "c-piece-bounds": "C = c1 ve C = c2 orta formüle girer; C c2'nin hemen üstünde K = 1, c1'in hemen altında "
                      "K = C (parçalar sınırda süreksiz).",
    "flag-equal-sd": "T = kesin SD olan teklif `other_label`; hemen altı `low_label`.",
    "valid-count-min": "n = 2 geçerli; n = 1 ve satırsız tablo INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "k-positive": "K = 4/9 × 10^-8 geçerli; K = 0 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı R geçerli; `half_up` yuvarlamayla 10^32 olan R INVALID_INPUT.",
    "coefficient-ranges": "b = a + 0.00000001, c2 = c1 + 0.00000001, a = 0.00000001, p = r = 0, q = -0 geçerli; "
                          "b = a (`0.40` ile `0.4`), c2 = c1, N = 0, YM = 0, p < 0 INVALID_INPUT.",
    "bid-positive": "Teklif 0.00000001 geçerli (aralık dışı, işaretlenir); `0` ve `-0` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı katsayı ve teklif kesin işlenir; 9 kesir basamaklı teklif "
                           "INVALID_INPUT.",
    "half-up-tie": "SD tam yarıda sıfırdan uzağa: 836.5 → 837 (`decimals` 0), 700.000000015 → 700.00000002.",
    "equal-bids": "Bütün geçerli teklifler eşit: S = 0, V = 0, hepsi σ kümesinde, Tort2 = Tort1.",
    "duplicate-bids": "Aynı tutarlı teklifler ayrı teklif sayılır; birleştirilseydi sonuç değişirdi.",
    "equal-decimal-forms": "`0700`, `700.00`, `500.00` sayısal değeriyle hesaplanır; hücreler aynen kalır.",
    "exact-names": "Ad eşleşmesi harf duyarlı (`Teklif` ≠ `teklif`), tabloda yalnız boşluk adlı sütun geçerli, "
                   "istekte yalnız boşluk ad, aynı etiketler ve tablodaki yeni sütun adı INVALID_INPUT.",
    "flag-exact-sd": "İşaret yazılan R ile değil kesin SD ile: `436.36` (= R) ve `436.36363636` `low_label`, "
                     "`436.36363637` `other_label`.",
    "passthrough-columns": "Adı geçmeyen sütunlardaki boş ve serbest metin denetlenmez, aynen taşınır.",
    "zero-rounded-sd": "Çok küçük pozitif SD 2 basamakta `0.00` yazılır; işaret kesin SD ile verilir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "k-zero"
OGRETI = ("Geçerlik aralığındaki tekliflerin ortalamasından ve örneklem varyansından σ kümesi bulunur; üyelik "
          "karekök alınmadan (n − 1) × di² ≤ S ile kesin denetlenir. σ kümesinin ortalaması Tort2, C = Tort2 / YM "
          "ve üç parçalı K kuralından SD = K × YM / N çıkar. SD yalnız yazımda `half_up` yuvarlanır; her teklif, "
          "aralık dışındakiler de, yuvarlanmamış SD ile karşılaştırılarak işaretlenir.")
KAYNAK = ("Yöntem: Türkiye'de yapım işleri ihalelerinde kamu ihale mevzuatıyla belirlenen aşırı düşük teklif "
          "sınır değeri yöntemi (kamuya açık mevzuat); atıf bellekten, doğrulanmadı. Adımlar ve formüller "
          "sözleşmenin kendi sözleriyle verildi; mevzuat metninden, tebliğden ya da yazılımdan metin, tablo ya da "
          "kod kopyalanmadı. Beklenen sonuçlar beceri koşusundan önce elle kesin kesirle hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Sözleşmenin dört elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, kesin kesirle. Her vektörde: geçerli teklifler a × YM ≤ T ≤ b × YM; Tort1; di = Ti − Tort1;
S = Σ di²; σ kümesi (n − 1) × di² ≤ S; Tort2; C = Tort2 / YM; K üç parçalı kural; SD = K × YM / N;
R = ⌊SD × 10^k + 1/2⌋ × 10^−k tam k basamakla; işaret T < kesin SD. Yeni sütunlar en sona, önce
`threshold_column`, sonra `flag_column`. Aksi yazılmadıkça a = 0.40, b = 1.20, N = 1.00,
k_rule = (c1 0.60, c2 1.00, p 3.2, q 0.6, r 1.6). `N32` = 32 dokuz (99999999999999999999999999999999).

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals` için JSON `2.0` sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0` `2`
  olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not edildi.
- İstek JSON'unda yinelenen anahtar `INVALID_JSON` hatasıdır; vectors.json girdisi JSON nesnesi olduğundan
  yinelenen anahtar taşıyamaz, bu durum için vektör yazılmadı.
- Geçersiz vektörler mümkün olduğunca tek kuralı bozar: `ratio-equal` iki eşit teklifli tabloda a = b
  (`0.40`, `0.4`) kullanır (b > a kuralı olmasa n = 2, SD = 400 geçerli olurdu); `p-negative` C < c1 olan
  Örnek 1'de p'yi bozar (K p'ye bağlı değil); `c-upper-equal` Örnek 4'te C = c1 = c2 iken orta formül yine
  K = 24/55 verirdi. YM = 0 ve N = 0 kaçınılmaz olarak başka adımları da tanımsız kılar.
- Büyük sayı sınırı kart, telefon, IBAN ya da kimlik numarası desenine uymayan değerlerle sınandı (N32, N32.5).

## contract-example-1
Sözleşme Örnek 1 aynen. YM 1000; aralık 400–1200; IS-15 (380) dışarıda. Geçerli 420, 440, 460, 720; n = 4.
Tort1 = 2040/4 = 510; d −90, −70, −50, 210; d² 8100, 4900, 2500, 44100; S = 59600. 3 × d²: 24300, 14700,
7500 ≤ 59600 içeride; 132300 > 59600 → 720 dışarıda. Tort2 = 1320/3 = 440. C = 11/25 < 3/5 → K = C.
SD = 11/25 × 1000 = 440 → `440.00`. 420 < 440 → `sinir_alti`; 440 = SD → `sinir_ustu`; 460, 720 → `sinir_ustu`;
380 → `sinir_alti`.

## contract-example-2
Sözleşme Örnek 2 aynen. YM 2000; aralık 800–2400; 2500 dışarıda. Geçerli 900, 1200, 1300, 1400; Tort1 = 1200;
d −300, 0, 100, 200; S = 140000; 3 × d²: 270000 > S → 900 dışarıda; 0, 30000, 120000 içeride. Tort2 = 1300.
C = 13/20; 12/20 ≤ 13/20 ≤ 20/20 → orta. pay = 3.2 × 0.65 − 0.4225 − 0.6 = 2.08 − 0.4225 − 0.6 = 1.0575 =
423/400; payda 0.65 + 1.6 = 2.25 = 9/4; K = 423/400 × 4/9 = 47/100. SD = 0.47 × 2000 = 940 → `940.00`.
900 < 940 → `ADT`; diğerleri `-`.

## contract-example-3
Sözleşme Örnek 3 aynen. YM 1003.8, N 1.20, decimals 0. Aralık 401.52–1204.56; 300 dışarıda. Geçerli 1100,
1150, 1200, 1000; Tort1 = 4450/4 = 1112.5; d −12.5, 37.5, 87.5, −112.5; d² 156.25, 1406.25, 7656.25,
12656.25; S = 21875. 3 × d²: 468.75, 4218.75 içeride; 22968.75, 37968.75 dışarıda. Tort2 = 2250/2 = 1125.
C = 1125/1003.8 = 1875/1673 > 1 → K = 1. SD = 1003.8 / 1.2 = 836.5 → half_up → `837`. 300 < 836.5 → `alt`;
diğerleri `ust`. `not` sütunu (boş ve `ek`) aynen.

## contract-example-4
Sözleşme Örnek 4 aynen. YM 1000; 400 tam alt sınırda geçerli; 390, 1250 dışarıda. Geçerli 400, 600, 800;
Tort1 = 600; d −200, 0, 200; S = 80000; 2 × 40000 = 80000 = S → 400 ve 800 sınırda içeride. Tort2 = 600.
C = 3/5 = c1 → orta. pay = 48/25 − 9/25 − 15/25 = 24/25; payda 11/5; K = 24/55. SD = 24/55 × 1000 = 4800/11
= 436.3636… → `436.36`. 11 × T < 4800: 400 (4400) ve 390 (4290) → `alt`; 600, 800, 1250 → `ust`.

## middle-r-zero
Örnek 2'nin girdisi, r = `0`, N = `2`. Geçerli küme, σ kümesi, Tort2 = 1300 ve C = 13/20 aynı (orta parça).
pay = 423/400; payda C + 0 = 13/20; K = 423/400 × 20/13 = 423/260 (K > 1 olabilir; sözleşme formülü
sınırlamaz). SD = K × YM / N = 423/260 × 2000 / 2 = 423000/260 = 21150/13 = 1626.923076… → `1626.92`.
900, 1200, 1300, 1400 < SD → `ADT`; 2500 → `-`.

## c-at-c2
YM 1000; teklifler 900, 1000, 1100, 300 (dışarıda). Tort1 = 1000; d −100, 0, 100; S = 20000; 2 × 10000 =
20000 = S → hepsi içeride. Tort2 = 1000; C = 1 = c2 → orta. pay = 3.2 − 1 − 0.6 = 1.6; payda 2.6; K = 8/13.
SD = 8000/13 = 615.384615… → `615.38`. 900, 1000, 1100 → `ust`; 300 → `alt`.

## c-above-c2
c-at-c2'nin teklifleri, YM 999.99. Aralık 399.996–1199.988; 300 dışarıda; σ kümesi ve Tort2 = 1000 aynı.
C = 1000/999.99 > 1 → K = 1. SD = YM / N = 999.99 → `999.99` (C = c2'deki 615.38'den süreksiz atlama).
900 < 999.99 → `alt`; 1000, 1100 → `ust`; 300 → `alt`.

## c-below-c1
YM 1000.01; c2 = 0.60000001 (c1'in hemen üstü, geçerli); p = `0`, q = `-0`, r = `0` (≥ 0, geçerli).
Aralık 400.004–1200.012; 350 dışarıda. Geçerli 500, 600, 700; Tort1 = 600; d −100, 0, 100; S = 20000;
hepsi içeride (2 × 10000 = S). Tort2 = 600. C = 600/1000.01 = 60000/100001 < 3/5 (300000 < 300003) → K = C.
SD = Tort2 / N = 600 → `600.00`. (Orta parçaya yanlış girilseydi p = q = r = 0 ile K = −C ≤ 0 olurdu.)
500 → `alt`; 600 = SD → `ust`; 700 → `ust`; 350 → `alt`.

## validity-bounds
YM 1000, a 0.40, b 0.50: aralık 400–500. 500 ve 400 sınırda geçerli; 500.00000001 ve 399.99999999 dışarıda.
Geçerli 500, 450, 400; Tort1 = 450; d 50, 0, −50; S = 5000; 2 × 2500 = S → hepsi içeride. Tort2 = 450;
C = 0.45 < 0.6 → K = C; SD = 450 → `450.00`. 500, 500.00000001 → `ust`; 450 = SD → `ust`; 400 ve
399.99999999 → `alt`. (Dışarıdaki iki teklif hesaba girseydi Tort2 değişirdi.)

## sigma-outside
YM 2000, a 0.00000001 (0'ın hemen üstü), N 1.00, decimals 8. Aralık 0.00002–2400; 0.00000001 dışarıda.
Geçerli 400, 600.00000003, 800; ε = 0.00000003. Toplam 1800.00000003; Tort1 = 600.00000001.
d1 = −200.00000001, d2 = 0.00000002, d3 = 199.99999999. S = 2 × 40000 + 2 × (10^-8)² + (2 × 10^-8)² =
80000 + 6 × 10^-16; V = 40000 + 3 × 10^-16. d1² = 40000 + 4 × 10^-6 + 10^-16 > V (fark
4 × 10^-6 − 2 × 10^-16) → 400 dışarıda. d3² = 40000 − 4 × 10^-6 + 10^-16 < V → içeride; d2² içeride. Tort2 = (600.00000003 + 800)/2 =
700.000000015. C = 0.3500000000075 < 0.6 → K = C; SD = 700.000000015 → 8 basamak, tam yarı → half_up →
`700.00000002`. 400, 600.00000003, 0.00000001 → `alt`; 800 → `ust`.

## k-tiny
Örnek 2'nin girdisi, q = `1.65749999`, decimals 2. pay = 2.08 − 0.4225 − 1.65749999 = 0.00000001; payda 9/4;
K = 4/9 × 10^-8 > 0. SD = K × 2000 = 8/9 × 10^-5 = 0.0000088… → `0.00`. Bütün teklifler > SD → `-`.
(q = 1.6575 ile pay = 0, K = 0 → INVALID_INPUT: k-zero.)

## integer-digits-max
YM = N32.5, teklifler N32.9 ve N32.8, N 1, decimals 1. İkisi de aralıkta (a × YM ≈ 4 × 10^31, b × YM ≈
1.2 × 10^32). n = 2; Tort1 = N32.85; d ±0.05; S = 0.005; V = 0.005; d² = 0.0025 ≤ V → ikisi içeride.
Tort2 = N32.85 > YM → C > 1 → K = 1. SD = YM = N32.5 → 1 basamak: `N32.5` (tam kısım 32 basamak, geçerli).
İki teklif > SD → `ust`. decimals 0 ile R = N32 + 1 = 10^32 (33 basamak) → INVALID_INPUT (digits-over-rounding).

## ratio-just-above
YM 1000, a 0.40, b 0.40000001 (a'nın hemen üstü, 8 kesir basamağı); aralık 400–400.00001. decimals 8.
Geçerli 400, 400.00001, 400.000005; Tort1 = 1200.000015/3 = 400.000005; d −0.000005, 0.000005, 0;
S = 2 × 2.5 × 10^-11 = 5 × 10^-11; V = 2.5 × 10^-11; d² = V → sınırda içeride. Tort2 = 400.000005;
C = 0.400000005 < 0.6 → K = C; SD = 400.000005 → `400.00000500`. 400 → `alt`; 400.00001 → `ust`;
400.000005 = SD → `ust`.

## equal-bids
YM 1000; teklifler `700`, `700.00`, `0700`, `300` (dışarıda), `1250` (dışarıda). Geçerli üç 700: S = 0, V = 0,
hepsi içeride; Tort2 = 700. C = 0.7 → orta. pay = 2.24 − 0.49 − 0.6 = 1.15; payda 2.3; K = 1/2. SD = 500 →
`500.00`. 700'ler → `ust`; 300 → `alt`; 1250 → `ust`. Hücreler aynen kalır.

## duplicate-bids
YM 1000; teklifler `500`, `500.00`, `800`, `350` (dışarıda). n = 3 (iki 500 ayrı sayılır); Tort1 = 600;
d −100, −100, 200; S = 60000; 2 × d²: 20000, 20000 içeride; 80000 > 60000 → 800 dışarıda. Tort2 = 500;
C = 0.5 → K = C; SD = 500 → `500.00`. 500, 500.00 = SD → `ust`; 800 → `ust`; 350 → `alt`.
(Birleştirilseydi n = 2, Tort2 = 650, orta parça; sonuç farklı olurdu.)

## flag-exact-sd
YM 1000, a 0.50 (aralık 500–1200). Geçerli 500 (sınırda), 600, 700; aralık dışı 436.36, 436.36363636,
436.36363637. Tort1 = 600, hepsi σ kümesinde; Tort2 = 600; C = 3/5 = c1 → K = 24/55; SD = 4800/11 =
436.363636363636… → `436.36`. 436.36 < SD → `alt` (R ile karşılaştırılsaydı `ust` olurdu); 436.36363636 < SD
→ `alt`; 436.36363637 > SD → `ust`; 500, 600, 700 → `ust`.

## exact-names
Sütunlar `Teklif`, `teklif`, ` ` (yalnız boşluk adı tabloda geçerli). bid_column `teklif`; threshold_column
`teklif ` (sonda boşluk, tabloda yok); flag_column `TEKLIF`; low_label ` x`, other_label `x` (birebir farklı).
`Teklif` ve ` ` sütunlarındaki `abc`, boş, `x`, `-`, ` ` denetlenmez. YM 1000; geçerli 500, 700 (n = 2, en az
sayı); 300 dışarıda. Tort1 = 600; d ±100; S = 20000; V = 20000/1; d² = 10000 ≤ V → ikisi içeride; Tort2 = 600;
C = 3/5 → K = 24/55; SD = 4800/11 → `436.36`. 500, 700 → `x`; 300 → ` x`.
"""

KR = {"c_lower": "0.60", "c_upper": "1.00", "p": "3.2", "q": "0.6", "r": "1.6"}
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731


def B(tablo, ym, decimals=2, a="0.40", b="1.20", n="1.00", kr=None, bid="teklif", sd="sd", isaret="isaret",
      low="alt", other="ust"):
    return {"table": tablo, "bid_column": bid, "estimated_cost": ym, "lower_ratio": a, "upper_ratio": b,
            "n_coefficient": n, "k_rule": {**KR, **(kr or {})}, "decimals": decimals, "threshold_column": sd,
            "flag_column": isaret, "low_label": low, "other_label": other}


IT = ["istekli", "teklif"]
ITS = ["istekli", "teklif", "sd", "isaret"]
R1 = [["IS-11", "420"], ["IS-12", "440"], ["IS-13", "460"], ["IS-14", "720"], ["IS-15", "380"]]
R2 = [["IS-21", "900"], ["IS-22", "1200"], ["IS-23", "1300"], ["IS-24", "1400"], ["IS-25", "2500"]]
R3 = [["IS-31", "1100", ""], ["IS-32", "1150", "ek"], ["IS-33", "1200", ""], ["IS-34", "1000", ""],
      ["IS-36", "300", ""]]
R4 = [["IS-41", "400"], ["IS-42", "600"], ["IS-43", "800"], ["IS-44", "390"], ["IS-46", "1250"]]
E1 = B(T(IT, R1), "1000", sd="sinir_deger", isaret="durum", low="sinir_alti", other="sinir_ustu")
E2 = B(T(IT, R2), "2000", low="ADT", other="-")
E3 = B(T(["istekli", "teklif", "not"], R3), "1003.8", decimals=0, n="1.20")
E4 = B(T(IT, R4), "1000")
RC2 = [["A", "900"], ["B", "1000"], ["C", "1100"], ["D", "300"]]
RC1 = [["A", "500"], ["B", "600"], ["C", "700"], ["D", "350"]]
RV = [["A", "500"], ["B", "500.00000001"], ["C", "450"], ["D", "400"], ["E", "399.99999999"]]
RS = [["A", "400"], ["B", "600.00000003"], ["C", "800"], ["D", "0.00000001"]]
RD = [["A", N32 + ".9"], ["B", N32 + ".8"]]
RJ = [["A", "400"], ["B", "400.00001"], ["C", "400.000005"]]
RE = [["A", "700"], ["B", "700.00"], ["C", "0700"], ["D", "300"], ["E", "1250"]]
RY = [["A", "500"], ["B", "500.00"], ["C", "800"], ["D", "350"]]
RF = [["A", "500"], ["B", "600"], ["C", "700"], ["D", "436.36"], ["E", "436.36363636"], ["F", "436.36363637"]]
RN = [["abc", "500", ""], ["", "700", " "], ["x", "300", "-"]]
U = lambda deger, n: [deger] * n  # noqa: E731
E4_ = lambda **degisen: {**E4, **degisen}  # noqa: E731
E4_EK = lambda hucre: E4_(table=T(IT, R4 + [["IS-47", hucre]]))  # noqa: E731

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["flag-equal-sd", "k-below-c1"],
     "oracle": "contract-example-1", "input": E1,
     "expected": SONUC(["istekli", "teklif", "sinir_deger", "durum"],
                       EK(R1, U("440.00", 5), ["sinir_alti", "sinir_ustu", "sinir_ustu", "sinir_ustu",
                                               "sinir_alti"]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["k-middle"], "oracle": "contract-example-2",
     "input": E2, "expected": SONUC(ITS, EK(R2, U("940.00", 5), ["ADT", "-", "-", "-", "-"]))},
    {"id": "contract-example-3", "case": "typical",
     "covers": ["decimals-range", "half-up-tie", "k-above-c2", "passthrough-columns"],
     "oracle": "contract-example-3", "input": E3,
     "expected": SONUC(["istekli", "teklif", "not", "sd", "isaret"],
                       EK(R3, U("837", 5), ["ust", "ust", "ust", "ust", "alt"]))},
    {"id": "middle-r-zero", "case": "typical", "covers": ["k-middle"], "oracle": "middle-r-zero",
     "input": {**E2, "n_coefficient": "2", "k_rule": {**KR, "r": "0"}},
     "expected": SONUC(ITS, EK(R2, U("1626.92", 5), ["ADT", "ADT", "ADT", "ADT", "-"]))},
    # sınırlar
    {"id": "contract-example-4", "case": "boundary", "covers": ["c-piece-bounds", "sigma-boundary", "validity-bounds"],
     "oracle": "contract-example-4", "input": E4,
     "expected": SONUC(ITS, EK(R4, U("436.36", 5), ["alt", "ust", "ust", "alt", "ust"]))},
    {"id": "c-at-c2", "case": "boundary", "covers": ["c-piece-bounds", "sigma-boundary"], "oracle": "c-at-c2",
     "input": B(T(IT, RC2), "1000"),
     "expected": SONUC(ITS, EK(RC2, U("615.38", 4), ["ust", "ust", "ust", "alt"]))},
    {"id": "c-above-c2", "case": "boundary", "covers": ["c-piece-bounds"], "oracle": "c-above-c2",
     "input": B(T(IT, RC2), "999.99"),
     "expected": SONUC(ITS, EK(RC2, U("999.99", 4), ["alt", "ust", "ust", "alt"]))},
    {"id": "c-below-c1", "case": "boundary", "covers": ["c-piece-bounds", "coefficient-ranges", "flag-equal-sd"],
     "oracle": "c-below-c1",
     "input": B(T(IT, RC1), "1000.01", kr={"c_upper": "0.60000001", "p": "0", "q": "-0", "r": "0"}),
     "expected": SONUC(ITS, EK(RC1, U("600.00", 4), ["alt", "ust", "ust", "alt"]))},
    {"id": "validity-bounds", "case": "boundary", "covers": ["flag-equal-sd", "validity-bounds"],
     "oracle": "validity-bounds", "input": B(T(IT, RV), "1000", b="0.50"),
     "expected": SONUC(ITS, EK(RV, U("450.00", 5), ["ust", "ust", "ust", "alt", "alt"]))},
    {"id": "sigma-outside", "case": "boundary",
     "covers": ["bid-positive", "coefficient-ranges", "decimals-range", "half-up-tie", "sigma-boundary"],
     "oracle": "sigma-outside", "input": B(T(IT, RS), "2000", decimals=8, a="0.00000001"),
     "expected": SONUC(ITS, EK(RS, U("700.00000002", 4), ["alt", "alt", "ust", "alt"]))},
    {"id": "k-tiny", "case": "boundary", "covers": ["k-positive", "zero-rounded-sd"], "oracle": "k-tiny",
     "input": {**E2, "k_rule": {**KR, "q": "1.65749999"}},
     "expected": SONUC(ITS, EK(R2, U("0.00", 5), U("-", 5)))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(IT, RD), N32 + ".5", decimals=1, n="1"),
     "expected": SONUC(ITS, EK(RD, U(N32 + ".5", 2), ["ust", "ust"]))},
    {"id": "ratio-just-above", "case": "boundary",
     "covers": ["coefficient-ranges", "decimals-range", "flag-equal-sd", "fraction-digits-max", "sigma-boundary"],
     "oracle": "ratio-just-above", "input": B(T(IT, RJ), "1000", decimals=8, b="0.40000001"),
     "expected": SONUC(ITS, EK(RJ, U("400.00000500", 3), ["alt", "ust", "ust"]))},
    # uçlar
    {"id": "equal-bids", "case": "edge", "covers": ["equal-bids", "equal-decimal-forms", "k-middle"],
     "oracle": "equal-bids", "input": B(T(IT, RE), "1000"),
     "expected": SONUC(ITS, EK(RE, U("500.00", 5), ["ust", "ust", "ust", "alt", "ust"]))},
    {"id": "duplicate-bids", "case": "edge", "covers": ["duplicate-bids", "equal-decimal-forms", "flag-equal-sd"],
     "oracle": "duplicate-bids", "input": B(T(IT, RY), "1000"),
     "expected": SONUC(ITS, EK(RY, U("500.00", 4), ["ust", "ust", "ust", "alt"]))},
    {"id": "flag-exact-sd", "case": "edge", "covers": ["flag-exact-sd", "validity-bounds"],
     "oracle": "flag-exact-sd", "input": B(T(IT, RF), "1000", a="0.50"),
     "expected": SONUC(ITS, EK(RF, U("436.36", 6), ["ust", "ust", "ust", "alt", "alt", "ust"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "passthrough-columns", "valid-count-min"],
     "oracle": "exact-names",
     "input": B(T(["Teklif", "teklif", " "], RN), "1000", sd="teklif ", isaret="TEKLIF", low=" x", other="x"),
     "expected": SONUC(["Teklif", "teklif", " ", "teklif ", "TEKLIF"], EK(RN, U("436.36", 3), ["x", "x", " x"]))},
    # geçersiz: sayım, teklif hücreleri
    {"id": "no-rows", "case": "invalid", "covers": ["valid-count-min"], "oracle": "sozlesme",
     "input": E4_(table=T(IT, []))},
    {"id": "one-valid-bid", "case": "invalid", "covers": ["valid-count-min"], "oracle": "sozlesme",
     "input": E4_(table=T(IT, [["IS-41", "400"], ["IS-44", "390"]]))},
    {"id": "bid-zero", "case": "invalid", "covers": ["bid-positive"], "oracle": "sozlesme", "input": E4_EK("0")},
    {"id": "bid-negative-zero", "case": "invalid", "covers": ["bid-positive"], "oracle": "sozlesme",
     "input": E4_EK("-0")},
    {"id": "bid-empty", "case": "invalid", "oracle": "sozlesme", "input": E4_EK("")},
    {"id": "bid-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": E4_EK("400.000000001")},
    # geçersiz: katsayılar
    {"id": "ratio-equal", "case": "invalid", "covers": ["coefficient-ranges"], "oracle": "sozlesme",
     "input": B(T(IT, [["A", "400"], ["B", "400.0"], ["C", "900"]]), "1000", a="0.40", b="0.4")},
    {"id": "c-upper-equal", "case": "invalid", "covers": ["coefficient-ranges"], "oracle": "sozlesme",
     "input": E4_(k_rule={**KR, "c_upper": "0.60"})},
    {"id": "n-zero", "case": "invalid", "covers": ["coefficient-ranges"], "oracle": "sozlesme",
     "input": E4_(n_coefficient="0")},
    {"id": "estimated-cost-zero", "case": "invalid", "covers": ["coefficient-ranges"], "oracle": "sozlesme",
     "input": E4_(estimated_cost="0")},
    {"id": "p-negative", "case": "invalid", "covers": ["coefficient-ranges"], "oracle": "sozlesme",
     "input": {**E1, "k_rule": {**KR, "p": "-0.00000001"}}},
    {"id": "k-zero", "case": "invalid", "covers": ["k-positive"], "oracle": "sozlesme",
     "input": {**E2, "k_rule": {**KR, "q": "1.6575"}}},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E4_(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": E4_(decimals=-1)},
    {"id": "digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(IT, RD), N32 + ".5", decimals=0, n="1")},
    # geçersiz: adlar ve etiketler
    {"id": "bid-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": E4_(bid_column="Teklif")},
    {"id": "whitespace-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": E4_(threshold_column="  ")},
    {"id": "labels-equal", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": E4_(low_label="alt", other_label="alt")},
    {"id": "threshold-column-exists", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": E4_(threshold_column="teklif")},
    # geçersiz: şema
    {"id": "k-rule-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": E4_(k_rule={**KR, "s": "1"})},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": E4_(mode="hizmet")},
    {"id": "estimated-cost-number", "case": "invalid", "oracle": "sozlesme", "input": E4_(estimated_cost=1000)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in E4.items() if k != "n_coefficient"}},
]
