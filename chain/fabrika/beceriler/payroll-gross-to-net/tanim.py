from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "payroll-gross-to-net"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute one payroll month per row from gross to net with capped rate deductions, cumulative-base "
            "progressive income tax brackets and a stamp tax rate given in the request, exactly. Use it for payrolls.")
GOVDE = (
    "Her satırda (bir çalışanın bir ayı) brüt ücrete istekte verilen kesinti oranlarını, kümülatif matraha göre "
    "artan oranlı gelir vergisi dilimlerini ve damga vergisi oranını uygular; kesintileri, vergi matrahını, yeni "
    "kümülatif matrahı, gelir vergisini, damga vergisini ve net ücreti yeni sütunlar olarak en sona ekler. Bütün "
    "oranlar, tavanlar ve dilimler istekte verilir; becerinin içinde hiçbir ülkenin ya da yılın değeri yoktur.\n\n"
    "Girdi: `table`, `id_column`, `gross_column`, `prior_base_column`, `deductions` (1–5 öğe; her öğe tam olarak "
    "`name`, `rate`, `ceiling`; `ceiling` `null` ise tavansız), `brackets` (1–10 öğe; her öğe tam olarak `upto` "
    "ve `rate`; son öğenin `upto` değeri `null`, diğerleri ondalık metin, ilki > 0 ve sayısal değerce kesin "
    "artan), `stamp_rate`, `base_column`, `cum_base_column`, `income_tax_column`, `stamp_column`, `net_column`, "
    "`decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok. Oranlar kesirdir, 0 ≤ oran ≤ 1; tavan ≥ 0. "
    "Ondalık metin JSON dizgisidir, deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n\n"
    "- Brüt B ve önceki kümülatif matrah P: ondalık metin, ≥ 0 ve değerce 10^−`decimals` katı.\n"
    "- y(x): `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa). Kᵢ = y(rateᵢ × min(B, ceilingᵢ)), "
    "tavansızsa y(rateᵢ × B). M = B − ΣKᵢ (M < 0 ise girdi geçersiz). KM = P + M.\n"
    "- V(x) = Σⱼ rateⱼ × max(0, min(x, Üⱼ) − Aⱼ), A₁ = 0, Aⱼ = `upto`ⱼ₋₁, son dilimde Ü sonsuz. "
    "GV = y(V(KM) − V(P)), fark kesin hesaplanıp bir kez yuvarlanır. DV = y(B × `stamp_rate`).\n"
    "- N = B − ΣKᵢ − GV − DV, yuvarlanmış kalemlerden, kesin; ayrıca yuvarlanmaz ve negatif olabilir.\n"
    "- Yeni değerler tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. "
    "Yazılacak bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Sütun sırası: girdi sütunları, kesintiler `deductions` sırasıyla, sonra `base_column`, `cum_base_column`, "
    "`income_tax_column`, `stamp_column`, `net_column`. Girdi hücreleri aynen kopyalanır.\n\n"
    "Önkoşullar: adlar boş olmayan, kırpılmayan, harf duyarlı dizgilerdir. Girdi sütunları tabloda vardır ve "
    "birbirinden farklıdır; yeni sütunlar (kesinti adları ve beş çıkış adı) tabloda yoktur ve hepsi birbirinden "
    "farklıdır. Kimlik hücresi boş olamaz, yinelenebilir; her satır bağımsız hesaplanır. Adı geçmeyen sütunların "
    "hücreleri denetlenmez. İstek alanları ve adlar satır olmasa da doğrulanır. Kurala uymayan tek bir alan ya da "
    "hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir.\n\n"
    "Kapsam dışı: asgari ücret istisnası, engellilik indirimi, AGİ, teşvikler, prim günü, kısmi ay, işveren payları, "
    "kümülatif matrahın önceki aylardan türetilmesi. Beceri hukuki, vergi ya da SGK görüşü vermez; sonuç resmî bir "
    "bordro beyanı değildir.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "gross_column", "prior_base_column", "deductions", "brackets", "stamp_rate",
                 "base_column", "cum_base_column", "income_tax_column", "stamp_column", "net_column", "decimals"],
    "description": "Tablo, kimlik, brüt ve önceki kümülatif matrah sütunları, kesintiler, gelir vergisi dilimleri, "
                   "damga oranı, beş yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "gross_column": SUTUN_ADI, "prior_base_column": SUTUN_ADI,
        "deductions": {"type": "array", "minItems": 1, "maxItems": 5, "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "rate", "ceiling"],
            "properties": {"name": SUTUN_ADI, "rate": _ONDALIK,
                           "ceiling": {"type": ["string", "null"], "pattern": ONDALIK}}}},
        "brackets": {"type": "array", "minItems": 1, "maxItems": 10, "items": {
            "type": "object", "additionalProperties": False, "required": ["upto", "rate"],
            "properties": {"upto": {"type": ["string", "null"], "pattern": ONDALIK}, "rate": _ONDALIK}}},
        "stamp_rate": _ONDALIK,
        "base_column": SUTUN_ADI, "cum_base_column": SUTUN_ADI, "income_tax_column": SUTUN_ADI,
        "stamp_column": SUTUN_ADI, "net_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["capped-deductions", "flat-tariff", "progressive-brackets", "uncapped-deductions"]
SINIRLAR = ["base-non-negative", "bracket-boundary", "brackets-count", "ceiling-boundary", "decimals-range",
            "deductions-count", "gross-precision", "integer-digits-max", "no-rows", "non-negative-inputs",
            "rate-range", "upto-order"]
UCLAR = ["duplicate-ids", "equal-decimal-forms", "exact-names", "half-up-tie", "item-rounding", "negative-net",
         "rates-not-monotonic"]
KAPSAM = {
    "capped-deductions": "Tavanlı kesinti: kesinti = oran × min(brüt, tavan); tavanın üstündeki brütte kesinti "
                         "tavandan alınır (sözleşme Örnek 1 ve 2).",
    "uncapped-deductions": "`ceiling` `null`: kesinti = oran × brüt; adı geçmeyen sütun denetlenmez ve aynen taşınır.",
    "progressive-brackets": "Üç dilimli artan oranlı tarife kümülatif matraha uygulanır; ay içinde dilim geçişi "
                            "(sözleşme Örnek 1).",
    "flat-tariff": "Tek öğeli `brackets` (`upto` `null`): düz oranlı tarife.",
    "ceiling-boundary": "Brüt = tavan, tavanın 0.01 altı ve üstü; tavan `0` kesintiyi 0 yapar; tavan altındaki "
                        "brütte yuvarlama kesintiyi tavan kesintisine eşitleyebilir.",
    "bracket-boundary": "Kümülatif matrah tam dilim sınırında (o dilimde) ve 0.00000001 altı/üstü; önceki matrah "
                        "sınırda; bir ayda iki sınır geçişi.",
    "brackets-count": "10 dilim geçerli; 11 dilim INVALID_INPUT.",
    "deductions-count": "5 kesinti geçerli; 6 kesinti ve boş `deductions` INVALID_INPUT.",
    "upto-order": "İlk `upto` 0.00000001 ve `5` ardından `5.00000001` geçerli; ilk `upto` `0`, değerce eşit "
                  "`100000`/`100000.0`, son öğede metin, ilk öğede `null` ardından öğe INVALID_INPUT.",
    "rate-range": "Kesinti, dilim ve damga oranı `0` ve `1` geçerli; `1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 (satırsız tabloda da) ve -1 INVALID_INPUT.",
    "gross-precision": "Brüt ve önceki matrah 10^−`decimals` katı (`1000.50000000` `decimals` 1 ile geçerli); bir "
                       "basamak fazlası (`1000.255`, `0.005` `decimals` 2 ile) INVALID_INPUT.",
    "non-negative-inputs": "Brüt `0` ve `-0`, önceki matrah `-0` geçerli; brüt `-0.1` (`decimals` 1) INVALID_INPUT.",
    "base-non-negative": "Kesintiler brütü tam alınca matrah 0 geçerli; yuvarlanmış kesintiler brütü 0.01 aşınca "
                         "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı kümülatif matrah, gelir vergisi ve net geçerli; kümülatif matrah 10^32 "
                          "olunca INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; geçersiz dilim ya da `decimals` satırsız tabloda da "
               "INVALID_INPUT.",
    "half-up-tie": "Kesinti, gelir vergisi ve damga tam yarıda sıfırdan uzağa; gelir vergisi farkı bir kez "
                   "yuvarlanır (V(KM) ve V(P) ayrı yuvarlansa farklı çıkardı).",
    "item-rounding": "Net yuvarlanmış kalemlerden kesin bulunur ve ayrıca yuvarlanmaz (sözleşme Örnek 1, C5).",
    "negative-net": "Kesinti ve damga brütü aşınca net eksi işaretle yazılır; sıfır net `-0` değil `0.00` yazılır.",
    "rates-not-monotonic": "Azalıp artan dilim oranları ve sıfır oranlı dilim olduğu gibi uygulanır.",
    "duplicate-ids": "Aynı kimlikli satırlar birleştirilmez, her satır bağımsız; yalnız boşluktan oluşan kimlik "
                     "geçerli.",
    "exact-names": "Adlar harf duyarlı birebir eşleşir (`Brut`/`brut`, `ID`/`id`, `matrah`/`MATRAH`); yalnız "
                   "boşluktan oluşan ad `\" \"` geçerli sütun adıdır.",
    "equal-decimal-forms": "`030000`, `090000.00`, `0.140`, `00.01`, `0120000.0`, `0100000` sayısal değeriyle "
                           "kullanılır; girdi hücreleri aynen kalır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "deduction-name-is-output"
OGRETI = ("Bordro bir ay için brütten nete şöyle gider: her kesinti kendi tavanıyla sınırlanan brütten oranla "
          "bulunup ayrı ayrı yuvarlanır; matrah brütten yuvarlanmış kesintiler düşülerek bulunur. Gelir vergisi, "
          "dilimli tarifenin yeni kümülatif matrahtaki ve önceki kümülatif matrahtaki değerlerinin kesin farkıdır "
          "ve bir kez yuvarlanır; böylece dilim sınırını geçen ayın matrahı sınırın iki yanında ayrı oranlarla "
          "vergilenir. Damga brütten alınır. Net yuvarlanmış kalemlerden bulunur, ayrıca yuvarlanmaz. Tek bir kural "
          "dışı alan ya da hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Genel bordro aritmetiği (net = brüt − çalışan kesintileri − vergiler); tavanlı oran kesintisi ve "
          "yüzde yöntemiyle dilimli kesinti için kamu malı başvuru: ABD Gelir İdaresi Publication 15 (Circular E) "
          "ve Publication 15-T (ABD hükümeti eserleri). Tanımlar sözleşmenin kendi sözleriyledir. Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` "
          "hesabıyla karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle hesaplanmış başarı örneği aynen "
          "vektördür ve ayrıca yeniden hesaplandı. Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32
N1 = "9" * 31 + "8"
YARIM_N = "5" + "0" * 31
NET_N = "4" + "9" * 31

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: Kᵢ = y(rateᵢ × min(B, ceilingᵢ)) (tavansızsa y(rateᵢ × B)); M = B − ΣKᵢ;
KM = P + M; V(x) = Σⱼ rateⱼ × max(0, min(x, Üⱼ) − Aⱼ); GV = y(V(KM) − V(P)); DV = y(B × stamp_rate);
N = B − ΣKᵢ − GV − DV. y: `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa). Bütün aritmetik kesin
kesirle. Yeni değerler tam `decimals` kesir basamağıyla yazılır; girdi hücreleri aynen kopyalanır. Her satırın
kalemleri ayrıca bağımsız bir `fractions.Fraction` hesabıyla denetlendi (beceri kodu değil).

Notlar ve varsayımlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals` için JSON `2.0` sözleşmeye göre geçersizdir (Örnek 4); ama vectors.json JCS ile yazıldığından
  `2.0` `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada
  not edildi.
- Brüt ve önceki matrahta `-0` sıfırdır ("`-0` sıfırdır" ondalık metin tanımı) ve ≥ 0 koşulunu sağlar. İstek
  alanlarında (`rate`, `ceiling`, `upto`, `stamp_rate`) `-0` yazımı sınanmadı.
- `N` = 32 dokuz; `N1` = 31 dokuz ve sonda 8.

## contract-example-1
Sözleşme Örnek 1 aynen; elle yeniden hesaplandı. Kesintiler 0.14 ve 0.01, tavan 120000; dilimler
(100000, 0.15), (250000, 0.20), (∞, 0.27); damga 0.0075; decimals 2.
C1 30000, P 0: K₁ 4200, K₂ 300, M 25500, KM 25500, GV 0.15 × 25500 = 3825, DV 225, N 30000 − 4500 − 3825 −
225 = 21450.
C2 30000, P 90000: M 25500, KM 115500; V(115500) = 15000 + 0.20 × 15500 = 18100; V(90000) = 13500; GV 4600;
N 30000 − 4500 − 4600 − 225 = 20675.
C3 150000: min(150000, 120000) = 120000 → K₁ 16800, K₂ 1200; M 132000; GV 15000 + 0.20 × 32000 = 21400;
DV 1125; N 150000 − 18000 − 21400 − 1125 = 109475.
C4 1000.25: K₁ 140.035 → tam yarı → 140.04; K₂ 10.0025 → 10.00; M 850.21; GV 127.5315 → 127.53;
DV 7.501875 → 7.50; N 1000.25 − 140.04 − 10.00 − 127.53 − 7.50 = 715.18.
C5 1000.02: K₁ 140.0028 → 140.00; K₂ 10.0002 → 10.00; M 850.02; GV 127.503 → 127.50; DV 7.50015 → 7.50;
N 715.02 (yuvarlanmamış kalemlerle 715.0143 → 715.01 olurdu; sözleşme 715.02 yazar).

## contract-example-2
Sözleşme Örnek 2 aynen. Kesinti oranı 1, tavan 500; düz tarife 0.1; damga 0.01; decimals 0.
D1 400, P 0: K 400, M 0, KM 0, GV 0, DV 4, N −4. D2 1050, P 7000: K 500, M 550, KM 7550, GV 755 − 700 = 55,
DV 10.5 → tam yarı → 11, N 1050 − 500 − 55 − 11 = 484. D3 0: hepsi 0.

## contract-example-3
Sözleşme Örnek 3: Örnek 2'nin isteği, satırsız → yalnız beş çıkış ve bir kesinti sütun adı eklenir.

## uncapped-deductions
Tavansız kesintiler 0.09 ve 0.005; dilimler (50000, 0.10), (∞, 0.30); damga 0.002; decimals 2. `not` sütunu
(`abc`, boş, `x y`) denetlenmez.
R1 200000, P 0: K 18000, 1000; M 181000; KM 181000; GV 5000 + 0.30 × 131000 = 44300; DV 400;
N 200000 − 19000 − 44300 − 400 = 136300.
R2 12345.67, P `40000.00`: K₁ 1111.1103 → 1111.11; K₂ 61.72835 → 61.73; ΣK 1172.84; M 11172.83;
KM 51172.83; GV 0.10 × 10000 + 0.30 × 1172.83 = 1000 + 351.849 = 1351.849 → 1351.85; DV 24.69134 → 24.69;
N 12345.67 − 1172.84 − 1351.85 − 24.69 = 9796.29.
R3 0.01, P 0: K 0.0009 → 0.00, 0.00005 → 0.00; M 0.01; KM 0.01; GV 0.001 → 0.00; DV 0.00002 → 0.00; N 0.01.

## ceiling-boundary
Kesintiler (0.1, tavan 5000), (0.5, tavan 0), (0.01, tavansız); düz tarife 0.2; damga 0; decimals 2; P 0.
T1 5000 (= tavan): K 500, 0, 50; M 4450; GV 890; N 5000 − 550 − 890 = 3560.
T2 5000.01: K₁ 0.1 × 5000 = 500.00; K₃ 50.0001 → 50.00; M 4450.01; GV 890.002 → 890.00; N 3560.01.
T3 4999.99: K₁ 499.999 → 500.00 (tavanın altında ama yuvarlama tavan kesintisine eşitler); K₃ 49.9999 → 50.00;
M 4449.99; GV 889.998 → 890.00; N 4999.99 − 550 − 890 = 3559.99.
Tavan `0` her satırda 0.00 verir.

## bracket-boundary-exact
Dilimler (100, 0), (∞, 1): V(x) = max(0, x − 100). Kesinti oranı 0 tavansız; damga 0; decimals 8.
F1 100, P 0: KM 100 (sınır, ilk dilimde) → GV 0; N 100.
F2 100.00000001, P 0: GV 0.00000001; N 100.
F3 99.99999999, P 0: GV 0; N 99.99999999.
F4 0.00000002, P 99.99999999: KM 100.00000001; GV 0.00000001 − 0 = 0.00000001; N 0.00000001.
F5 5, P 100 (önceki matrah sınırda): KM 105; GV 5 − 0 = 5; N 0 → `0.00000000`.

## upto-tight
Dilimler (0.00000001, 1), (5, 0), (5.00000001, 1), (∞, 0): V(x) = min(x, 0.00000001) +
max(0, min(x, 5.00000001) − 5). Kesinti oranı 0; damga 0; decimals 8.
U1 10, P 0: V 0.00000002 → GV 0.00000002; N 9.99999998.
U2 0.00000001, P 0: GV 0.00000001; N 0.
U3 5, P 0.00000001: KM 5.00000001; GV 0.00000002 − 0.00000001 = 0.00000001; N 4.99999999.
U4 0.00000001, P 4.99999999: KM 5; V(5) = V(4.99999999) = 0.00000001; GV 0; N 0.00000001.

## brackets-ten
Dilim j (j = 1…9): (j − 1, j], oran j/10; onuncu dilim (9, ∞), oran 1. Kesinti oranı 0; damga 0; decimals 1.
V(9) = 0.1 + 0.2 + … + 0.9 = 4.5.
S1 12, P 0: GV 4.5 + 3 × 1 = 7.5; N 4.5.
S2 0.5, P 8.5: KM 9; V(8.5) = 3.6 + 0.5 × 0.9 = 4.05; GV 0.45 → tam yarı → 0.5; N 0.5 − 0.5 = `0.0`.
S3 9.9, P 0: GV 4.5 + 0.9 = 5.4; N 4.5.

## deductions-five
Beş tavansız kesinti 0.01…0.05; düz tarife 0; damga 0.001; decimals 2.
S1 1000: K 10, 20, 30, 40, 50; M 850; GV 0; DV 1; N 849.
S2 0.5: K 0.005 → 0.01, 0.01, 0.015 → 0.02, 0.02, 0.025 → 0.03; ΣK 0.09; M 0.41; DV 0.0005 → 0.00; N 0.41.

## rate-one
Kesinti oranı 1 tavansız; düz tarife oranı 1; damga 1; decimals 2.
R1 100, P 50: K 100; M 0; KM 50; GV 0; DV 100; N 100 − 100 − 0 − 100 = −100.
R2 0, P 0 ve R3 `-0`, P `-0`: hepsi 0, `0.00` (eksi sıfır yazılmaz).

## gross-precision
Kesinti 0.15 tavansız; düz tarife 0.2; damga 0.01; decimals 1.
G1 1000.5, P 0: K 150.075 → 150.1; M 850.4; KM 850.4; GV 170.08 → 170.1; DV 10.005 → 10.0;
N 1000.5 − 150.1 − 170.1 − 10.0 = 670.3.
G2 `1000.50000000`, P `0.10`: K 150.1; M 850.4; KM 850.5; GV 0.2 × (850.5 − 0.1) = 170.08 → 170.1; N 670.3.
G3 0.1, P `-0`: K 0.015 → 0.0; M 0.1; KM 0.1; GV 0.02 → 0.0; DV 0.001 → 0.0; N 0.1.

## base-zero
İki tavansız kesinti 0.5; düz tarife 0.1; damga 0.01; decimals 2.
Z1 100, P 0: K 50, 50; M 0; KM 0; GV 0; DV 1; N −1.
Z2 0.02, P 0: K 0.01, 0.01; M 0; DV 0.0002 → 0.00; N 0.
Z3 0.04, P 10: K 0.02, 0.02; M 0; KM 10; GV 0; DV 0.0004 → 0.00; N 0.
Geçersiz (base-negative-by-rounding): brüt 0.01 → her kesinti 0.005 → tam yarı → 0.01; ΣK 0.02 > 0.01 → M < 0.

## integer-digits-max
Kesinti oranı 0; düz tarife 0.5; damga 0; decimals 0.
I1 1, P N1: KM N1 + 1 = N (32 basamak); GV y(0.5 × N − 0.5 × N1) = y(0.5) = 1; N 1 − 1 = 0.
I2 N, P 0: M N; KM N; GV y(0.5 × N) = y(49999999999999999999999999999999.5) = 5 × 10^31
(`5` ve 31 sıfır); net N − 5 × 10^31 = `4` ve 31 dokuz.
Geçersiz (integer-digits-over): 1, P N → KM 10^32 (33 basamak).

## half-up-tie
Kesinti 0.5 tavansız; düz tarife 0.5; damga 0.5; decimals 0.
H1 1, P 0: K 0.5 → 1; M 0; GV 0; DV 0.5 → 1; N 1 − 1 − 0 − 1 = −1.
H2 3, P 0: K 1.5 → 2; M 1; KM 1; GV 0.5 → 1; DV 1.5 → 2; N −2.
H3 3, P 1: K 2; M 1; KM 2; GV y(1 − 0.5) = y(0.5) = 1 (ayrı yuvarlansa y(1) − y(0.5) = 0 olurdu); DV 2; N −2.

## rates-not-monotonic
Dilimler (1000, 0.3), (2000, 0.1), (∞, 0.2); kesinti oranı 0; damga 0; decimals 2.
R1 2500, P 0 (bir ayda iki sınır): GV 300 + 100 + 100 = 500; N 2000.
R2 500, P 800: KM 1300; GV 330 − 240 = 90; N 410.
R3 1500, P 1500: KM 3000; GV 600 − 350 = 250; N 1250.

## duplicate-ids
Kesinti 0.1 tavansız; düz tarife 0.2; damga 0; decimals 0.
A 100, P 0: K 10, M 90, KM 90, GV 18, N 72. A 100, P 90: K 10, M 90, KM 180, GV 18, N 72 (birleştirilmez).
" " 50, P 0: K 5, M 45, KM 45, GV 9, N 36.

## exact-names
Sütunlar `Brut`, `brut`, `ID`, `id`, `" "`; `gross_column` brut, `id_column` id, `prior_base_column` `" "`.
Yeni sütunlar `Kesinti`, `matrah`, `MATRAH`, `gv`, `dv`, `Net`. `Brut` ve `ID` denetlenmez (`abc`, boş).
Kesinti 0.2, tavan 100; düz tarife 0.1; damga 0.01; decimals 2.
x1 150, P 0: K 20; M 130; KM 130; GV 13; DV 1.5; N 150 − 20 − 13 − 1.5 = 115.5.
" " 50, P 10.5: K 10; M 40; KM 50.5; GV 5.05 − 1.05 = 4; DV 0.5; N 35.5.

## equal-decimal-forms
Örnek 1 isteğinin eşdeğer yazımı: oranlar `0.140`, `00.01`, `0.15000000`; tavanlar `0120000.0`,
`120000.00000000`; `upto` `0100000`, `250000.0`; damga `0.00750`.
E1 `030000`, P `090000.00`: C2 ile aynı → 4200.00, 300.00, 25500.00, 115500.00, 4600.00, 225.00, 20675.00.
E2 `150000.00`, P `0.00`: C3 ile aynı → 16800.00, 1200.00, 132000.00, 132000.00, 21400.00, 1125.00, 109475.00.
Girdi hücreleri aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
KES = lambda ad, oran, tavan=None: {"name": ad, "rate": oran, "ceiling": tavan}  # noqa: E731
DIL = lambda upto, oran: {"upto": upto, "rate": oran}  # noqa: E731
DUZ = lambda oran: [DIL(None, oran)]  # noqa: E731
SIFIR_KES = [KES("kesinti", "0")]


def B(tablo, kesintiler, dilimler, damga, ondalik, kimlik="sicil", brut="brut", onceki="onceki", matrah="matrah",
      kum="kum_matrah", gv="gv", dv="dv", net="net"):
    return {"table": tablo, "id_column": kimlik, "gross_column": brut, "prior_base_column": onceki,
            "deductions": kesintiler, "brackets": dilimler, "stamp_rate": damga, "base_column": matrah,
            "cum_base_column": kum, "income_tax_column": gv, "stamp_column": dv, "net_column": net,
            "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
SBO = ["sicil", "brut", "onceki"]
CIKIS = ["matrah", "kum_matrah", "gv", "dv", "net"]
SAT = lambda *bp: [[f"S{i + 1}", b, p] for i, (b, p) in enumerate(bp)]  # noqa: E731

# Sözleşme Örnek 1
O1_SUT = ["calisan", "ay", "brut", "onceki_matrah"]
O1_CIK = ["sgk_isci", "issizlik_isci", "gv_matrahi", "kumulatif_matrah", "gelir_vergisi", "damga_vergisi", "net"]
O1_KES = [KES("sgk_isci", "0.14", "120000"), KES("issizlik_isci", "0.01", "120000")]
O1_DIL = [DIL("100000", "0.15"), DIL("250000", "0.20"), DIL(None, "0.27")]
O1_SATIR = [["C1", "2026-01", "30000", "0"], ["C2", "2026-04", "30000", "90000"], ["C3", "2026-01", "150000", "0"],
            ["C4", "2026-01", "1000.25", "0"], ["C5", "2026-01", "1000.02", "0"]]


def O1(satirlar=None, kesintiler=None, dilimler=None, damga="0.0075", ondalik=2, net="net"):
    return B(T(O1_SUT, O1_SATIR if satirlar is None else satirlar), O1_KES if kesintiler is None else kesintiler,
             O1_DIL if dilimler is None else dilimler, damga, ondalik, kimlik="calisan",
             onceki="onceki_matrah", matrah="gv_matrahi", kum="kumulatif_matrah", gv="gelir_vergisi",
             dv="damga_vergisi", net=net)


# Sözleşme Örnek 2
O2_SATIR = [["D1", "400", "0"], ["D2", "1050", "7000"], ["D3", "0", "0"]]
O2 = lambda satirlar, ondalik=0, dilimler=None: B(  # noqa: E731
    T(SBO, satirlar), [KES("kesinti", "1", "500")], DUZ("0.1") if dilimler is None else dilimler, "0.01", ondalik)
O2_CIK = ["sicil", "brut", "onceki", "kesinti"] + CIKIS

UNCAP_SATIR = [["R1", "200000", "0", "abc"], ["R2", "12345.67", "40000.00", ""], ["R3", "0.01", "0", "x y"]]
TAVAN_SATIR = SAT(("5000", "0"), ("5000.01", "0"), ("4999.99", "0"))
SINIR_SATIR = SAT(("100", "0"), ("100.00000001", "0"), ("99.99999999", "0"), ("0.00000002", "99.99999999"),
                  ("5", "100"))
DAR_SATIR = SAT(("10", "0"), ("0.00000001", "0"), ("5", "0.00000001"), ("0.00000001", "4.99999999"))
DAR_DIL = [DIL("0.00000001", "1"), DIL("5", "0"), DIL("5.00000001", "1"), DIL(None, "0")]
ON_DIL = [DIL(str(j), f"0.{j}") for j in range(1, 10)] + [DIL(None, "1")]
ONBIR_DIL = [DIL(str(j), "0.1") for j in range(1, 11)] + [DIL(None, "0.2")]
ON_SATIR = SAT(("12", "0"), ("0.5", "8.5"), ("9.9", "0"))
BES_KES = [KES(f"d{i}", f"0.0{i}") for i in range(1, 6)]
BES_SATIR = SAT(("1000", "0"), ("0.5", "0"))
BIR_SATIR = SAT(("100", "50"), ("0", "0"), ("-0", "-0"))
HASSAS_SATIR = SAT(("1000.5", "0"), ("1000.50000000", "0.10"), ("0.1", "-0"))
HASSAS = lambda satirlar: B(T(SBO, satirlar), [KES("sgk", "0.15")], DUZ("0.2"), "0.01", 1)  # noqa: E731
SIFIR_SATIR = SAT(("100", "0"), ("0.02", "0"), ("0.04", "10"))
SIFIR = lambda satirlar: B(T(SBO, satirlar), [KES("k1", "0.5"), KES("k2", "0.5")], DUZ("0.1"),  # noqa: E731
                           "0.01", 2)
BUYUK_SATIR = SAT(("1", N1), (N, "0"))
BUYUK = lambda satirlar: B(T(SBO, satirlar), SIFIR_KES, DUZ("0.5"), "0", 0)  # noqa: E731
YARI_SATIR = SAT(("1", "0"), ("3", "0"), ("3", "1"))
KARMA_SATIR = SAT(("2500", "0"), ("500", "800"), ("1500", "1500"))
TEKRAR_SATIR = [["A", "100", "0"], ["A", "100", "90"], [" ", "50", "0"]]
AD_SUT = ["Brut", "brut", "ID", "id", " "]
AD_SATIR = [["abc", "150", "", "x1", "0"], ["", "50", "z", " ", "10.5"]]
ESIT_SATIR = [["E1", "2026-04", "030000", "090000.00"], ["E2", "2026-01", "150000.00", "0.00"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["capped-deductions", "half-up-tie", "item-rounding", "progressive-brackets"],
     "oracle": "contract-example-1", "input": O1(),
     "expected": SONUC(O1_SUT + O1_CIK, EK(O1_SATIR, [
         ["4200.00", "300.00", "25500.00", "25500.00", "3825.00", "225.00", "21450.00"],
         ["4200.00", "300.00", "25500.00", "115500.00", "4600.00", "225.00", "20675.00"],
         ["16800.00", "1200.00", "132000.00", "132000.00", "21400.00", "1125.00", "109475.00"],
         ["140.04", "10.00", "850.21", "850.21", "127.53", "7.50", "715.18"],
         ["140.00", "10.00", "850.02", "850.02", "127.50", "7.50", "715.02"]]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["base-non-negative", "capped-deductions", "decimals-range", "flat-tariff", "half-up-tie",
                "negative-net"],
     "oracle": "contract-example-2", "input": O2(O2_SATIR),
     "expected": SONUC(O2_CIK, EK(O2_SATIR, [["400", "0", "0", "0", "4", "-4"],
                                             ["500", "550", "7550", "55", "11", "484"],
                                             ["0", "0", "0", "0", "0", "0"]]))},
    {"id": "uncapped-deductions", "case": "typical", "covers": ["progressive-brackets", "uncapped-deductions"],
     "oracle": "uncapped-deductions",
     "input": B(T(["sicil", "brut", "onceki", "not"], UNCAP_SATIR), [KES("emeklilik", "0.09"), KES("sendika", "0.005")],
                [DIL("50000", "0.10"), DIL(None, "0.30")], "0.002", 2),
     "expected": SONUC(["sicil", "brut", "onceki", "not", "emeklilik", "sendika"] + CIKIS, EK(UNCAP_SATIR, [
         ["18000.00", "1000.00", "181000.00", "181000.00", "44300.00", "400.00", "136300.00"],
         ["1111.11", "61.73", "11172.83", "51172.83", "1351.85", "24.69", "9796.29"],
         ["0.00", "0.00", "0.01", "0.01", "0.00", "0.00", "0.01"]]))},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "covers": ["no-rows"], "oracle": "contract-example-3",
     "input": O2([]), "expected": SONUC(O2_CIK, [])},
    {"id": "ceiling-boundary", "case": "boundary",
     "covers": ["capped-deductions", "ceiling-boundary", "flat-tariff", "rate-range", "uncapped-deductions"],
     "oracle": "ceiling-boundary",
     "input": B(T(SBO, TAVAN_SATIR), [KES("k_tavan", "0.1", "5000"), KES("k_sifir", "0.5", "0"),
                                      KES("k_serbest", "0.01")], DUZ("0.2"), "0", 2),
     "expected": SONUC(SBO + ["k_tavan", "k_sifir", "k_serbest"] + CIKIS, EK(TAVAN_SATIR, [
         ["500.00", "0.00", "50.00", "4450.00", "4450.00", "890.00", "0.00", "3560.00"],
         ["500.00", "0.00", "50.00", "4450.01", "4450.01", "890.00", "0.00", "3560.01"],
         ["500.00", "0.00", "50.00", "4449.99", "4449.99", "890.00", "0.00", "3559.99"]]))},
    {"id": "bracket-boundary-exact", "case": "boundary",
     "covers": ["bracket-boundary", "decimals-range", "negative-net", "rate-range"],
     "oracle": "bracket-boundary-exact",
     "input": B(T(SBO, SINIR_SATIR), SIFIR_KES, [DIL("100", "0"), DIL(None, "1")], "0", 8),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(SINIR_SATIR, [
         ["0.00000000", "100.00000000", "100.00000000", "0.00000000", "0.00000000", "100.00000000"],
         ["0.00000000", "100.00000001", "100.00000001", "0.00000001", "0.00000000", "100.00000000"],
         ["0.00000000", "99.99999999", "99.99999999", "0.00000000", "0.00000000", "99.99999999"],
         ["0.00000000", "0.00000002", "100.00000001", "0.00000001", "0.00000000", "0.00000001"],
         ["0.00000000", "5.00000000", "105.00000000", "5.00000000", "0.00000000", "0.00000000"]]))},
    {"id": "upto-tight", "case": "boundary", "covers": ["bracket-boundary", "rates-not-monotonic", "upto-order"],
     "oracle": "upto-tight", "input": B(T(SBO, DAR_SATIR), SIFIR_KES, DAR_DIL, "0", 8),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(DAR_SATIR, [
         ["0.00000000", "10.00000000", "10.00000000", "0.00000002", "0.00000000", "9.99999998"],
         ["0.00000000", "0.00000001", "0.00000001", "0.00000001", "0.00000000", "0.00000000"],
         ["0.00000000", "5.00000000", "5.00000001", "0.00000001", "0.00000000", "4.99999999"],
         ["0.00000000", "0.00000001", "5.00000000", "0.00000000", "0.00000000", "0.00000001"]]))},
    {"id": "brackets-ten", "case": "boundary", "covers": ["brackets-count", "half-up-tie"], "oracle": "brackets-ten",
     "input": B(T(SBO, ON_SATIR), SIFIR_KES, ON_DIL, "0", 1),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(ON_SATIR, [
         ["0.0", "12.0", "12.0", "7.5", "0.0", "4.5"],
         ["0.0", "0.5", "9.0", "0.5", "0.0", "0.0"],
         ["0.0", "9.9", "9.9", "5.4", "0.0", "4.5"]]))},
    {"id": "brackets-eleven", "case": "invalid", "covers": ["brackets-count"], "oracle": "sozlesme",
     "input": B(T(SBO, ON_SATIR), SIFIR_KES, ONBIR_DIL, "0", 1)},
    {"id": "deductions-five", "case": "boundary", "covers": ["deductions-count", "half-up-tie", "rate-range"],
     "oracle": "deductions-five", "input": B(T(SBO, BES_SATIR), BES_KES, DUZ("0"), "0.001", 2),
     "expected": SONUC(SBO + ["d1", "d2", "d3", "d4", "d5"] + CIKIS, EK(BES_SATIR, [
         ["10.00", "20.00", "30.00", "40.00", "50.00", "850.00", "850.00", "0.00", "1.00", "849.00"],
         ["0.01", "0.01", "0.02", "0.02", "0.03", "0.41", "0.41", "0.00", "0.00", "0.41"]]))},
    {"id": "deductions-six", "case": "invalid", "covers": ["deductions-count"], "oracle": "sozlesme",
     "input": B(T(SBO, BES_SATIR), BES_KES + [KES("d6", "0.06")], DUZ("0"), "0.001", 2)},
    {"id": "deductions-empty", "case": "invalid", "covers": ["deductions-count"], "oracle": "sozlesme",
     "input": B(T(SBO, BES_SATIR), [], DUZ("0"), "0.001", 2)},
    {"id": "rate-one", "case": "boundary", "covers": ["negative-net", "non-negative-inputs", "rate-range"],
     "oracle": "rate-one", "input": B(T(SBO, BIR_SATIR), [KES("kesinti", "1")], DUZ("1"), "1", 2),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(BIR_SATIR, [
         ["100.00", "0.00", "50.00", "0.00", "100.00", "-100.00"],
         ["0.00", "0.00", "0.00", "0.00", "0.00", "0.00"],
         ["0.00", "0.00", "0.00", "0.00", "0.00", "0.00"]]))},
    {"id": "deduction-rate-over-one", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(SBO, BIR_SATIR), [KES("kesinti", "1.00000001")], DUZ("1"), "1", 2)},
    {"id": "stamp-rate-over-one", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(SBO, BIR_SATIR), [KES("kesinti", "1")], DUZ("1"), "1.00000001", 2)},
    {"id": "bracket-rate-negative", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(SBO, BIR_SATIR), [KES("kesinti", "1")], [DIL("100", "-0.00000001"), DIL(None, "1")], "1", 2)},
    {"id": "gross-precision", "case": "boundary",
     "covers": ["equal-decimal-forms", "gross-precision", "non-negative-inputs"], "oracle": "gross-precision",
     "input": HASSAS(HASSAS_SATIR),
     "expected": SONUC(SBO + ["sgk"] + CIKIS, EK(HASSAS_SATIR, [
         ["150.1", "850.4", "850.4", "170.1", "10.0", "670.3"],
         ["150.1", "850.4", "850.5", "170.1", "10.0", "670.3"],
         ["0.0", "0.1", "0.1", "0.0", "0.0", "0.1"]]))},
    {"id": "gross-extra-digit", "case": "invalid", "covers": ["gross-precision"], "oracle": "sozlesme",
     "input": O1([["C1", "2026-01", "30000", "0"], ["C4", "2026-01", "1000.255", "0"]])},
    {"id": "prior-extra-digit", "case": "invalid", "covers": ["gross-precision"], "oracle": "sozlesme",
     "input": O1([["C1", "2026-01", "30000", "0.005"]])},
    {"id": "gross-negative", "case": "invalid", "covers": ["non-negative-inputs"], "oracle": "sozlesme",
     "input": HASSAS(SAT(("1000.5", "0"), ("-0.1", "0")))},
    {"id": "base-zero", "case": "boundary", "covers": ["base-non-negative", "negative-net"], "oracle": "base-zero",
     "input": SIFIR(SIFIR_SATIR),
     "expected": SONUC(SBO + ["k1", "k2"] + CIKIS, EK(SIFIR_SATIR, [
         ["50.00", "50.00", "0.00", "0.00", "0.00", "1.00", "-1.00"],
         ["0.01", "0.01", "0.00", "0.00", "0.00", "0.00", "0.00"],
         ["0.02", "0.02", "0.00", "10.00", "0.00", "0.00", "0.00"]]))},
    {"id": "base-negative-by-rounding", "case": "invalid", "covers": ["base-non-negative"], "oracle": "sozlesme",
     "input": SIFIR(SAT(("100", "0"), ("0.01", "0")))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": BUYUK(BUYUK_SATIR),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(BUYUK_SATIR, [
         ["0", "1", N, "1", "0", "0"],
         ["0", N, N, YARIM_N, "0", NET_N]]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BUYUK(SAT(("1", N)))},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": O2([], ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(O2_SATIR, ondalik=-1)},
    {"id": "no-rows-bad-brackets", "case": "invalid", "covers": ["no-rows", "upto-order"], "oracle": "sozlesme",
     "input": O2([], dilimler=[DIL(None, "0.1"), DIL("100", "0.2")])},
    {"id": "upto-zero", "case": "invalid", "covers": ["upto-order"], "oracle": "sozlesme",
     "input": O1(dilimler=[DIL("0", "0.15"), DIL(None, "0.27")])},
    {"id": "upto-equal-forms", "case": "invalid", "covers": ["upto-order"], "oracle": "sozlesme",
     "input": O1(dilimler=[DIL("100000", "0.15"), DIL("100000.0", "0.20"), DIL(None, "0.27")])},
    {"id": "last-upto-string", "case": "invalid", "covers": ["upto-order"], "oracle": "sozlesme",
     "input": O1(dilimler=[DIL("100000", "0.15"), DIL("250000", "0.20"), DIL("500000", "0.27")])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-net"], "oracle": "half-up-tie",
     "input": B(T(SBO, YARI_SATIR), [KES("kesinti", "0.5")], DUZ("0.5"), "0.5", 0),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(YARI_SATIR, [
         ["1", "0", "0", "0", "1", "-1"],
         ["2", "1", "1", "1", "2", "-2"],
         ["2", "1", "2", "1", "2", "-2"]]))},
    {"id": "rates-not-monotonic", "case": "edge", "covers": ["bracket-boundary", "rates-not-monotonic"],
     "oracle": "rates-not-monotonic",
     "input": B(T(SBO, KARMA_SATIR), SIFIR_KES, [DIL("1000", "0.3"), DIL("2000", "0.1"), DIL(None, "0.2")], "0", 2),
     "expected": SONUC(SBO + ["kesinti"] + CIKIS, EK(KARMA_SATIR, [
         ["0.00", "2500.00", "2500.00", "500.00", "0.00", "2000.00"],
         ["0.00", "500.00", "1300.00", "90.00", "0.00", "410.00"],
         ["0.00", "1500.00", "3000.00", "250.00", "0.00", "1250.00"]]))},
    {"id": "duplicate-ids", "case": "edge", "covers": ["duplicate-ids"], "oracle": "duplicate-ids",
     "input": B(T(["kimlik", "brut", "onceki"], TEKRAR_SATIR), [KES("kesinti", "0.1")], DUZ("0.2"), "0", 0,
                kimlik="kimlik"),
     "expected": SONUC(["kimlik", "brut", "onceki", "kesinti"] + CIKIS, EK(TEKRAR_SATIR, [
         ["10", "90", "90", "18", "0", "72"],
         ["10", "90", "180", "18", "0", "72"],
         ["5", "45", "45", "9", "0", "36"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["capped-deductions", "exact-names"], "oracle": "exact-names",
     "input": B(T(AD_SUT, AD_SATIR), [KES("Kesinti", "0.2", "100")], DUZ("0.1"), "0.01", 2, kimlik="id",
                onceki=" ", kum="MATRAH", net="Net"),
     "expected": SONUC(AD_SUT + ["Kesinti", "matrah", "MATRAH", "gv", "dv", "Net"], EK(AD_SATIR, [
         ["20.00", "130.00", "130.00", "13.00", "1.50", "115.50"],
         ["10.00", "40.00", "50.50", "4.00", "0.50", "35.50"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": O1(ESIT_SATIR, kesintiler=[KES("sgk_isci", "0.140", "0120000.0"),
                                         KES("issizlik_isci", "00.01", "120000.00000000")],
                 dilimler=[DIL("0100000", "0.15000000"), DIL("250000.0", "0.2"), DIL(None, "0.27")],
                 damga="0.00750"),
     "expected": SONUC(O1_SUT + O1_CIK, EK(ESIT_SATIR, [
         ["4200.00", "300.00", "25500.00", "115500.00", "4600.00", "225.00", "20675.00"],
         ["16800.00", "1200.00", "132000.00", "132000.00", "21400.00", "1125.00", "109475.00"]]))},
    # adlar ve şema
    {"id": "deduction-name-is-output", "case": "invalid", "oracle": "sozlesme",
     "input": O1(kesintiler=[KES("net", "0.14", "120000")], net="net")},
    {"id": "deduction-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": O1(kesintiler=[KES("sgk_isci", "0.14", "120000"), KES("ay", "0.01", "120000")])},
    {"id": "deduction-names-same", "case": "invalid", "oracle": "sozlesme",
     "input": O1(kesintiler=[KES("sgk_isci", "0.14", "120000"), KES("sgk_isci", "0.01", "120000")])},
    {"id": "id-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["C1", "2026-01", "30000", "0"], ["", "2026-02", "30000", "25500"]])},
    {"id": "ceiling-missing", "case": "invalid", "oracle": "sozlesme",
     "input": O1(kesintiler=[KES("sgk_isci", "0.14", "120000"), {"name": "issizlik_isci", "rate": "0.01"}])},
]
