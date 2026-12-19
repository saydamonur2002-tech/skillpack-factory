# life-annuity-pv 0.1.0 sözleşmesi

Görev: yaş başına ölüm olasılığı (q_x) içeren mortalite tablosu, yıllık faiz oranı ve başlangıç nüfusundan her yaş için hayatta kalan sayısını (l_x), ölen sayısını (d_x), ömür boyu peşin anüitenin bugünkü değerini (ä_x) ve ömür boyu sigortanın bugünkü değerini (A_x) hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: genel aktüerya aritmetiğinin yaşam tablosu ve bileşik faizle iskonto tanımları; kamu malı başvurular ABD Sosyal Güvenlik İdaresi (SSA) Actuarial Study yaşam tablosu fonksiyon tanımları (l_x, d_x, q_x ilişkisi) ve ABD Gelir İdaresi IRS Publication 1457 "Actuarial Valuations" (hayat şartlı ödemelerin faizle bugünkü değeri) — ABD hükümeti eserleri. Formüller kendi sözlerimizle yazılmıştır; bu belgelerin ya da başka bir kaynağın mortalite tabloları, faktör tabloları, metni ya da kodu kopyalanmamıştır. Mortalite tablosu ve faiz kodda sabit değildir; girdide ve istekte verilir.

Bu beceri aktüer görüşü, rezerv yeterlilik raporu, yasal karşılık hesabı, prim hesabı ya da hukuki görüş değildir; yalnız verilen tablo ve faizle aritmetik yapar. Tablonun ve faizin uygunluğuna kullanıcı karar verir.

Zincirdeki yeri: `csv-table-read` → `life-annuity-pv` → `table-xlsx-write` (060-06). Yalnız bu hesap adımını tanımlar; okuma, sıralama, birleştirme ve yazma başka becerilerin işidir (yaşa göre sıralı olmayan tablo önce `table-sort-rows` ile sıralanmalıdır).

Girdi: `{"table": ortak tablo, "age_column": ad, "qx_column": ad, "interest_rate": ondalık metin, "radix": tam sayı metni, "lx_column": ad, "dx_column": ad, "annuity_due_column": ad, "insurance_column": ad, "decimals": 0–8 tam sayı, "factor_decimals": 1–10 tam sayı}`; başka alan yok.

- Bütün alanlar zorunludur. Eksik alan, fazla alan ya da `null` değer girdiyi geçersiz yapar.
- `interest_rate` (i) JSON dizgisidir (`0.04` JSON sayısı geçersiz, `"0.04"` geçerli), ondalık metin desenine uyar, kesir olarak yazılır (`"0.04"` = %4; `"4"` yüzde değil 4 katı sayılır ve aralık dışıdır) ve 0 < i ≤ 1'dir (`"0"` ve `"-0"` geçersiz).
- `radix` JSON dizgisidir, desen `^[1-9][0-9]{0,31}$`: pozitif tam sayı, başında sıfır yok, en çok 32 basamak (`"0"`, `"01000"`, `"1000.0"`, `"1E3"`, `1000` JSON sayısı geçersiz).
- `decimals` ve `factor_decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz); `decimals` 0–8, `factor_decimals` 1–10.
- `interest_rate`, `radix`, `decimals`, `factor_decimals` ve bütün adlar satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`qx` ≠ `QX`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`age_column`, `qx_column`) tabloda bulunur ve birbirinden farklıdır.
- Yeni sütunlar (`lx_column`, `dx_column`, `annuity_due_column`, `insurance_column`) tabloda bulunmaz ve dördü birbirinden farklıdır.

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON dizgisi.
- Bir satır = bir tam yaş.
- Yaş hücresi: tam sayı metni, desen `^(0|[1-9][0-9]{0,2})$`, değer 0–130 (`131`, `-1`, `060`, `60.0`, `+60`, `" 60"` ve boş hücre geçersiz).
- Yaş dizisi: ilk satırın yaşı 0–130 arasında herhangi bir değer olabilir; sonraki her satırın yaşı bir önceki satırınkinin tam 1 fazlasıdır. Azalan, atlayan (ara yaş eksik) ya da yinelenen yaş girdiyi geçersiz yapar; beceri sıralamaz. Bu yüzden tablo en çok 131 satırdır.
- q_x hücresi: ondalık metin, desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve geçerlidir), 0 ≤ q_x ≤ 1. Boşluk, `+`, virgül, üs gösterimi ve boş hücre geçersizdir.
- Tablo kapanışı: son satırın q değeri tam 1'dir (değerce: `1`, `1.0`, `1.00000000` geçerli; `0.99999999` geçersiz). Ara satırlarda q = 1 de geçerlidir; o yaştan sonraki satırlarda l ve d 0 olur, ä ve A yine aşağıdaki özyinelemeyle hesaplanır.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta yoktur. Ara sonuçlar (v, l, d, ä, A) yuvarlanmaz; yalnız yazılan değerler yuvarlanır.

- v = 1 / (1 + i); iskonto oranı d = i / (1 + i).
- Satırlar yukarıdan aşağı 0, 1, …, N − 1 diye numaralanır; x satırın yaşıdır.
- Yaşam tablosu (yukarıdan aşağı): ilk satırda l = radix; sonraki satırda l_(x+1) = l_x × (1 − q_x); her satırda d_x = l_x × q_x. Son satırda q = 1 olduğundan d = l'dir.
- Değerler (aşağıdan yukarı): son satırda ä = 1, A = v. Önceki satırlarda ä_x = 1 + v × (1 − q_x) × ä_(x+1) ve A_x = v × q_x + v × (1 − q_x) × A_(x+1). (Son satırın değerleri, tablonun bittiği yerde ä = A = 0 alınarak aynı formülden de çıkar.)
- Anlamı: ä_x, x yaşındaki kişi hayatta oldukça her yıl başında 1 birim ödenen ömür boyu anüitenin; A_x, ölüm yılının sonunda 1 birim ödenen ömür boyu sigortanın bugünkü değeridir. İkisi de l ve radix'ten bağımsızdır; yalnız q ve i'ye bağlıdır.
- Denetim özdeşliği: kesin değerlerde her satırda A_x = 1 − d × ä_x sağlanır (Örnek 1 ve 2'de gösterilmiştir). Yuvarlanmış yazılı değerler bu özdeşliği son basamakta sağlamayabilir; beceri yazılı değerleri bu özdeşliğe göre düzeltmez.
- Yuvarlama: l ve d `decimals`, ä ve A `factor_decimals` kesir basamağına, kesin değerden tek adımda `half_up` ile (tam yarıda sıfırdan uzağa: `149.985`→`149.99`) yuvarlanır.
- Kapsam dışı: süreli (geçici) anüite ve süreli sigorta, sonradan ödemeli (dönem sonu) anüite, yıl içi kesirli ödemeler ve kesirli yaş, ertelenmiş anüite, gider ve kâr yüklemesi, seçim (select) tabloları, iki ya da çok hayatlı fonksiyonlar, komütasyon sütunları, net ya da brüt prim ve rezerv hesabı. Bunlar için ayrı beceri gerekir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `lx_column`, `dx_column`, `annuity_due_column`, `insurance_column`.
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır (`0.25` `0.25` kalır).
- l ve d her zaman tam `decimals` kesir basamağıyla (`decimals` 0 ise nokta yazılmaz); ä ve A her zaman tam `factor_decimals` kesir basamağıyla (`1` → `1.000000`). Negatif sıfır yazılmaz (değerler negatif olamaz; `0` → `0` ya da `0.00`).
- Kesir basamağı uyarısı: `factor_decimals` 9 ya da 10 ise ä ve A hücreleri 8'den çok kesir basamağı taşır; bu hücreler ortak ondalık desenine (`{1,8}` kesir) uymaz ve zincirde onları ondalık olarak okuyan beceriler reddeder. Bu beceri yazarken ortak desenin 8 kesir sınırını uygulamaz; bu iki sütunda kesir tam `factor_decimals` basamaktır. Aritmetik zincir için `factor_decimals` ≤ 8 seçilmelidir.
- Sonuç sınırı: yazılan bir değerin tam kısmı 32 basamağı aşarsa (|değer| ≥ 10^32) bütün girdi geçersizdir. Bu becerinin kurallarıyla bu durum oluşmaz: l ve d radix'i aşmaz (radix ≤ 32 basamaklı tam sayı), ä satır sayısını (≤ 131), A 1'i aşmaz.
- Satırsız tablo: yalnız dört sütun adı eklenir, `rows` boş kalır; son satır koşulu aranmaz; istek alanları (`interest_rate`, `radix`, basamaklar) ve sütun adları yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, çift anahtar ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

Örneklerdeki mortalite tabloları uydurmadır; hiçbir gerçek nüfusu ya da yayımlanmış tabloyu temsil etmez.

### Örnek 1: 5 yaşlık tablo, i = 0.04

Girdi (`kaynak` sütunu adı geçmediği için denetlenmez; boş hücresi olduğu gibi kopyalanır):

```json
{"table":{"columns":["yas","qx","kaynak"],"rows":[["60","0.1","t"],["61","0.2","t"],["62","0.25","t"],["63","0.4",""],["64","1","t"]]},"age_column":"yas","qx_column":"qx","interest_rate":"0.04","radix":"1000","lx_column":"lx","dx_column":"dx","annuity_due_column":"a_pesin","insurance_column":"A_omur","decimals":0,"factor_decimals":6}
```

Hesap: v = 1 / 1.04 = 25/26 = 0.96153846…; d = 0.04 / 1.04 = 1/26.

- Yaşam tablosu: l_60 = 1000, d_60 = 100; l_61 = 1000 × 0.9 = 900, d_61 = 180; l_62 = 900 × 0.8 = 720, d_62 = 180; l_63 = 720 × 0.75 = 540, d_63 = 216; l_64 = 540 × 0.6 = 324, d_64 = 324 (q = 1).
- Yaş 64 (son satır): ä = 1 → `1.000000`; A = v = 0.96153846… → `0.961538`.
- Yaş 63: ä = 1 + v × 0.6 × 1 = 41/26 = 1.57692307… → `1.576923`; A = v × 0.4 + v × 0.6 × v = 635/676 = 0.93934911… → `0.939349`.
- Yaş 62: ä = 1 + v × 0.75 × 1.57692307… = 2.13720414… → `2.137204`; A = v × 0.25 + v × 0.75 × 0.93934911… = 0.91779984… → `0.917800` (sondaki sıfırlar yazılır).
- Yaş 61: ä = 1 + v × 0.8 × 2.13720414… = 2.64400318… → `2.644003`; A = v × 0.2 + v × 0.8 × 0.91779984… = 0.89830756… → `0.898308`.
- Yaş 60: ä = 1 + v × 0.9 × 2.64400318… = 3.28807968… → `3.288080`; A = v × 0.1 + v × 0.9 × 0.89830756… = 0.87353539… → `0.873535`.
- Özdeşlik: yaş 60'ta 1 − d × ä = 1 − 3.28807968… / 26 = 1 − 0.12646460… = 0.87353539… = A_60; yaş 63'te 1 − (41/26) / 26 = 1 − 41/676 = 635/676 = A_63.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["yas","qx","kaynak","lx","dx","a_pesin","A_omur"],"rows":[["60","0.1","t","1000","100","3.288080","0.873535"],["61","0.2","t","900","180","2.644003","0.898308"],["62","0.25","t","720","180","2.137204","0.917800"],["63","0.4","","540","216","1.576923","0.939349"],["64","1","t","324","324","1.000000","0.961538"]]}}}
```

### Örnek 2: üst yaş sınırı 130, tam yarıda yuvarlama, i = 0.1

Girdi:

```json
{"table":{"columns":["x","q"],"rows":[["128","0.0001"],["129","0.15"],["130","1"]]},"age_column":"x","qx_column":"q","interest_rate":"0.1","radix":"1000","lx_column":"l","dx_column":"d","annuity_due_column":"a","insurance_column":"A","decimals":2,"factor_decimals":4}
```

Hesap: v = 1 / 1.1 = 10/11 = 0.90909090…; d = 0.1 / 1.1 = 1/11.

- Yaşam tablosu: l_128 = 1000 → `1000.00`, d_128 = 0.1 → `0.10`; l_129 = 1000 × 0.9999 = 999.9 → `999.90`, d_129 = 999.9 × 0.15 = 149.985, tam yarı → `149.99`; l_130 = 999.9 × 0.85 = 849.915 (kesin değer kullanılır, 849.92 değil), tam yarı → `849.92`; d_130 = 849.915 → `849.92`.
- Yaş 130: ä = 1 → `1.0000`; A = 10/11 = 0.90909090… → `0.9091`.
- Yaş 129: ä = 1 + (10/11) × 0.85 × 1 = 1.77272727… → `1.7727`; A = (10/11) × 0.15 + (10/11) × 0.85 × (10/11) = 0.83884297… → `0.8388`. Özdeşlik: 1 − 1.77272727… / 11 = 0.83884297… = A_129.
- Yaş 128: ä = 1 + (10/11) × 0.9999 × 1.77272727… = 2.61140909… → `2.6114`; A = 1 − 2.61140909… / 11 = 0.76259917… → `0.7626` (özyinelemeyle de aynı: (10/11) × 0.0001 + (10/11) × 0.9999 × 0.83884297…).

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["x","q","l","d","a","A"],"rows":[["128","0.0001","1000.00","0.10","2.6114","0.7626"],["129","0.15","999.90","149.99","1.7727","0.8388"],["130","1","849.92","849.92","1.0000","0.9091"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 1'in isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["yas","qx","kaynak","lx","dx","a_pesin","A_omur"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Örnek 1'de son satırın q değeri `"0.9"` (tablo kapanmıyor).
- Örnek 1'de yaşlar `60, 61, 63, …` (atlama), `60, 60, …` (yineleme) ya da `61, 60, …` (azalma).
- Yaş hücresi `"131"`, `"060"`, `"60.0"` ya da `""`.
- q hücresi `"1.1"`, `"-0.1"`, `"0,1"` ya da `""`.
- `interest_rate` `"0"`, `"1.1"`, `"-0.04"`, `"4%"` ya da `0.04` (JSON sayısı); satır olmasa da.
- `radix` `"0"`, `"01000"`, `"1000.0"` ya da `"-1000"`; satır olmasa da.
- `decimals` `9`; `factor_decimals` `0` ya da `11`; satır olmasa da.
- `lx_column` tabloda zaten var (`"qx"`), ya da `dx_column` ile aynı ad.
- `age_column` ile `qx_column` aynı sütun; ya da fazla alan (ör. `"term":10`).
