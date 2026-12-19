from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "acid-base-interpret"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Classify the primary acid-base disorder of each blood gas row from pH, pCO2 and HCO3 with a fixed "
            "decision table and append the expected compensation range and where the measured value falls.")
GOVDE = (
    "Her satırda pH, pCO2 (mmHg) ve HCO3 (mmol/L) değerlerinden birincil asit-baz bozukluğu sınıfını sabit bir "
    "karar tablosuyla belirler; bu sınıf için yaygın kompanzasyon kuralının beklediği aralığı ve ölçülen değerin "
    "bu aralığa göre yerini dört yeni sütun olarak (`class_column`, `expected_low_column`, "
    "`expected_high_column`, `compensation_column`) tablonun sonuna bu sırayla ekler. Diğer sütunlar, satır "
    "sırası ve sayısı değişmez. Bu beceri tıbbi tanı, klinik karar, kan gazı sonucunun onayı ya da tedavi önerisi "
    "değildir; yalnız verilen üç sayıya karar tablosunu ve aritmetiği uygular.\n\n"
    "Girdi: `table`, `ph_column`, `pco2_column`, `hco3_column`, `chronicity_column`, `acute_label`, "
    "`chronic_label`, `class_column`, `expected_low_column`, `expected_high_column`, `compensation_column`, "
    "`decimals` (0–4 JSON tam sayısı); on ikisi zorunlu, başka alan yok.\n\n"
    "- Sütun adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma ve Unicode normalleştirme yok). "
    "`ph_column`, `pco2_column`, `hco3_column`, `chronicity_column` tabloda var ve dördü farklı; dört yeni sütun "
    "adı tabloda yok ve dördü farklı.\n"
    "- pH, pCO2, HCO3 hücreleri her satırda ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, "
    "baştaki sıfırlar geçerli) ve > 0. `0`, `-0`, negatif, boş, boşluklu, `+`, `.5`, `5.`, üs ve virgül "
    "geçersiz. Fizyolojik üst sınır denetlenmez; birim dönüşümü yoktur.\n"
    "- Normal aralıklar (iki uç dahil, kesin değerle): pH 7.35–7.45, pCO2 35–45, HCO3 22–26.\n"
    "- Karar tablosu (ilk sağlanan): pH düşük: pCO2 yüksek ve HCO3 düşük → `mixed_or_undetermined`; pCO2 yüksek "
    "→ `respiratory_acidosis`; HCO3 düşük → `metabolic_acidosis`; değilse `mixed_or_undetermined`. pH yüksek: "
    "pCO2 düşük ve HCO3 yüksek → `mixed_or_undetermined`; pCO2 düşük → `respiratory_alkalosis`; HCO3 yüksek → "
    "`metabolic_alkalosis`; değilse `mixed_or_undetermined`. pH normal: ikisi de normal → `normal`, değilse "
    "`mixed_or_undetermined`.\n"
    "- Beklenen merkez m (kesin kesir), aralık [m − 2, m + 2]: metabolik asidoz 3/2 × HCO3 + 8 (pCO2 ölçülür); "
    "metabolik alkaloz 40 + 7/10 × (HCO3 − 24) (pCO2); solunumsal asidoz 24 + k × (pCO2 − 40) / 10, akut k = 1, "
    "kronik k = 7/2 (HCO3); solunumsal alkaloz 24 − k × (40 − pCO2) / 10, akut k = 2, kronik k = 5 (HCO3).\n"
    "- Kroniklik hücresi yalnız solunumsal sınıflı satırlarda okunur ve `acute_label` ya da `chronic_label` ile "
    "birebir eşit olmalıdır; diğer satırlarda denetlenmez. İki etiket boş olmayan, birbirinden farklı metinlerdir.\n"
    "- `compensation_column`: kesin sınırlarla m − 2 ≤ ölçülen ≤ m + 2 ise `expected`, altındaysa "
    "`below_expected`, üstündeyse `above_expected`. Alt/üst değerler `decimals` basamağına `half_up` ile "
    "yuvarlanıp tam o kadar kesir basamağıyla yazılır. `normal` ve `mixed_or_undetermined` satırlarında üç sütun "
    "`\"\"`.\n\n"
    "Önkoşullar: her satır başlık genişliğinde, bütün hücreler JSON metni; adı geçmeyen sütunlar denetlenmez, "
    "aynen taşınır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "dört sütun adı eklenir, `rows` boş; etiketler ve `decimals` yine doğrulanır.")
ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "ph_column", "pco2_column", "hco3_column", "chronicity_column", "acute_label",
                 "chronic_label", "class_column", "expected_low_column", "expected_high_column",
                 "compensation_column", "decimals"],
    "description": "Kan gazı tablosu, pH/pCO2/HCO3/kroniklik sütun adları, akut ve kronik etiketleri, dört yeni "
                   "sütunun adı ve beklenen sınırların kesir basamağı.",
    "properties": {
        "table": TABLO, "ph_column": SUTUN_ADI, "pco2_column": SUTUN_ADI, "hco3_column": SUTUN_ADI,
        "chronicity_column": SUTUN_ADI, "acute_label": ETIKET, "chronic_label": ETIKET,
        "class_column": SUTUN_ADI, "expected_low_column": SUTUN_ADI, "expected_high_column": SUTUN_ADI,
        "compensation_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 4},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["metabolic", "normal-mixed", "respiratory"]
SINIRLAR = ["cell-positive", "comp-edges", "decimals-range", "digits-max", "hco3-edges", "no-rows", "pco2-edges",
            "ph-edges"]
UCLAR = ["chronicity-labels", "column-names", "decimal-forms", "decision-order", "duplicate-rows",
         "exact-comparison", "half-up-rounding"]
KAPSAM = {
    "metabolic": "Metabolik asidoz (Winter) ve metabolik alkaloz satırları; `expected`, `below_expected`, "
                 "`above_expected`; kroniklik hücresi okunmaz.",
    "respiratory": "Solunumsal asidoz ve alkaloz, akut ve kronik katsayılarla; üç kompanzasyon etiketi.",
    "normal-mixed": "`normal` ve `mixed_or_undetermined` satırları: üç yeni hücre boş, kroniklik okunmaz.",
    "ph-edges": "pH 7.35 ve 7.45 normal; 7.34999999 düşük, 7.45000001 yüksek.",
    "pco2-edges": "pCO2 35 ve 45 normal; 34.99999999 düşük, 45.00000001 yüksek.",
    "hco3-edges": "HCO3 22 ve 26 normal; 21.99999999 düşük, 26.00000001 yüksek.",
    "comp-edges": "Ölçülen m − 2 ve m + 2'ye eşitse `expected`; 0.00000001 altı/üstü `below_expected`/"
                  "`above_expected`; dört sınıf ve iki kroniklik.",
    "decimals-range": "`decimals` 0 (noktasız) ve 4 geçerli; 5, -1 ve metin `\"2\"` INVALID_INPUT.",
    "cell-positive": "0.00000001 pH, pCO2, HCO3 geçerli; `0`, `-0`, eksi değer INVALID_INPUT.",
    "digits-max": "32 tam ve 8 kesir basamaklı hücre geçerli; 33 tam ya da 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir; `decimals` 5 ve eşit etiketler yine INVALID_INPUT.",
    "decision-order": "Ters yöndeki parametre kompanzasyon sayılır; iki asidoz ya da iki alkaloz birlikteyse ve "
                      "yön veren parametre yoksa `mixed_or_undetermined` (kroniklik okunmaz).",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı ve aynı sonuçla hesaplanır.",
    "chronicity-labels": "Yalnız boşluktan oluşan etiket ve harf duyarlı etiket birebir eşleşir; solunumsal "
                         "satırda boş, harfi farklı ya da kırpılmamış hücre ve eşit etiketler INVALID_INPUT.",
    "exact-comparison": "Karşılaştırma kesin sınırla: yazılan üst sınıra eşit görünen değer `above_expected`, "
                        "yazılan alt sınırın altında görünen kesin alt sınır `expected`.",
    "half-up-rounding": "Beklenen sınırlar tam yarıda yukarı: 28.5 → 29, 27.375 → 27.38, 42.20035 → 42.2004; "
                        "25.999999995 → 26.0000.",
    "decimal-forms": "`007.40`, `040`, `7.3500`, `0045.00000001` gibi yazımlar sayısal değerle karşılaştırılır; "
                     "hücreler aynen kalır.",
    "column-names": "Harf duyarlı adlar (`pH`, `PH`, `ph` ayrı), yalnız boşluktan oluşan sütun adı; adı geçmeyen "
                    "sütunlar denetlenmez.",
}
ORNEK_GECERLI = "metabolic"
ORNEK_GECERSIZ = "onset-empty-respiratory"
OGRETI = ("Sınıf, pH'ın yönüne uyan parametreden sabit karar tablosuyla seçilir; tek birincil sınıf seçilemiyorsa "
          "`mixed_or_undetermined` yazılır. Beklenen aralık sınıfın kompanzasyon kuralıyla kesin kesir olarak "
          "hesaplanır (±2); ölçülen değer yuvarlanmamış kesin sınırlarla karşılaştırılır, yazılan sınırlar yalnız "
          "gösterim için `half_up` yuvarlanır. Solunumsal sınıflarda akut/kronik seçimi satırın kroniklik "
          "hücresinden okunur, tahmin edilmez.")
KAYNAK = ("Kurallar ve katsayılar becerinin sözleşmesinden (acid-base-interpret 0.1.0 sözleşmesi): normal "
          "aralıklar, karar tablosu, Winter formülü (Albert, Dell ve Winters, Annals of Internal Medicine, 1967) ve "
          "yaygın ders bilgisi kompanzasyon katsayıları; sözleşme atıfların bellekten verildiğini ve doğrulanmadığını "
          "belirtir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; ayrıca yalnız aritmetik denetimi için "
          "ayrı bir kesin kesir (`fractions.Fraction`) hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Ortak alanlar (aksi yazılmadıkça): `ph_column` ph, `pco2_column` pco2, `hco3_column` hco3,
`chronicity_column` onset, `acute_label` akut, `chronic_label` kronik, `class_column` class, `expected_low_column`
exp_low, `expected_high_column` exp_high, `compensation_column` comp. Tablo sütunları ph, pco2, hco3, onset
(metabolic, respiratory, normal-mixed vektörlerinde başta id). Satır gösterimi pH/pCO2/HCO3 [onset].
Kısaltmalar: MA metabolic_acidosis, MK metabolic_alkalosis, RA respiratory_acidosis, RK respiratory_alkalosis,
X mixed_or_undetermined, N normal; exp/below/above kompanzasyon etiketleri. Sınıfı N ya da X olan satırda üç yeni
hücre boştur.

Hesap: m kesin kesirdir; aralık [m − 2, m + 2]. MA m = 3/2·HCO3 + 8; MK m = 40 + 7/10·(HCO3 − 24);
RA m = 24 + k·(pCO2 − 40)/10 (akut 1, kronik 7/2); RK m = 24 − k·(40 − pCO2)/10 (akut 2, kronik 5). Yazılan
sınır `decimals` basamağına half_up; karşılaştırma kesin sınırla.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin çıkış örneği).
- "Yazılacak değer 32 tam basamağı aşarsa geçersiz" kuralı bu becerinin formülleriyle ulaşılamaz: hücreler
  < 10^32 olduğundan en büyük m + 2 (MK, HCO3 ≈ 10^32) ≈ 7·10^31'dir. Bu yüzden taşma vektörü yazılmadı; en büyük
  hücre (32 dokuz ve 32 dokuz.99999999) 32 tam basamaklı beklenen değerle sınandı.
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` → `2`
  olur ve girdi geçerli hâle gelir; bu yüzden vektörü yazılmadı. `true` mantıksal değeri de yazılmadı (metin
  `"2"` vektörü var).
- Girdi JSON'unda yinelenen anahtar (INVALID_JSON) nesne vektörüyle ifade edilemez; yazılmadı.
- Sondaki satır sonu (`7.40\\n`) desenin tam eşleşmesi gereği ve "sondaki boşluk geçersiz" maddesiyle
  INVALID_INPUT sayıldı.

## metabolic
`decimals` 1. Kroniklik hücreleri (boş, x, akut, -, kronik, ?) MA/MK satırlarında okunmaz, aynen kalır.
- M1 7.31/33/16: pH düşük, pCO2 33 yüksek değil, HCO3 16 düşük → MA. m = 24 + 8 = 32; 30–34; 33 → exp.
  `30.0`, `34.0`.
- M2 7.25/26/12: MA. m = 18 + 8 = 26; 24–28; 26 → exp. `24.0`, `28.0`.
- M3 7.33/38/18: MA. m = 27 + 8 = 35; 33–37; 38 > 37 → above. `33.0`, `37.0`.
- M4 7.29/22/17: MA (pCO2 22 düşük, kompanzasyon). m = 25.5 + 8 = 33.5; 31.5–35.5; 22 → below. `31.5`, `35.5`.
- M5 7.49/47/34: pH yüksek, pCO2 47 düşük değil, HCO3 34 yüksek → MK. m = 40 + 7/10·10 = 47; 45–49; 47 → exp.
  `45.0`, `49.0`.
- M6 7.55/55/40: MK. m = 40 + 7/10·16 = 51.2; 49.2–53.2; 55 → above. `49.2`, `53.2`.
- M7 7.52/40/32: MK. m = 40 + 7/10·8 = 45.6; 43.6–47.6; 40 → below. `43.6`, `47.6`.

## respiratory
`decimals` 2.
- R1 7.28/55/25.5 akut: pH düşük, pCO2 yüksek, HCO3 düşük değil → RA. m = 24 + 1·15/10 = 25.5; 23.5–27.5;
  25.5 → exp. `23.50`, `27.50`.
- R2 7.33/58/30.3 kronik: RA. m = 24 + 7/2·18/10 = 24 + 6.3 = 30.3; 28.3–32.3; exp. `28.30`, `32.30`.
- R3 7.30/62/22.5 kronik: RA. m = 24 + 7/2·22/10 = 24 + 7.7 = 31.7; 29.7–33.7; 22.5 → below. `29.70`, `33.70`.
- R4 7.31/50/29 akut: RA (HCO3 29 yüksek, düşük değil). m = 24 + 1 = 25; 23–27; 29 → above. `23.00`, `27.00`.
- R5 7.50/28/21.5 akut: pH yüksek, pCO2 düşük, HCO3 yüksek değil → RK. m = 24 − 2·12/10 = 21.6; 19.6–23.6;
  exp. `19.60`, `23.60`.
- R6 7.46/32/20 kronik: RK. m = 24 − 5·8/10 = 20; 18–22; exp. `18.00`, `22.00`.
- R7 7.55/24/15 akut: RK. m = 24 − 2·16/10 = 20.8; 18.8–22.8; 15 → below. `18.80`, `22.80`.
- R8 7.47/30/25 kronik: RK. m = 24 − 5·10/10 = 19; 17–21; 25 → above. `17.00`, `21.00`.

## normal-mixed
`decimals` 1. X1 7.40/40/24 → N. X2 7.38/44/25 [kronik] → N. X3 7.40/30/18 [akut] → X (pH normal, ikisi normal
dışı). X4 7.42/50/24 → X (pCO2 yüksek). X5 7.25/50/18 [boş] → X (pCO2 yüksek ve HCO3 düşük; RA satırına gelinmez,
kroniklik okunmaz). X6 7.60/30/30 → X (pCO2 düşük ve HCO3 yüksek). X7 7.30/40/24 [?] → X (pH düşük, yön veren
yok). X8 7.50/40/24 [akut] → X (pH yüksek, yön veren yok). Üç yeni hücre her satırda boş.

## ph-edges
`decimals` 1.
- 7.34999999/40/18: pH < 7.35 düşük; HCO3 düşük → MA. m = 27 + 8 = 35; 33–37; 40 → above. `33.0`, `37.0`.
- 7.35/40/18: pH normal, HCO3 normal dışı → X. 7.35/40/24 → N. 7.45/40/24 → N. 7.45/40/30 → X.
- 7.45000001/40/30: pH yüksek; HCO3 yüksek → MK. m = 40 + 7/10·6 = 44.2; 42.2–46.2; 40 → below. `42.2`, `46.2`.

## pco2-edges
`decimals` 1.
- 7.30/45/24 [akut]: pCO2 45 yüksek değil, HCO3 düşük değil → X (kroniklik okunmaz ama burada zaten geçerli).
- 7.30/45.00000001/24 akut: RA. m = 24 + 5.00000001/10 = 24.500000001; 22.500000001–26.500000001; 24 → exp.
  1 basamağa: `22.5`, `26.5`.
- 7.50/35/24 [akut]: pCO2 35 düşük değil → X.
- 7.50/34.99999999/24 akut: RK. m = 24 − 2·5.00000001/10 = 22.999999998; 20.999999998–24.999999998; 24 → exp.
  1 basamağa: `21.0`, `25.0`.
- 7.40/35/24 → N; 7.40/45/24 → N; 7.40/34.99999999/24 → X; 7.40/45.00000001/24 → X.

## hco3-edges
`decimals` 1.
- 7.30/40/22 → X (HCO3 22 düşük değil).
- 7.30/40/21.99999999 → MA. m = 3/2·21.99999999 + 8 = 40.999999985; 38.999999985–42.999999985; 40 → exp.
  `39.0`, `43.0`.
- 7.50/40/26 → X (HCO3 26 yüksek değil).
- 7.50/40/26.00000001 → MK. m = 40 + 7/10·2.00000001 = 41.400000007; 39.400000007–43.400000007; 40 → exp.
  `39.4`, `43.4`.
- 7.40/40/22 → N; 7.40/40/26 → N; 7.40/40/21.99999999 → X; 7.40/40/26.00000001 → X.

## comp-edges
`decimals` 2. Her grupta ölçülen = m − 2 → exp, m − 2 − 0.00000001 → below, m + 2 → exp, m + 2 + 0.00000001 →
above.
- MA, 7.30, HCO3 14: m = 21 + 8 = 29; pCO2 27, 26.99999999, 31, 31.00000001; `27.00`, `31.00`.
- MK, 7.50, HCO3 36: m = 40 + 7/10·12 = 48.4; pCO2 46.4, 46.39999999, 50.4, 50.40000001; `46.40`, `50.40`.
- RA akut, 7.25, pCO2 60: m = 24 + 2 = 26; HCO3 24, 23.99999999, 28, 28.00000001; `24.00`, `28.00`.
- RA kronik, 7.25, pCO2 60: m = 24 + 7/2·2 = 31; HCO3 29, 28.99999999, 33, 33.00000001 (33 ve üstü HCO3
  yüksek ama düşük değil, sınıf RA); `29.00`, `33.00`.
- RK akut, 7.50, pCO2 30: m = 24 − 2 = 22; HCO3 20, 19.99999999, 24, 24.00000001; `20.00`, `24.00`.
- RK kronik, 7.50, pCO2 30: m = 24 − 5 = 19; HCO3 17, 16.99999999, 21, 21.00000001; `17.00`, `21.00`.

## decimals-range
`decimals` 0 (nokta yazılmaz), half_up:
- 7.30/30/15 → MA. m = 22.5 + 8 = 30.5; 28.5 → `29`, 32.5 → `33` (tam yarı, yukarı); 30 → exp.
- 7.30/30/14.9 → MA. m = 22.35 + 8 = 30.35; 28.35 → `28`, 32.35 → `32`; 30 → exp.
- 7.48/25/16.5 kronik → RK. m = 24 − 5·15/10 = 16.5; 14.5 → `15`, 18.5 → `19`; 16.5 → exp.
- 7.40/40/24 → N.
`decimals` 4:
- 7.50/44/30.0005 → MK. m = 40 + 7/10·6.0005 = 44.20035; 42.20035 → `42.2004`, 46.20035 → `46.2004` (tam
  yarı); 44 → exp.
- 7.30/47.3/26.555 kronik → RA. m = 24 + 7/2·7.3/10 = 26.555; `24.5550`, `28.5550`; 26.555 → exp.
- 7.30/20/13.33333333 → MA. m = 3/2·13.33333333 + 8 = 27.999999995; 25.999999995 → `26.0000`,
  29.999999995 → `30.0000` (5. basamak 9, eldeyle yukarı); 20 → below.
`decimals` 5, -1 ve `"2"` → INVALID_INPUT.

## cell-limits
`decimals` 2. N = 32 dokuz (10^32 − 1).
- 0.00000001/40/24 → pH düşük, yön veren yok → X.
- 7.50/0.00000001/24 kronik → RK. m = 24 − 5·39.99999999/10 = 4.000000005; 2.000000005–6.000000005 → `2.00`,
  `6.00`; 24 → above.
- 7.30/40/0.00000001 → MA. m = 0.000000015 + 8 = 8.000000015; `6.00`, `10.00`; 40 → above.
- 7.60/40/N → MK. m = 40 + 7/10·(10^32 − 25) = 7·10^31 + 22.5; alt 7·10^31 + 20.5 →
  `70000000000000000000000000000020.50`, üst `70000000000000000000000000000024.50` (32 tam basamak); 40 → below.
- 7.60/40/N.99999999 → MK. m = 7·10^31 + 23.2 − 0.000000007; alt …21.199999993 → `…21.20`, üst …25.199999993 →
  `…25.20`; 40 → below.
- 7.30/10^31 (1 ve 31 sıfır)/24 kronik → RA. m = 24 + 7/2·(10^31 − 40)/10 = 35·10^29 + 10; alt
  35·10^29 + 8 → `3500000000000000000000000000008.00`, üst `3500000000000000000000000000012.00`; 24 → below.
Geçersiz: pH `0`, pCO2 `-0`, HCO3 `-24`, HCO3 1 ve 32 sıfır (33 tam basamak), pH `7.400000000` (9 kesir).

## no-rows
columns ph, pco2, hco3, onset; rows [] → columns ph, pco2, hco3, onset, class, exp_low, exp_high, comp; rows [].
Satırsızken `decimals` 5 ve `acute_label` = `chronic_label` → INVALID_INPUT.

## decision-order
`decimals` 1.
- 7.30/30/15 → MA (pCO2 düşük ters yönde, kompanzasyon). m = 30.5; `28.5`, `32.5`; 30 → exp.
- 7.30/60/30 kronik → RA (HCO3 yüksek ters yönde). m = 24 + 7/2·2 = 31; `29.0`, `33.0`; 30 → exp.
- 7.50/50/36 → MK (pCO2 yüksek ters yönde). m = 48.4; `46.4`, `50.4`; 50 → exp.
- 7.50/25/18 akut → RK (HCO3 düşük ters yönde). m = 24 − 2·15/10 = 21; `19.0`, `23.0`; 18 → below.
- 7.30/30/30 → X (pH düşük; pCO2 yüksek değil, HCO3 düşük değil).
- 7.50/50/18 → X (pH yüksek; pCO2 düşük değil, HCO3 yüksek değil).
- 7.25/45.00000001/21.99999999 [boş] → X (ilk satır: iki asidoz; kroniklik okunmaz, boş hücre geçerli).
- 7.55/34.99999999/26.00000001 [boş] → X (iki alkaloz).
- Son iki satır 1. ve 4. satırın aynısıdır (duplicate-rows): aynı sonuç, ayrı ayrı yazılır.

## chronicity-labels
`acute_label` " " (tek boşluk), `chronic_label` K, `decimals` 1.
- 7.30/50/25 " " → RA akut. m = 25; `23.0`, `27.0`; exp.
- 7.30/50/25 K → RA kronik. m = 24 + 7/2·1 = 27.5; `25.5`, `29.5`; 25 → below.
- 7.50/30/22 " " → RK akut. m = 22; `20.0`, `24.0`; exp.
- 7.50/30/22 K → RK kronik. m = 19; `17.0`, `21.0`; 22 → above.
- 7.30/40/18 k → MA (küçük k okunmaz). m = 35; `33.0`, `37.0`; 40 → above.
- 7.40/40/24 boş → N.
Geçersiz (etiketler akut/kronik): RA satırında onset boş, `Akut`, ` akut`; etiketler ikisi de akut.

## exact-comparison
`decimals` 2.
- MA, 7.30, HCO3 14.25: m = 21.375 + 8 = 29.375; kesin 27.375–31.375, yazılan `27.38`, `31.38` (half_up).
  pCO2 31.38 > 31.375 → above (yazılan üst sınıra eşit görünse de); 27.375 → exp (yazılan alt sınırın altında
  görünse de); 31.375 → exp.
- RA kronik, 7.30, pCO2 46.5: m = 24 + 7/2·6.5/10 = 26.275; kesin 24.275–28.275, yazılan `24.28`, `28.28`.
  HCO3 28.28 → above; 24.275 → exp; 24.27 → below.

## decimal-forms
`decimals` 1. 007.40/040/024.000 → N. 7.3500/45.0/22.00 → N (uçlar). 7.30/030.00/015 → MA, m = 30.5; `28.5`,
`32.5`; exp. 07.5/0050/036.0 → MK, m = 48.4; `46.4`, `50.4`; exp. 7.34999999/0045.00000001/24.0 akut → RA,
m = 24.500000001; `22.5`, `26.5`; exp. Hücreler aynen kalır.

## column-names
columns " ", PH, pH, Pco2, chron, note; `ph_column` pH, `pco2_column` Pco2, `hco3_column` " ", `chronicity_column`
chron, `acute_label` a, `chronic_label` A, `class_column` ph (tabloda yok; pH ve PH farklı), `expected_low_column`
lo, `expected_high_column` hi, `compensation_column` Chron (chron'dan farklı), `decimals` 1. PH ve note sütunları
denetlenmez (abc, boş).
- pH 7.40, Pco2 40, " " 24 → N.
- 7.30/56/25.6 a → RA akut. m = 24 + 16/10 = 25.6; `23.6`, `27.6`; exp.
- 7.30/56/25.6 A → RA kronik. m = 24 + 7/2·1.6 = 29.6; `27.6`, `31.6`; 25.6 → below.
Geçersiz: `ph_column` PH, tabloda ph varken.
"""

COLS = ["ph", "pco2", "hco3", "onset"]
YENI = ["class", "exp_low", "exp_high", "comp"]
IDCOLS = ["id"] + COLS


def B(satirlar, ondalik, sutunlar=None, **degis):
    istek = {"table": {"columns": sutunlar or COLS, "rows": satirlar}, "ph_column": "ph", "pco2_column": "pco2",
             "hco3_column": "hco3", "chronicity_column": "onset", "acute_label": "akut", "chronic_label": "kronik",
             "class_column": "class", "expected_low_column": "exp_low", "expected_high_column": "exp_high",
             "compensation_column": "comp", "decimals": ondalik}
    istek.update(degis)
    return istek


def S(satirlar, ekler, sutunlar=None):
    return {"table": {"columns": (sutunlar or COLS) + YENI, "rows": [s + e for s, e in zip(satirlar, ekler)]}}


MA, MK = "metabolic_acidosis", "metabolic_alkalosis"
RA, RK = "respiratory_acidosis", "respiratory_alkalosis"
X, NO = ["mixed_or_undetermined", "", "", ""], ["normal", "", "", ""]
EXP, BEL, ABO = "expected", "below_expected", "above_expected"
N32 = "9" * 32
ON31 = "1" + "0" * 31
TABAN = [["7.40", "40", "24", ""], ["7.30", "50", "25", "akut"]]


def bozuk(satir, sutun, deger):
    satirlar = [list(r) for r in TABAN]
    satirlar[satir][sutun] = deger
    return satirlar


METABOLIK = [["M1", "7.31", "33", "16", ""], ["M2", "7.25", "26", "12", "x"], ["M3", "7.33", "38", "18", "akut"],
             ["M4", "7.29", "22", "17", "-"], ["M5", "7.49", "47", "34", ""], ["M6", "7.55", "55", "40", "kronik"],
             ["M7", "7.52", "40", "32", "?"]]
SOLUNUM = [["R1", "7.28", "55", "25.5", "akut"], ["R2", "7.33", "58", "30.3", "kronik"],
           ["R3", "7.30", "62", "22.5", "kronik"], ["R4", "7.31", "50", "29", "akut"],
           ["R5", "7.50", "28", "21.5", "akut"], ["R6", "7.46", "32", "20", "kronik"],
           ["R7", "7.55", "24", "15", "akut"], ["R8", "7.47", "30", "25", "kronik"]]
NORMKAR = [["X1", "7.40", "40", "24", ""], ["X2", "7.38", "44", "25", "kronik"], ["X3", "7.40", "30", "18", "akut"],
           ["X4", "7.42", "50", "24", ""], ["X5", "7.25", "50", "18", ""], ["X6", "7.60", "30", "30", ""],
           ["X7", "7.30", "40", "24", "?"], ["X8", "7.50", "40", "24", "akut"]]
PH_UC = [["7.34999999", "40", "18", ""], ["7.35", "40", "18", ""], ["7.35", "40", "24", ""],
         ["7.45", "40", "24", ""], ["7.45", "40", "30", ""], ["7.45000001", "40", "30", ""]]
PCO2_UC = [["7.30", "45", "24", "akut"], ["7.30", "45.00000001", "24", "akut"], ["7.50", "35", "24", "akut"],
           ["7.50", "34.99999999", "24", "akut"], ["7.40", "35", "24", ""], ["7.40", "45", "24", ""],
           ["7.40", "34.99999999", "24", ""], ["7.40", "45.00000001", "24", ""]]
HCO3_UC = [["7.30", "40", "22", ""], ["7.30", "40", "21.99999999", ""], ["7.50", "40", "26", ""],
           ["7.50", "40", "26.00000001", ""], ["7.40", "40", "22", ""], ["7.40", "40", "26", ""],
           ["7.40", "40", "21.99999999", ""], ["7.40", "40", "26.00000001", ""]]
KOMP_MET = [["7.30", p, "14", ""] for p in ("27", "26.99999999", "31", "31.00000001")] + \
           [["7.50", p, "36", ""] for p in ("46.4", "46.39999999", "50.4", "50.40000001")]
KOMP_SOL = [["7.25", "60", h, "akut"] for h in ("24", "23.99999999", "28", "28.00000001")] + \
           [["7.25", "60", h, "kronik"] for h in ("29", "28.99999999", "33", "33.00000001")] + \
           [["7.50", "30", h, "akut"] for h in ("20", "19.99999999", "24", "24.00000001")] + \
           [["7.50", "30", h, "kronik"] for h in ("17", "16.99999999", "21", "21.00000001")]
KADEME = [EXP, BEL, EXP, ABO]
ONDALIK0 = [["7.30", "30", "15", ""], ["7.30", "30", "14.9", ""], ["7.48", "25", "16.5", "kronik"],
            ["7.40", "40", "24", ""]]
ONDALIK4 = [["7.50", "44", "30.0005", ""], ["7.30", "47.3", "26.555", "kronik"], ["7.30", "20", "13.33333333", ""]]
HUCRE = [["0.00000001", "40", "24", ""], ["7.50", "0.00000001", "24", "kronik"], ["7.30", "40", "0.00000001", ""],
         ["7.60", "40", N32, ""], ["7.60", "40", N32 + ".99999999", ""], ["7.30", ON31, "24", "kronik"]]
KARAR = [["7.30", "30", "15", ""], ["7.30", "60", "30", "kronik"], ["7.50", "50", "36", ""],
         ["7.50", "25", "18", "akut"], ["7.30", "30", "30", ""], ["7.50", "50", "18", ""],
         ["7.25", "45.00000001", "21.99999999", ""], ["7.55", "34.99999999", "26.00000001", ""],
         ["7.30", "30", "15", ""], ["7.50", "25", "18", "akut"]]
ETIKETLER = [["7.30", "50", "25", " "], ["7.30", "50", "25", "K"], ["7.50", "30", "22", " "],
             ["7.50", "30", "22", "K"], ["7.30", "40", "18", "k"], ["7.40", "40", "24", ""]]
KESIN = [["7.30", "31.38", "14.25", ""], ["7.30", "27.375", "14.25", ""], ["7.30", "31.375", "14.25", ""],
         ["7.30", "46.5", "28.28", "kronik"], ["7.30", "46.5", "24.275", "kronik"], ["7.30", "46.5", "24.27", "kronik"]]
YAZIM = [["007.40", "040", "024.000", ""], ["7.3500", "45.0", "22.00", ""], ["7.30", "030.00", "015", ""],
         ["07.5", "0050", "036.0", ""], ["7.34999999", "0045.00000001", "24.0", "akut"]]
ADLAR = [" ", "PH", "pH", "Pco2", "chron", "note"]
ADLI = [["24", "abc", "7.40", "40", "", "x"], ["25.6", "", "7.30", "56", "a", ""],
        ["25.6", "7.40", "7.30", "56", "A", "-"]]
BUYUK = "70000000000000000000000000000"

VEKTORLER = [
    # bölümler
    {"id": "metabolic", "case": "typical", "covers": ["metabolic"], "oracle": "metabolic",
     "input": B(METABOLIK, 1, IDCOLS),
     "expected": S(METABOLIK, [[MA, "30.0", "34.0", EXP], [MA, "24.0", "28.0", EXP], [MA, "33.0", "37.0", ABO],
                               [MA, "31.5", "35.5", BEL], [MK, "45.0", "49.0", EXP], [MK, "49.2", "53.2", ABO],
                               [MK, "43.6", "47.6", BEL]], IDCOLS)},
    {"id": "respiratory", "case": "typical", "covers": ["respiratory"], "oracle": "respiratory",
     "input": B(SOLUNUM, 2, IDCOLS),
     "expected": S(SOLUNUM, [[RA, "23.50", "27.50", EXP], [RA, "28.30", "32.30", EXP], [RA, "29.70", "33.70", BEL],
                             [RA, "23.00", "27.00", ABO], [RK, "19.60", "23.60", EXP], [RK, "18.00", "22.00", EXP],
                             [RK, "18.80", "22.80", BEL], [RK, "17.00", "21.00", ABO]], IDCOLS)},
    {"id": "normal-mixed", "case": "typical", "covers": ["normal-mixed"], "oracle": "normal-mixed",
     "input": B(NORMKAR, 1, IDCOLS),
     "expected": S(NORMKAR, [NO, NO, X, X, X, X, X, X], IDCOLS)},
    # sınırlar
    {"id": "ph-edges", "case": "boundary", "covers": ["ph-edges"], "oracle": "ph-edges",
     "input": B(PH_UC, 1),
     "expected": S(PH_UC, [[MA, "33.0", "37.0", ABO], X, NO, NO, X, [MK, "42.2", "46.2", BEL]])},
    {"id": "pco2-edges", "case": "boundary", "covers": ["pco2-edges"], "oracle": "pco2-edges",
     "input": B(PCO2_UC, 1),
     "expected": S(PCO2_UC, [X, [RA, "22.5", "26.5", EXP], X, [RK, "21.0", "25.0", EXP], NO, NO, X, X])},
    {"id": "hco3-edges", "case": "boundary", "covers": ["hco3-edges"], "oracle": "hco3-edges",
     "input": B(HCO3_UC, 1),
     "expected": S(HCO3_UC, [X, [MA, "39.0", "43.0", EXP], X, [MK, "39.4", "43.4", EXP], NO, NO, X, X])},
    {"id": "comp-edges-metabolic", "case": "boundary", "covers": ["comp-edges"], "oracle": "comp-edges",
     "input": B(KOMP_MET, 2),
     "expected": S(KOMP_MET, [[MA, "27.00", "31.00", k] for k in KADEME] +
                   [[MK, "46.40", "50.40", k] for k in KADEME])},
    {"id": "comp-edges-respiratory", "case": "boundary", "covers": ["comp-edges"], "oracle": "comp-edges",
     "input": B(KOMP_SOL, 2),
     "expected": S(KOMP_SOL, [[RA, "24.00", "28.00", k] for k in KADEME] +
                   [[RA, "29.00", "33.00", k] for k in KADEME] +
                   [[RK, "20.00", "24.00", k] for k in KADEME] +
                   [[RK, "17.00", "21.00", k] for k in KADEME])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-rounding"],
     "oracle": "decimals-range", "input": B(ONDALIK0, 0),
     "expected": S(ONDALIK0, [[MA, "29", "33", EXP], [MA, "28", "32", EXP], [RK, "15", "19", EXP], NO])},
    {"id": "decimals-four", "case": "boundary", "covers": ["decimals-range", "half-up-rounding"],
     "oracle": "decimals-range", "input": B(ONDALIK4, 4),
     "expected": S(ONDALIK4, [[MK, "42.2004", "46.2004", EXP], [RA, "24.5550", "28.5550", EXP],
                              [MA, "26.0000", "30.0000", BEL]])},
    {"id": "cell-limits", "case": "boundary", "covers": ["cell-positive", "digits-max"], "oracle": "cell-limits",
     "input": B(HUCRE, 2),
     "expected": S(HUCRE, [X, [RK, "2.00", "6.00", ABO], [MA, "6.00", "10.00", ABO],
                           [MK, BUYUK + "020.50", BUYUK + "024.50", BEL],
                           [MK, BUYUK + "021.20", BUYUK + "025.20", BEL],
                           [RA, "35" + "0" * 28 + "8.00", "35" + "0" * 27 + "12.00", BEL]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B([], 2), "expected": S([], [])},
    # uçlar
    {"id": "decision-order", "case": "edge", "covers": ["decision-order", "duplicate-rows"],
     "oracle": "decision-order", "input": B(KARAR, 1),
     "expected": S(KARAR, [[MA, "28.5", "32.5", EXP], [RA, "29.0", "33.0", EXP], [MK, "46.4", "50.4", EXP],
                           [RK, "19.0", "23.0", BEL], X, X, X, X, [MA, "28.5", "32.5", EXP],
                           [RK, "19.0", "23.0", BEL]])},
    {"id": "chronicity-labels", "case": "edge", "covers": ["chronicity-labels"], "oracle": "chronicity-labels",
     "input": B(ETIKETLER, 1, acute_label=" ", chronic_label="K"),
     "expected": S(ETIKETLER, [[RA, "23.0", "27.0", EXP], [RA, "25.5", "29.5", BEL], [RK, "20.0", "24.0", EXP],
                               [RK, "17.0", "21.0", ABO], [MA, "33.0", "37.0", ABO], NO])},
    {"id": "exact-comparison", "case": "edge", "covers": ["exact-comparison", "half-up-rounding"],
     "oracle": "exact-comparison", "input": B(KESIN, 2),
     "expected": S(KESIN, [[MA, "27.38", "31.38", ABO], [MA, "27.38", "31.38", EXP], [MA, "27.38", "31.38", EXP],
                           [RA, "24.28", "28.28", ABO], [RA, "24.28", "28.28", EXP], [RA, "24.28", "28.28", BEL]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(YAZIM, 1),
     "expected": S(YAZIM, [NO, NO, [MA, "28.5", "32.5", EXP], [MK, "46.4", "50.4", EXP],
                           [RA, "22.5", "26.5", EXP]])},
    {"id": "column-names", "case": "edge", "covers": ["column-names"], "oracle": "column-names",
     "input": B(ADLI, 1, ADLAR, ph_column="pH", pco2_column="Pco2", hco3_column=" ", chronicity_column="chron",
                acute_label="a", chronic_label="A", class_column="ph", expected_low_column="lo",
                expected_high_column="hi", compensation_column="Chron"),
     "expected": {"table": {"columns": ADLAR + ["ph", "lo", "hi", "Chron"],
                            "rows": [ADLI[0] + NO, ADLI[1] + [RA, "23.6", "27.6", EXP],
                                     ADLI[2] + [RA, "27.6", "31.6", BEL]]}}},
    # geçersizler
    {"id": "decimals-five", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TABAN, 5)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TABAN, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TABAN, "2")},
    {"id": "ph-zero", "case": "invalid", "covers": ["cell-positive"], "oracle": "sozlesme",
     "input": B(bozuk(0, 0, "0"), 1)},
    {"id": "pco2-negative-zero", "case": "invalid", "covers": ["cell-positive"], "oracle": "sozlesme",
     "input": B(bozuk(1, 1, "-0"), 1)},
    {"id": "hco3-negative", "case": "invalid", "covers": ["cell-positive"], "oracle": "sozlesme",
     "input": B(bozuk(0, 2, "-24"), 1)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["digits-max"], "oracle": "sozlesme",
     "input": B(bozuk(0, 2, "1" + "0" * 32), 1)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["digits-max"], "oracle": "sozlesme",
     "input": B(bozuk(0, 0, "7.400000000"), 1)},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": B(bozuk(0, 2, "24,0"), 1)},
    {"id": "cell-trailing-newline", "case": "invalid", "oracle": "sozlesme",
     "input": B(bozuk(0, 0, "7.40\n"), 1)},
    {"id": "pco2-exponent", "case": "invalid", "oracle": "sozlesme", "input": B(bozuk(0, 1, "4e1"), 1)},
    {"id": "later-row-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(TABAN + [["7.40", "40", "", ""]], 1)},
    {"id": "onset-empty-respiratory", "case": "invalid", "covers": ["chronicity-labels"], "oracle": "sozlesme",
     "input": B(bozuk(1, 3, ""), 1)},
    {"id": "onset-case-respiratory", "case": "invalid", "covers": ["chronicity-labels"], "oracle": "sozlesme",
     "input": B(bozuk(1, 3, "Akut"), 1)},
    {"id": "onset-untrimmed-respiratory", "case": "invalid", "covers": ["chronicity-labels"], "oracle": "sozlesme",
     "input": B(bozuk(1, 3, " akut"), 1)},
    {"id": "labels-equal", "case": "invalid", "covers": ["chronicity-labels"], "oracle": "sozlesme",
     "input": B(TABAN, 1, chronic_label="akut")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B([r + ["n"] for r in TABAN], 1, COLS + ["class"])},
    {"id": "output-names-equal", "case": "invalid", "oracle": "sozlesme",
     "input": B(TABAN, 1, expected_low_column="exp", expected_high_column="exp")},
    {"id": "input-names-equal", "case": "invalid", "oracle": "sozlesme",
     "input": B(TABAN, 1, chronicity_column="hco3")},
    {"id": "input-column-case", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": B(TABAN, 1, ph_column="PH")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(TABAN, 1), "mode": "acute"}},
    {"id": "no-rows-decimals-five", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B([], 5)},
    {"id": "no-rows-labels-equal", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B([], 1, acute_label="kronik")},
]
