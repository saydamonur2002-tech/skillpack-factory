from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "concrete-mix-quantities"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute cement, water, fine and coarse aggregate masses per cubic metre of concrete with the absolute "
            "volume method, exactly, and append them as four columns of the shared table. Use it for mix designs.")
GOVDE = (
    "Her satırda (bir karışım) 1 m³ beton için su miktarı, su/çimento oranı, hava içeriği, özgül ağırlıklar ve "
    "iri agrega miktarından mutlak hacim yöntemiyle çimento, su, ince agrega ve iri agrega miktarlarını (kg/m³) "
    "hesaplar ve `cement_kg`, `water_kg`, `fine_aggregate_kg`, `coarse_aggregate_kg` sütunlarını bu sırayla "
    "tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez. Kaynak: mutlak hacim yönteminin "
    "tanımı (US Bureau of Reclamation, Concrete Manual; FHWA-HIF-07-004). ACI 211.1 ve TS EN 206 tabloları "
    "alınmaz; su, oran, hava ve iri agrega miktarı girdidir.\n\n"
    "Girdi: `table`, yedi sütun adı (`water_column` W kg, `wc_ratio_column` R, `air_content_column` A hacimce %, "
    "`cement_sg_column` G_ç, `fine_sg_column` G_i, `coarse_sg_column` G_ir, `coarse_mass_column` M_ir kg), "
    "`water_density` ρ_s (kg/m³, ondalık metin) ve `decimals` (0–8 tam sayı); hepsi zorunlu, başka alan yok.\n\n"
    "- Hesap: M_ç = W / R; V_ç = M_ç / (G_ç × ρ_s); V_su = W / ρ_s; V_hava = A / 100; V_ir = M_ir / (G_ir × ρ_s); "
    "V_ince = 1 − V_ç − V_su − V_hava − V_ir; M_ince = V_ince × G_i × ρ_s. Su ve iri agrega çıkışları girdideki "
    "W ve M_ir değerleridir.\n"
    "- Aralıklar: W, R, G_ç, G_i, G_ir, M_ir > 0; A ≥ 0; ρ_s > 0 (satır olmasa da). V_ince ≤ 0 (eşitlik dahil) "
    "olan tek satır bütün girdiyi geçersiz yapar.\n"
    "- Hesap kesindir; her çıkış kesin değerinden bir kez `decimals` kesir basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok). Yuvarlanmış ince "
    "agrega `0` ya da `0.0` olabilir. Yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi "
    "geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfır geçerli; `-0` sıfırdır) "
    "adı geçen yedi sütunun hücrelerine ve `water_density`'ye uygulanır; adı geçmeyen sütunlar denetlenmez.\n\n"
    "Önkoşullar: yedi ad tabloda vardır ve birbirinden farklıdır (birebir, harf duyarlı eşleşme); dört çıkış adı "
    "tabloda yoktur; her satır başlık genişliğindedir. Kurala uymayan tek bir hücre, alan ya da satır bütün "
    "girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız dört sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "water_column", "wc_ratio_column", "air_content_column", "cement_sg_column",
                 "fine_sg_column", "coarse_sg_column", "coarse_mass_column", "water_density", "decimals"],
    "description": "Karışım tablosu, yedi girdi sütununun adları, suyun yoğunluğu (kg/m³) ve kesir basamağı.",
    "properties": {
        "table": TABLO, "water_column": SUTUN_ADI, "wc_ratio_column": SUTUN_ADI, "air_content_column": SUTUN_ADI,
        "cement_sg_column": SUTUN_ADI, "fine_sg_column": SUTUN_ADI, "coarse_sg_column": SUTUN_ADI,
        "coarse_mass_column": SUTUN_ADI,
        "water_density": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["custom-water-density", "passthrough-columns", "typical-mixes"]
SINIRLAR = ["air-range", "decimals-range", "fine-volume-zero", "fraction-digits-max", "integer-digits-max",
            "no-rows", "positive-inputs", "water-density-positive"]
UCLAR = ["decimal-forms", "duplicate-rows", "half-up-tie", "high-wc-ratio", "name-matching", "not-a-tie"]
KAPSAM = {
    "typical-mixes": "İki karışım, ρ_s 1000, `decimals` 1 ve 0: tam sonuçlu ve sonsuz ondalıklı ince agrega.",
    "custom-water-density": "ρ_s 998: bütün mutlak hacimler aynı ρ_s ile; ince agrega 722.904 ve 591.708.",
    "passthrough-columns": "Adı geçen sütunlar karışık sırada; adı geçmeyen sütunlarda boş, `abc`, `1e3` hücreler "
                           "denetlenmeden aynen taşınır.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fine-volume-zero": "V_ince = 0 ve V_ince < 0 INVALID_INPUT (aynı tablodaki geçerli satır da yazılmaz); "
                        "V_ince = 4·10^-12 ve 10^-10 geçerli, ince agrega `0` yazılır.",
    "air-range": "Hava `0`, `-0` ve `0.00000001` geçerli; `24.99999999` V_ince 10^-10 bırakır (`0.00000024`); "
                 "`-0.00000001` INVALID_INPUT.",
    "positive-inputs": "W, M_ir, G_i `0.00000001` geçerli; W `0`, R `-0`, G_ç `0`, G_i `0`, G_ir `0`, M_ir `0` "
                       "INVALID_INPUT.",
    "water-density-positive": "ρ_s `0.00000002` geçerli (en küçük geçerli değerlerle); `0` satırlı tabloda, sayı "
                              "tipi `1000` satırsız tabloda INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı hücreler ve sonuçlar geçerli (7.5·10^31 − 1.5 tam yarıda yukarı); "
                          "çimento 3·10^32 ve yuvarlamayla 10^32'ye ulaşan iri agrega INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; 9 kesir basamaklı oran hücresi INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; sayı tipi ρ_s ve tabloda olmayan sütun adı yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 427.5 → `428` (0 basamak), 666.25 → `666.3`, 213.75 → `213.8`, "
                   "998.5 → `999`.",
    "not-a-tie": "Yarıya 10^-8 yakın W ve ince agrega: 100.04999999 → `100.0`, 100.05000001 → `100.1`; "
                 "1116.50000003… → `1117`, 1116.49999996… → `1116`.",
    "high-wc-ratio": "Oranın üst sınırı yok: R = 100 → çimento 1.8 → `2`.",
    "decimal-forms": "`0150.0`, `0.50`, `-0`, `3.000`, `02.40`, `1250.00000000`, ρ_s `01000.0` sayısal değeriyle "
                     "hesaplanır; hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı hesaplanır; yinelenen satır hata değildir.",
    "name-matching": "`Su` ile `su` ayrı sütun; yalnız boşluk olan ad (` `) parametre olarak eşlenir; "
                     "`Cement_kg` çakışma sayılmaz ve aynen taşınır; `İri` adı birebir eşlenir.",
}
ORNEK_GECERLI = "typical-mixes"
ORNEK_GECERSIZ = "fine-volume-zero"
OGRETI = ("Mutlak hacim yönteminde 1 m³ beton, çimento, su, hava, ince ve iri agrega mutlak hacimlerinin "
          "toplamıdır; bir bileşenin hacmi kütle / (özgül ağırlık × suyun yoğunluğu). Çimento su/oran ile, ince "
          "agrega kalan hacimden bulunur; kalan hacim sıfır ya da eksiyse karışım geçersizdir. Dört çıkış kesin "
          "değerlerinden bağımsız olarak, tam yarıda sıfırdan uzağa, bir kez yuvarlanır.")
KAYNAK = ("Mutlak hacim yöntemi: US Bureau of Reclamation, Concrete Manual ve FHWA, Integrated Materials and "
          "Construction Practices for Concrete Pavement (FHWA-HIF-07-004), ABD hükümeti yayınları; yalnız tanım ve "
          "formül. Beklenen sonuçlar beceri koşusundan önce elle (kesir hesabı ve uzun bölme) hesaplandı; ayrıca "
          "yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer ve yarım farkı karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı (KUDÜS, beceri kodu görülmeden). Her satır için: M_ç = W / R; V_ç = M_ç / (G_ç × ρ_s);
V_su = W / ρ_s; V_hava = A / 100; V_ir = M_ir / (G_ir × ρ_s); V_ince = 1 − V_ç − V_su − V_hava − V_ir;
M_ince = V_ince × G_i × ρ_s. Çıkış sırası çimento, su, ince, iri; her biri kesin değerden bir kez half_up.
Satırlar aksi yazılmadıkça (W, R, A, G_ç, G_i, G_ir, M_ir) sırasıyla verilir.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunları sınayan vektör yok):
- Sözleşme yalnız ince agreganın yuvarlanmış `0` yazılabileceğini söyler; çimento, su ya da iri agreganın
  `decimals` 0 ile `0`'a yuvarlanması (ör. W = 0.00000001) hakkında sessizdir. Bu nedenle küçük W/M_ir
  vektörleri `decimals` 8 ile yazıldı.
- Ondalık metin desenine uyan ama çok büyük oran (R = 32 dokuz) çimentoyu `0`'a yuvarlar; aynı sessiz nokta.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`,
  `2` olur ve girdi geçerli hâle gelir. Sözleşmedeki `1.0` geçersizliği bu nedenle vektörle sınanmadı.
- Hata öncelikleri ve hangi kuralın önce denetlendiği tek hata kodu olduğundan sonucu değiştirmez.

## typical-mixes
Sözleşme Örnek 1, decimals 1, ρ_s 1000.
K1 (180, 0.45, 2, 3.15, 2.65, 2.70, 1100): M_ç = 400 → 400.0. V_ç = 400/3150 = 8/63; V_su = 0.18; V_hava = 0.02;
V_ir = 1100/2700 = 11/27; V_ince = 1 − 8/63 − 9/50 − 1/50 − 11/27 = 251/945; M_ince = 251/945 × 2650 =
133030/189 = 703.8624… → 703.9. Su 180.0, iri 1100.0.
K2 (160, 0.5, 4, 3, 2.5, 2.5, 1000): M_ç = 320 → 320.0; V_ç = 320/3000 = 8/75; V_su = 0.16; V_hava = 0.04;
V_ir = 0.4; V_ince = 22/75; M_ince = 22/75 × 2500 = 2200/3 = 733.333… → 733.3. Su 160.0, iri 1000.0.

Sözleşme Örnek 2, decimals 0 (example-two): M1 (171, 0.4, 2, 3, 2.5, 2.5, 1000): M_ç = 427.5 tam yarı → 428;
V_ç = 0.1425; V_su = 0.171; V_hava = 0.02; V_ir = 0.4; V_ince = 0.2665; M_ince = 666.25 → 666; su 171, iri 1000.
M2 (185, 0.42, 1.5, 3.1, 2.6, 2.7, 1050): M_ç = 9250/21 = 440.476… → 440; V_ince = 2627/9765; M_ince =
1366040/1953 = 699.457… → 699; su 185, iri 1050. `not` sütunundaki boş hücre denetlenmez.

## custom-water-density
ρ_s = 998, decimals 2.
R1 (180, 0.5, 2, 3, 2.6, 2.5, 1000): M_ç = 360. V_ç = 360/2994 = 60/499; V_su = 180/998 = 90/499;
V_ir = 1000/2495 = 200/499; V_hava = 1/50. V_ince = 1 − 350/499 − 1/50 = 149/499 − 1/50 = 6951/24950.
M_ince = 6951/24950 × 2.6 × 998 = 6951 × 2.6 / 25 = 18072.6 / 25 = 722.904 → 722.90. Çıkış 360.00, 180.00,
722.90, 1000.00.
R2 (200, 0.4, 1.5, 3.2, 2.6, 2.5, 998): M_ç = 500. V_ç = 500/(3.2 × 998) = 156.25/998; V_su = 200/998;
V_ir = 998/(2.5 × 998) = 0.4; V_hava = 0.015. V_ince = 0.585 − 356.25/998. M_ince = 2.6 × (0.585 × 998 − 356.25)
= 2.6 × (583.83 − 356.25) = 2.6 × 227.58 = 591.708 → 591.71. Çıkış 500.00, 200.00, 591.71, 998.00.

## passthrough-columns
Sütunlar sira, Mir, not, Gir, W, Gi, R, Gc, A, bos (adı geçenler karışık sırada); decimals 2, ρ_s 1000.
P1: W 150, R 0.5, A 0, Gc 3, Gi 2.4, Gir 2.5, Mir 1250 → M_ç = 300; V_ç = 0.1; V_su = 0.15; V_hava = 0;
V_ir = 0.5; V_ince = 0.25; M_ince = 0.25 × 2400 = 600 → 300.00, 150.00, 600.00, 1250.00.
P2: W 165, R 0.55, A 1, Gc 3.0, Gi 2.6, Gir 2.75, Mir 1100 → M_ç = 300; V_ç = 0.1; V_su = 0.165; V_hava = 0.01;
V_ir = 1100/2750 = 0.4; V_ince = 0.325; M_ince = 0.325 × 2600 = 845 → 300.00, 165.00, 845.00, 1100.00.
not (`abc`, boş) ve bos (`-`, `1e3`) denetlenmez, aynen taşınır.

## decimals-range
decimals 8, Örnek 1 satırları: K1 → 400.00000000, 180.00000000, 133030/189 = 703.86243386|2433… →
703.86243386, 1100.00000000. K2 → 320.00000000, 160.00000000, 2200/3 = 733.33333333|33… → 733.33333333,
1000.00000000. decimals 0 example-two vektöründe (noktasız). decimals 9 ve -1 → INVALID_INPUT.

## fine-volume-zero
Sözleşme Örnek 4: S (180, 0.5, 2, 3, 2.65, 2.5, 1700): V_ç = 0.12, V_su = 0.18, V_hava = 0.02, V_ir = 0.68 →
V_ince = 0 → INVALID_INPUT (önündeki geçerli K1 satırı da yazılmaz). N (200, 0.3, 5, 3.15, 2.65, 2.7, 1500):
V_ince = 1 − 0.211640… − 0.2 − 0.05 − 0.555555… = −13/756 < 0 → INVALID_INPUT.
Hemen içi, decimals 0: T (180, 0.5, 2, 3, 2.65, 2.5, 1699.99999999): V_ir = 0.679999999996 → V_ince = 4·10^-12 =
1/250000000000; M_ince = 4·10^-12 × 2650 = 1.06·10^-8 → 0. Çimento 360, su 180, iri 1699.99999999 → 1700.
U (150, 0.5, 24.99999999, 3, 2.4, 2.5, 1250): V_ince = 0.25 − 0.2499999999 = 10^-10; M_ince = 2.4·10^-7 → 0.
Çimento 300, su 150, iri 1250.

## air-range
decimals 8, taban (150, 0.5, A, 3, 2.4, 2.5, 1250): V_ç + V_su + V_ir = 0.1 + 0.15 + 0.5 = 0.75;
M_ince = (0.25 − A/100) × 2400. A `0` → 600.00000000; A `-0` → 600.00000000; A `0.00000001` → 600 − 2.4·10^-7 =
599.99999976; A `24.99999999` → 2.4·10^-7 → 0.00000024. Çimento 300.00000000, su 150.00000000,
iri 1250.00000000. A `-0.00000001` → INVALID_INPUT (A ≥ 0).

## positive-inputs
decimals 8, ρ_s 1000: (0.00000001, 1, 0, 1, 0.00000001, 1, 0.00000001): M_ç = 0.00000001;
V_ç = V_su = V_ir = 10^-11; V_ince = 1 − 3·10^-11; M_ince = (1 − 3·10^-11) × 10^-8 × 1000 = 10^-5 − 3·10^-16 =
0.00000999… (8. basamaktan sonra 9 gelir) → 0.00001000. Çıkış 0.00000001, 0.00000001, 0.00001000,
0.00000001. Hemen dışı (her biri tek hata, K1 tabanında): W `0`, R `-0`, G_ç `0`, G_i `0`, G_ir `0`, M_ir `0`
→ INVALID_INPUT.

## water-density-positive
ρ_s `0.00000002`, decimals 8: (0.00000001, 1, 0, 100, 1, 100, 0.00000001): V_ç = 10^-8 / (100 × 2·10^-8) =
0.005; V_su = 0.5; V_ir = 0.005; V_ince = 0.49; M_ince = 0.49 × 2·10^-8 = 9.8·10^-9 → 0.00000001. Çıkış dört
kez 0.00000001. ρ_s `0` (satırlı) → INVALID_INPUT. Not: ρ_s = 0.00000001 her zaman V_su ≥ 1 verir (W ≥ 10^-8),
bu yüzden geçerli en küçük örnek 0.00000002'dir.

## integer-digits-max
ρ_s = 9·10^31 (`9` ve 31 sıfır), decimals 0. W = 3·10^31.
I1 (3·10^31, 1, 0, 3, 1.5, 1, 1): M_ç = 3·10^31 (32 basamak); V_ç = 1/9; V_su = 1/3; V_ir = 1/(9·10^31);
V_ince = 5/9 − 1/(9·10^31); M_ince = 1.5 × (5·10^31 − 1) = 7.5·10^31 − 1.5 = 74999…998.5 (32 basamak) tam yarı →
74999999999999999999999999999999. Su 3·10^31, iri 1.
I2 (3·10^31, 1, 0, 3, 1.5, 10, 32 dokuz.4): V_ir = (10^32 − 0.6)/(9·10^32); V_ince = 4/9 + 0.6/(9·10^32);
M_ince = 1.5 × (4·10^31 + 0.06) = 6·10^31 + 0.09 → 60000000000000000000000000000000. İri 32 dokuz.4 → 32 dokuz.
Hemen dışı: R 0.1 ve G_ç 30 → M_ç = 3·10^32 (33 basamak; V_ç yine 1/9, V_ince > 0) → INVALID_INPUT.
ρ_s 1000, decimals 0, (180, 0.5, 2, 3, 2.5, 10^31, 32 dokuz.5): V_ir ≈ 0.01, V_ince ≈ 0.67 > 0; iri 32 dokuz.5
→ half_up → 10^32 → INVALID_INPUT (yuvarlamayla 10^32).

## fraction-digits-max
8 kesir basamaklı hücreler positive-inputs, air-range ve fine-volume-zero vektörlerinde geçerli. Oran
`0.450000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 2 sütunları, rows [] → 13 sütun (dört ek ad), rows []. Satırsızken ρ_s sayı tipi 1000 ve tabloda olmayan
`coarse_mass_column` → INVALID_INPUT.

## half-up-tie
decimals 1, ρ_s 1000. M1 (171, 0.4, 2, 3, 2.5, 2.5, 1000): 427.5 → 427.5; su 171.0; M_ince 666.25 tam yarı →
666.3 (half_even 666.2 olurdu); iri 1000.0. H2 (171, 0.8, 2, 3, 2.5, 2.5, 1000): M_ç = 213.75 → 213.8;
V_ç = 0.07125; V_ince = 1 − 0.07125 − 0.171 − 0.02 − 0.4 = 0.33775; M_ince = 844.375 → 844.4.

## not-a-tie
(W, 1, 2, 3, 2.5, 2.5, 1000), ρ_s 1000: V_ç + V_su = 4W/3000; V_ince = 0.58 − 4W/3000;
M_ince = 1450 − 10W/3.
W = 100.04999999: M_ince = 1450 − 333.4999999666… = 1116.5000000333…; W = 100.05000001: M_ince =
1116.4999999666….
decimals 1: çimento ve su 100.0 ve 100.1 (yarının altı/üstü); ince 1116.5 ve 1116.5; iri 1000.0.
decimals 0 (not-a-tie-integer): çimento ve su 100 ve 100; ince 1117 ve 1116 (kesin V_ince ile); iri 1000.

## high-wc-ratio
decimals 0: (180, 100, 2, 3, 2.5, 2.5, 1000): M_ç = 1.8 → 2; V_ç = 0.0006; V_ince = 1 − 0.0006 − 0.18 − 0.02 −
0.4 = 0.3994; M_ince = 998.5 tam yarı → 999. Su 180, iri 1000.

## decimal-forms
decimals 2, ρ_s `01000.0` = 1000. D1 (`0150.0`, `0.50`, `-0`, `3.000`, `02.40`, `2.5`, `1250.00000000`) =
(150, 0.5, 0, 3, 2.4, 2.5, 1250) → 300.00, 150.00, 600.00, 1250.00. Aynı değerli düz yazım D2 satırı
(150, 0.5, 0, 3, 2.4, 2.5, 1250) birebir iki kez → her biri 300.00, 150.00, 600.00, 1250.00 (yinelenen satır hata
değil). Hücreler olduğu gibi taşınır.

## name-matching
Sütunlar `Su`, `su`, ` `, `hava`, `gc`, `gi`, `gir`, `İri`, `Cement_kg`; water_column `su`, wc_ratio_column ` `,
coarse_mass_column `İri`. Satır: Su 999 (kullanılmaz; kullanılsaydı V_su = 0.999 ile V_ince < 0 olurdu),
su 150, ` ` 0.5, hava 0, gc 3, gi 2.4, gir 2.5, İri 1250, Cement_kg `eski` → 300.00, 150.00, 600.00, 1250.00
(decimals 2). `Cement_kg` aynen taşınır, çakışma değildir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S1 = ["karisim", "su", "wc", "hava", "gc", "gi", "gir", "iri"]
S2 = ["id", "not", "W", "R", "A", "Gc", "Gi", "Gir", "Mir"]
S3 = ["id", "W", "R", "A", "Gc", "Gi", "Gir", "Mir"]
EK = ["cement_kg", "water_kg", "fine_aggregate_kg", "coarse_aggregate_kg"]


def B(tablo, ondalik, yogunluk="1000", su="su", wc="wc", hava="hava", gc="gc", gi="gi", gir="gir", iri="iri"):
    return {"table": tablo, "water_column": su, "wc_ratio_column": wc, "air_content_column": hava,
            "cement_sg_column": gc, "fine_sg_column": gi, "coarse_sg_column": gir, "coarse_mass_column": iri,
            "water_density": yogunluk, "decimals": ondalik}


def B2(tablo, ondalik, yogunluk="1000"):
    return B(tablo, ondalik, yogunluk, "W", "R", "A", "Gc", "Gi", "Gir", "Mir")


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(sutunlar + EK, [s + r for s, r in zip(satirlar, sonuclar)])}


K1 = ["K1", "180", "0.45", "2", "3.15", "2.65", "2.70", "1100"]
K2 = ["K2", "160", "0.5", "4", "3", "2.5", "2.5", "1000"]
ORNEK1 = [K1, K2]
ORNEK2 = [["M1", "", "171", "0.4", "2", "3", "2.5", "2.5", "1000"],
          ["M2", "deneme", "185", "0.42", "1.5", "3.1", "2.6", "2.7", "1050"]]
OZEL = [["R1", "180", "0.5", "2", "3", "2.6", "2.5", "1000"], ["R2", "200", "0.4", "1.5", "3.2", "2.6", "2.5", "998"]]
SP = ["sira", "Mir", "not", "Gir", "W", "Gi", "R", "Gc", "A", "bos"]
TASI = [["1", "1250", "abc", "2.5", "150", "2.4", "0.5", "3", "0", "-"],
        ["2", "1100", "", "2.75", "165", "2.6", "0.55", "3.0", "1", "1e3"]]
INCE = [["T", "180", "0.5", "2", "3", "2.65", "2.5", "1699.99999999"],
        ["U", "150", "0.5", "24.99999999", "3", "2.4", "2.5", "1250"]]
HAVA = [[f"A{i}", "150", "0.5", a, "3", "2.4", "2.5", "1250"]
        for i, a in enumerate(["0", "-0", "0.00000001", "24.99999999"], 1)]
OTUZ_IKI = "9" * 32
RHO = "9" + "0" * 31
W31 = "3" + "0" * 31
BUYUK = [["I1", W31, "1", "0", "3", "1.5", "1", "1"], ["I2", W31, "1", "0", "3", "1.5", "10", OTUZ_IKI + ".4"]]
YARI = [["M1", "171", "0.4", "2", "3", "2.5", "2.5", "1000"], ["H2", "171", "0.8", "2", "3", "2.5", "2.5", "1000"]]
YAKIN = [["Y1", "100.04999999", "1", "2", "3", "2.5", "2.5", "1000"],
         ["Y2", "100.05000001", "1", "2", "3", "2.5", "2.5", "1000"]]
BICIM = [["D1", "0150.0", "0.50", "-0", "3.000", "02.40", "2.5", "1250.00000000"],
         ["D2", "150", "0.5", "0", "3", "2.4", "2.5", "1250"],
         ["D2", "150", "0.5", "0", "3", "2.4", "2.5", "1250"]]
ADLAR = ["Su", "su", " ", "hava", "gc", "gi", "gir", "İri", "Cement_kg"]
AD_SATIR = [["999", "150", "0.5", "0", "3", "2.4", "2.5", "1250", "eski"]]
TAKIM = ["300.00", "150.00", "600.00", "1250.00"]


def K1_ILE(**degis):
    """K1 satırında tek hücreyi değiştirir (sütun adına göre)."""
    satir = list(K1)
    for ad, deger in degis.items():
        satir[S1.index(ad)] = deger
    return [satir]


VEKTORLER = [
    # bölümler
    {"id": "typical-mixes", "case": "typical", "covers": ["typical-mixes"], "oracle": "typical-mixes",
     "input": B(T(S1, ORNEK1), 1),
     "expected": SONUC(S1, ORNEK1, [["400.0", "180.0", "703.9", "1100.0"], ["320.0", "160.0", "733.3", "1000.0"]])},
    {"id": "example-two", "case": "typical", "covers": ["decimals-range", "half-up-tie", "passthrough-columns",
                                                        "typical-mixes"],
     "oracle": "typical-mixes", "input": B2(T(S2, ORNEK2), 0),
     "expected": SONUC(S2, ORNEK2, [["428", "171", "666", "1000"], ["440", "185", "699", "1050"]])},
    {"id": "custom-water-density", "case": "typical", "covers": ["custom-water-density"],
     "oracle": "custom-water-density", "input": B(T(S1, OZEL), 2, "998"),
     "expected": SONUC(S1, OZEL, [["360.00", "180.00", "722.90", "1000.00"],
                                  ["500.00", "200.00", "591.71", "998.00"]])},
    {"id": "passthrough-columns", "case": "typical", "covers": ["passthrough-columns"],
     "oracle": "passthrough-columns", "input": B2(T(SP, TASI), 2),
     "expected": SONUC(SP, TASI, [TAKIM, ["300.00", "165.00", "845.00", "1100.00"]])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(S1, ORNEK1), 8),
     "expected": SONUC(S1, ORNEK1, [["400.00000000", "180.00000000", "703.86243386", "1100.00000000"],
                                    ["320.00000000", "160.00000000", "733.33333333", "1000.00000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(S1, [K1]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(S1, [K1]), -1)},
    {"id": "fine-volume-zero", "case": "invalid", "covers": ["fine-volume-zero"], "oracle": "sozlesme",
     "input": B(T(S1, [K1, ["S", "180", "0.5", "2", "3", "2.65", "2.5", "1700"]]), 1)},
    {"id": "fine-volume-negative", "case": "invalid", "covers": ["fine-volume-zero"], "oracle": "sozlesme",
     "input": B(T(S1, [["N", "200", "0.3", "5", "3.15", "2.65", "2.7", "1500"]]), 1)},
    {"id": "fine-volume-tiny", "case": "boundary", "covers": ["air-range", "fine-volume-zero",
                                                              "fraction-digits-max"],
     "oracle": "fine-volume-zero", "input": B(T(S1, INCE), 0),
     "expected": SONUC(S1, INCE, [["360", "180", "0", "1700"], ["300", "150", "0", "1250"]])},
    {"id": "air-zero", "case": "boundary", "covers": ["air-range", "fine-volume-zero"], "oracle": "air-range",
     "input": B(T(S1, HAVA), 8),
     "expected": SONUC(S1, HAVA, [["300.00000000", "150.00000000", m, "1250.00000000"]
                                  for m in ["600.00000000", "600.00000000", "599.99999976", "0.00000024"]])},
    {"id": "air-negative", "case": "invalid", "covers": ["air-range"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(hava="-0.00000001")), 1)},
    {"id": "positive-minimum", "case": "boundary", "covers": ["fraction-digits-max", "positive-inputs"],
     "oracle": "positive-inputs",
     "input": B(T(S1, [["P", "0.00000001", "1", "0", "1", "0.00000001", "1", "0.00000001"]]), 8),
     "expected": SONUC(S1, [["P", "0.00000001", "1", "0", "1", "0.00000001", "1", "0.00000001"]],
                       [["0.00000001", "0.00000001", "0.00001000", "0.00000001"]])},
    {"id": "water-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(su="0")), 1)},
    {"id": "wc-negative-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(wc="-0")), 1)},
    {"id": "cement-sg-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(gc="0")), 1)},
    {"id": "fine-sg-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(gi="0")), 1)},
    {"id": "coarse-sg-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(gir="0")), 1)},
    {"id": "coarse-mass-zero", "case": "invalid", "covers": ["positive-inputs"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(iri="0")), 1)},
    {"id": "water-density-small", "case": "boundary", "covers": ["positive-inputs", "water-density-positive"],
     "oracle": "water-density-positive",
     "input": B(T(S1, [["Q", "0.00000001", "1", "0", "100", "1", "100", "0.00000001"]]), 8, "0.00000002"),
     "expected": SONUC(S1, [["Q", "0.00000001", "1", "0", "100", "1", "100", "0.00000001"]],
                       [["0.00000001", "0.00000001", "0.00000001", "0.00000001"]])},
    {"id": "water-density-zero", "case": "invalid", "covers": ["water-density-positive"], "oracle": "sozlesme",
     "input": B(T(S1, ORNEK1), 1, "0")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(S1, BUYUK), 0, RHO),
     "expected": SONUC(S1, BUYUK, [[W31, W31, "7" + "4" + "9" * 30, "1"], [W31, W31, "6" + "0" * 31, OTUZ_IKI]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(S1, [["O", W31, "0.1", "0", "30", "1.5", "1", "1"]]), 0, RHO)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme",
     "input": B(T(S1, [["O", "180", "0.5", "2", "3", "2.5", "1" + "0" * 31, OTUZ_IKI + ".5"]]), 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(S1, K1_ILE(wc="0.450000001")), 1)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B2(T(S2, []), 0), "expected": {"table": T(S2 + EK, [])}},
    {"id": "no-rows-numeric-density", "case": "invalid", "covers": ["no-rows", "water-density-positive"],
     "oracle": "sozlesme", "input": B2(T(S2, []), 0, 1000)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(S2, []), 0, "1000", "W", "R", "A", "Gc", "Gi", "Gir", "iri")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B2(T(S3, YARI), 1),
     "expected": SONUC(S3, YARI, [["427.5", "171.0", "666.3", "1000.0"], ["213.8", "171.0", "844.4", "1000.0"]])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B2(T(S3, YAKIN), 1),
     "expected": SONUC(S3, YAKIN, [["100.0", "100.0", "1116.5", "1000.0"], ["100.1", "100.1", "1116.5", "1000.0"]])},
    {"id": "not-a-tie-integer", "case": "edge", "covers": ["decimals-range", "not-a-tie"], "oracle": "not-a-tie",
     "input": B2(T(S3, YAKIN), 0),
     "expected": SONUC(S3, YAKIN, [["100", "100", "1117", "1000"], ["100", "100", "1116", "1000"]])},
    {"id": "high-wc-ratio", "case": "edge", "covers": ["half-up-tie", "high-wc-ratio"], "oracle": "high-wc-ratio",
     "input": B2(T(S3, [["Z", "180", "100", "2", "3", "2.5", "2.5", "1000"]]), 0),
     "expected": SONUC(S3, [["Z", "180", "100", "2", "3", "2.5", "2.5", "1000"]], [["2", "180", "999", "1000"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "duplicate-rows"], "oracle": "decimal-forms",
     "input": B2(T(S3, BICIM), 2, "01000.0"),
     "expected": SONUC(S3, BICIM, [TAKIM, TAKIM, TAKIM])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(ADLAR, AD_SATIR), 2, "1000", "su", " ", "hava", "gc", "gi", "gir", "İri"),
     "expected": SONUC(ADLAR, AD_SATIR, [TAKIM])},
    # önkoşullar ve şema
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": B(T(S1, K1_ILE(su="")), 1)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, ORNEK1), 1, gir="gi")},
    {"id": "case-mismatch-name", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1, ORNEK1), 1, su="Su")},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S1 + ["cement_kg"], [K1 + ["x"]]), 1)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(S1, ORNEK1), 1).items() if k != "water_density"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(S1, ORNEK1), 1), "volume": "1"}},
]
