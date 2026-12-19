from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "truck-shovel-match"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute bucket passes per truck, truck load, truck cycle time, required truck count and the Douglas "
            "match factor per row from bucket size, fill factor, loose density, payload and cycle times, exactly, "
            "and append them to the shared table. Use it for loader and haul fleet matching.")
GOVDE = (
    "Her satırda kova hacmi, doluluk faktörü, gevşek malzeme yoğunluğu, kamyon kapasitesi ve çevrim sürelerinden "
    "kamyon başına kova geçiş sayısını, kamyon yükünü, kamyon çevrim süresini, gereken kamyon sayısını ve eşleşme "
    "faktörünü hesaplar ve beş yeni sütun olarak en sona ekler. Eşleşme faktörü Douglas (1964) tanımıdır: "
    "MF = (kamyon sayısı × yükleme süresi) / (yükleyici sayısı × kamyon çevrim süresi).\n\n"
    "Girdi: `table`, `bucket_capacity`, `fill_factor`, `loose_density`, `truck_payload`, `shovel_cycle_time`, "
    "`truck_travel_time`, `shovel_count` (her biri kaynak) ve `decimals` (0–8 JSON tam sayısı); bütün alanlar "
    "zorunlu, başka alan yok. Kaynak `{\"column\": ad}` ya da `{\"constant\": ondalık metin}` nesnesidir; tam "
    "olarak bu iki anahtardan biri bulunur. Aynı sütun birden çok alana verilebilir. Varsayılan değer yoktur.\n\n"
    "Anlamlar: Vb kova hacmi (m³), k doluluk faktörü, ρ gevşek yoğunluk (t/m³), P kamyon yük kapasitesi (t), ts bir "
    "kova geçişi süresi, tr kamyon çevriminin yükleme dışındaki kısmı (ts ile aynı zaman birimi), Ns yükleyici "
    "sayısı. Birim dönüşümü yoktur. Aralıklar (satır başına; sabitler satır olmasa da): Vb, k, ρ, P, ts, tr > 0 "
    "(k için üst sınır yok); Ns tam sayı değerli ve ≥ 1 (`2.0` = 2).\n\n"
    "Hesap kesin kesirle, ara yuvarlama yok: mb = Vb × k × ρ; `passes` n = ⌊P / mb⌋ (n = 0 olan satır bütün "
    "girdiyi geçersiz yapar; bu kural yalnız satırlarda denetlenir); `truck_load` = n × mb; tL = n × ts; "
    "`truck_cycle_time` Tc = tL + tr; `truck_count` N = ⌈Ns × Tc / tL⌉; `match_factor` = N × tL / (Ns × Tc) ≥ 1. "
    "`passes` ve `truck_count` ondalıksız tam sayı metnidir; diğer üçü kesin değerden bir kez `decimals` "
    "basamağına `half_up` yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). "
    "Herhangi bir çıkışın tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmeden, sonuna `passes`, `truck_load`, `truck_cycle_time`, "
    "`truck_count`, `match_factor`; satır sırası korunur, satırlar bağımsızdır. Bu beş ad tabloda varsa girdi "
    "geçersizdir. Satırsız tablo: yalnız beş ad eklenir; `column` sütunları yine tabloda bulunmalı, sabitler ve "
    "`decimals` yine doğrulanır.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (`-0` sıfırdır); sütun adları birebir, "
    "harf duyarlı, kırpmasız eşlenir; `column` boş olamaz ve tabloda bulunur; adı geçen sütunlarda her hücre "
    "ondalık metindir, diğer sütunlar denetlenmez; her satır başlık genişliğinde, bütün hücreler JSON metni. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Kapsam dışı: kuyruk teorisi, verim "
    "çarpanları, saatlik üretim, karışık filo.")
KAYNAK_SEMA = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
ALANLAR = ["bucket_capacity", "fill_factor", "loose_density", "truck_payload", "shovel_cycle_time",
           "truck_travel_time", "shovel_count"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table"] + ALANLAR + ["decimals"],
    "description": "Tablo; kova hacmi, doluluk faktörü, gevşek yoğunluk, kamyon kapasitesi, kova geçiş süresi, "
                   "yükleme dışı kamyon çevrim süresi ve yükleyici sayısı için sütun ya da sabit kaynakları; kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, **{a: KAYNAK_SEMA for a in ALANLAR},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "column-travel", "two-shovels"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "passes-floor",
            "positive-ranges", "shovel-count-integer", "truck-count-ceil"]
UCLAR = ["equal-decimal-forms", "exact-chain", "fill-factor-over-one", "half-up-tie", "independent-rows",
         "match-factor-one", "name-matching", "not-a-tie", "shared-column", "unnamed-columns-unchecked"]
KAPSAM = {
    "column-travel": "Yükleme dışı çevrim süresi sütundan, diğerleri sabit (sözleşme örneği 1).",
    "two-shovels": "İki yükleyici, bütün alanlar sabit (sözleşme örneği 2).",
    "all-columns": "Yedi alanın hepsi sütundan, satır başına farklı ekipman; `note` sütunu denetlenmez.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "passes-floor": "P / mb tam sayıysa n değişmez (P = 4·mb, P = mb, P = 2·mb); P = 2·mb − 0.00000001 → n = 1; "
                    "P = mb − 0.00000001 → n = 0 → INVALID_INPUT.",
    "truck-count-ceil": "Ns·Tc/tL tam 6 → 6; 10^-8 üstünde → 7; 10^-8 altında → 6.",
    "shovel-count-integer": "Ns `1`, `2.0`, `03.00000000`, `11` geçerli; `0`, `2.00000001` ve satırsız tabloda "
                            "`1.5` INVALID_INPUT.",
    "positive-ranges": "Vb, k, ρ, P, ts, tr için `0.00000001` geçerli; tr `0` sabiti ve ts `-0` hücresi "
                       "INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı `passes`, `truck_count` ve yuvarlanmış `truck_cycle_time` geçerli; 33 "
                          "basamaklı `passes`, `truck_count` ya da yuvarlamayla 10^32 olan çevrim INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: beş ad eklenir; n = 0 verecek sabitler denetlenmez; Ns `1.5` sabiti INVALID_INPUT.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: yük 126.225 → `126.23`, MF 1.125 → `1.13`, Tc 720.125 → `720.13`.",
    "not-a-tie": "Yarının hemen altı: MF 1.1249999998… → `1.12`, Tc 720.12499999 → `720.12`.",
    "exact-chain": "Yük kesin mb'den: decimals 0'da 4 × 19.44 = 77.76 → `78` (yuvarlanmış mb ile 76 olurdu).",
    "match-factor-one": "Ns·Tc/tL tam sayıysa MF tam 1 yazılır (`1.000`, `1.00`).",
    "fill-factor-over-one": "k `1.15` (tepeleme) geçerli, üst sınır denetlenmez.",
    "shared-column": "Aynı `x` sütunu hem kamyon kapasitesi hem yükleme dışı çevrim süresi olarak kullanılır.",
    "equal-decimal-forms": "`012`, `0.90`, `1.800`, `090.0`, `30.00`, `0600`, `01` değerleriyle hesaplanır; hücreler "
                           "değişmeden kopyalanır.",
    "name-matching": "`Payload` ile `payload`, `\" tr\"` ile `tr` ayrı; `Match_Factor` çıkış adıyla çakışmaz; "
                     "`{\"column\": \"Tr\"}` INVALID_INPUT.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır.",
    "unnamed-columns-unchecked": "Adı geçmeyen sütunlardaki boş, harfli ve `-` hücreler aynen kopyalanır.",
}
ORNEK_GECERLI = "column-travel"
ORNEK_GECERSIZ = "payload-below-bucket"
OGRETI = ("Kova yükü hacim × doluluk × gevşek yoğunluktur. Kamyona sığan geçiş sayısı kapasite / kova yükünün "
          "aşağı yuvarlanmışıdır; hiç geçiş sığmıyorsa girdi geçersizdir. Kamyon çevrimi yükleme süresi (geçiş × "
          "kova süresi) ile yükleme dışı sürenin toplamıdır. Yükleyicinin beklememesi için kamyon sayısı yukarı "
          "yuvarlanır; bu yüzden Douglas eşleşme faktörü hep 1 ya da büyüktür. Yazılan değerler kesin değerlerden "
          "bir kez yuvarlanır.")
KAYNAK = ("Eşleşme faktörü: Douglas, J. (1964), kamyon-yükleyici eşleşme oranı tanımı, MF = (N × tL) / "
          "(Ns × Tc); kova yükü ve çevrim süresi tanım düzeyinde formüllerdir. Üretici el kitabı tablosu "
          "kullanılmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve yalnız aritmetik denetimi için "
          "ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı; beceri kodu değil. Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: mb = Vb × k × ρ; n = ⌊P / mb⌋; yük = n × mb; tL = n × ts; Tc = tL + tr; N = ⌈Ns × Tc / tL⌉;
MF = N × tL / (Ns × Tc). Ara yuvarlama yok; `truck_load`, `truck_cycle_time`, `match_factor` kesin değerden `half_up`
ile bir kez yuvarlanır; `passes` ve `truck_count` tam sayı metnidir. Çıkış sırası: passes, truck_load,
truck_cycle_time, truck_count, match_factor. Aritmetik ayrıca `fractions.Fraction` ile denetlendi (beceri kodu değil).

Varsayımlar ve notlar:
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; bu yalnız burada not edilir.
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle ifade edilemez; vektör yazılmadı.
- Sözleşme 32 basamak sınırını yalnız çıkışlar için söyler; ara değerler (mb, tL, Ns × Tc, N × tL) için bir şey
  söylemez. Bu noktayı sınayan vektör yazılmadı; geçerli vektörlerde hiçbir ara değer 32 tam basamağı aşmaz.
- Ns için "tam sayı değerli" kuralı aralık maddesinde yer aldığından satırsız tabloda sabit `1.5` de geçersiz
  sayıldı (sözleşme: "sabitler satır olmasa da kendi aralığına göre denetlenir").

## column-travel
Sözleşme örneği 1. mb = 12 × 0.9 × 1.8 = 19.44; 90 / 19.44 = 4.6296… → n 4; yük 77.76 → `77.760`; tL = 120.
R1: Tc 720 → `720.000`; 720 / 120 = 6 (tam) → N 6; MF 720 / 720 = 1 → `1.000`.
R2: Tc 770 → `770.000`; 770 / 120 = 6.4166… → N 7; MF 840 / 770 = 1.090909… → `1.091`.

## two-shovels
Sözleşme örneği 2. mb = 15 × 0.85 × 1.65 = 21.0375; 136 / 21.0375 = 6.4646… → n 6; yük 126.225 (tam yarı) →
`126.23`; tL = 198; Tc 1098 → `1098.00`; 2 × 1098 / 198 = 11.0909… → N 12; MF 2376 / 2196 = 1.081967… → `1.08`.

## all-columns
Bütün alanlar sütundan; `note` denetlenmez (boş, `x`, `-`). decimals 2.
U1: Vb 7.6, k 0.95, ρ 1.7 → mb 12.274; P 55 / 12.274 = 4.4810… → n 4; yük 49.096 → `49.10`; ts 28 → tL 112; tr 420
→ Tc 532 → `532.00`; Ns 1: 532 / 112 = 4.75 → N 5; MF 560 / 532 = 1.052631… → `1.05`.
U2: Vb 22, k 1.1, ρ 1.9 → mb 45.98; 220 / 45.98 = 4.7846… → n 4; yük 183.92 → `183.92`; ts 36 → tL 144; tr 1250 →
Tc 1394 → `1394.00`; Ns 2: 2788 / 144 = 19.3611… → N 20; MF 2880 / 2788 = 1.032998… → `1.03`.
U3: Vb 4.5, k 0.8, ρ 2.0 → mb 7.2; 36.5 / 7.2 = 5.0694… → n 5; yük 36 → `36.00`; ts 24 → tL 120; tr 300 → Tc 420
→ `420.00`; Ns 3: 1260 / 120 = 10.5 → N 11; MF 1320 / 1260 = 1.047619… → `1.05`.

## decimals-range
Örnek 1, decimals 0: yük 77.76 → `78`; Tc `720`, `770`; N 6, 7; MF 1 → `1`, 1.0909… → `1`. Nokta yazılmaz.
Yük kesin mb'den: yuvarlanmış mb 19 ile 4 × 19 = 76 olurdu (`exact-chain`).
Örnek 2, decimals 8: yük `126.22500000`; Tc `1098.00000000`; N 12; MF 66 / 61 = 1.08196721|31… → `1.08196721`.
decimals 9, -1, metin `"2"` → INVALID_INPUT.

## passes-floor
Vb 10, k 1, ρ 2 → mb 20; ts 30; tr 600; Ns 1; decimals 2.
F80: 80 / 20 = 4 (tam) → n 4; yük `80.00`; tL 120; Tc `720.00`; 720 / 120 = 6 → N 6; MF `1.00`.
F20: P = mb → n 1; yük `20.00`; tL 30; Tc `630.00`; 630 / 30 = 21 → N 21; MF `1.00`.
F39: P 39.99999999 → 1.9999999995 → n 1; yük `20.00`; Tc `630.00`; N 21; MF `1.00`.
F40: 40 / 20 = 2 → n 2; yük `40.00`; tL 60; Tc `660.00`; 660 / 60 = 11 → N 11; MF `1.00`.
P 19.99999999 (mb'nin 10^-8 altı) → 0.9999999995 → n 0 → INVALID_INPUT (diğer satırlar geçerli olsa da).
Örnek 2'de P 15 < mb 21.0375 → n 0 → INVALID_INPUT.

## truck-count-ceil
Örnek 1 sabitleri (n 4, yük 77.76, tL 120), decimals 8.
C1: tr 600 → Tc 720 → 6 (tam) → N 6; MF `1.00000000`; yük `77.76000000`; Tc `720.00000000`.
C2: tr 600.00000001 → Tc `720.00000001`; 720.00000001 / 120 = 6.0000000000833… → N 7; MF = 840 / 720.00000001 =
1.16666666|650… → `1.16666667`.
C3: tr 599.99999999 → Tc `719.99999999`; 5.9999999999166… → N 6; MF = 720 / 719.99999999 = 1.0000000000138… →
`1.00000000`.

## shovel-count-integer
Örnek 2 sabitleri (n 6, yük 126.225, tL 198, Tc 1098), Ns sütundan, decimals 2. Tc / tL = 1098 / 198 = 61 / 11.
S1 Ns 1: 61 / 11 = 5.5454… → N 6; MF 6 × 198 / 1098 = 1188 / 1098 = 1.081967… → `1.08`.
S2 Ns `2.0` = 2: 122 / 11 = 11.0909… → N 12; MF 2376 / 2196 → `1.08`.
S3 Ns `03.00000000` = 3: 183 / 11 = 16.6363… → N 17; MF 17 × 198 / 3294 = 3366 / 3294 = 1.021857… → `1.02`.
S4 Ns 11: 11 × 61 / 11 = 61 (tam) → N 61; MF 12078 / 12078 = 1 → `1.00`.
Her satırda yük `126.23`, Tc `1098.00`, n 6.
Ns `0` sabiti, `2.00000001` hücresi, satırsız tabloda `1.5` sabiti → INVALID_INPUT.

## positive-ranges
Vb = k = ρ = P = ts = tr = 0.00000001, Ns 1, decimals 8. mb = 10^-24; n = 10^-8 / 10^-24 = 10^16 →
`10000000000000000`; yük = 10^16 × 10^-24 = 10^-8 → `0.00000001`; tL = 10^16 × 10^-8 = 10^8; Tc = 10^8 + 10^-8 →
`100000000.00000001`; Tc / tL = 1 + 10^-16 → N 2; MF = 2 × 10^8 / (10^8 + 10^-8) = 2 / (1 + 10^-16) = 1.99999999999999980… →
`2.00000000`.
tr `0` sabiti ve ts `-0` hücresi → INVALID_INPUT.

## integer-digits-max
Çevrim: Vb = k = ρ = P = 1 → mb 1, n 1, yük 1; ts = 19999999999999999999999999999999.9 → tL aynı; tr =
79999999999999999999999999999999.6 = 4 × tL → Tc = 5 × tL = 99999999999999999999999999999999.5. decimals 1 →
`99999999999999999999999999999999.5` (32 basamak); Ns × Tc / tL = 5 (tam) → N 5; MF = 5 × tL / Tc = 1 → `1.0`;
yük `1.0`. Ara değerler (Ns × Tc, N × tL) de 32 tam basamağı aşmaz.
Aynı girdi decimals 0: Tc tam yarı → yukarı 100000000000000000000000000000000 (33 basamak) → INVALID_INPUT.
Sayılar (decimals 2, Vb = k = ρ = 1, tr 1):
A: P = 32 dokuz, ts 0.00000001, Ns 1 → n = P (32 basamak); yük `99999999999999999999999999999999.00`; tL = P × 10^-8 =
999999999999999999999999.99999999; Tc = 1000000000000000000000000.99999999 → `1000000000000000000000001.00`;
Tc / tL = 1 + 1 / tL → N 2; MF = 2 tL / Tc = 1.999999999999999999999998… → `2.00`.
B: P 1, ts 1, Ns 10^31 → n 1, yük `1.00`, tL 1, Tc `2.00`; N = 10^31 × 2 = 20000000000000000000000000000000
(32 basamak, tam); MF = 1 → `1.00`.
Hemen dışı: Vb 0.1, P 32 dokuz, ts 0.00000001, tr 1, Ns 1 → n = ⌊10 × P⌋ = 999999999999999999999999999999990 (33
basamak; diğer çıkışlar sınır içinde) → INVALID_INPUT. Vb = k = ρ = P = ts = tr = 1, Ns 32 dokuz → N = 2 × Ns =
199999999999999999999999999999998 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Vb 12.00000001, k 0.90000001, ρ 1.80000001, P 90.00000001, ts 30.00000001, tr 600.00000001 (hücreler), Ns 1,
decimals 8. mb = 19.44000034…; P / mb = 4.6296295… → n 4; yük = 4 × mb = 77.76000136|08… → `77.76000136`; tL =
120.00000004; Tc = 720.00000005 → `720.00000005`; Tc / tL = 5.9999999984… → N 6; MF = 720.00000024 / 720.00000005 =
1.00000000026… → `1.00000000`.
tr `600.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örneği 3: rows [] → beş ad eklenir. Örnek 2 sabitleri ve P 15 (n = 0 olurdu): satırsız tabloda alanlar arası
kural denetlenmez → yine beş ad, rows []. Ns `1.5` sabiti → INVALID_INPUT.

## half-up-tie
Vb 10, k 1, ρ 1 → mb 10; P 30 → n 3, yük `30.00`; Ns 1; decimals 2.
T1: ts 3 → tL 9; tr 55 → Tc 64 → `64.00`; 64 / 9 = 7.11… → N 8; MF = 72 / 64 = 1.125 (tam yarı) → `1.13`.
T2: ts 40 → tL 120; tr 600.125 → Tc 720.125 (tam yarı) → `720.13`; 720.125 / 120 = 6.0010… → N 7; MF = 840 / 720.125
= 1.16646… → `1.17`.
T3 (`not-a-tie`): ts 3, tr 55.00000001 → Tc 64.00000001 → `64.00`; N 8; MF = 72 / 64.00000001 = 1.12499999998… →
`1.12`.
T4 (`not-a-tie`): ts 40, tr 600.12499999 → Tc 720.12499999 → `720.12`; N 7; MF 840 / 720.12499999 = 1.16646… →
`1.17`.

## equal-decimal-forms
Vb `012`, k `0.90`, ρ `1.800`, P `090.0`, ts `30.00`, Ns `01`, tr hücresi `0600` → örnek 1 R1 ile aynı: 4, `77.760`,
`720.000`, 6, `1.000`. Hücre `0600` aynen kopyalanır.

## name-matching
Sütunlar `Payload`, `payload`, `" tr"`, `tr`, `Match_Factor`; kapasite `payload`, yükleme dışı süre `" tr"`; diğer
alanlar örnek 1 sabitleri; decimals 3. `Payload`, `tr`, `Match_Factor` adı geçmeyen sütunlardır (`abc`, boş, `x`, `?`).
Satır 1: P 90, tr 600 → 4, `77.760`, `720.000`, 6, `1.000`. Satır 2: P 90, tr 650 → 4, `77.760`, `770.000`, 7,
`1.091`. `{"column": "Tr"}` (tabloda yalnız `tr`) → INVALID_INPUT.

## independent-rows
Örnek 1 R1 satırı iki kez: ikisi de 4, `77.760`, `720.000`, 6, `1.000`.

## fill-factor-over-one
Vb 12, ρ 1.8, ts 30, Ns 1, decimals 3; k sütundan; `x` sütunu hem P hem tr.
K1: k 1.15 → mb 24.84; 90 / 24.84 = 3.6231… → n 3; yük 74.52 → `74.520`; tL 90; Tc = 90 + 90 = 180 → `180.000`;
180 / 90 = 2 → N 2; MF `1.000`.
K2: k `1.0` → mb 21.6; 90 / 21.6 = 4.1666… → n 4; yük `86.400`; tL 120; Tc 210 → `210.000`; 1.75 → N 2; MF 240 / 210
= 1.142857… → `1.143`.
K3: k 1, x 43.2 → 43.2 / 21.6 = 2 (tam) → n 2; yük `43.200`; tL 60; Tc 103.2 → `103.200`; 1.72 → N 2; MF 120 / 103.2
= 1.162790… → `1.163`.

## invalid (sözleşme maddeleri)
decimals 9, -1, `"2"`; n = 0 (hücre ve sabit); Ns `0`, `2.00000001`, satırsız `1.5`; tr `0`; ts `-0`; yuvarlamayla
33 basamaklı Tc; 33 basamaklı n ve N; 9 kesir basamaklı hücre; tabloda `match_factor`; boş hücre; JSON sayısı sabit;
iki anahtarlı kaynak; `{"column":"Tr"}`; fazladan alan; eksik `shovel_count`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["passes", "truck_load", "truck_cycle_time", "truck_count", "match_factor"]


def G(tablo, Vb, k, rho, P, ts, tr, Ns, ondalik):
    return {"table": tablo, "bucket_capacity": Vb, "fill_factor": k, "loose_density": rho, "truck_payload": P,
            "shovel_cycle_time": ts, "truck_travel_time": tr, "shovel_count": Ns, "decimals": ondalik}


def O1(satirlar, ondalik=3, sutunlar=("route", "tr"), **degis):
    """Örnek 1 düzeni: tr sütundan; Vb 12, k 0.9, ρ 1.8, P 90, ts 30, Ns 1 sabit."""
    alan = {"Vb": SAB("12"), "k": SAB("0.9"), "rho": SAB("1.8"), "P": SAB("90"), "ts": SAB("30"),
            "tr": SUT("tr"), "Ns": SAB("1")}
    alan.update(degis)
    return G(T(list(sutunlar), satirlar), ondalik=ondalik, **alan)


def O2(satirlar=(("P1",),), ondalik=2, sutunlar=("pit",), **degis):
    """Örnek 2 düzeni: bütün alanlar sabit; Vb 15, k 0.85, ρ 1.65, P 136, ts 33, tr 900, Ns 2."""
    alan = {"Vb": SAB("15"), "k": SAB("0.85"), "rho": SAB("1.65"), "P": SAB("136"), "ts": SAB("33"),
            "tr": SAB("900"), "Ns": SAB("2")}
    alan.update(degis)
    return G(T(list(sutunlar), [list(s) for s in satirlar]), ondalik=ondalik, **alan)


def BIR(Vb, k, rho, P, ts, tr, Ns, ondalik):
    """Tek satırlı, bütün alanları sabit vektör."""
    return G(T(["id"], [["X"]]), SAB(Vb), SAB(k), SAB(rho), SAB(P), SAB(ts), SAB(tr), SAB(Ns), ondalik)


RT = ["route", "tr"]
ORN1 = [["R1", "600"], ["R2", "650"]]
R1C = ["4", "77.760", "720.000", "6", "1.000"]
R2C = ["4", "77.760", "770.000", "7", "1.091"]
P2C = ["6", "126.23", "1098.00", "12", "1.08"]
HEPSI_C = ["unit", "Vb", "k", "rho", "P", "ts", "tr", "Ns", "note"]
HEPSI = [["U1", "7.6", "0.95", "1.7", "55", "28", "420", "1", ""],
         ["U2", "22", "1.1", "1.9", "220", "36", "1250", "2", "x"],
         ["U3", "4.5", "0.8", "2.0", "36.5", "24", "300", "3", "-"]]
TABAN = [["F80", "80"], ["F20", "20"], ["F39", "39.99999999"], ["F40", "40"]]
TAVAN = [["C1", "600"], ["C2", "600.00000001"], ["C3", "599.99999999"]]
NS = [["S1", "1"], ["S2", "2.0"], ["S3", "03.00000000"], ["S4", "11"]]
N32 = "9" * 32
M = "0.00000001"
TS_B = "19999999999999999999999999999999.9"
TR_B = "79999999999999999999999999999999.6"
SAYI_C = ["P", "ts", "Ns"]
SAYI = [[N32, M, "1"], ["1", "1", "1" + "0" * 31]]
KESIR_C = ["id", "Vb", "k", "rho", "P", "ts", "tr"]
KESIR = [["Q1", "12.00000001", "0.90000001", "1.80000001", "90.00000001", "30.00000001", "600.00000001"]]
BAG = [["T1", "3", "55"], ["T2", "40", "600.125"], ["T3", "3", "55.00000001"], ["T4", "40", "600.12499999"]]
DOLU = [["K1", "1.15", "90"], ["K2", "1.0", "90"], ["K3", "1", "43.2"]]
ADLAR = ["Payload", "payload", " tr", "tr", "Match_Factor"]
ADLAR_S = [["abc", "90", "600", "", "?"], ["", "90", "650", "x", ""]]

VEKTORLER = [
    {"id": "column-travel", "case": "typical", "covers": ["column-travel", "match-factor-one"],
     "oracle": "column-travel", "input": O1(ORN1), "expected": SONUC(RT + YENI, EK(ORN1, [R1C, R2C]))},
    {"id": "two-shovels", "case": "typical", "covers": ["half-up-tie", "two-shovels"], "oracle": "two-shovels",
     "input": O2(), "expected": SONUC(["pit"] + YENI, [["P1"] + P2C])},
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "unnamed-columns-unchecked"],
     "oracle": "all-columns",
     "input": G(T(HEPSI_C, HEPSI), SUT("Vb"), SUT("k"), SUT("rho"), SUT("P"), SUT("ts"), SUT("tr"), SUT("Ns"), 2),
     "expected": SONUC(HEPSI_C + YENI, EK(HEPSI, [["4", "49.10", "532.00", "5", "1.05"],
                                                  ["4", "183.92", "1394.00", "20", "1.03"],
                                                  ["5", "36.00", "420.00", "11", "1.05"]]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "exact-chain"],
     "oracle": "decimals-range", "input": O1(ORN1, 0),
     "expected": SONUC(RT + YENI, EK(ORN1, [["4", "78", "720", "6", "1"], ["4", "78", "770", "7", "1"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O2(ondalik=8),
     "expected": SONUC(["pit"] + YENI, [["P1", "6", "126.22500000", "1098.00000000", "12", "1.08196721"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(ondalik=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O2(ondalik="2")},
    {"id": "passes-floor", "case": "boundary", "covers": ["match-factor-one", "passes-floor"],
     "oracle": "passes-floor",
     "input": O1(TABAN, 2, ["case", "P"], Vb=SAB("10"), k=SAB("1"), rho=SAB("2"), P=SUT("P"), tr=SAB("600")),
     "expected": SONUC(["case", "P"] + YENI, EK(TABAN, [["4", "80.00", "720.00", "6", "1.00"],
                                                        ["1", "20.00", "630.00", "21", "1.00"],
                                                        ["1", "20.00", "630.00", "21", "1.00"],
                                                        ["2", "40.00", "660.00", "11", "1.00"]]))},
    {"id": "passes-zero-cell", "case": "invalid", "covers": ["passes-floor"], "oracle": "sozlesme",
     "input": O1(TABAN + [["F19", "19.99999999"]], 2, ["case", "P"], Vb=SAB("10"), k=SAB("1"), rho=SAB("2"),
                 P=SUT("P"), tr=SAB("600"))},
    {"id": "payload-below-bucket", "case": "invalid", "covers": ["passes-floor"], "oracle": "sozlesme",
     "input": O2(P=SAB("15"))},
    {"id": "truck-count-ceil", "case": "boundary", "covers": ["match-factor-one", "truck-count-ceil"],
     "oracle": "truck-count-ceil", "input": O1(TAVAN, 8, ["case", "tr"]),
     "expected": SONUC(["case", "tr"] + YENI, EK(TAVAN, [
         ["4", "77.76000000", "720.00000000", "6", "1.00000000"],
         ["4", "77.76000000", "720.00000001", "7", "1.16666667"],
         ["4", "77.76000000", "719.99999999", "6", "1.00000000"]]))},
    {"id": "shovel-count-integer", "case": "boundary", "covers": ["shovel-count-integer"],
     "oracle": "shovel-count-integer", "input": O2(NS, 2, ["case", "Ns"], Ns=SUT("Ns")),
     "expected": SONUC(["case", "Ns"] + YENI, EK(NS, [["6", "126.23", "1098.00", "6", "1.08"],
                                                      ["6", "126.23", "1098.00", "12", "1.08"],
                                                      ["6", "126.23", "1098.00", "17", "1.02"],
                                                      ["6", "126.23", "1098.00", "61", "1.00"]]))},
    {"id": "shovel-count-zero", "case": "invalid", "covers": ["shovel-count-integer"], "oracle": "sozlesme",
     "input": O2(Ns=SAB("0"))},
    {"id": "shovel-count-non-integer-cell", "case": "invalid", "covers": ["shovel-count-integer"],
     "oracle": "sozlesme", "input": O2([["S1", "2"], ["S2", "2.00000001"]], 2, ["case", "Ns"], Ns=SUT("Ns"))},
    {"id": "positive-minimum", "case": "boundary", "covers": ["positive-ranges", "shovel-count-integer"],
     "oracle": "positive-ranges", "input": BIR(M, M, M, M, M, M, "1", 8),
     "expected": SONUC(["id"] + YENI, [["X", "10000000000000000", "0.00000001", "100000000.00000001", "2",
                                         "2.00000000"]])},
    {"id": "travel-time-zero", "case": "invalid", "covers": ["positive-ranges"], "oracle": "sozlesme",
     "input": O2(tr=SAB("0"))},
    {"id": "shovel-cycle-negative-zero-cell", "case": "invalid", "covers": ["positive-ranges"],
     "oracle": "sozlesme", "input": O2([["A", "33"], ["B", "-0"]], 2, ["case", "ts"], ts=SUT("ts"))},
    {"id": "integer-digits-max-cycle", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": BIR("1", "1", "1", "1", TS_B, TR_B, "1", 1),
     "expected": SONUC(["id"] + YENI, [["X", "1", "1.0", "99999999999999999999999999999999.5", "5", "1.0"]])},
    {"id": "cycle-time-over-digits-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": BIR("1", "1", "1", "1", TS_B, TR_B, "1", 0)},
    {"id": "integer-digits-max-counts", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": G(T(SAYI_C, SAYI), SAB("1"), SAB("1"), SAB("1"), SUT("P"), SUT("ts"), SAB("1"), SUT("Ns"), 2),
     "expected": SONUC(SAYI_C + YENI, EK(SAYI, [
         [N32, N32 + ".00", "1000000000000000000000001.00", "2", "2.00"],
         ["1", "1.00", "2.00", "2" + "0" * 31, "1.00"]]))},
    {"id": "passes-over-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BIR("0.1", "1", "1", N32, M, "1", "1", 2)},
    {"id": "truck-count-over-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BIR("1", "1", "1", "1", "1", "1", N32, 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": G(T(KESIR_C, KESIR), SUT("Vb"), SUT("k"), SUT("rho"), SUT("P"), SUT("ts"), SUT("tr"), SAB("1"), 8),
     "expected": SONUC(KESIR_C + YENI, EK(KESIR, [["4", "77.76000136", "720.00000005", "6", "1.00000000"]]))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1([["R1", "600.000000001"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O2(()), "expected": SONUC(["pit"] + YENI, [])},
    {"id": "no-rows-cross-field-unchecked", "case": "boundary", "covers": ["no-rows", "passes-floor"],
     "oracle": "no-rows", "input": O2((), P=SAB("15")), "expected": SONUC(["pit"] + YENI, [])},
    {"id": "no-rows-shovel-fraction", "case": "invalid", "covers": ["no-rows", "shovel-count-integer"],
     "oracle": "sozlesme", "input": O2((), Ns=SAB("1.5"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "half-up-tie",
     "input": G(T(["case", "ts", "tr"], BAG), SAB("10"), SAB("1"), SAB("1"), SAB("30"), SUT("ts"), SUT("tr"),
                SAB("1"), 2),
     "expected": SONUC(["case", "ts", "tr"] + YENI, EK(BAG, [["3", "30.00", "64.00", "8", "1.13"],
                                                             ["3", "30.00", "720.13", "7", "1.17"],
                                                             ["3", "30.00", "64.00", "8", "1.12"],
                                                             ["3", "30.00", "720.12", "7", "1.17"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": O1([["R1", "0600"]], Vb=SAB("012"), k=SAB("0.90"), rho=SAB("1.800"), P=SAB("090.0"),
                 ts=SAB("30.00"), Ns=SAB("01")),
     "expected": SONUC(RT + YENI, [["R1", "0600"] + R1C])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-columns-unchecked"],
     "oracle": "name-matching", "input": O1(ADLAR_S, 3, ADLAR, P=SUT("payload"), tr=SUT(" tr")),
     "expected": SONUC(ADLAR + YENI, EK(ADLAR_S, [R1C, R2C]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": O1([ORN1[0], ORN1[0]]), "expected": SONUC(RT + YENI, [ORN1[0] + R1C] * 2)},
    {"id": "fill-factor-over-one", "case": "edge", "covers": ["fill-factor-over-one", "passes-floor", "shared-column"],
     "oracle": "fill-factor-over-one",
     "input": O1(DOLU, 3, ["id", "k", "x"], k=SUT("k"), P=SUT("x"), tr=SUT("x")),
     "expected": SONUC(["id", "k", "x"] + YENI, EK(DOLU, [["3", "74.520", "180.000", "2", "1.000"],
                                                          ["4", "86.400", "210.000", "2", "1.143"],
                                                          ["2", "43.200", "103.200", "2", "1.163"]]))},
    # önkoşullar ve şema
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["R1", "600", ""]], 3, RT + ["match_factor"])},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": O1([["R1", "600"], ["R2", ""]])},
    {"id": "constant-json-number", "case": "invalid", "oracle": "sozlesme", "input": O1(ORN1, P={"constant": 90})},
    {"id": "source-both-keys", "case": "invalid", "oracle": "sozlesme",
     "input": O1(ORN1, tr={"column": "tr", "constant": "600"})},
    {"id": "unknown-column", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": O1(ORN1, tr=SUT("Tr"))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in O1(ORN1).items() if k != "shovel_count"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(ORN1), "availability": "0.9"}},
]
