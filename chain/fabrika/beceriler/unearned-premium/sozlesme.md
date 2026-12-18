# unearned-premium 0.1.0 sözleşmesi

Görev: her satırda (poliçede) başlangıç, bitiş ve değerleme tarihinden süre gününü ve kalan günü bulur, primi gün esasıyla (günlük oransal yöntem) kazanılmamış ve kazanılmış parçalara ayırır ve dört yeni sütun olarak en sona ekler. Kaynak: genel sigorta muhasebesi aritmetiğinin gün esaslı oransal kazanılmamış prim tanımı (kazanılmamış prim = prim × kalan gün / süre günü); kazanılmış prim ile kazanılmamış prim arasındaki ilişki için kamu malı başvuru 26 U.S.C. §832(b)(4) (ABD federal yasası; kazanılmış prim, yazılan primden kazanılmamış prim değişimi düşülerek bulunur). Yasa günlük yöntemi tarif etmez; günlük yöntem burada kendi sözlerimizle yazılmıştır. Hiçbir yönetmelik, standart, ders kitabı ya da yazılım belgesinden metin, tablo ya da kod kopyalanmamıştır.

Bu beceri aktüer görüşü, rezerv yeterlilik raporu, yasal karşılık hesabı ya da hukuki görüş değildir; yalnız verilen tarihler ve primle aritmetik yapar. Hangi yöntemin ve hangi tutarın yasal karşılık olarak kullanılacağına kullanıcı ve ilgili mevzuat karar verir.

Zincirdeki yeri: `csv-table-read` → `unearned-premium` → `table-group-sum` → `table-xlsx-write` (060-02). Yalnız bu hesap adımını tanımlar; okuma, toplama, sıralama, eşik ve yazma başka becerilerin işidir.

Girdi: `{"table": ortak tablo, "id_column": ad, "start_column": ad, "end_column": ad, "premium_column": ad, "valuation_date": tarih metni, "term_days_column": ad, "unexpired_days_column": ad, "unearned_column": ad, "earned_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok.

- Bütün alanlar zorunludur. Eksik alan, fazla alan ya da `null` değer girdiyi geçersiz yapar.
- `valuation_date` JSON dizgisidir; biçimi aşağıdaki tarih kuralıdır. Bütün satırlar için tek değerleme tarihi vardır.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8.
- `valuation_date`, `decimals` ve bütün adlar satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`Prim` ≠ `prim`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`id_column`, `start_column`, `end_column`, `premium_column`) tabloda bulunur ve dördü birbirinden farklıdır.
- Yeni sütunlar (`term_days_column`, `unexpired_days_column`, `unearned_column`, `earned_column`) tabloda bulunmaz ve dördü birbirinden farklıdır.

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON dizgisi.
- Kimlik hücresi boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır; yalnız boşluktan oluşan hücre geçerli bir kimliktir. Kimlikler birbirinden farklıdır (birebir dizgi eşitliği); yinelenen kimlik girdiyi geçersiz yapar. Kimlik hesaba katılmaz.
- Tarih (başlangıç, bitiş hücreleri ve `valuation_date`): desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`, takvimde var olan gün (proleptik Gregoryen; `2026-02-29` geçersiz, `2024-02-29` geçerli), aralık `0001-01-01`–`9999-12-31`. Boş hücre, boşluk, saat kısmı (`2026-01-01T00:00`), tek haneli ay ya da gün (`2026-1-1`) ve başka biçim geçersizdir.
- Bitiş tarihi başlangıç tarihinden kesin sonradır (aynı gün ya da önce → geçersiz). Değerleme tarihi ile başlangıç ve bitiş arasında hiçbir sıra koşulu yoktur.
- Prim: ondalık metin, desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve geçerlidir), değer ≥ 0. Boşluk, `+`, virgül, üs gösterimi (`1E3`) ve boş hücre geçersizdir.
- Prim kesinliği: prim × 10^`decimals` tam sayı olmalıdır (değerce; yazımdaki sondaki sıfırlar sayılmaz). `decimals` 0 iken `1200.00` geçerli, `1200.40` geçersiz; `decimals` 1 iken `12.30` geçerli, `12.34` geçersiz. Bu kural, yuvarlanmış iki parçanın toplamının primi tam vermesi içindir.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) ya da tam sayıyla yapılır; kayan nokta yoktur.

- Gün farkı: iki tarihin takvim gün sırası farkıdır (bitiş − başlangıç); saat, saat dilimi, iş günü ve tatil yoktur.
- Süre günü T = bitiş − başlangıç (T ≥ 1).
- Bitiş günü sorusu: bu tanımda gün farkı kullanılır. Başlangıç günü kapsamın içinde, bitiş günü kapsamın dışında sayılır (`2026-01-01`→`2027-01-01` poliçesi 365 gündür, 366 değil). Değerleme tarihi o günün başı kabul edilir: değerleme gününden önceki günler kazanılmış, değerleme günü ve sonrası kazanılmamıştır.
- Kalan gün K = bitiş − değerleme, sonra 0 ile T arasına kırpılır: K = min(max(bitiş − değerleme, 0), T). Değerleme başlangıçta ya da önceyse K = T (bütün prim kazanılmamış); değerleme bitişte ya da sonraysa K = 0.
- Kazanılmamış prim U = prim × K / T, kesin hesaplanır ve `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `1.5`→`2`, `2.125`→`2.13`) tek adımda yuvarlanır: U_y.
- Kazanılmış prim E = prim − U_y. Kazanılmış prim kendi kesin değerinden ayrıca yuvarlanmaz; yuvarlanmış kazanılmamıştan çıkarılarak bulunur, böylece U_y + E = prim her satırda tam sağlanır. Prim kesinliği kuralı sayesinde E zaten `decimals` basamağa tam oturur; ek yuvarlama gerekmez. E ≥ 0'dır.
- Ara yuvarlama yoktur; K / T oranı yuvarlanmaz.
- Kapsam dışı: 1/24 ve 1/8 yöntemleri (aylık ve üç aylık yaklaşımlar), 365 ya da 360 günlük sabit yıl, komisyon ve gider indirimi, devam eden riskler karşılığı, reasürans payı, döviz ve kur çevrimi. Bunlar için ayrı beceri gerekir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `term_days_column`, `unexpired_days_column`, `unearned_column`, `earned_column`.
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır (`1200.00` `1200.00` kalır).
- Süre günü ve kalan gün ondalıksız tam sayı metnidir (`365`, `0`).
- Kazanılmamış ve kazanılmış her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz.
- Sonuç sınırı: yazılan bir değerin tam kısmı 32 basamağı aşarsa (|değer| ≥ 10^32) bütün girdi geçersizdir. Bu becerinin kurallarıyla bu durum oluşmaz: U_y ve E primi aşamaz, prim de 32 tam basamaklıdır.
- Satırsız tablo: yalnız dört sütun adı eklenir, `rows` boş kalır; istek alanları, `valuation_date`, `decimals` ve sütun adları yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, bugünün tarihi, saat dilimi, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, çift anahtar ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

### Örnek 1: değerleme başlangıçtan önce, arada ve bitişten sonra

Girdi (`sube` sütunu adı geçmediği için denetlenmez; boş hücresi olduğu gibi kopyalanır):

```json
{"table":{"columns":["police","baslangic","bitis","prim","sube"],"rows":[["P1","2026-01-01","2027-01-01","1200.00","A"],["P2","2026-09-01","2027-09-01","730","B"],["P3","2025-03-01","2026-03-01","480.40",""]]},"id_column":"police","start_column":"baslangic","end_column":"bitis","premium_column":"prim","valuation_date":"2026-06-30","term_days_column":"sure_gun","unexpired_days_column":"kalan_gun","unearned_column":"kazanilmamis","earned_column":"kazanilmis","decimals":2}
```

Hesap:

- P1 (değerleme arada): T = 2027-01-01 − 2026-01-01 = 365. Bitiş − değerleme = 2027-01-01 − 2026-06-30 = 185 (temmuz–aralık 184 gün + 30 haziran 1 gün); 0 ≤ 185 ≤ 365, K = 185. U = 1200 × 185 / 365 = 608.21917808… → `608.22`; E = 1200.00 − 608.22 = `591.78`.
- P2 (değerleme başlangıçtan önce): T = 365. Bitiş − değerleme = 2027-09-01 − 2026-06-30 = 428 > 365, kırpılır: K = 365. U = 730 × 365 / 365 = 730 → `730.00`; E = 730 − 730.00 = `0.00`.
- P3 (değerleme bitişten sonra): T = 2026-03-01 − 2025-03-01 = 365. Bitiş − değerleme = −121 < 0, kırpılır: K = 0. U = 0 → `0.00`; E = 480.40 − 0.00 = `480.40`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["police","baslangic","bitis","prim","sube","sure_gun","kalan_gun","kazanilmamis","kazanilmis"],"rows":[["P1","2026-01-01","2027-01-01","1200.00","A","365","185","608.22","591.78"],["P2","2026-09-01","2027-09-01","730","B","365","365","730.00","0.00"],["P3","2025-03-01","2026-03-01","480.40","","365","0","0.00","480.40"]]}}}
```

### Örnek 2: artık yıl, tam yarı, değerleme tam başlangıçta ve tam bitişte, `decimals` 0

Girdi:

```json
{"table":{"columns":["no","bas","bit","prim"],"rows":[["A1","2023-04-01","2026-04-01","1000"],["A2","2026-03-30","2026-04-01","3"],["A3","2026-01-31","2026-03-31","59"],["A4","2026-03-31","2026-07-01","100.00"]]},"id_column":"no","start_column":"bas","end_column":"bit","premium_column":"prim","valuation_date":"2026-03-31","term_days_column":"T","unexpired_days_column":"K","unearned_column":"U","earned_column":"E","decimals":0}
```

Hesap:

- A1: T = 2026-04-01 − 2023-04-01 = 366 + 365 + 365 = 1096 (29 şubat 2024 içeride). K = 2026-04-01 − 2026-03-31 = 1. U = 1000 × 1 / 1096 = 0.91240875… → `1`; E = 1000 − 1 = `999`.
- A2: T = 2; K = 1. U = 3 × 1 / 2 = 1.5, tam yarı, `half_up` → `2`; E = 3 − 2 = `1`. (Kazanılmış kesin değerinden yuvarlansaydı 1.5 → 2 olur, toplam 4 ederdi; bu yol kullanılmaz.)
- A3 (değerleme tam bitişte): T = 2026-03-31 − 2026-01-31 = 59; K = 0. U = `0`; E = `59`.
- A4 (değerleme tam başlangıçta): T = 2026-07-01 − 2026-03-31 = 92; K = 92. U = 100 → `100`; E = 100.00 − 100 = `0`. Prim `100.00`, `decimals` 0 ile geçerlidir (değeri tam sayı) ve girdi hücresi `100.00` olarak kalır.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["no","bas","bit","prim","T","K","U","E"],"rows":[["A1","2023-04-01","2026-04-01","1000","1096","1","1","999"],["A2","2026-03-30","2026-04-01","3","2","1","2","1"],["A3","2026-01-31","2026-03-31","59","59","0","0","59"],["A4","2026-03-31","2026-07-01","100.00","92","92","100","0"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 1'in isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["police","baslangic","bitis","prim","sube","sure_gun","kalan_gun","kazanilmamis","kazanilmis"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Örnek 1'de P1'in bitişi `2026-01-01` (başlangıçla aynı gün) ya da `2025-12-31` (önce).
- Bir tarih `2026-02-29`, `2026-1-1`, `2026-01-01T00:00` ya da `""`; `valuation_date` `"2026/06/30"`; satır olmasa da.
- Prim `"-1"`, `"1,5"`, `"1E3"` ya da `""`.
- `decimals` 2 iken prim `"12.345"`; `decimals` 0 iken prim `"1200.40"`.
- İki satırda aynı kimlik `"P1"`; kimlik hücresi `""`.
- `earned_column` tabloda zaten var (`"prim"`), ya da `unearned_column` ile aynı ad.
- `start_column` ile `end_column` aynı sütun.
- `decimals` `9`, `-1`, `2.0` ya da `"2"`; satır olmasa da.
- Fazla alan (ör. `"method":"1/24"`) ya da eksik `valuation_date`.
