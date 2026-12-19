# late-interest-simple 0.1.0 sözleşmesi

Görev: her satırda anapara ve gecikme gün sayısından, istekte verilen yıllık oran ve gün tabanıyla basit gecikme faizini (faiz = anapara × oran × gün / gün tabanı) hesaplar ve faizle toplam borcu iki yeni sütun olarak en sona ekler. Kaynak: basit faizin genel tanımı I = P × r × t (faiz yalnız anaparaya işler, faize faiz yürütülmez), t = gün / gün tabanı; gün tabanı uzlaşımları (gerçek gün/365, gerçek gün/360) genel finans bilgisidir. Resmî dayanak olarak yalnız tanım: 3095 sayılı Kanuni Faiz ve Temerrüt Faizine İlişkin Kanun md. 1–2'de faiz ve temerrüt faizinin yıllık oran üzerinden tanımlanması (resmî mevzuat metni; FSEK md. 31 gereği üzerinde fikrî hak yoktur). Hiçbir kanuni faiz, temerrüt faizi, kamu alacağı gecikme zammı ya da aidat gecikme tazminatı oranı ve oran tablosu beceriye gömülmez; oran ve gün tabanı girdidir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "principal_column": ad, "days_column": ad, "annual_rate": ondalık metin, "day_basis": tam sayı, "decimals": 0–8 tam sayı}`; altı alanın hepsi zorunludur, başka alan yok; `principal_column` ile `days_column` birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Bir satır = bir gecikmiş borç kalemi (ör. bir ayın aidatı). Tek işlev: tek oranla, tek dönem için basit faiz.
- **Bileşik faiz yoktur**; dönemlere bölme, aylık/yıllık kapitalizasyon, oranın dönem içinde değişmesi (oran değişim tarihlerine göre bölme), kısmi ödeme mahsubu, asgari/azami faiz sınırı, vergi ve masraf yoktur. Oran değişen dönemler zincirde ayrı satır ya da ayrı çağrı olarak verilir.
- Gün sayısı hazır verilir; tarihten gün hesabı bu becerinin işi değildir (029-09 zincirinde önceden `date-diff-days` ile üretilir: `csv-table-read` → `date-diff-days` → `late-interest-simple` → `table-xlsx-write`). Vade günü dahil mi hariç mi, tatil kaydırması gibi kurallar gün hesabına aittir.
- **Oran sabit parametredir, sütun değildir** (`annual_rate`): bir çağrıdaki bütün satırlara aynı yıllık oran uygulanır. Oran **oran olarak verilir, yüzde değil** (%24 → `0.24`). Aylık bir oran kullanılacaksa çağıran onu yıllığa çevirir (ör. aylık `0.05` → yıllık `0.60`; gün tabanı 360 ile 30 gün tam 0.05 eder); bu dönüşüm ve hangi oranın hukuken uygulanacağı becerinin işi değildir.
- Gün tabanı gömülü değildir (365 ya da 360 varsayılan değildir); her istekte `day_basis` olarak verilir.

## Girdi değerleri

- `annual_rate` (r): JSON metni olarak ondalık metin (`0.24` sayı tipi geçersiz), r ≥ 0 (`0` geçerlidir, bütün faizler sıfır olur; negatif oran geçersiz). Üst sınır yoktur (yalnız desen). `%` işareti geçersizdir. Satır olmasa da doğrulanır.
- `day_basis` (B): JSON tam sayısı, B ≥ 1 (`365.0`, `"365"`, `true`, `null`, `0`, `-360` geçersiz); üst sınır yalnız JSON tam sayı sınırıdır (standart §5.2: |değer| ≤ 2⁵³−1). 360, 365, 366 dışındaki değerler de geçerlidir. Satır olmasa da doğrulanır.
- `decimals` (d): JSON tam sayısı (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ d ≤ 8; satır olmasa da doğrulanır.
- `principal_column` (anapara P): her hücre ondalık metin, P ≥ 0 (`0` ve `-0` geçerlidir, faiz sıfır olur; negatif geçersiz). P, değerce en çok d kesir basamağı taşır (P × 10^d tam sayıdır): d = 2 iken `1500`, `2250.50`, `2250.5` geçerli, `10.005` geçersiz; d = 0 iken `1500.00` geçerli, `1500.5` geçersiz. Böylece toplam borç yuvarlanmadan anapara + faiz olur.
- `days_column` (gün n): her hücre ondalık metin, değerce tam sayı ve ≥ 0: `30`, `030` ve `30.0` geçerli ve 30 sayılır; `-0` sıfırdır ve geçerlidir; `30.5` geçersiz; **negatif gün geçersizdir** (`-1`; erken ödeme ya da vadesi gelmemiş borç zincirde önceden ayıklanır, ör. `table-filter-rows`). Üst sınır yoktur (yalnız desen).

## Hesap

Kesin hesap (Fraction ile tam rasyonel ya da tablo.py bağlamı); kayan nokta ve ara yuvarlama yok. Her satır için:

1. Kesin faiz I = P × r × n / B.
2. Yazılan faiz Iy: I, d kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.125` → d = 2'de `0.13`; `half_even` olsaydı `0.12`). I ≥ 0 olduğundan negatif sonuç çıkmaz.
3. Toplam borç = P + Iy (kesin toplam; P'nin en çok d kesir basamağı olduğundan yeniden yuvarlama gerekmez). Böylece her satırda toplam − anapara = yazılan faiz tam olarak.
- n = 0 ya da r = 0 ya da P = 0 ise faiz `0` (d basamakla) ve toplam P'dir.
- 32 tam basamak sınırı: yazılan faizin ya da toplamın tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. çok büyük oran ya da gün) bütün girdi geçersizdir.

## Çıkış

- Girdi tablosunun bütün sütunları ve satırları aynı sırayla ve hücreleri değiştirilmeden kalır (`30.0` yine `30.0`, `-0` yine `-0`); sonuna sırasıyla sabit adlı `interest`, `total` sütunları eklenir. Satır sayısı ve sırası değişmez.
- Bu iki addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir eşitlik, harf duyarlı: `Interest` sorun değildir ve aynen taşınır).
- `interest` ve `total` her zaman tam d kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `75` → d = 2'de `75.00`); tam kısımda baştaki sıfır yazılmaz (`0` dışında: `0.66`; anapara `01500` ise toplam `1575.00`); negatif sıfır yazılmaz (`-0` anapara → toplam `0.00`).
- Satırsız tablo: `annual_rate`, `day_basis`, `decimals` doğrulanır, adı geçen iki sütunun varlığı ve farklılığı ile `interest`/`total` ad çakışması denetlenir, yalnız iki sütun adı eklenir, satır yoktur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Gun` ≠ `gun`), kırpma ve Unicode normalleştirmesi yapılmaz (`"gun "` ≠ `"gun"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir. `principal_column` ve `days_column` tabloda vardır ve birbirinden farklıdır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz; baştaki sıfırlar geçerlidir). Anapara ve gün hücreleri ile `annual_rate` buna uyar. Boş hücre (`""`), yalnız boşluk, baştaki/sondaki boşluk (`" 30"`), `+` işareti, `.5`, `5.`, virgül (`1.500,50`), binlik ayraç, `%` işareti ve üslü gösterim (`1e2`) geçersizdir.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin, tarih dahil) olduğu gibi taşınır. Aynı değerli satırlar (yinelenen daire ya da borç kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez ve birleştirme yapılmaz.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. (JSON'da yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur.)
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz (bugünün tarihi kullanılmaz; gün sayısı girdidir).

## Elle hesaplanmış örnekler

Örnek 1 — yıllık 0.60, gün tabanı 360, `decimals` 2 (oran yalnız örnek değeridir, resmî veri değildir):

```json
{"table":{"columns":["daire","borc","gun"],
 "rows":[["A","1500","30"],["B","2250.50","45"],["C","800","0"],["D","1000","7.0"]]},
 "principal_column":"borc","days_column":"gun","annual_rate":"0.60","day_basis":360,"decimals":2}
```

Hesap:
- `A`: 1500 × 0.60 × 30 / 360 = 75 → `75.00`; toplam 1500 + 75.00 = `1575.00`.
- `B`: 2250.50 × 0.60 × 45 / 360 = 1350.30 × 0.125 = 168.7875 → `168.79`; toplam `2419.29`.
- `C`: gün 0 → `0.00`; toplam `800.00`.
- `D`: gün `7.0` = 7; 1000 × 0.60 × 7 / 360 = 4200 / 360 = 11.666… → `11.67`; toplam `1011.67`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["daire","borc","gun","interest","total"],
 "rows":[["A","1500","30","75.00","1575.00"],
         ["B","2250.50","45","168.79","2419.29"],
         ["C","800","0","0.00","800.00"],
         ["D","1000","7.0","11.67","1011.67"]]}}}
```

Örnek 2 — gün tabanı 365, tam yarı yuvarlama; `decimals` 2:

```json
{"table":{"columns":["k","p","n"],"rows":[["X","1000","1"],["Y","500","73"],["Z","1","365"]]},
 "principal_column":"p","days_column":"n","annual_rate":"0.24","day_basis":365,"decimals":2}
```

Hesap:
- `X`: 1000 × 0.24 × 1 / 365 = 240 / 365 = 0.6575… → `0.66`; toplam `1000.66`.
- `Y`: 500 × 0.24 × 73 / 365 = 8760 / 365 = 24 → `24.00`; toplam `524.00`.
- `Z`: 1 × 0.24 × 365 / 365 = 0.24 → `0.24`; toplam `1.24`.

```json
{"ok":true,"result":{"table":{"columns":["k","p","n","interest","total"],
 "rows":[["X","1000","1","0.66","1000.66"],["Y","500","73","24.00","524.00"],["Z","1","365","0.24","1.24"]]}}}
```

Örnek 3 — tam yarı: tablo `{"columns":["p","n"],"rows":[["1","365"]]}`, `annual_rate` `"0.125"`, `day_basis` 365, `decimals` 2. I = 0.125 → `half_up` → `0.13`; toplam `1.13`:

```json
{"ok":true,"result":{"table":{"columns":["p","n","interest","total"],"rows":[["1","365","0.13","1.13"]]}}}
```

Örnek 4 — `decimals` 0: tablo `{"columns":["p","n"],"rows":[["1000","10"],["250","30"]]}`, `annual_rate` `"0.18"`, `day_basis` 365. 1000 × 0.18 × 10 / 365 = 1800 / 365 = 4.93… → `5`, toplam `1005`; 250 × 0.18 × 30 / 365 = 1350 / 365 = 3.69… → `4`, toplam `254`:

```json
{"ok":true,"result":{"table":{"columns":["p","n","interest","total"],"rows":[["1000","10","5","1005"],["250","30","4","254"]]}}}
```

Örnek 5 — satırsız tablo `{"columns":["p","n"],"rows":[]}`, `annual_rate` `"0.24"`, `day_basis` 365, `decimals` 2 → `{"ok":true,"result":{"table":{"columns":["p","n","interest","total"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): gün `"-1"`, `"30.5"`, `""` ya da `" 30"`; anapara `"-100"`, `"1.500,50"` ya da `decimals` 2 iken `"10.005"`; `decimals` 0 iken anapara `"1500.5"`; `annual_rate` `"-0.1"`, `"24%"`, JSON sayısı `0.24`; `day_basis` `0`, `-365`, `365.0` ya da `"365"`; `decimals` `9`, `-1`, `2.0` ya da `"2"` (satırsız tabloda da); `principal_column` ile `days_column` aynı ad; tabloda olmayan sütun adı; tabloda zaten `interest` ya da `total` adlı sütun bulunması; eksik alan (ör. `day_basis`); fazladan alan (ör. `"rate_column"` ya da `"compound"`).
