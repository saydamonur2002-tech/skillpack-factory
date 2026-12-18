# item-analysis 0.1.0 sözleşmesi

Görev: puanlanmış (0/1) öğrenci cevaplarından seçilen her madde için madde güçlük indeksini (p) ve üst-alt grup ayırt edicilik indeksini (D) hesaplayıp madde başına bir satırlık yeni tablo olarak yazar. Kaynak: klasik test kuramındaki madde güçlük indeksi (maddeyi doğru yapanların oranı) ve T. L. Kelley'nin 1939 tarihli %27 üst-alt grup yöntemi (Journal of Educational Psychology'deki üst ve alt grupların seçimine ilişkin makale); atıflar bellekten yapılmıştır, doğrulanmadı. Tanımlar bu sözleşmenin kendi sözleriyle, sayısal olgu olarak verilir; yönetmelik, sınav kurumu belgesi, ders kitabı ya da yazılım belgesinden metin, tablo ya da kod kopyalanmamıştır.

Kapsam: beceri yalnız iki indeksin aritmetik hesabını yapar; madde seçme ya da atma kararı, resmi not, geçme kararı ya da öğrenci hakkında değerlendirme değildir; indeks için "iyi/zayıf madde" eşiği üretmez (eşik gerekiyorsa zincirde `table-threshold-flag` ile, istekte verilen eşikle yapılır). Kapsam dışı: ham cevaptan (A/B/C/D) cevap anahtarıyla puanlama, kısmi puanlı (0/1 dışı) maddeler, nokta çift serili korelasyon, düzeltilmiş madde-toplam korelasyonu, KR-20 ve diğer güvenirlik katsayıları, çeldirici analizi, %27 dışındaki grup oranları (%25, %33 gibi; oran seçen alan yoktur). Kip alanı yoktur (standart §3).

## Girdi

```text
{"table": ortak tablo, "item_columns": [ad, ...], "decimals": tam sayı,
 "item_column": ad, "difficulty_column": ad, "discrimination_column": ad}
```

- Altı alanın hepsi zorunludur, başka alan yok.
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py), başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir). Bir satır = bir öğrenci.
- `item_columns`: en az 1 öğelik JSON dizisi; her öğe tabloda bulunan bir sütun adıdır; öğeler birbirinden farklıdır (aynı madde iki kez yazılırsa geçersiz). Dizinin sırası çıktının satır sırasıdır; madde sütunlarının tablodaki sırası önemsizdir.
- Çıkış sütun adları `item_column`, `difficulty_column`, `discrimination_column` istekte verilir (sabit ad yoktur) ve birbirinden farklıdır. Çıkış yeni tablodur: bu adların girdi tablosunda bulunması sorun değildir.
- Ad kuralları: istekteki bütün adlar (madde adları ve üç çıkış adı) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`M1` ≠ `m1`), kırpma ve Unicode normalleştirmesi yapılmaz (`"m1 "` ≠ `"m1"`). Tabloda yalnız boşluktan oluşan bir sütun adı bulunabilir, ama istekte adı geçemez.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `-1`, `9` geçersiz). p ve D bu basamakla yazılır.
- Madde hücresi tam olarak `"0"` (yanlış ya da boş bırakılmış, puanlanmış hali) ya da `"1"` (doğru) metnidir. Başka her metin geçersizdir: `""` (boş bırakılan madde önceden 0 olarak puanlanmalıdır), `"1.0"`, `"01"`, `"-0"`, `"+1"`, `" 1"`, `"2"`, `"A"`. Tek bir geçersiz hücre bütün girdiyi INVALID_INPUT yapar.
- Satır sayısı N ≥ 2 olmalıdır. Satırsız tablo (N = 0) ve tek satırlı tablo (N = 1) geçersizdir: ayırt edicilik iki ayrı grup gerektirir ve bu sözleşme boş D yazmaz.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya aktarılmaz; öğrenci kodu sütunu gerekmez.
- Yinelenen değerler (aynı öğrenci kodu iki satırda) denetlenmez; her satır ayrı bir öğrenci sayılır.
- İstek JSON'unda yinelenen anahtar çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Hesap

Bütün hesap tam sayı ve kesin kesirle (Fraction ya da kesin Decimal) yapılır; kayan nokta kullanılmaz.

- Toplam puan: her satır için `item_columns` maddelerindeki 1'lerin sayısı (tam sayı, 0 ile madde sayısı arası). Yalnız seçilen maddeler toplanır; maddenin kendisi de toplamın içindedir (düzeltilmiş toplam kapsam dışı).
- Grup büyüklüğü: g = round_half_up(N × 27 / 100), kesin; tam yarıda yukarı (N = 50 → 13.5 → 14). Örnek değerler: N = 2 → 1 (54/100), 3 → 1, 4 → 1, 5 → 1 (1.35), 6 → 2 (1.62), 10 → 3 (2.7), 40 → 11 (10.8).
- g ≥ 1 ve 2g ≤ N (kanıt): N ≥ 2 için N × 27 / 100 ≥ 54/100 olduğundan g ≥ 1'dir ("en az 1" kuralı kendiliğinden sağlanır). Yuvarlamadan g ≤ 27N / 100 + 1/2, yani 2g ≤ 54N / 100 + 1. N ≥ 3 için 54N / 100 + 1 ≤ N ⇔ 46N ≥ 100 ⇔ N ≥ 2.18 olduğundan 2g ≤ N; N = 2 için g = 1 ve 2g = 2 = N. Böylece üst ve alt grup hiçbir zaman örtüşmez (N = 2'de bütün satırları kapsar).
- Sıralama: satırlar toplam puana göre azalan sıraya dizilir; eşit toplamlarda girdi sırası korunur (kararlı sıralama). Bu sıranın ilk g satırı üst grup, son g satırı alt gruptur.
- Eşitlikte sınır: grup sınırına düşen eşit toplamlı satırlardan hangisinin gruba gireceği yalnız girdi sırasına bağlıdır; aynı veri farklı satır sırasıyla verilirse D değişebilir (Örnek 1'in sonundaki not). Beceri eşit toplamlı satırları gruplara bölüştürmez, ortalama almaz, grubu büyütmez.
- Her madde j için:
  - Güçlük indeksi p_j = (bütün satırlarda j'nin 1 sayısı) / N. 0 ≤ p ≤ 1; büyük p kolay madde demektir.
  - Üst grup oranı p_Ü = (üst gruptaki 1 sayısı) / g; alt grup oranı p_A = (alt gruptaki 1 sayısı) / g.
  - Ayırt edicilik indeksi D_j = p_Ü − p_A = (Ü − A) / g, kesin; −1 ≤ D ≤ 1, eksi olabilir.
- Yuvarlama: p ve D kesin değerlerinden `decimals` kesir basamağına `half_up` ile tek adımda yuvarlanır (tam yarıda sıfırdan uzağa: 1/8 → `decimals` 2'de `0.13`, −1/8 → `-0.13`, 1/2 → `decimals` 0'da `1`, −1/2 → `-1`). Bir değer yuvarlanmış başka bir değerden türetilmez (D, yuvarlanmış p_Ü ve p_A'dan değil kesin kesirden yuvarlanır).
- Yazım: her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (D = 0 → `0.00`; −1/1000 yuvarlanınca `0.00`, `-0.00` değil). |p| ≤ 1 ve |D| ≤ 1 olduğundan 32 tam basamak sınırına ulaşılamaz; ayrıca denetim gerekmez.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[item_column, difficulty_column, discrimination_column],"rows":[[madde adı, p, D], ...]}}}`, çıkış 0.
- Sütun sırası tam olarak budur. Satır sırası `item_columns` sırasıdır; madde başına tam bir satır. Madde hücresi istekteki madde adının birebir kopyasıdır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: altı alandan biri eksik, fazla alan (ör. `"mode"`, `"group_ratio"`, `"answer_key"`), `item_columns` dizi değil ya da boş dizi, bir ad metin değil.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- Bir madde sütunu tabloda yok (harf duyarlı); `item_columns` içinde yinelenen ad; üç çıkış adından ikisi aynı; istekteki bir ad boş ya da yalnız boşluk.
- `decimals` JSON tam sayısı değil ya da 0–8 dışında.
- Bir madde hücresi tam olarak `"0"` ya da `"1"` değil.
- Satır sayısı 0 ya da 1.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (N = 10, g = 3, grup sınırında eşit toplamlar, eksi ve sıfır D, istek sırası tablo sırasından farklı, `decimals` 2).

Girdi:

```json
{"table":{"columns":["kod","m1","m2","m3","m4","not"],"rows":[["O-111","1","0","0","1",""],["O-112","0","1","0","1",""],["O-113","0","0","1","1","?"],["O-114","0","0","1","1",""],["O-115","1","0","1","1",""],["O-116","1","0","0","1",""],["O-117","0","1","1","0",""],["O-118","0","1","1","0",""],["O-119","1","1","1","1",""],["O-120","0","0","0","0",""]]},"item_columns":["m3","m1","m2","m4"],"decimals":2,"item_column":"madde","difficulty_column":"p","discrimination_column":"D"}
```

Elle yol:

- g = round_half_up(10 × 27 / 100 = 2.7) = 3.
- Toplamlar (girdi sırasıyla): O-111 2, O-112 2, O-113 2, O-114 2, O-115 3, O-116 2, O-117 2, O-118 2, O-119 4, O-120 0.
- Azalan, eşitlikte girdi sırası: O-119 (4), O-115 (3), O-111, O-112, O-113, O-114, O-116, O-117, O-118 (hepsi 2), O-120 (0).
- Üst grup: O-119, O-115, O-111. Alt grup: O-117, O-118, O-120. Toplamı 2 olan yedi satırdan üst gruba yalnız ilki, alt gruba yalnız son ikisi girer; seçim girdi sırasındandır.
- `m3`: 1'ler O-113, O-114, O-115, O-117, O-118, O-119 → p = 6/10 → `0.60`; Ü = 2 (O-119, O-115), A = 2 (O-117, O-118) → D = 0/3 → `0.00`.
- `m1`: 1'ler O-111, O-115, O-116, O-119 → p = 4/10 → `0.40`; Ü = 3, A = 0 → D = 3/3 → `1.00`.
- `m2`: 1'ler O-112, O-117, O-118, O-119 → p = 4/10 → `0.40`; Ü = 1 (O-119), A = 2 (O-117, O-118) → D = −1/3 = −0.333… → `-0.33`.
- `m4`: 1'ler O-111, O-112, O-113, O-114, O-115, O-116, O-119 → p = 7/10 → `0.70`; Ü = 3, A = 0 → D = 1 → `1.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["madde","p","D"],"rows":[["m3","0.60","0.00"],["m1","0.40","1.00"],["m2","0.40","-0.33"],["m4","0.70","1.00"]]}}}
```

Not (girdi sırasına bağlılık): aynı tabloda O-111 ile O-112 satırları yer değiştirirse üst grup O-119, O-115, O-112 olur (alt grup aynı kalır). O zaman `m1` için Ü = 2 → D = 2/3 → `0.67`; `m2` için Ü = 2 → D = 0 → `0.00`; `m3` ve `m4` değişmez; p değerleri değişmez.

Örnek 2 (N = 6, g = 2, tam yarılar, `decimals` 0).

Girdi:

```json
{"table":{"columns":["kod","s1","s2","s3"],"rows":[["O-021","1","0","1"],["O-022","0","1","1"],["O-023","0","1","1"],["O-024","1","0","0"],["O-026","1","0","0"],["O-027","0","1","1"]]},"item_columns":["s1","s2","s3"],"decimals":0,"item_column":"item","difficulty_column":"difficulty","discrimination_column":"discrimination"}
```

Elle yol:

- g = round_half_up(6 × 27 / 100 = 1.62) = 2.
- Toplamlar: O-021 2, O-022 2, O-023 2, O-024 1, O-026 1, O-027 2. Azalan, kararlı: O-021, O-022, O-023, O-027, O-024, O-026.
- Üst grup: O-021, O-022. Alt grup: O-024, O-026.
- `s1`: p = 3/6 = 1/2 → tam yarı → `1`; Ü = 1, A = 2 → D = −1/2 → sıfırdan uzağa → `-1`.
- `s2`: p = 3/6 → `1`; Ü = 1, A = 0 → D = 1/2 → `1`.
- `s3`: p = 4/6 = 2/3 → `1`; Ü = 2, A = 0 → D = 1 → `1`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["item","difficulty","discrimination"],"rows":[["s1","1","-1"],["s2","1","1"],["s3","1","1"]]}}}
```

Örnek 3 (en küçük geçerli tablo N = 2, g = 1, eşit toplam, `decimals` 3).

Girdi:

```json
{"table":{"columns":["kod","a","b"],"rows":[["O-041","1","0"],["O-042","1","0"]]},"item_columns":["a","b"],"decimals":3,"item_column":"madde","difficulty_column":"guclukp","discrimination_column":"ayirt"}
```

Elle yol: g = round_half_up(54/100) = 1; iki toplam da 1, kararlı sırada üst grup O-041, alt grup O-042. `a`: p = 2/2 → `1.000`, D = (1 − 1)/1 → `0.000`. `b`: p = 0/2 → `0.000`, D = 0 → `0.000`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["madde","guclukp","ayirt"],"rows":[["a","1.000","0.000"],["b","0.000","0.000"]]}}}
```

Örnek 4 (geçersiz): Örnek 3'ün tek satırı bırakılırsa (N = 1) ya da `rows` boş dizi olursa; Örnek 1'de bir madde hücresi `""`, `"1.0"`, `" 1"`, `"2"` ya da `"B"` olursa; bir madde hücresi JSON sayısı `1` olursa; `item_columns` `[]` olursa, `["m1","m1"]` olursa ya da `"M1"` içerirse (tabloda yok); `difficulty_column` ile `discrimination_column` aynı ad olursa; `item_column` `" "` olursa; `decimals` `9` ya da `2.0` olursa; üst düzeye `"group_ratio":"0.33"` ya da `"answer_key":["A","C"]` eklenirse çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız madde başına p ve D tablosunu üretir. Okuma `csv-table-read`, öğrenci bilgisiyle birleştirme `table-join`, sıralama `table-sort-rows`, eşik işaretleme `table-threshold-flag`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer (073-04 Sınav madde analizi: `csv-table-read` → `item-analysis` → `table-xlsx-write`).
