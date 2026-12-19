from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "payroll-net-to-gross"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Gross up a target monthly net pay to the gross pay per row by an exact bisection over payroll-gross-to-net "
            "0.1.0 rules, and append the gross and every payroll line as new columns. Use it for net-pay agreements.")
GOVDE = (
    "Her satırda (bir çalışanın bir ayı) `net_column` sütunundaki hedef net H'den brüt ücreti bulur: "
    "`payroll-gross-to-net` 0.1.0 bordro hesabını 10^−`decimals` adımlı brütler üzerinde ikiye bölme aramasıyla "
    "tersine çözer; brütü ve o brütle hesaplanan kesintileri, vergi matrahını, kümülatif matrahı, gelir vergisini, "
    "damga vergisini ve hesaplanan neti yeni sütunlar olarak en sona ekler. Diğer sütunlar ve satır sırası "
    "değişmez.\n\n"
    "Girdi: `table`, `id_column`, `net_column` (hedef net, girdi), `prior_base_column`, `deductions` (1–5 öğe; her "
    "öğe tam olarak `name`, `rate`, `ceiling`; `ceiling` `null` ise tavansız), `brackets` (1–10 öğe; her öğe tam "
    "olarak `upto`, `rate`; yalnız son öğenin `upto` değeri `null`; `upto` değerleri sayısal değerce kesin artan, "
    "ilki > 0), `stamp_rate`, `gross_column`, `base_column`, `cum_base_column`, `income_tax_column`, "
    "`stamp_column`, `computed_net_column`, `decimals` (0–8 JSON tam sayısı); bütün alanlar zorunlu, başka alan "
    "yok. Oranlar kesir (0 ≤ oran ≤ 1), tavanlar ≥ 0, ondalık metinler JSON dizgisi.\n\n"
    "- Arama paydası D = 1 − Σ kesinti oranı − en büyük dilim oranı − `stamp_rate` (kesin). D ≤ 0 ise girdi "
    "geçersizdir; satır olmasa da.\n"
    "- a = 10^−`decimals`, n = kesinti sayısı. B = k × a için: Kᵢ = y(rateᵢ × min(B, ceilingᵢ)); M = B − ΣKᵢ; "
    "KM = P + M; GV = y(V(KM) − V(P)); DV = y(B × `stamp_rate`); N = B − ΣKᵢ − GV − DV. y: `decimals` basamağa "
    "`half_up`; V: dilimli artan oranlı vergi fonksiyonu.\n"
    "- k kabul ⇔ M ≥ 0 ve N ≥ H. M < 0 olan aday yalnız reddedilir, satırı geçersiz yapmaz.\n"
    "- k = 0 kabulse sonuç 0; değilse lo = 0, hi = ⌈(H + (n + 2) × a) / (D × a)⌉, hi − lo > 1 oldukça "
    "m = ⌊(lo + hi) / 2⌋, m kabulse hi = m, değilse lo = m; sonuç hi × a. Bağlayıcı sonuç bu ikiye bölmenin "
    "sonucudur; yuvarlama kaynaklı yerel düşüşte daha küçük kabul edilen brüt aranmaz.\n"
    "- Değerler tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok, `-0` yok). Hesaplanan net "
    "hedefe eşit ya da büyüktür.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`. H ≥ 0 (10^−`decimals` katı olması "
    "gerekmez); P ≥ 0 ve 10^−`decimals` katı; kimlik hücresi boş değil. Girdi sütunları tabloda ve birbirinden "
    "farklı; yeni sütunlar tabloda yok ve birbirinden farklı. Yazılacak bir değerin tam kısmı 32 basamağı aşarsa "
    "bütün girdi geçersizdir; aramadaki ara adaylar bu sınıra bağlı değildir. Kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar. Satırsız tablo: yeni sütun adları eklenir, `rows` boş.\n\n"
    "Kapsam dışı: `payroll-gross-to-net` kapsam dışı konuları, birden çok aylık plan ve yıllık net hedefi. Beceri "
    "hukuki, vergi ya da SGK görüşü vermez; yalnız verilen değerlerle aritmetik yapar.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
_ONDALIK_YA_DA_NULL = {"type": ["string", "null"], "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "net_column", "prior_base_column", "deductions", "brackets", "stamp_rate",
                 "gross_column", "base_column", "cum_base_column", "income_tax_column", "stamp_column",
                 "computed_net_column", "decimals"],
    "description": "Tablo; kimlik, hedef net ve önceki kümülatif matrah sütunları; kesintiler, gelir vergisi "
                   "dilimleri ve damga oranı; brüt ve bordro kalemleri için yeni sütun adları; kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "net_column": SUTUN_ADI, "prior_base_column": SUTUN_ADI,
        "deductions": {"type": "array", "minItems": 1, "maxItems": 5, "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "rate", "ceiling"],
            "properties": {"name": SUTUN_ADI, "rate": _ONDALIK, "ceiling": _ONDALIK_YA_DA_NULL}}},
        "brackets": {"type": "array", "minItems": 1, "maxItems": 10, "items": {
            "type": "object", "additionalProperties": False, "required": ["upto", "rate"],
            "properties": {"upto": _ONDALIK_YA_DA_NULL, "rate": _ONDALIK}}},
        "stamp_rate": _ONDALIK,
        "gross_column": SUTUN_ADI, "base_column": SUTUN_ADI, "cum_base_column": SUTUN_ADI,
        "income_tax_column": SUTUN_ADI, "stamp_column": SUTUN_ADI, "computed_net_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["flat-uncapped", "graduated-capped"]
SINIRLAR = ["brackets-count", "ceiling-edge", "decimals-range", "deductions-count", "denominator-positive",
            "fraction-digits-max", "integer-digits-max", "no-rows", "prior-base-rule", "rate-range", "target-zero",
            "upto-order"]
UCLAR = ["equal-decimal-forms", "exact-names", "local-dip-binding", "max-bracket-rate", "rejected-negative-base",
         "search-candidate-overflow", "target-not-multiple"]
KAPSAM = {
    "graduated-capped": "Sözleşme Örnek 1: iki tavanlı kesinti, üç dilim, önceki matrahla dilim geçişi, hedeften "
                        "büyük net ve H = 0.",
    "flat-uncapped": "Tek dilimli (düz oranlı) tarife, iki tavansız kesinti, damga; `decimals` 2.",
    "target-zero": "H `0` ve `-0` k = 0 verir (brüt sıfır, kümülatif matrah = P); hemen üstü H 0.00000001 en "
                   "küçük brüt adımını verir; H -0.00000001 INVALID_INPUT.",
    "denominator-positive": "D = 0.00000001 geçerli (`decimals` 0, brüt 50000001); D = 0 (satırlı ve satırsız) ve "
                            "tavanı `0` olan kesintinin oranının D'ye sayıldığı D = 0 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "ceiling-edge": "Brüt tam tavanda (1000) ve hemen üstünde (1001); `ceiling` `0` kesintiyi 0 yapar; `ceiling` "
                    "-0.01 INVALID_INPUT.",
    "prior-base-rule": "P `0.01`, `-0`, `1234.50` (`decimals` 2) geçerli, kümülatif matraha eklenir; `0.005` ve "
                       "`-0.01` INVALID_INPUT.",
    "deductions-count": "5 kesinti geçerli; 6 kesinti INVALID_INPUT.",
    "brackets-count": "10 dilim geçerli; 11 dilim INVALID_INPUT.",
    "upto-order": "İlk `upto` 0.00000001 geçerli ve ikinci dilimin alt sınırıdır; ilk `upto` `0` ve eşit değerli "
                  "`100`, `100.0` INVALID_INPUT.",
    "rate-range": "Dilim oranı `0` ve `-0` geçerli; kesinti oranı -0.00000001 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı H (0.00000001, 100.00000001) geçerli; 9 kesir basamaklı H "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı brüt ve kümülatif matrah geçerli; brütün ya da kümülatif matrahın 33 "
                          "basamağa çıkması INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları eklenir; D = 0 satırsızken de INVALID_INPUT.",
    "local-dip-binding": "Sözleşme Örnek 2: kabul edilen en küçük brüt 66, bağlayıcı ikiye bölme sonucu 69.",
    "target-not-multiple": "H'nin `decimals`'tan fazla kesir basamağı var (715.015, 100.00000001, 0.001); net "
                           "hedeften büyük çıkar.",
    "max-bracket-rate": "D en büyük dilim oranıyla (son dilimin değil) hesaplanır: 0.45 ve 0.1 dilimlerinde "
                        "D = 0.05; ilk dilim oranı 0.5 iken D = 0 INVALID_INPUT.",
    "rejected-negative-base": "Arama yolunda M < 0 olan aday (k = 9) yalnız reddedilir, satır geçerli kalır.",
    "search-candidate-overflow": "hi ve ilk ara aday 33 basamaklı, bulunan brüt 32 basamaklı: girdi geçerli.",
    "exact-names": "Yalnız boşluktan oluşan sütun adı ve kimlik, yinelenen kimlik, harf duyarlı ad (`Brut` ≠ "
                   "`brut`), denetlenmeyen sütun aynen taşınır.",
    "equal-decimal-forms": "`0.140`, `0120000`, `100000.0`, `021450.000`, `090000.00` gibi yazımlar sayısal "
                           "değeriyle işlenir; girdi hücreleri aynen kalır.",
}
ORNEK_GECERLI = "graduated-capped"
ORNEK_GECERSIZ = "denominator-zero"
OGRETI = ("Hedef netten brüt, brütten nete bordro hesabının 10^−decimals adımlı brütler üzerinde ikiye bölmeyle "
          "tersine çözülmesiyle bulunur. Arama paydası D = 1 − Σ kesinti oranı − en büyük dilim oranı − damga "
          "oranıdır; D ≤ 0 ise girdi geçersizdir. Kalemler ayrı ayrı yuvarlandığı için net brütle yerel olarak "
          "düşebilir; bağlayıcı sonuç ikiye bölmenin bulduğu brüttür ve hesaplanan net hedefe eşit ya da büyüktür.")
KAYNAK = ("Kural: `payroll-net-to-gross` 0.1.0 sözleşmesi (`payroll-gross-to-net` 0.1.0 hesabının ikiye bölmeyle "
          "tersi; IRS Publication 15-A gross-up kavramı, sayısal analizin bisection yöntemi). Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı: bulunan brütte bütün kalemler ve bir adım altındaki brütte net "
          "elle; yerel düşüşlü iki vektörde ikiye bölme yolu adım adım. Ayrıca yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile sözleşme formülü, ikiye bölme ve [0, hi] aralığında kabul geçişleri tarandı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: D ve hi bulunur; bulunan brüt B'de bütün kalemler (Kᵢ = y(rateᵢ × min(B, tavan)),
M = B − ΣK, KM = P + M, GV = y(V(KM) − V(P)), DV = y(B × damga), N = B − ΣK − GV − DV) hesaplanır ve N ≥ H
gösterilir; B − a'da N < H (ya da M < 0) gösterilir. y: `decimals` basamağa `half_up`. Yerel düşüş olmayan
satırlarda kabul [0, hi] aralığında tek bir yerde reddedilmekten kabule geçer, bu yüzden ikiye bölme tam bu
B'yi bulur (Fraction ile [0, hi] taraması ayrıca denetlendi). Yerel düşüşlü satırlarda (local-dip-binding,
rejected-negative-base) ikiye bölme yolu adım adım yazıldı.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir.
- Oran üst sınırı 1'in kendisi geçerli bir vektörle sınanamaz: herhangi bir kesinti, dilim ya da damga oranı 1
  ise D ≤ 0 olur ve girdi zaten geçersizdir. Bu yüzden üst sınır yalnız alt sınırla (−0.00000001) sınandı.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2`
  olur ve girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız not olarak kalır.

## graduated-capped
Sözleşme Örnek 1. D = 1 − 0.15 − 0.27 − 0.0075 = 0.5725; a = 0.01; n = 2; D × a = 0.005725.
V(x) = 0.15 × min(x, 100000) + 0.20 × max(0, min(x, 250000) − 100000) + 0.27 × max(0, x − 250000).
- N1 (H 21450, P 0): hi = ⌈21450.04 / 0.005725⌉ = 3746732. B = 30000.00: K₁ = 4200.00, K₂ = 300.00,
  M = 25500.00, GV = 3825.00, DV = 225.00, N = 21450.00 ≥ 21450. B = 29999.99: 4199.9986 → 4200.00,
  299.9999 → 300.00, M = 25499.99, GV 3824.9985 → 3825.00, DV 224.999925 → 225.00, N = 21449.99 < 21450.
- N2 (H 20675, P 90000): hi = 3611361. B = 30000.00: M = 25500.00, KM = 115500.00, V(115500) − V(90000) =
  18100 − 13500 = 4600.00, N = 30000 − 4500 − 4600 − 225 = 20675.00. B = 29999.99: M = 25499.99, KM =
  115499.99, GV = 4599.998 → 4600.00, N = 20674.99 < 20675.
- N3 (H 715.015): hi = 124901. B = 1000.02: 140.0028 → 140.00, 10.0002 → 10.00, M = 850.02, GV 127.503 →
  127.50, DV 7.50015 → 7.50, N = 715.02 ≥ 715.015. B = 1000.01: N = 715.01 < 715.015.
- N4 (H 0, P 5000): k = 0 kabul (bütün kalemler 0, N = 0 ≥ 0); brüt 0.00, KM = 5000.00.

## flat-uncapped
Kesintiler 0.09 ve 0.01 tavansız, tek dilim 0.2, damga 0.005, `decimals` 2, P 0.
D = 1 − 0.10 − 0.2 − 0.005 = 0.695; D × a = 0.00695; n = 2.
- F1 H 1000: hi = ⌈1000.04 / 0.00695⌉ = 143891. B = 1398.60: K₁ 125.874 → 125.87; K₂ 13.986 → 13.99;
  M = 1258.74; GV 251.748 → 251.75; DV 6.993 → 6.99; N = 1398.60 − 125.87 − 13.99 − 251.75 − 6.99 = 1000.00.
  B = 1398.59: 125.8731 → 125.87, 13.9859 → 13.99, M = 1258.73, GV 251.746 → 251.75, DV 6.99295 → 6.99,
  N = 999.99 < 1000.
- F2 H 2500.50: hi = 359790. B = 3497.21: K₁ 314.7489 → 314.75; K₂ 34.9721 → 34.97; M = 3147.49;
  GV 629.498 → 629.50; DV 17.48605 → 17.49; N = 3497.21 − 314.75 − 34.97 − 629.50 − 17.49 = 2500.50.
  B = 3497.20: 314.748 → 314.75, 34.972 → 34.97, M = 3147.48, GV 629.496 → 629.50, DV 17.486 → 17.49,
  N = 2500.49 < 2500.50.
- F3 H 123.45: hi = 17769. B = 172.66: K₁ 15.5394 → 15.54; K₂ 1.7266 → 1.73; M = 155.39; GV 31.078 → 31.08;
  DV 0.8633 → 0.86; N = 172.66 − 15.54 − 1.73 − 31.08 − 0.86 = 123.45. B = 172.65: 15.5385 → 15.54,
  1.7265 → 1.73 (tam yarı, yukarı), M = 155.38, GV 31.076 → 31.08, DV 0.86325 → 0.86, N = 123.44 < 123.45.
- F4 H 7.77: hi = ⌈7.81 / 0.00695⌉ = 1124. B = 10.86: K₁ 0.9774 → 0.98; K₂ 0.1086 → 0.11; M = 9.77;
  GV 1.954 → 1.95; DV 0.0543 → 0.05; N = 10.86 − 0.98 − 0.11 − 1.95 − 0.05 = 7.77. B = 10.85: 0.9765 → 0.98,
  0.1085 → 0.11, M = 9.76, GV 1.952 → 1.95, DV 0.05425 → 0.05, N = 7.76 < 7.77.

## target-zero
flat-uncapped isteği.
- H `0`, P 0: k = 0 kabul; bütün değerler 0.00.
- H `-0` (sıfır), P 250.00: k = 0 kabul; brüt 0.00, KM = 250.00, diğerleri 0.00.
- H 0.00000001, P 0: k = 0'da N = 0 < H. hi = ⌈(0.00000001 + 0.04) / 0.00695⌉ = ⌈5.7568…⌉ = 6.
  B = 0.01: K₁ 0.0009 → 0.00, K₂ 0.0001 → 0.00, M = 0.01, GV 0.002 → 0.00, DV 0.00005 → 0.00, N = 0.01 ≥ H.
  Sonuç 0.01 (k = 1).
- H -0.00000001 → INVALID_INPUT (H ≥ 0).

## denominator-positive
Kesinti 0.99999999 tavansız, tek dilim 0, damga 0, `decimals` 0. D = 0.00000001 > 0 (geçerli).
N(B) = B − y(0.99999999 × B) = B − y(B − B/10^8): N yuvarlama dışında B/10^8'dir ve brütle azalmaz.
- T1 H 1, P 0: hi = ⌈(1 + 3) / 0.00000001⌉ = 400000000. B = 50000001: 0.99999999 × 50000001 =
  50000000.49999999 → 50000000; M = 1; KM = 1; GV 0; DV 0; N = 1 ≥ 1. B = 50000000: 49999999.5 tam yarı →
  50000000; M = 0, N = 0 < 1. Sonuç 50000001.
- T2 H 0, P 7: k = 0; brüt 0, KM = 7.
- INVALID_INPUT: kesintiler 0.5 ve 0.3, tek dilim 0.2, damga 0 → D = 0 (satırlı ve satırsız). Kesinti 0.9
  tavan `0` (kesinti hep 0 olsa da oranı D'ye sayılır), tek dilim 0.1, damga 0 → D = 0.

## decimals-range
`decimals` 0: denominator-positive, local-dip-binding ve diğerleri. `decimals` 8: kesinti 0.5 tavansız, tek
dilim 0, damga 0. a = 0.00000001; D = 0.5. B = k × a için K = y(k/2 × a): k çiftse kesin k/2 × a, tekse tam yarı
yukarı (k + 1)/2 × a; N = ⌊k/2⌋ × a (azalmayan).
- H 0.00000003: hi = ⌈0.00000006 / 0.000000005⌉ = 12; k = 6: K 0.00000003, N 0.00000003 ≥ H; k = 5: K
  0.000000025 → 0.00000003, N 0.00000002 < H. Brüt 0.00000006.
- H 1: hi = 200000006; k = 200000000: brüt 2.00000000, K 1.00000000, N 1.00000000; k − 1: N 0.99999999.
- H 0.00000001: hi = 8; k = 2: brüt 0.00000002, K 0.00000001, N 0.00000001; k = 1: K 0.000000005 →
  0.00000001, N 0.
- `decimals` 9 ve -1 → INVALID_INPUT.

## ceiling-edge
Kesintiler 0.1 tavan 1000 ve 0.05 tavan `0`; tek dilim 0; damga 0; `decimals` 0. D = 1 − 0.15 − 0 − 0 = 0.85
(tavanı 0 olan kesintinin oranı da sayılır). K₂ = y(0.05 × min(B, 0)) = 0. B ≤ 1000: N = B − y(0.1 B);
B > 1000: N = B − 100 (azalmayan).
- H 900: hi = ⌈904 / 0.85⌉ = 1064. B = 1000 (tam tavanda): K₁ 100, K₂ 0, M 900, N 900. B = 999: y(99.9) = 100,
  N = 899 < 900.
- H 901: hi = ⌈905 / 0.85⌉ = 1065. B = 1001 (tavan üstü): K₁ = 0.1 × 1000 = 100, M 901, N 901. B = 1000: N 900.
- `ceiling` -0.01 → INVALID_INPUT.

## prior-base-rule
flat-uncapped isteği, H 100. Tek dilimde GV = y(0.2 × M), P'den bağımsız. hi = ⌈100.04 / 0.00695⌉ = 14395.
B = 139.86: K₁ 12.5874 → 12.59; K₂ 1.3986 → 1.40; M = 125.87; GV 25.174 → 25.17; DV 0.6993 → 0.70;
N = 139.86 − 12.59 − 1.40 − 25.17 − 0.70 = 100.00. B = 139.85: 12.5865 → 12.59, 1.3985 → 1.40, M = 125.86,
GV 25.172 → 25.17, DV 0.69925 → 0.70, N = 99.99 < 100.
KM = P + 125.87: P 0.01 → 125.88; P `-0` → 125.87; P 1234.50 → 1360.37.
P 0.005 (0.01'in katı değil) ve P -0.01 → INVALID_INPUT.

## brackets-ten
Kesinti 0.1 tavansız; damga 0; `decimals` 2. 10 dilim: (0, 0.00000001] 0; (0.00000001, 1000] 0.1;
(1000, 2000] 0.2; (2000, 3000] `-0`; (3000, 4000] 0.3; (4000, 5000] 0.05; (5000, 6000] 0.15; (6000, 7000] 0.25;
(7000, 8000] 0.35; 8000 üstü 0.4. En büyük oran 0.4; D = 1 − 0.1 − 0.4 = 0.5; D × a = 0.005; n = 1.
V(x), 2000 ≤ x ≤ 3000 için = 0.1 × (1000 − 0.00000001) + 0.2 × 1000 = 299.999999999.
- G1 H 2000, P 0: hi = ⌈2000.03 / 0.005⌉ = 400006. B = 2555.56: K 255.556 → 255.56; M = 2300.00; GV =
  y(299.999999999) = 300.00; N = 2555.56 − 255.56 − 300.00 = 2000.00. B = 2555.55: K 255.555 → 255.56 (tam
  yarı), M = 2299.99, GV 300.00, N = 1999.99 < 2000.
- G2 H 1000, P 2500: hi = 200006. B = 1349.20: K 134.92; M = 1214.28; KM = 3714.28; V(KM) − V(2500) =
  0 × 500 + 0.3 × 714.28 = 214.284 → 214.28; N = 1349.20 − 134.92 − 214.28 = 1000.00. B = 1349.19:
  K 134.919 → 134.92, M = 1214.27, GV 214.281 → 214.28, N = 999.99.
- G3 H 3000, P 5500: hi = 600006. B = 4953.70: K 495.37; M = 4458.33; KM = 9958.33; V(KM) − V(5500) =
  0.15 × 500 + 0.25 × 1000 + 0.35 × 1000 + 0.4 × 1958.33 = 75 + 250 + 350 + 783.332 = 1458.332 → 1458.33;
  N = 4953.70 − 495.37 − 1458.33 = 3000.00. B = 4953.69: K 495.369 → 495.37, M = 4458.32, GV 1458.328 →
  1458.33, N = 2999.99.
- 11 dilim, ilk `upto` `0`, `upto` `100` ardından `100.0`, kesinti oranı -0.00000001 → INVALID_INPUT.

## integer-digits-max
Kesinti 0.5 tavansız, tek dilim 0, damga 0, `decimals` 0: N = ⌊B/2⌋ (azalmayan), D = 0.5.
- I1 H = 49999999999999999999999999999999 (32 basamak), P 0: B = 99999999999999999999999999999998
  (32 basamak): K = M = KM = N = 49999999999999999999999999999999, GV 0, DV 0. B − 1: N = H − 1 < H.
  hi = 2H + 6 (33 basamak) bir ara adaydır ve yazılmaz.
- I2 H 0, P = 99999999999999999999999999999999 (32 dokuz): k = 0; KM = P (32 basamak), diğerleri 0.
- INVALID_INPUT: H = 49999999999999999999999999999999.5 → ⌊B/2⌋ ≥ H için B = 10^32 (33 basamak brüt).
  Kesinti 0 tavansız, tek dilim 0, damga 0, P = 32 dokuz, H 1 → B = 1, KM = 10^32 (33 basamak).

## no-rows
Sözleşme Örnek 3: Örnek 2 isteği, `rows` boş → yalnız 8 yeni sütun adı eklenir.

## local-dip-binding
Sözleşme Örnek 2: kesintiler 0.14 ve 0.01 tavansız, dilimler (0, 100] 0.15 ve 100 üstü 0.2, damga 0.0075,
`decimals` 0, H 48, P 0. D = 0.6425; hi = ⌈52 / 0.6425⌉ = ⌈80.93…⌉ = 81.
B: K₁, K₂, M, GV, DV, N
40: 5.6→6, 0.4→0, 34, 5.1→5, 0.3→0, 29 | 60: 8.4→8, 0.6→1, 51, 7.65→8, 0.45→0, 43 |
65: 9.1→9, 0.65→1, 55, 8.25→8, 0.4875→0, 47 | 66: 9.24→9, 0.66→1, 56, 8.4→8, 0.495→0, 48 |
67: 9.38→9, 0.67→1, 57, 8.55→9, 0.5025→1, 47 | 68: 9.52→10, 0.68→1, 57, 8.55→9, 0.51→1, 47 |
69: 9.66→10, 0.69→1, 58, 8.7→9, 0.5175→1, 48 | 70: 9.8→10, 0.7→1, 59, 8.85→9, 0.525→1, 49.
Yol: (0, 81) m 40 ret → (40, 81) m 60 ret → (60, 81) m 70 kabul → (60, 70) m 65 ret → (65, 70) m 67 ret →
(67, 70) m 68 ret → (68, 70) m 69 kabul → (68, 69) bitti. Sonuç 69 (kabul edilen en küçük brüt 66 olsa da).

## target-not-multiple
graduated-capped isteği, P 0.
- 715.015: graduated-capped N3 → 1000.02 … 715.02.
- H 100.00000001: hi = ⌈100.04000001 / 0.005725⌉ = 17475. B = 139.87: K₁ 19.5818 → 19.58; K₂ 1.3987 → 1.40;
  M = 118.89; GV 17.8335 → 17.83; DV 1.049025 → 1.05; N = 139.87 − 19.58 − 1.40 − 17.83 − 1.05 = 100.01 ≥ H.
  B = 139.86: 19.5804 → 19.58, 1.3986 → 1.40, M = 118.88, GV 17.832 → 17.83, DV 1.04895 → 1.05, N = 100.00
  < 100.00000001.
- H 0.001: hi = ⌈0.041 / 0.005725⌉ = 8. B = 0.01: 0.0014 → 0, 0.0001 → 0, M = 0.01, GV 0.0015 → 0,
  DV 0.000075 → 0, N = 0.01 ≥ 0.001; k = 0: N = 0.
- H 715.015000001 (9 kesir basamağı) → INVALID_INPUT.

## max-bracket-rate
Kesinti 0.5 tavansız; dilimler (0, 100] 0.45 ve 100 üstü 0.1; damga 0; `decimals` 0.
D = 1 − 0.5 − max(0.45, 0.1) − 0 = 0.05 (son dilim oranıyla hesaplansaydı 0.4 olurdu ve hi kabul edilmezdi).
- H 9: hi = ⌈12 / 0.05⌉ = 240. B = 32: K 16, M 16, GV y(7.2) = 7, N = 9. B = 31: K y(15.5) = 16, M 15,
  GV y(6.75) = 7, N = 8.
- H 57: hi = ⌈60 / 0.05⌉ = 1200. B = 204: K 102, M 102, GV y(45 + 0.2) = 45, N = 57. B = 203: K y(101.5) = 102,
  M 101, GV y(45.1) = 45, N = 56.
- INVALID_INPUT: kesinti 0.5, dilimler (0, 100] 0.5 ve 100 üstü 0.1, damga 0 → D = 1 − 0.5 − 0.5 = 0.

## rejected-negative-base
5 kesinti, her biri 0.18 tavansız (d1–d5); tek dilim 0; damga 0; `decimals` 0; H 0.5; P 0.
D = 1 − 0.9 = 0.1; n = 5; hi = ⌈(0.5 + 7) / 0.1⌉ = 75. Kᵢ = y(0.18 B), M = B − 5 Kᵢ, N = M.
Yol: (0, 75) m 37: 6.66 → 7, M = 37 − 35 = 2, N 2 kabul → (0, 37) m 18: 3.24 → 3, M 3 kabul → (0, 18) m 9:
1.62 → 2, M = 9 − 10 = −1 < 0: aday reddedilir (satır geçersiz olmaz) → (9, 18) m 13: 2.34 → 2, M 3 kabul →
(9, 13) m 11: 1.98 → 2, M 1 kabul → (9, 11) m 10: 1.8 → 2, M 0, N 0 < 0.5 ret → (10, 11) bitti. Sonuç 11:
d1–d5 2, matrah 1, kümülatif 1, GV 0, DV 0, net 1. (Kabul edilen en küçük brüt 1'dir; bağlayıcı sonuç 11.)
- 6 kesinti (her biri 0.1, D = 0.4 > 0, tek neden öğe sayısı) → INVALID_INPUT; 5 kesinti yukarıda geçerli.

## search-candidate-overflow
Kesinti 0 tavansız; dilimler (0, 90000000000000000000000000000000] 0 ve üstü 0.9; damga 0; `decimals` 0;
H = 30000000000000000000000000000000 (3 × 10^31), P 0. D = 1 − 0 − 0.9 − 0 = 0.1.
hi = ⌈(3 × 10^31 + 3) / 0.1⌉ = 3 × 10^32 + 30 (33 basamak); ilk ara aday m = 1.5 × 10^32 + 15 (33 basamak),
kabul edilir ama yazılmaz. B ≤ 9 × 10^31 iken N = B; üstünde N brütle artar; bu yüzden sonuç B = 3 × 10^31
(32 basamak): kesinti 0, M = KM = N = 3 × 10^31, GV 0, DV 0. B − 1: N < H.

## exact-names
Örnek 2'nin oranları (`decimals` 0). Sütunlar ` ` (kimlik), `Brut`, `hedef`, `onceki`, `not`; yeni brüt sütunu
`brut` (`Brut` ile harf farkı, geçerli); kesinti adları `K1`, `k1` (ikisi farklı ad); hesaplanan net `net`.
`Brut` ve `not` sütunları denetlenmez (`x`, `abc`, boş) ve aynen taşınır. D = 0.6425.
- A, H 10: hi = ⌈14 / 0.6425⌉ = 22. B = 14: 1.96 → 2, 0.14 → 0, M 12, GV y(1.8) = 2, DV y(0.105) = 0, N 10.
  B = 13: 1.82 → 2, 0.13 → 0, M 11, GV y(1.65) = 2, N 9.
- A (yinelenen kimlik), H 0: k = 0, bütün değerler 0.
- ` ` (yalnız boşluk kimlik), H 20: hi = ⌈24 / 0.6425⌉ = 38. B = 27: 3.78 → 4, 0.27 → 0, M 23, GV y(3.45) = 3,
  DV y(0.2025) = 0, N 20. B = 26: 3.64 → 4, M 22, GV y(3.3) = 3, N 19.
- INVALID_INPUT: `gross_column` tabloda var (`hedef_net`); `net_column` ile `prior_base_column` aynı; kesinti
  adı `brut` (= `gross_column`); `computed_net_column` alanı eksik; fazla alan.

## equal-decimal-forms
graduated-capped isteği şu yazımlarla: oranlar `0.140`, `0.010`, tavanlar `0120000`, `120000.00`, `upto`
`100000.0`, `0250000.00`, dilim oranları `0.150`, `0.2`, `0.27000000`, damga `0.00750`. Satırlar H `021450.000`
P `0` ve H `20675` P `090000.00`: sayısal değerler N1 ve N2 ile aynı → N1 ve N2 çıktıları; girdi hücreleri
(`021450.000`, `090000.00`) aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
DED = lambda ad, oran, tavan=None: {"name": ad, "rate": oran, "ceiling": tavan}  # noqa: E731
DIL = lambda ust, oran: {"upto": ust, "rate": oran}  # noqa: E731
YENI1 = ["brut", "gv_matrahi", "kumulatif_matrah", "gelir_vergisi", "damga_vergisi", "hesaplanan_net"]
YENI2 = ["brut", "matrah", "kum", "gv", "dv", "net"]


def B(tablo, kesintiler, dilimler, damga, ondalik, kimlik="calisan", net="hedef_net", onceki="onceki_matrah",
      yeni=None):
    yeni = yeni or YENI1
    return {"table": tablo, "id_column": kimlik, "net_column": net, "prior_base_column": onceki,
            "deductions": kesintiler, "brackets": dilimler, "stamp_rate": damga, "gross_column": yeni[0],
            "base_column": yeni[1], "cum_base_column": yeni[2], "income_tax_column": yeni[3],
            "stamp_column": yeni[4], "computed_net_column": yeni[5], "decimals": ondalik}


def SONUC(girdi, satirlar_sonuc):
    t = girdi["table"]
    ks = [d["name"] for d in girdi["deductions"]]
    sut = t["columns"] + [girdi["gross_column"]] + ks + [girdi["base_column"], girdi["cum_base_column"],
                                                        girdi["income_tax_column"], girdi["stamp_column"],
                                                        girdi["computed_net_column"]]
    return {"table": {"columns": sut, "rows": [s + r for s, r in zip(t["rows"], satirlar_sonuc)]}}


C3 = ["calisan", "hedef_net", "onceki_matrah"]
EX1_DED = [DED("sgk_isci", "0.14", "120000"), DED("issizlik_isci", "0.01", "120000")]
EX1_BR = [DIL("100000", "0.15"), DIL("250000", "0.20"), DIL(None, "0.27")]
EX1 = lambda satirlar: B(T(C3, satirlar), EX1_DED, EX1_BR, "0.0075", 2)  # noqa: E731
FLAT_DED = [DED("emeklilik", "0.09"), DED("sendika", "0.01")]
FLAT = lambda satirlar: B(T(C3, satirlar), FLAT_DED, [DIL(None, "0.2")], "0.005", 2)  # noqa: E731
EX2_DED = [DED("k1", "0.14"), DED("k2", "0.01")]
EX2_BR = [DIL("100", "0.15"), DIL(None, "0.2")]
EX2 = lambda satirlar: B(T(["sicil", "hedef", "onceki"], satirlar), EX2_DED, EX2_BR, "0.0075", 0,  # noqa: E731
                         "sicil", "hedef", "onceki", YENI2)
HALF = lambda satirlar, ondalik=0: B(T(C3, satirlar), [DED("k", "0.5")], [DIL(None, "0")], "0", ondalik)  # noqa
SIFIR = lambda satirlar: B(T(C3, satirlar), [DED("k", "0")], [DIL(None, "0")], "0", 0)  # noqa: E731
TINY = lambda satirlar: B(T(C3, satirlar), [DED("k", "0.99999999")], [DIL(None, "0")], "0", 0)  # noqa: E731
CEIL_DED = [DED("sgk", "0.1", "1000"), DED("ozel", "0.05", "0")]
CEIL = lambda satirlar, ded=CEIL_DED: B(T(C3, satirlar), ded, [DIL(None, "0")], "0", 0)  # noqa: E731
BR10 = [DIL("0.00000001", "0"), DIL("1000", "0.1"), DIL("2000", "0.2"), DIL("3000", "-0"), DIL("4000", "0.3"),
        DIL("5000", "0.05"), DIL("6000", "0.15"), DIL("7000", "0.25"), DIL("8000", "0.35"), DIL(None, "0.4")]
BRK = lambda satirlar, dilimler=BR10, ded=None: B(T(C3, satirlar), ded or [DED("k", "0.1")], dilimler, "0", 2)  # noqa
MAXBR = lambda satirlar, ilk="0.45": B(T(C3, satirlar), [DED("k", "0.5")],  # noqa: E731
                                     [DIL("100", ilk), DIL(None, "0.1")], "0", 0)
NEG5 = lambda satirlar, adet=5: B(T(C3, satirlar), [DED(f"d{i}", "0.18") for i in range(1, adet + 1)],  # noqa
                                  [DIL(None, "0")], "0", 0)
N32 = "9" * 32
H32 = "4" + "9" * 31
UC31 = "3" + "0" * 31
DOKUZ31 = "9" + "0" * 31
BIG = lambda satirlar: B(T(C3, satirlar), [DED("k", "0")], [DIL(DOKUZ31, "0"), DIL(None, "0.9")], "0", 0)  # noqa

# --- girdiler (beklenenler elle; bkz. BEKLENEN_MD)
G_EX1 = EX1([["N1", "21450", "0"], ["N2", "20675", "90000"], ["N3", "715.015", "0"], ["N4", "0", "5000"]])
R_EX1 = [["30000.00", "4200.00", "300.00", "25500.00", "25500.00", "3825.00", "225.00", "21450.00"],
         ["30000.00", "4200.00", "300.00", "25500.00", "115500.00", "4600.00", "225.00", "20675.00"],
         ["1000.02", "140.00", "10.00", "850.02", "850.02", "127.50", "7.50", "715.02"],
         ["0.00", "0.00", "0.00", "0.00", "5000.00", "0.00", "0.00", "0.00"]]
G_FLAT = FLAT([["F1", "1000", "0"], ["F2", "2500.50", "0"], ["F3", "123.45", "0"], ["F4", "7.77", "0"]])
R_FLAT = [["1398.60", "125.87", "13.99", "1258.74", "1258.74", "251.75", "6.99", "1000.00"],
          ["3497.21", "314.75", "34.97", "3147.49", "3147.49", "629.50", "17.49", "2500.50"],
          ["172.66", "15.54", "1.73", "155.39", "155.39", "31.08", "0.86", "123.45"],
          ["10.86", "0.98", "0.11", "9.77", "9.77", "1.95", "0.05", "7.77"]]
G_ZERO = FLAT([["Z1", "0", "0"], ["Z2", "-0", "250.00"], ["Z3", "0.00000001", "0"]])
R_ZERO = [["0.00", "0.00", "0.00", "0.00", "0.00", "0.00", "0.00", "0.00"],
          ["0.00", "0.00", "0.00", "0.00", "250.00", "0.00", "0.00", "0.00"],
          ["0.01", "0.00", "0.00", "0.01", "0.01", "0.00", "0.00", "0.01"]]
G_TINY = TINY([["T1", "1", "0"], ["T2", "0", "7"]])
R_TINY = [["50000001", "50000000", "1", "1", "0", "0", "1"], ["0", "0", "0", "7", "0", "0", "0"]]
G_DEC8 = HALF([["E1", "0.00000003", "0"], ["E2", "1", "0"], ["E3", "0.00000001", "0"]], 8)
R_DEC8 = [["0.00000006", "0.00000003", "0.00000003", "0.00000003", "0.00000000", "0.00000000", "0.00000003"],
          ["2.00000000", "1.00000000", "1.00000000", "1.00000000", "0.00000000", "0.00000000", "1.00000000"],
          ["0.00000002", "0.00000001", "0.00000001", "0.00000001", "0.00000000", "0.00000000", "0.00000001"]]
G_CEIL = CEIL([["C1", "900", "0"], ["C2", "901", "0"]])
R_CEIL = [["1000", "100", "0", "900", "900", "0", "0", "900"], ["1001", "100", "0", "901", "901", "0", "0", "901"]]
G_PRIOR = FLAT([["P1", "100", "0.01"], ["P2", "100", "-0"], ["P3", "100", "1234.50"]])
R_PRIOR = [["139.86", "12.59", "1.40", "125.87", k, "25.17", "0.70", "100.00"]
           for k in ("125.88", "125.87", "1360.37")]
G_BR10 = BRK([["G1", "2000", "0"], ["G2", "1000", "2500"], ["G3", "3000", "5500"]])
R_BR10 = [["2555.56", "255.56", "2300.00", "2300.00", "300.00", "0.00", "2000.00"],
          ["1349.20", "134.92", "1214.28", "3714.28", "214.28", "0.00", "1000.00"],
          ["4953.70", "495.37", "4458.33", "9958.33", "1458.33", "0.00", "3000.00"]]
G_INT = HALF([["I1", H32, "0"], ["I2", "0", N32]])
R_INT = [["9" * 31 + "8", H32, H32, H32, "0", "0", H32], ["0", "0", "0", N32, "0", "0", "0"]]
G_NOROWS = EX2([])
G_DIP = EX2([["Y1", "48", "0"]])
R_DIP = [["69", "10", "1", "58", "58", "9", "1", "48"]]
G_NOTMULT = EX1([["M1", "715.015", "0"], ["M2", "100.00000001", "0"], ["M3", "0.001", "0"]])
R_NOTMULT = [["1000.02", "140.00", "10.00", "850.02", "850.02", "127.50", "7.50", "715.02"],
             ["139.87", "19.58", "1.40", "118.89", "118.89", "17.83", "1.05", "100.01"],
             ["0.01", "0.00", "0.00", "0.01", "0.01", "0.00", "0.00", "0.01"]]
G_MAXBR = MAXBR([["X1", "9", "0"], ["X2", "57", "0"]])
R_MAXBR = [["32", "16", "16", "16", "7", "0", "9"], ["204", "102", "102", "102", "45", "0", "57"]]
G_NEG = NEG5([["R1", "0.5", "0"]])
R_NEG = [["11", "2", "2", "2", "2", "2", "1", "1", "0", "0", "1"]]
G_BIG = BIG([["B1", UC31, "0"]])
R_BIG = [[UC31, "0", UC31, UC31, "0", "0", UC31]]
G_NAMES = B(T([" ", "Brut", "hedef", "onceki", "not"],
              [["A", "x", "10", "0", "abc"], ["A", "", "0", "0", ""], [" ", "abc", "20", "0", "-"]]),
            [DED("K1", "0.14"), DED("k1", "0.01")], EX2_BR, "0.0075", 0, " ", "hedef", "onceki", YENI2)
R_NAMES = [["14", "2", "0", "12", "12", "2", "0", "10"], ["0", "0", "0", "0", "0", "0", "0", "0"],
           ["27", "4", "0", "23", "23", "3", "0", "20"]]
G_FORMS = B(T(C3, [["N1", "021450.000", "0"], ["N2", "20675", "090000.00"]]),
            [DED("sgk_isci", "0.140", "0120000"), DED("issizlik_isci", "0.010", "120000.00")],
            [DIL("100000.0", "0.150"), DIL("0250000.00", "0.2"), DIL(None, "0.27000000")], "0.00750", 2)
R_FORMS = R_EX1[:2]


def ile(girdi, **degis):
    return {**girdi, **degis}


VEKTORLER = [
    {"id": "graduated-capped", "case": "typical", "covers": ["graduated-capped", "target-not-multiple", "target-zero"],
     "oracle": "graduated-capped", "input": G_EX1, "expected": SONUC(G_EX1, R_EX1)},
    {"id": "flat-uncapped", "case": "typical", "covers": ["flat-uncapped"], "oracle": "flat-uncapped",
     "input": G_FLAT, "expected": SONUC(G_FLAT, R_FLAT)},
    # sınırlar
    {"id": "target-zero", "case": "boundary", "covers": ["fraction-digits-max", "target-zero"],
     "oracle": "target-zero", "input": G_ZERO, "expected": SONUC(G_ZERO, R_ZERO)},
    {"id": "target-negative", "case": "invalid", "covers": ["target-zero"], "oracle": "sozlesme",
     "input": FLAT([["Z1", "100", "0"], ["Z2", "-0.00000001", "0"]])},
    {"id": "denominator-tiny", "case": "boundary", "covers": ["decimals-range", "denominator-positive"],
     "oracle": "denominator-positive", "input": G_TINY, "expected": SONUC(G_TINY, R_TINY)},
    {"id": "denominator-zero", "case": "invalid", "covers": ["denominator-positive"], "oracle": "sozlesme",
     "input": B(T(C3, [["D1", "100", "0"]]), [DED("a", "0.5"), DED("b", "0.3")], [DIL(None, "0.2")], "0", 2)},
    {"id": "denominator-zero-no-rows", "case": "invalid", "covers": ["denominator-positive", "no-rows"],
     "oracle": "sozlesme",
     "input": B(T(C3, []), [DED("a", "0.5"), DED("b", "0.3")], [DIL(None, "0.2")], "0", 2)},
    {"id": "denominator-zero-ceiling-zero", "case": "invalid", "covers": ["ceiling-edge", "denominator-positive"],
     "oracle": "sozlesme",
     "input": B(T(C3, [["D1", "100", "0"]]), [DED("a", "0.9", "0")], [DIL(None, "0.1")], "0", 2)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G_DEC8, "expected": SONUC(G_DEC8, R_DEC8)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HALF([["E1", "1", "0"]], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HALF([["E1", "1", "0"]], -1)},
    {"id": "ceiling-edge", "case": "boundary", "covers": ["ceiling-edge"], "oracle": "ceiling-edge",
     "input": G_CEIL, "expected": SONUC(G_CEIL, R_CEIL)},
    {"id": "ceiling-negative", "case": "invalid", "covers": ["ceiling-edge"], "oracle": "sozlesme",
     "input": CEIL([["C1", "900", "0"]], [DED("sgk", "0.1", "1000"), DED("ozel", "0.05", "-0.01")])},
    {"id": "prior-base-rule", "case": "boundary", "covers": ["prior-base-rule"], "oracle": "prior-base-rule",
     "input": G_PRIOR, "expected": SONUC(G_PRIOR, R_PRIOR)},
    {"id": "prior-base-not-multiple", "case": "invalid", "covers": ["prior-base-rule"], "oracle": "sozlesme",
     "input": FLAT([["P1", "100", "0"], ["P2", "100", "0.005"]])},
    {"id": "prior-base-negative", "case": "invalid", "covers": ["prior-base-rule"], "oracle": "sozlesme",
     "input": FLAT([["P1", "100", "-0.01"]])},
    {"id": "brackets-ten", "case": "boundary", "covers": ["brackets-count", "rate-range", "upto-order"],
     "oracle": "brackets-ten", "input": G_BR10, "expected": SONUC(G_BR10, R_BR10)},
    {"id": "brackets-eleven", "case": "invalid", "covers": ["brackets-count"], "oracle": "sozlesme",
     "input": BRK([["G1", "2000", "0"]], BR10[:9] + [DIL("9000", "0.4"), DIL(None, "0.4")])},
    {"id": "upto-first-zero", "case": "invalid", "covers": ["upto-order"], "oracle": "sozlesme",
     "input": BRK([["G1", "2000", "0"]], [DIL("0", "0"), DIL(None, "0.2")])},
    {"id": "upto-equal-values", "case": "invalid", "covers": ["upto-order"], "oracle": "sozlesme",
     "input": BRK([["G1", "2000", "0"]], [DIL("100", "0.1"), DIL("100.0", "0.2"), DIL(None, "0.3")])},
    {"id": "rate-negative", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": BRK([["G1", "2000", "0"]], ded=[DED("k", "-0.00000001")])},
    {"id": "deductions-six", "case": "invalid", "covers": ["deductions-count"], "oracle": "sozlesme",
     "input": B(T(C3, [["R1", "1", "0"]]), [DED(f"d{i}", "0.1") for i in range(1, 7)], [DIL(None, "0")], "0", 0)},
    {"id": "target-fraction-nine", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": EX1([["M1", "715.015000001", "0"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G_INT, "expected": SONUC(G_INT, R_INT)},
    {"id": "integer-digits-over-gross", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HALF([["I1", H32 + ".5", "0"]])},
    {"id": "integer-digits-over-cum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": SIFIR([["I1", "1", N32]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G_NOROWS, "expected": SONUC(G_NOROWS, [])},
    # uçlar
    {"id": "local-dip-binding", "case": "edge", "covers": ["decimals-range", "local-dip-binding"],
     "oracle": "local-dip-binding", "input": G_DIP, "expected": SONUC(G_DIP, R_DIP)},
    {"id": "target-not-multiple", "case": "edge", "covers": ["fraction-digits-max", "target-not-multiple"],
     "oracle": "target-not-multiple", "input": G_NOTMULT, "expected": SONUC(G_NOTMULT, R_NOTMULT)},
    {"id": "max-bracket-rate", "case": "edge", "covers": ["max-bracket-rate"], "oracle": "max-bracket-rate",
     "input": G_MAXBR, "expected": SONUC(G_MAXBR, R_MAXBR)},
    {"id": "max-bracket-rate-zero", "case": "invalid", "covers": ["denominator-positive", "max-bracket-rate"],
     "oracle": "sozlesme", "input": MAXBR([["X1", "9", "0"]], "0.5")},
    {"id": "rejected-negative-base", "case": "edge", "covers": ["deductions-count", "rejected-negative-base"],
     "oracle": "rejected-negative-base", "input": G_NEG, "expected": SONUC(G_NEG, R_NEG)},
    {"id": "search-candidate-overflow", "case": "edge", "covers": ["integer-digits-max", "search-candidate-overflow"],
     "oracle": "search-candidate-overflow", "input": G_BIG, "expected": SONUC(G_BIG, R_BIG)},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": G_NAMES, "expected": SONUC(G_NAMES, R_NAMES)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G_FORMS, "expected": SONUC(G_FORMS, R_FORMS)},
    # adlar ve şema
    {"id": "new-column-exists", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": ile(EX1([["N1", "21450", "0"]]), gross_column="hedef_net")},
    {"id": "deduction-name-is-gross", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": ile(EX1([["N1", "21450", "0"]]), deductions=[DED("brut", "0.14", "120000"), EX1_DED[1]])},
    {"id": "net-equals-prior", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": ile(EX1([["N1", "21450", "0"]]), net_column="onceki_matrah")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in EX1([["N1", "21450", "0"]]).items() if k != "computed_net_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": ile(EX1([["N1", "21450", "0"]]), rounding="half_up")},
]
