# portfolio-return-twr 0.1.0 sözleşmesi

Görev: alt dönemlere bölünmüş bir portföyün her alt dönemi için dönem başı değer, dönem başında gelen net nakit akışı ve dönem sonu değerden alt dönem getirisini ve o satıra kadar zincirlenmiş zaman ağırlıklı kümülatif getiriyi hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: genel yatırım matematiğinin zaman ağırlıklı getiri tanımı: ölçüm dönemi nakit akışı anlarında alt dönemlere bölünür, her alt dönemin getirisi akıştan bağımsız hesaplanır ve (1 + getiri) çarpanları geometrik olarak zincirlenir. Bu, kamuya açık bir matematiksel tanımdır; GIPS metni, SPK düzenlemeleri, ders kitapları ya da yazılım belgelerinden metin, tablo veya kod kopyalanmamıştır; tanım bu sözleşmenin kendi sözleriyledir.

Girdi: `{"table": ortak tablo, "period_column": ad, "begin_column": ad, "end_column": ad, "flow_column": ad, "period_return_column": ad, "cumulative_return_column": ad, "decimals": tam sayı}`; sekiz alan da zorunludur, başka alan yok.

## Kapsam

- Bir satır = bir alt dönem. Satırların tablo sırası zaman sırasıdır; beceri sıralama yapmaz, dönem kimliğinden sıra çıkarmaz.
- Model: alt dönem başında portföy değeri B ölçülür, hemen ardından net nakit akışı A gelir (giriş artı, çıkış eksi), dönem sonunda değer E ölçülür. Alt dönem getirisi r = (E − (B + A)) / (B + A). Akışın dönem ortasında ya da sonunda gelmesi modellenmez.
- Kümülatif getiri (satır k) = (1 + r_1) × (1 + r_2) × … × (1 + r_k) − 1; r_1 tablonun ilk satırıdır.
- Getiriler kesir olarak yazılır, yüzde olarak değil (`0.0123` = %1,23).
- Kapsam dışı: yıllıklandırma, gün ağırlıklı (Dietz ya da değiştirilmiş Dietz) yöntem, dönem içi akış zamanlaması, ücret ve vergi düşümü (brüt/net getiri ayrımı), karşılaştırma ölçütü, para birimi çevirisi. Beceri yalnız yukarıdaki iki formülü uygular.
- Dönemler arası süreklilik denetlenmez: bir satırın B değerinin önceki satırın E değerine eşit olması gerekmez ve eşit olmaması hata sayılmaz.
- Beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen değerlerden aritmetik hesap yapar. Sonuç resmî bir performans sunumu (ör. GIPS uyumlu beyan) değildir.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre (sayı, `null`, `true`) girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yoktur, harf duyarlıdır (`Donem` ≠ `donem`); yalnız `""` boş sayılır; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tam o adla eşleşir.
- Dört girdi sütunu (`period_column`, `begin_column`, `end_column`, `flow_column`) tabloda vardır ve birbirinden farklıdır. İki yeni sütun (`period_return_column`, `cumulative_return_column`) tabloda yoktur ve birbirinden farklıdır.
- Dönem kimliği hücresi `""` olamaz; kimlikler birbirinden farklıdır (birebir dizgi eşitliği; yinelenen kimlik girdiyi geçersiz yapar). Kimliğin içeriği başka kurala bağlı değildir (tarih, sayı ya da serbest metin olabilir) ve sıralama için kullanılmaz.
- Dönem başı değer B ve dönem sonu değer E ondalık metin ve ≥ 0'dır. Net akış A ondalık metindir ve eksi olabilir.
- Her satırda B + A > 0 olmalıdır; B + A ≤ 0 (ör. B `100`, A `-100`) bütün girdiyi geçersiz yapar.
- E = 0 geçerlidir (r = −1, portföy tümüyle kaybedilmiştir). Bu durumda o satırdan sonraki bütün kümülatif getiriler −1'dir (çarpan 0 olduğundan).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır). Boş hücre (`""`), boşluk içeren hücre (`" 5"`), `+5`, `5.`, `.5`, `1e3`, virgüllü yazım desene uymaz ve geçersizdir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz) ve satır olmasa da doğrulanır.
- Adı geçmeyen sütunların içeriği denetlenmez (yalnız ortak tablo gereği metin olmaları gerekir) ve olduğu gibi kopyalanır.

## Hesap

- Bütün hesap kesin kesirle (Fraction) yapılır; kayan nokta ve Decimal yaklaşığı kullanılmaz. Girdi metinleri kesin rasyonel sayıya çevrilir.
- Her satır için: P = B + A; r = (E − P) / P (eşdeğeri 1 + r = E / P).
- Kümülatif çarpan G_0 = 1, G_k = G_{k−1} × (1 + r_k); kümülatif getiri c_k = G_k − 1. Ara adımlarda yuvarlama yoktur: c_k yuvarlanmış r değerlerinden değil, kesin r değerlerinden hesaplanır.
- Yazım: r_k ve c_k ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `-0.125`→`-0.13`) tek adımda yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`-0.001`, `decimals` 2 → `0.00`).
- r ≥ −1 ve c ≥ −1 her zaman sağlanır. Yazılacak herhangi bir değerin tam kısmı 32 basamağı aşarsa (yuvarlanmış metin desene sığmazsa; ör. P çok küçük, E çok büyükken) bütün girdi geçersizdir.
- Kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `period_return_column`, sonra `cumulative_return_column`. Satır sırası ve girdi hücreleri değişmez.
- Satırsız tablo: girdi sütunları ve iki yeni sütun adıyla satırsız sonuç döner (`decimals` ve ad kuralları yine doğrulanır).

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplanmış)

Örnek 1 (`decimals` 4; ilk dönem sıfır değerle başlar, üçüncü dönemde çekiş var):

Girdi:

```json
{"table":{"columns":["donem","bas","akis","son","not"],"rows":[["D1","0","1000","1040","ilk yatirim"],["D2","1040","160","1320",""],["D3","1320","-120","1176","cekis"]]},"period_column":"donem","begin_column":"bas","end_column":"son","flow_column":"akis","period_return_column":"r","cumulative_return_column":"kumulatif","decimals":4}
```

Elle hesap:

- D1: P = 0 + 1000 = 1000; r = (1040 − 1000) / 1000 = 1/25 = 0.04 → `0.0400`; G = 1.04; c = 0.04 → `0.0400`.
- D2: P = 1040 + 160 = 1200; r = 120 / 1200 = 0.1 → `0.1000`; G = 1.04 × 1.1 = 1.144; c = 0.144 → `0.1440`.
- D3: P = 1320 − 120 = 1200; r = (1176 − 1200) / 1200 = −0.02 → `-0.0200`; G = 1.144 × 0.98 = 1.12112; c = 0.12112 → `0.1211`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["donem","bas","akis","son","not","r","kumulatif"],"rows":[["D1","0","1000","1040","ilk yatirim","0.0400","0.0400"],["D2","1040","160","1320","","0.1000","0.1440"],["D3","1320","-120","1176","cekis","-0.0200","0.1211"]]}}}
```

Örnek 2 (`decimals` 2; tam yarıda yuvarlama, sıfıra inen portföy):

Girdi:

```json
{"table":{"columns":["id","b","e","a"],"rows":[["A","800","900","0"],["B","900","875","100"],["C","875","0","25"],["D","0","510","500"]]},"period_column":"id","begin_column":"b","end_column":"e","flow_column":"a","period_return_column":"getiri","cumulative_return_column":"zincir","decimals":2}
```

Elle hesap:

- A: P = 800; r = 100/800 = 1/8 = 0.125 → `half_up` → `0.13`; c = 0.125 → `0.13`.
- B: P = 900 + 100 = 1000; r = −125/1000 = −0.125 → sıfırdan uzağa → `-0.13`; G = 1.125 × 0.875 = 63/64; c = −1/64 = −0.015625 → `-0.02`.
- C: P = 875 + 25 = 900; E = 0 → r = −1 → `-1.00`; G = 0; c = −1 → `-1.00`.
- D: P = 0 + 500 = 500; r = 10/500 = 0.02 → `0.02`; G = 0 × 1.02 = 0; c = −1 → `-1.00` (kümülatif, sıfıra inmiş portföyden sonra −1'de kalır).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","b","e","a","getiri","zincir"],"rows":[["A","800","900","0","0.13","0.13"],["B","900","875","100","-0.13","-0.02"],["C","875","0","25","-1.00","-1.00"],["D","0","510","500","0.02","-1.00"]]}}}
```

Örnek 3 (satırsız tablo): `{"table":{"columns":["d","b","a","e"],"rows":[]},"period_column":"d","begin_column":"b","end_column":"e","flow_column":"a","period_return_column":"r","cumulative_return_column":"c","decimals":3}` → `{"ok":true,"result":{"table":{"columns":["d","b","a","e","r","c"],"rows":[]}}}`.

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): B `100` ve A `-100` (P = 0); B `0` ve A `0`; B `-1`; E `""`; iki satırda aynı dönem kimliği; dönem kimliği `""`; `decimals` `9` ya da `2.0`; `period_return_column` tabloda zaten var; iki yeni sütun adı aynı; `begin_column` ile `end_column` aynı ad.
