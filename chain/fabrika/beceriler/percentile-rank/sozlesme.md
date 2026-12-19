# percentile-rank 0.1.0 sözleşmesi

Görev: her satırda puan sütununun değerinin, bütün tablo ya da satırın grubu içindeki orta nokta yüzdelik sırasını hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: eğitimde ölçme ve değerlendirmede yaygın orta nokta yüzdelik sıra tanımı, PR = 100 × (B + E / 2) / N (atıf bellekten yapılmıştır, doğrulanmadı). Tanım bu sözleşmenin kendi sözleriyle, sayısal olgu olarak verilir; yönetmelik, sınav kurumu belgesi, ders kitabı ya da yazılım belgesinden metin, tablo ya da kod kopyalanmamıştır.

Kapsam: beceri yalnız bu aritmetik sırayı hesaplar; resmi not, sıralama sonucu, geçme kararı, yerleştirme ya da öğrenci hakkında değerlendirme değildir. Kapsam dışı: yalnız B / N ("daha düşük olanların oranı") tanımı, B + E dahil ("en çok bu kadar") tanımı, enterpolasyonlu yüzdelik (doğrusal ara değer), yüzdelik puandan (belirli bir yüzdeliğe karşılık gelen puan) hesap, ters yön (düşük puanın iyi sayılması). Tanım seçen bir alan yoktur; kip alanı yoktur (standart §3).

## Girdi

```text
{"table": ortak tablo, "score_column": ad, "output_column": ad, "decimals": tam sayı, "group_column": ad}
```

- `table`, `score_column`, `output_column`, `decimals` zorunludur. `group_column` isteğe bağlıdır: yoksa bütün tablo tek gruptur; verilirse sıra yalnız aynı gruptaki satırlar arasında hesaplanır. `group_column` bir kip değil, aynı hesabın kapsam parametresidir (sınıf içi sıra gibi). `null` değeri geçersizdir; grup istenmiyorsa alan hiç yazılmaz. Başka alan yok.
- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py), başka alan yok: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleri; her satır başlık genişliğinde; bütün sütunlardaki bütün hücreler JSON metnidir (sayı, `null`, mantıksal değer geçersizdir).
- `score_column` tabloda vardır. `group_column` verilmişse tabloda vardır ve `score_column`'dan farklıdır. `output_column` tabloda yoktur.
- Ad kuralları: istekteki adlar (`score_column`, `output_column`, `group_column`) boş olamaz ve yalnız boşluk karakterlerinden (Python `str.isspace()` doğru) oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlıdır (`Puan` ≠ `puan`), kırpma ve Unicode normalleştirmesi yapılmaz (`"puan "` ≠ `"puan"`). Tabloda yalnız boşluktan oluşan bir sütun adı bulunabilir, ama istekte adı geçemez.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null`, `-1`, `9` geçersiz); satır olmasa da doğrulanır.
- Puan hücresi ondalık metindir: `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır). İşaret serbesttir (eksi puan geçerlidir); değer aralığı denetlenmez. Boş hücre (`""`), boşluk içeren hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir. Eksik puanlı satır atlanmaz; tek bir geçersiz puan bütün girdiyi geçersiz yapar.
- Grup hücresi herhangi bir JSON metnidir; boş metin (`""`) de geçerli bir grup değeridir ve kendi grubunu oluşturur. Grup eşitliği birebir dizgi eşitliğidir: `9A` ≠ `9a` ≠ `"9A "`.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş metin dahil her metin kabul) ve çıktıya değişmeden geçer.
- Yinelenen değerler (aynı öğrenci kodu iki satırda) denetlenmez; her satır ayrı bir gözlem sayılır ve N'ye girer.
- İstek JSON'unda yinelenen anahtar çağrı sözleşmesine göre `INVALID_JSON` hatasıdır (çıkış 2, "Girdi geçerli JSON değil.").

## Hesap

- Bir satırın grubu G, `group_column` yoksa bütün satırlar, varsa grup hücresi aynı olan satırlardır (satırın kendisi dahil). N = G'nin satır sayısı (N ≥ 1).
- x satırın puanı olmak üzere: B = G içinde puanı sayısal değerce x'ten kesin küçük olan satır sayısı; E = G içinde puanı sayısal değerce x'e eşit olan satır sayısı (satırın kendisi dahil, E ≥ 1). Karşılaştırma sayısal değerledir (`72` = `72.0` = `072`, `-0` = `0`).
- PR = 100 × (B + E / 2) / N = 100 × (2B + E) / (2N), kesin kesir (Fraction ya da kesin Decimal) olarak. Kayan nokta kullanılmaz.
- Yuvarlama: kesin PR, `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `6.25` → `6.3`). PR her zaman pozitiftir; yuvarlanmış değer `0` ya da `100` olabilir (ör. N = 101, en yüksek puan, `decimals` 0: 100 × 201 / 202 ≈ 99.50495 → `100`). Negatif sıfır oluşmaz.
- Yazım: her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz; `75` → `decimals` 2'de `75.00`). PR ≤ 100 olduğundan 32 tam basamak sınırına ulaşılamaz; ayrıca denetim gerekmez.
- Sonuçlar:
  - Aynı gruptaki sayısal değerce eşit puanlar aynı PR'yi alır.
  - Satır sırası sonucu değiştirmez (B ve E sayımdır); grup sırası da önemsizdir.
  - Tek satırlı grup: B = 0, E = 1, N = 1 → PR = 50.
  - Yüksek puan yüksek PR alır.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `output_column`.
- Satır sırası: girdi sırası; girdi hücreleri değişmeden kalır.
- Satırsız tablo geçerlidir: yalnız `output_column` adı eklenir, `rows` boş dizidir; ad kuralları ve `decimals` yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar, saat ve ortam kullanılmaz.

## Geçersiz durumlar

Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz. Geçersiz olanlar:

- Şemaya uymayan girdi: zorunlu alanlardan biri eksik, fazla alan (ör. `"mode"`, `"method"`), bir ad metin değil, `group_column` `null`.
- Ortak tablo kuralı ihlali: `table` nesne değil ya da `columns`/`rows` dışında alan taşıyor, sütunsuz başlık, boş ya da yinelenen sütun adı, başlık genişliğinde olmayan satır, herhangi bir sütunda metin olmayan hücre.
- `score_column` ya da `group_column` tabloda yok (harf duyarlı); `group_column` = `score_column`; `output_column` tabloda var; istekteki bir ad boş ya da yalnız boşluk.
- `decimals` JSON tam sayısı değil ya da 0–8 dışında.
- Bir puan hücresi ondalık metin değil (boş metin dahil).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Örnek 1 (grup yok, eşit puanlar, tam yarılar, `decimals` 1).

Girdi:

```json
{"table":{"columns":["kod","puan"],"rows":[["O-311","72"],["O-312","85.5"],["O-313","72.0"],["O-314","60"],["O-316","91"],["O-317","85.5"],["O-318","72"],["O-319","40"]]},"score_column":"puan","output_column":"yuzdelik_sira","decimals":1}
```

Elle yol: N = 8; sıralı değerler 40, 60, 72, 72, 72, 85.5, 85.5, 91 (`72.0` = `72`). PR = 100 × (2B + E) / 16 = 6.25 × (2B + E).

- 40: B = 0, E = 1 → 6.25 → tam yarı → `6.3`.
- 60: B = 1, E = 1 → 18.75 → `18.8`.
- 72 (üç satır): B = 2, E = 3 → 43.75 → `43.8`.
- 85.5 (iki satır): B = 5, E = 2 → 75 → `75.0`.
- 91: B = 7, E = 1 → 93.75 → `93.8`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","puan","yuzdelik_sira"],"rows":[["O-311","72","43.8"],["O-312","85.5","75.0"],["O-313","72.0","43.8"],["O-314","60","18.8"],["O-316","91","93.8"],["O-317","85.5","75.0"],["O-318","72","43.8"],["O-319","40","6.3"]]}}}
```

Örnek 2 (grup içinde sıra, harf duyarlı grup, tek satırlı grup, `decimals` 2).

Girdi:

```json
{"table":{"columns":["kod","sinif","puan"],"rows":[["O-321","9A","50"],["O-322","9B","70"],["O-323","9A","80"],["O-324","9A","80"],["O-326","9B","40"],["O-327","9A","65"],["O-328","9B","55"],["O-329","9a","90"]]},"score_column":"puan","output_column":"pr","decimals":2,"group_column":"sinif"}
```

Elle yol:

- `9A` (N = 4; 50, 65, 80, 80): 50 → 100 × 1 / 8 = 12.5 → `12.50`; 65 → 100 × 3 / 8 = 37.5 → `37.50`; 80 → B = 2, E = 2 → 100 × 6 / 8 = 75 → `75.00`.
- `9B` (N = 3; 40, 55, 70): 40 → 100 × 1 / 6 = 16.666… → `16.67`; 55 → 100 × 3 / 6 = 50 → `50.00`; 70 → 100 × 5 / 6 = 83.333… → `83.33`.
- `9a` ayrı gruptur (N = 1): 90 → 100 × 1 / 2 = 50 → `50.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","sinif","puan","pr"],"rows":[["O-321","9A","50","12.50"],["O-322","9B","70","83.33"],["O-323","9A","80","75.00"],["O-324","9A","80","75.00"],["O-326","9B","40","16.67"],["O-327","9A","65","37.50"],["O-328","9B","55","50.00"],["O-329","9a","90","50.00"]]}}}
```

Örnek 3 (satırsız tablo).

Girdi:

```json
{"table":{"columns":["kod","sinif","puan"],"rows":[]},"score_column":"puan","output_column":"pr","decimals":0,"group_column":"sinif"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["kod","sinif","puan","pr"],"rows":[]}}}
```

Örnek 4 (geçersiz): Örnek 1'de bir puan `""`, `"72,0"`, `" 72"` ya da `"+72"` olursa; bir puan hücresi JSON sayısı `72` olursa; `score_column` `"Puan"` olursa (tabloda yok); `output_column` `"kod"` olursa; `output_column` `"  "` olursa; `decimals` `9`, `1.0` ya da `"1"` olursa; `"group_column":null` ya da `"group_column":"puan"` yazılırsa; üst düzeye `"method":"interpolate"` eklenirse; Örnek 3'te `decimals` `-1` olursa ya da `score_column` `"not"` olursa (satırsız tabloda da doğrulanır) çıktı (çıkış 2):

```json
{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}
```

## Zincirde yeri

Tek beceri tek işlev (standart §2, §3): yalnız satır başına yüzdelik sırayı ekler. Okuma `csv-table-read`, birleştirme `table-join`, sıralama `table-sort-rows`, eşik işaretleme `table-threshold-flag`, yazma `table-xlsx-write` ile yapılır; çıktı ortak tablo olduğu için bu becerilere doğrudan girer (073-10 Yüzdelik sıra: `csv-table-read` → `percentile-rank` → `table-xlsx-write`).
