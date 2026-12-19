from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bond-duration"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute exact bond price, Macaulay duration and modified duration per row from face, coupon rate, "
            "yield and remaining periods on a coupon date, appended as three new columns of the shared table.")
GOVDE = (
    "Her satırda (bir tahvil, kupon tarihinde değerleme) nominal, yıllık kupon oranı, yıllık nominal getiri ve "
    "kalan kupon dönemi sayısından fiyatı, Macaulay süresini ve düzeltilmiş süreyi kesin rasyonel hesapla bulur ve "
    "`price_column`, `macaulay_column`, `modified_column` adlı üç yeni sütunu sırayla tablonun sonuna ekler. Diğer "
    "sütunlar ve satır sırası değişmez. Bu beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım "
    "danışmanlığı değildir; yalnız verilen getiri ve nakit akışı varsayımıyla aritmetik yapar.\n\n"
    "Girdi: `table`, `id_column`, `face_column`, `coupon_rate_column`, `yield_column`, `periods_column`, "
    "`frequency`, `price_column`, `macaulay_column`, `modified_column`, `decimals`, `factor_decimals`; on iki "
    "alanın hepsi zorunludur, başka alan yoktur.\n\n"
    "- Model: değerleme bir kupon tarihinde, o günün kuponu ödendikten hemen sonra yapılır; kalan n kuponun ilki "
    "bir dönem sonra, anapara son kuponla ödenir; birikmiş faiz sıfırdır. F nominal, c yıllık kupon oranı, y yıllık "
    "nominal getiri (f kez bileşik), f = `frequency`. C = c × F / f; CF_k = C (k < n), CF_n = C + F; "
    "v = 1 / (1 + y/f).\n"
    "- P = Σ CF_k × v^k; D_mac = Σ (k / f) × CF_k × v^k / P (yıl); D_mod = D_mac / (1 + y/f). Fiyat nominalle aynı "
    "ölçektedir; süreler nominalden bağımsızdır. D_mod kesin D_mac'tan hesaplanır.\n"
    "- Bütün aritmetik kesin kesirle yapılır, ara yuvarlama yoktur. P `decimals` (0–8), D_mac ve D_mod "
    "`factor_decimals` (1–8) kesir basamağına ayrı ayrı `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o "
    "kadar basamakla yazılır (`decimals` 0 ise nokta yok); sıfıra yuvarlanan fiyat `0.00…` yazılır, `-0` yazılmaz.\n\n"
    "Önkoşullar: sütun adları birebir dizgidir (kırpma ve Unicode normalleştirmesi yok, harf duyarlı; `\" \"` geçerli "
    "ad). Beş girdi sütunu tabloda vardır ve birbirinden farklıdır; üç yeni sütun tabloda yoktur ve birbirinden "
    "farklıdır. Kimlik hücresi `\"\"` olamaz ve kimlikler birebir farklıdır. Ondalık metin deseni "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (`-0` sıfırdır). Nominal > 0; 0 ≤ kupon oranı ≤ 1; getiri > −`frequency`; "
    "kalan dönem `^[1-9][0-9]{0,3}$` ve 1–1200. `frequency` JSON tam sayısı 1, 2, 4 ya da 12; `decimals` 0–8, "
    "`factor_decimals` 1–8 JSON tam sayısı; bunlar satır olmasa da doğrulanır. Yuvarlanmış üç değerden biri 32 tam "
    "basamağı aşarsa bütün girdi geçersizdir. Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır. Kurala uymayan "
    "tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız üç sütun adı eklenir.\n\n"
    "Kapsam dışı: konveksite, etkin süre, anahtar vade süreleri, DV01, opsiyonlu, değişken ya da enflasyona bağlı "
    "kupon, amortismanlı anapara, birikmiş faiz ve kirli fiyat, iki kupon arasında değerleme, gün sayım kuralı, "
    "vergi. Fiyattan getiri için `bond-ytm` kullanılır.")
_AD = SUTUN_ADI
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "face_column", "coupon_rate_column", "yield_column", "periods_column",
                 "frequency", "price_column", "macaulay_column", "modified_column", "decimals", "factor_decimals"],
    "description": "Tablo, beş girdi sütunu (kimlik, nominal, kupon oranı, getiri, kalan dönem), yıllık kupon "
                   "sıklığı, üç yeni sütun adı (fiyat, Macaulay, düzeltilmiş süre) ve iki kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": _AD, "face_column": _AD, "coupon_rate_column": _AD, "yield_column": _AD,
        "periods_column": _AD, "price_column": _AD, "macaulay_column": _AD, "modified_column": _AD,
        "frequency": {"type": "integer", "enum": [1, 2, 4, 12]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "factor_decimals": {"type": "integer", "minimum": 1, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["annual", "monthly", "quarterly", "semiannual"]
SINIRLAR = ["coupon-rate-range", "decimals-range", "face-positive", "factor-decimals-range", "frequency-values",
            "integer-digits-max", "no-rows", "periods-range", "yield-lower-bound"]
UCLAR = ["d-mod-from-exact", "decimal-forms", "exact-names", "half-up-tie", "negative-yield", "not-a-tie",
         "price-rounds-to-zero", "zero-coupon", "zero-yield"]
KAPSAM = {
    "annual": "Yıllık kupon (`frequency` 1), sözleşme Örnek 1: sıfır kupon, başa baş, eksi getiri, sıfır getiri.",
    "semiannual": "Yarıyıllık kupon (`frequency` 2), sözleşme Örnek 2.",
    "quarterly": "Üç aylık kupon (`frequency` 4): başa baş, primli ve sıfır kuponlu tahvil.",
    "monthly": "Aylık kupon (`frequency` 12): primli ve sıfır kuponlu tahvil.",
    "frequency-values": "1, 2, 4, 12 geçerli; `3` ve metin `\"2\"` INVALID_INPUT.",
    "coupon-rate-range": "Kupon oranı `0`, `-0` ve `1` geçerli; `1.00000001` ve `-0.01` INVALID_INPUT.",
    "yield-lower-bound": "1 + y/f > 0: `frequency` 2 iken `-1.99`, 1 iken `-0.99999999` geçerli; `-2` (f 2) ve "
                         "`-1` (f 1) INVALID_INPUT.",
    "periods-range": "Kalan dönem `1` ve `1200` geçerli; `0` ve `1201` INVALID_INPUT.",
    "face-positive": "Nominal `0.00000001` geçerli; `-0` (sıfır) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız fiyat) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "factor-decimals-range": "`factor_decimals` 1 ve 8 geçerli; 0 ve 9 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı fiyat geçerli; yuvarlamayla ya da getiri −f'ye çok yakınken 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; tabloda zaten olan yeni sütun adı satırsız tabloda da "
               "INVALID_INPUT.",
    "zero-coupon": "Sıfır kuponlu tahvil: D_mac = n / f tam.",
    "negative-yield": "Eksi getiri (v > 1) sınırın üstünde olağan hesaplanır.",
    "zero-yield": "Sıfır getiri: v = 1, fiyat akışların toplamı, D_mod = D_mac.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: fiyat 25.25 → 25.3, 100.05 → 100.1, 0.005 → 0.01; süre 0.25 → 0.3, "
                   "1.25 → 1.3, 1.75 → 1.8.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (fiyat 25.24999999 ve 25.25000001; düzeltilmiş "
                 "süre 1/4.00000001 ve 1/3.99999999) en yakına.",
    "d-mod-from-exact": "D_mod kesin D_mac'tan: yuvarlanmış D_mac'tan hesaplansa 1.7 ve 1.7 çıkacak satırlar 1.8 ve "
                        "1.6 yazılır.",
    "price-rounds-to-zero": "Çok küçük artı fiyat `0.00` yazılır (`-0` değil); 0.00499999 → `0.00`.",
    "decimal-forms": "`0100`, `0.10`, `0.1000`, `100.0`, `-0`, `-0.0` ve baştaki sıfırlarla 32 basamaklı nominal "
                     "sayısal değeriyle hesaplanır; hücreler aynen kalır.",
    "exact-names": "Sütun adları harf duyarlı birebir (`Getiri` ile `getiri`, `Dmac` ile `dmac` ayrı); `\" \"` ve "
                   "`\"  \"` geçerli ad; `\" \"`, `a`, `\" a\"` farklı kimlikler; adı geçmeyen sütun denetlenmez.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "yield-at-bound-f1"
OGRETI = ("Fiyat, kalan kupon ve anapara akışlarının dönemlik getiriyle iskonto edilmiş toplamıdır; Macaulay süresi "
          "akış zamanlarının (yıl), bugünkü değerlerle ağırlıklı ortalamasıdır; düzeltilmiş süre Macaulay süresinin "
          "(1 + y/f)'ye bölümüdür ve kesin Macaulay süresinden hesaplanır. Bütün hesap kesin kesirle yapılır ve "
          "her değer yalnız sonda bir kez `half_up` ile yuvarlanır. Tek bir kural dışı hücre bütün girdiyi geçersiz "
          "kılar.")
KAYNAK = ("Fiyatın bugünkü değer toplamı olarak tanımı, Macaulay süresinin genel tanımı ve düzeltilmiş sürenin "
          "Macaulay süresi / (1 + dönemlik getiri) tanımı: genel tahvil matematiği; aynı tanımlar ABD hükümeti "
          "belgesi Federal Reserve Commercial Bank Examination Manual, faiz oranı riski bölümünde (kamu malı); "
          "tanımlar kendi sözlerimizle. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (kesir, "
          "annüite ve geometrik toplam kapalı biçimi); yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin iki elle hesaplanmış örneği aynen vektördür. "
          "Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda i = y/f, v = 1/(1 + i), C = c × F / f; P = Σ CF_k v^k; D_mac = Σ (k/f) CF_k v^k / P;
D_mod = D_mac / (1 + i). Kupon varken kapalı biçim: P = C × a + F × v^n, a = (1 − v^n)/i; zaman ağırlıklı toplam
dönem cinsinden Σ k v^k = v (1 − (n + 1) v^n + n v^(n+1)) / (1 − v)^2. Kesin değerler sonda bir kez `half_up` ile
yuvarlanır. Yeni sütunlar en sona: fiyat, Macaulay, düzeltilmiş. Değerler ayrıca `fractions.Fraction` ile kesin
denetlendi (beceri kodu değil).

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `frequency`, `decimals`, `factor_decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json
  JCS ile yazıldığından `2.0` `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör
  yazılmadı; yalnız burada not edildi.
- `N` = 32 dokuz.

## contract-example-1
Sözleşme Örnek 1 aynen (f 1, decimals 4, factor_decimals 6); sözleşmedeki adımlar kesirle yeniden yapıldı.
Z3: P = 100/1.331 = 100000/1331 = 75.131480… → `75.1315`; D_mac = 3 → `3.000000`; D_mod = 3/1.1 = 2.7272727… →
`2.727273`.
K2: P = 10/1.1 + 110/1.21 = (11 + 110)/1.21 = 100 → `100.0000`; D_mac = (11 + 220)/121 = 21/11 = 1.9090909… →
`1.909091`; D_mod = 210/121 = 1.7355371… → `1.735537`.
N2: P = (6 × 0.99 + 106)/0.9801 = 111.94/0.9801 = 1119400/9801 = 114.2128354… → `114.2128`; D_mac = (5.94 + 212)
/ 111.94 = 217.94/111.94 = 1.9469358… → `1.946936`; D_mod = 1.9469358…/0.99 = 1.9666018… → `1.966602`.
S4: v = 1; P = 132 → `132.0000`; D_mac = 480/132 = 40/11 → `3.636364`; D_mod aynı.

## contract-example-2
Sözleşme Örnek 2 aynen (f 2, decimals 2, factor_decimals 4). i = 0.04, akışlar 30, 30, 30, 1030.
P = 963.7010477… → `963.70`; D_mac = 1843.061233…/963.7010477…/… = 1.9124823… → `1.9125`; D_mod = 1.9124823…/1.04
= 1.8389253… → `1.8389`. (Kesin P = 220194125/228488.)

## quarterly
f 4, decimals 8, factor_decimals 1.
Q1 F 100, c 0.08, y 0.08, n 4: kupon oranı = getiri → P = 100 tam → `100.00000000`. Başa baş tahvilde dönem cinsinden
süre (1 + i)/i × (1 − v^n): 1.02^4 = 1.08243216; 51 × 0.08243216/1.08243216 = 3.8838833 dönem → /4 = 0.9709708 yıl
→ `1.0`; D_mod = 0.9709708/1.02 = 0.9519322 → `1.0`.
Q2 F 100, c 0.1, y 0.06, n 8: i = 0.015, C = 2.5, 1.015^8 = 1.12649259; v^8 = 0.8877111; a = (1 − v^8)/0.015 =
7.4859251; P = 2.5 × 7.4859251 + 88.7711172 = 107.48592508 (kesin 107.48592507…) → `107.48592508`;
D_mac = 1.8442486 → `1.8`; D_mod = 1.8442486/1.015 = 1.8169937 → `1.8`.
Q3 F 250, c 0, y 0.04, n 6 (sıfır kupon): 1.01^6 = 1.06152015; P = 250/1.01^6 = 235.51130881… →
`235.51130881`; D_mac = 6/4 = 1.5 → `1.5`; D_mod = 1.5/1.01 = 1.4851485 → `1.5`.

## monthly
f 12, decimals 0, factor_decimals 8.
M1 F 1000, c 0.12, y 0.06, n 12: i = 0.005, C = 10, 1.005^12 = 1.06167781; v^12 = 0.9419053; a = 11.6189321;
P = 10 × 11.6189321 + 941.9052712 = 1058.0946603 → `1058`; D_mac = 0.949126594… → `0.94912659`; D_mod =
0.949126594…/1.005 = 0.944404571… → `0.94440457`.
M2 F 1000, c 0, y 0.12, n 24 (sıfır kupon): 1.01^24 = 1.26973465; P = 787.566127… → `788`; D_mac = 24/12 = 2 →
`2.00000000`; D_mod = 2/1.01 = 1.980198019… → `1.98019802`.

## coupon-rate-range
f 1, decimals 4, factor_decimals 6, F 100, y 0.1, n 2.
c `0` ve `-0`: P = 100/1.21 = 10000/121 = 82.644628… → `82.6446`; D_mac = 2 → `2.000000`; D_mod = 2/1.1 = 1.8181818…
→ `1.818182`.
c `1`: C = 100, akışlar 100, 200. P = (110 + 200)/1.21 = 31000/121 = 256.198347… → `256.1983`; D_mac = (110 + 400)
/ 310 = 51/31 = 1.6451612… → `1.645161`; D_mod = 510/341 = 1.4956011… → `1.495601`.
c `1.00000001` ve `-0.01` → INVALID_INPUT.

## yield-lower-bound
f 2, y −1.99: 1 + i = 1 − 0.995 = 0.005, v = 200. decimals 2, factor_decimals 6.
L1 F 100, c 0, n 1: P = 100 × 200 = 20000 → `20000.00`; D_mac = 1/2 → `0.500000`; D_mod = 0.5/0.005 = 100 →
`100.000000`.
L2 F 100, c 0.1, n 2: C = 5; P = 5 × 200 + 105 × 40000 = 4201000 → `4201000.00`; D_mac = (0.5 × 1000 + 1 × 4200000)
/ 4201000 = 8401/8402 = 0.99988098… → `0.999881`; D_mod = 200 × 8401/8402 = 199.9761961… → `199.976196`.
f 2, y −2 (1 + i = 0) ve f 1, y −1 → INVALID_INPUT.
f 1, y −0.99999999: bkz. integer-digits-max.

## integer-digits-max
f 1, y −0.99999999: 1 + y = 0.00000001, v = 10^8. F 99999999, c 0, n 3: P = 99999999 × 10^24 (8 + 24 = 32 tam
basamak) → `99999999` ve 24 sıfır, `.00`; D_mac = 3 → `3.000000`; D_mod = 3 × 10^8 → `300000000.000000`.
Aynı getiriyle F 1, n 4: P = 10^32 (33 basamak) → INVALID_INPUT.
f 1, c 0, y 0, n 1, decimals 0, factor_decimals 1: P = F. F = N → `N`; F = N.4 → `N` (0.4 < 0.5); D_mac = D_mod = 1
→ `1.0`. F = N.5 → half_up → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## periods-range
f 12, y 0 (v = 1), F 100, c 0.12 (C = 1), decimals 2, factor_decimals 4.
n 1: P = 1 + 100 = 101 → `101.00`; D_mac = 1/12 = 0.083333… → `0.0833`; D_mod aynı.
n 1200: P = 1200 + 100 = 1300 → `1300.00`; zaman ağırlıklı toplam (1/12)(1 + 2 + … + 1200) + 100 × 100 =
(1/12)(720600) + 10000 = 60050 + 10000 = 70050; D_mac = 70050/1300 = 53.884615… → `53.8846`; D_mod aynı.
n 0 ve 1201 → INVALID_INPUT.

## face-positive
f 1, decimals 2, factor_decimals 2.
F1 F 0.00000001, c 0.05, y 0.05, n 1: P = F × 1.05/1.05 = 0.00000001 → `0.00`; D_mac = 1 → `1.00`; D_mod = 1/1.05 =
0.952380… → `0.95`.
F2 F 200, aynı: P = 200 → `200.00`; `1.00`, `0.95`.
F3 F 0.005, c 0, y 0, n 1: P = 0.005 tam yarı → `0.01`; `1.00`, `1.00`.
F4 F 0.00499999, c 0, y 0, n 1: P = 0.00499999 → `0.00`; `1.00`, `1.00`.
F `-0` (sıfır) → INVALID_INPUT.

## no-rows
columns [id, F, c, y, n], rows []; f 4, decimals 2, factor_decimals 4 → columns [id, F, c, y, n, P, Dmac, Dmod],
rows []. Satırsızken `macaulay_column` tabloda zaten varsa → INVALID_INPUT.

## half-up-tie
f 1, decimals 1, factor_decimals 1.
T1 F 100, c 0.01, y 3, n 1: P = 101/4 = 25.25 → `25.3`; D_mac = 1 → `1.0`; D_mod = 1/4 = 0.25 → `0.3`.
T2 F 100, c 0, y −0.2, n 1: P = 100/0.8 = 125 → `125.0`; `1.0`; D_mod = 1/0.8 = 1.25 → `1.3`.
T3 F 100.05, c 0, y 0, n 1: P = 100.05 tam yarı → `100.1` (ikili kayan noktada 100.0499… olur ve `100.0` verirdi).
`1.0`, `1.0`.
T4 F 100, c 0.5, y 0, n 2: akışlar 50, 150; P = 200 → `200.0`; D_mac = (50 + 300)/200 = 1.75 → `1.8`; D_mod aynı.

## not-a-tie
f 1, decimals 1, factor_decimals 1.
U1 F 25.24999999, c 0, y 0, n 1: P = 25.24999999 → `25.2`. U2 F 25.25000001 → `25.3`. İkisinde `1.0`, `1.0`.
U3 F 100, c 0, y 3.00000001, n 1: P = 100/4.00000001 = 24.99999993… → `25.0`; D_mac `1.0`; D_mod = 1/4.00000001 =
0.249999999… → `0.2`.
U4 y 2.99999999: P = 100/3.99999999 = 25.00000006… → `25.0`; D_mod = 0.250000000… (yarının 6 × 10^-10 üstü) → `0.3`.

## d-mod-from-exact
f 1, decimals 2, factor_decimals 1, n 2.
E1 F 100, c 0.06, y 0.1: P = (6.6 + 106)/1.21 = 11260/121 = 93.057851… → `93.06`; D_mac = (6.6 + 212)/112.6 =
1093/563 = 1.9413854… → `1.9`; D_mod = 10930/6193 = 1.7648958… → `1.8` (yuvarlanmış 1.9/1.1 = 1.727… → 1.7
olurdu).
E2 F 100, c 0.02, y 0.2: P = (2.4 + 102)/1.44 = 72.5 → `72.50`; D_mac = (2.4 + 204)/104.4 = 172/87 = 1.9770114… →
`2.0`; D_mod = 430/261 = 1.6475095… → `1.6` (yuvarlanmış 2.0/1.2 = 1.666… → 1.7 olurdu).

## decimal-forms
f 1, decimals 4, factor_decimals 6. Hücreler aynen kalır.
D1 F `0100`, c `0.10`, y `0.1000`, n 2: K2 ile aynı → `100.0000`, `1.909091`, `1.735537`.
D2 F `100.0`, c `-0`, y `-0.0`, n 3: c = 0, y = 0 → P = 100 → `100.0000`; D_mac = 3 → `3.000000`; D_mod aynı.
D3 F 29 sıfır ve `100` (32 basamak), c `0.1`, y `0.1`, n 2: değeri 100 → D1 ile aynı.

## exact-names
Sütunlar [" ", Getiri, getiri, nominal, kupon, donem]; kimlik " ", getiri sütunu `getiri` (küçük harf); `Getiri`
adı geçmeyen sütundur, içindeki `abc`, `6%`, boş denetlenmez. Yeni sütunlar "  " (iki boşluk), `Dmac`, `dmac`.
Kimlikler " ", `a`, " a" birbirinden farklı. f 1, decimals 4, factor_decimals 6; her satır F 100, c 0.1, y 0.1,
n 1: P = 110/1.1 = 100 → `100.0000`; D_mac = 1 → `1.000000`; D_mod = 1/1.1 = 0.9090909… → `0.909091`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
S = ["id", "F", "c", "y", "n"]
YENI = ["P", "Dmac", "Dmod"]


def B(tablo, frekans, ondalik, fondalik, **ad):
    girdi = {"table": tablo, "id_column": "id", "face_column": "F", "coupon_rate_column": "c", "yield_column": "y",
             "periods_column": "n", "frequency": frekans, "price_column": "P", "macaulay_column": "Dmac",
             "modified_column": "Dmod", "decimals": ondalik, "factor_decimals": fondalik}
    girdi.update(ad)
    return girdi


def GEC(satir_degis=None, **alan):
    """Geçerli küçük temel girdi (f 1, decimals 2, factor_decimals 4); tek bir noktası bozulur."""
    satir = ["A", "100", "0.05", "0.05", "2"]
    for i, deger in (satir_degis or {}).items():
        satir[i] = deger
    temel = B(T(S, [satir, ["B", "100", "0.05", "0.05", "1"]]), 1, 2, 4)
    temel.update(alan)
    return temel


ORNEK1_SUT = ["kod", "nominal", "kupon", "getiri", "donem", "not"]
ORNEK1 = [["Z3", "100", "0", "0.1", "3", "sifir kupon"], ["K2", "100", "0.1", "0.1", "2", ""],
          ["N2", "100", "0.06", "-0.01", "2", "eksi getiri"], ["S4", "100", "0.08", "0", "4", ""]]
ORNEK2 = [["B-A", "1000", "0.06", "0.08", "4"]]
CEYREK = [["Q1", "100", "0.08", "0.08", "4"], ["Q2", "100", "0.1", "0.06", "8"], ["Q3", "250", "0", "0.04", "6"]]
AYLIK = [["M1", "1000", "0.12", "0.06", "12"], ["M2", "1000", "0", "0.12", "24"]]
KUPON = [["C0", "100", "0", "0.1", "2"], ["CN", "100", "-0", "0.1", "2"], ["C1", "100", "1", "0.1", "2"]]
ALT = [["L1", "100", "0", "-1.99", "1"], ["L2", "100", "0.1", "-1.99", "2"]]
DONEM = [["P1", "100", "0.12", "0", "1"], ["P1200", "100", "0.12", "0", "1200"]]
NOMINAL = [["F1", "0.00000001", "0.05", "0.05", "1"], ["F2", "200", "0.05", "0.05", "1"],
           ["F3", "0.005", "0", "0", "1"], ["F4", "0.00499999", "0", "0", "1"]]
YARI = [["T1", "100", "0.01", "3", "1"], ["T2", "100", "0", "-0.2", "1"], ["T3", "100.05", "0", "0", "1"],
        ["T4", "100", "0.5", "0", "2"]]
YARIDEGIL = [["U1", "25.24999999", "0", "0", "1"], ["U2", "25.25000001", "0", "0", "1"],
             ["U3", "100", "0", "3.00000001", "1"], ["U4", "100", "0", "2.99999999", "1"]]
KESIN = [["E1", "100", "0.06", "0.1", "2"], ["E2", "100", "0.02", "0.2", "2"]]
BICIM = [["D1", "0100", "0.10", "0.1000", "2"], ["D2", "100.0", "-0", "-0.0", "3"],
         ["D3", "0" * 29 + "100", "0.1", "0.1", "2"]]
ADLAR_SUT = [" ", "Getiri", "getiri", "nominal", "kupon", "donem"]
ADLAR = [[" ", "abc", "0.1", "100", "0.1", "1"], ["a", "6%", "0.1", "100", "0.1", "1"],
         [" a", "", "0.1", "100", "0.1", "1"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["annual", "frequency-values", "negative-yield", "zero-coupon", "zero-yield"],
     "input": B(T(ORNEK1_SUT, ORNEK1), 1, 4, 6, id_column="kod", face_column="nominal", coupon_rate_column="kupon",
                yield_column="getiri", periods_column="donem", price_column="fiyat", macaulay_column="macaulay",
                modified_column="duzeltilmis"),
     "expected": SONUC(ORNEK1_SUT + ["fiyat", "macaulay", "duzeltilmis"],
                       EK(ORNEK1, [["75.1315", "3.000000", "2.727273"], ["100.0000", "1.909091", "1.735537"],
                                   ["114.2128", "1.946936", "1.966602"], ["132.0000", "3.636364", "3.636364"]]))},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["frequency-values", "semiannual"],
     "input": B(T(["id", "nom", "c", "y", "n"], ORNEK2), 2, 2, 4, face_column="nom", price_column="p",
                macaulay_column="dmac", modified_column="dmod"),
     "expected": SONUC(["id", "nom", "c", "y", "n", "p", "dmac", "dmod"],
                       EK(ORNEK2, [["963.70", "1.9125", "1.8389"]]))},
    {"id": "quarterly", "case": "typical", "oracle": "quarterly",
     "covers": ["decimals-range", "factor-decimals-range", "frequency-values", "quarterly", "zero-coupon"],
     "input": B(T(S, CEYREK), 4, 8, 1),
     "expected": SONUC(S + YENI, EK(CEYREK, [["100.00000000", "1.0", "1.0"], ["107.48592508", "1.8", "1.8"],
                                             ["235.51130881", "1.5", "1.5"]]))},
    {"id": "monthly", "case": "typical", "oracle": "monthly",
     "covers": ["decimals-range", "factor-decimals-range", "frequency-values", "monthly", "zero-coupon"],
     "input": B(T(S, AYLIK), 12, 0, 8),
     "expected": SONUC(S + YENI, EK(AYLIK, [["1058", "0.94912659", "0.94440457"],
                                            ["788", "2.00000000", "1.98019802"]]))},
    # sınırlar
    {"id": "coupon-rate-bounds", "case": "boundary", "covers": ["coupon-rate-range", "zero-coupon"],
     "oracle": "coupon-rate-range", "input": B(T(S, KUPON), 1, 4, 6),
     "expected": SONUC(S + YENI, EK(KUPON, [["82.6446", "2.000000", "1.818182"], ["82.6446", "2.000000", "1.818182"],
                                            ["256.1983", "1.645161", "1.495601"]]))},
    {"id": "coupon-rate-over", "case": "invalid", "covers": ["coupon-rate-range"], "oracle": "sozlesme",
     "input": GEC({2: "1.00000001"})},
    {"id": "coupon-rate-negative", "case": "invalid", "covers": ["coupon-rate-range"], "oracle": "sozlesme",
     "input": GEC({2: "-0.01"})},
    {"id": "yield-lower-inside", "case": "boundary", "covers": ["negative-yield", "yield-lower-bound"],
     "oracle": "yield-lower-bound", "input": B(T(S, ALT), 2, 2, 6),
     "expected": SONUC(S + YENI, EK(ALT, [["20000.00", "0.500000", "100.000000"],
                                          ["4201000.00", "0.999881", "199.976196"]]))},
    {"id": "yield-at-bound-f2", "case": "invalid", "covers": ["yield-lower-bound"], "oracle": "sozlesme",
     "input": GEC({3: "-2"}, frequency=2)},
    {"id": "yield-at-bound-f1", "case": "invalid", "covers": ["yield-lower-bound"], "oracle": "sozlesme",
     "input": GEC({3: "-1"})},
    {"id": "yield-near-bound-32-digits", "case": "boundary", "oracle": "integer-digits-max",
     "covers": ["integer-digits-max", "negative-yield", "yield-lower-bound", "zero-coupon"],
     "input": B(T(S, [["X", "99999999", "0", "-0.99999999", "3"]]), 1, 2, 6),
     "expected": SONUC(S + YENI, [["X", "99999999", "0", "-0.99999999", "3", "99999999" + "0" * 24 + ".00",
                                   "3.000000", "300000000.000000"]])},
    {"id": "price-33-digits-near-yield-bound", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(S, [["X", "1", "0", "-0.99999999", "4"]]), 1, 2, 6)},
    {"id": "face-32-digits", "case": "boundary", "covers": ["decimals-range", "integer-digits-max", "zero-yield"],
     "oracle": "integer-digits-max",
     "input": B(T(S, [["G1", N, "0", "0", "1"], ["G2", N + ".4", "0", "0", "1"]]), 1, 0, 1),
     "expected": SONUC(S + YENI, [["G1", N, "0", "0", "1", N, "1.0", "1.0"],
                                  ["G2", N + ".4", "0", "0", "1", N, "1.0", "1.0"]])},
    {"id": "price-33-digits-by-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(S, [["G3", N + ".5", "0", "0", "1"]]), 1, 0, 1)},
    {"id": "periods-bounds", "case": "boundary", "covers": ["periods-range", "zero-yield"], "oracle": "periods-range",
     "input": B(T(S, DONEM), 12, 2, 4),
     "expected": SONUC(S + YENI, EK(DONEM, [["101.00", "0.0833", "0.0833"], ["1300.00", "53.8846", "53.8846"]]))},
    {"id": "periods-zero", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": GEC({4: "0"})},
    {"id": "periods-over", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": GEC({4: "1201"})},
    {"id": "face-minimum", "case": "boundary", "covers": ["face-positive", "half-up-tie", "price-rounds-to-zero"],
     "oracle": "face-positive", "input": B(T(S, NOMINAL), 1, 2, 2),
     "expected": SONUC(S + YENI, EK(NOMINAL, [["0.00", "1.00", "0.95"], ["200.00", "1.00", "0.95"],
                                              ["0.01", "1.00", "1.00"], ["0.00", "1.00", "1.00"]]))},
    {"id": "face-zero", "case": "invalid", "covers": ["face-positive"], "oracle": "sozlesme",
     "input": GEC({1: "-0"})},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GEC(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": GEC(decimals=-1)},
    {"id": "factor-decimals-zero", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": GEC(factor_decimals=0)},
    {"id": "factor-decimals-nine", "case": "invalid", "covers": ["factor-decimals-range"], "oracle": "sozlesme",
     "input": GEC(factor_decimals=9)},
    {"id": "frequency-three", "case": "invalid", "covers": ["frequency-values"], "oracle": "sozlesme",
     "input": GEC(frequency=3)},
    {"id": "frequency-string", "case": "invalid", "covers": ["frequency-values"], "oracle": "sozlesme",
     "input": GEC(frequency="2")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(S, []), 4, 2, 4), "expected": SONUC(S + YENI, [])},
    {"id": "no-rows-macaulay-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(S + ["Dmac"], []), 4, 2, 4)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-yield", "zero-yield"],
     "oracle": "half-up-tie", "input": B(T(S, YARI), 1, 1, 1),
     "expected": SONUC(S + YENI, EK(YARI, [["25.3", "1.0", "0.3"], ["125.0", "1.0", "1.3"], ["100.1", "1.0", "1.0"],
                                           ["200.0", "1.8", "1.8"]]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(S, YARIDEGIL), 1, 1, 1),
     "expected": SONUC(S + YENI, EK(YARIDEGIL, [["25.2", "1.0", "1.0"], ["25.3", "1.0", "1.0"],
                                                ["25.0", "1.0", "0.2"], ["25.0", "1.0", "0.3"]]))},
    {"id": "d-mod-from-exact", "case": "edge", "covers": ["d-mod-from-exact"], "oracle": "d-mod-from-exact",
     "input": B(T(S, KESIN), 1, 2, 1),
     "expected": SONUC(S + YENI, EK(KESIN, [["93.06", "1.9", "1.8"], ["72.50", "2.0", "1.6"]]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "zero-yield"], "oracle": "decimal-forms",
     "input": B(T(S, BICIM), 1, 4, 6),
     "expected": SONUC(S + YENI, EK(BICIM, [["100.0000", "1.909091", "1.735537"], ["100.0000", "3.000000", "3.000000"],
                                            ["100.0000", "1.909091", "1.735537"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADLAR_SUT, ADLAR), 1, 4, 6, id_column=" ", face_column="nominal", coupon_rate_column="kupon",
                yield_column="getiri", periods_column="donem", price_column="  ", macaulay_column="Dmac",
                modified_column="dmac"),
     "expected": SONUC(ADLAR_SUT + ["  ", "Dmac", "dmac"],
                       EK(ADLAR, [["100.0000", "1.000000", "0.909091"]] * 3))},
    # önkoşullar ve şema
    {"id": "duplicate-id", "case": "invalid", "oracle": "sozlesme", "input": GEC({0: "B"})},
    {"id": "empty-id", "case": "invalid", "oracle": "sozlesme", "input": GEC({0: ""})},
    {"id": "periods-not-integer", "case": "invalid", "covers": ["periods-range"], "oracle": "sozlesme",
     "input": GEC({4: "4.0"})},
    {"id": "yield-not-decimal", "case": "invalid", "oracle": "sozlesme", "input": GEC({3: ""})},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme", "input": GEC(yield_column="c")},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme", "input": GEC(modified_column="P")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**GEC(), "convexity_column": "K"}},
]
