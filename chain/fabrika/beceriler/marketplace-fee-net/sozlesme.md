# marketplace-fee-net 0.1.0 sözleşmesi

Görev: ortak tablonun her satırında satış tutarına yüzde komisyon oranını ve sabit hizmet bedelini uygulayarak yuvarlanmış komisyonu ve net hakedişi hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: ticari aritmetiğin kamuya açık genel yüzde tanımı (bir tutarın yüzde r'si = tutar × r / 100) ve satıcı hakedişinin genel tanımı (net = satış tutarı − komisyon − sabit hizmet bedeli); komisyonun faturada para birimi basamağına yuvarlanmış ayrı bir kalem olarak yazılması genel ticari uygulamadır. Tanımlar burada kendi sözlerimizle yazılmıştır; hiçbir pazar yerinin komisyon tablosu, oranı, sözleşme metni ya da yazılımı kullanılmamış, kod kopyalanmamıştır.

Girdi: `{"table": ortak tablo, "amount_column": ad, "rate_column": ad, "fee_column": ad, "commission_column": ad, "net_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: satır başına komisyon ve net hakediş. Toplamak (table-group-sum), birleştirmek (table-join), kargo ya da maliyet düşmek (table-column-subtract), sıralamak (table-sort-rows) bu becerinin işi değildir. Uygulama 041-01'de çıktı table-group-sum ile toplanır; 041-06'da table-join'den gelen tabloya uygulanır, ardından table-column-subtract ile kargo ve maliyet düşülür.
- Tutar, oran ve bedel girdide nasıl verildiyse öyle kullanılır: tutarın KDV dahil ya da hariç olduğu, bedelin hangi para biriminde olduğu beceriyi ilgilendirmez; birim dönüşümü yoktur. Üç değer aynı para birimindedir (çağıranın sorumluluğu).
- Kapsam dışı: KDV (komisyon ve hizmet bedeli üzerindeki KDV dahil), stopaj ve diğer vergi kesintileri, kargo kesintisi, iade ve iptal mahsubu, kademeli (tutar ya da hacim dilimine göre değişen) komisyon, en az/en çok komisyon tutarı, kampanya indirimi, para birimi çevirisi, ödeme vadesi.

## Tablo ve hücreler

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`, yalnız bu iki alan; en az bir sütun. Sütun adları boş olmayan ve birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir (sayı, `null`, mantıksal değer, dizi ya da nesne olan hücre hangi sütunda olursa olsun geçersizdir).
- Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlı (`Tutar` ≠ `tutar`), kırpma yok (`"tutar "` ≠ `"tutar"`). Yalnız boşluktan oluşan ad (`" "`) boş sayılmaz, geçerli bir addır ve birebir eşleşir. Boş ad (`""`) geçersizdir. İstekteki ad alanları JSON metnidir (`null`, sayı, dizi geçersiz).
- `amount_column`, `rate_column`, `fee_column` tabloda vardır ve üçü birbirinden farklıdır.
- `commission_column` ve `net_column` tabloda yoktur ve birbirinden farklıdır (dolayısıyla üç girdi sütunundan da farklıdır).
- Tutar hücresi A: ondalık metin ve A ≥ 0.
- Oran hücresi r: yüzde olarak ondalık metin ve 0 ≤ r ≤ 100 (`100` geçerli; `100.00000001` ve `-0.1` geçersiz). `12` %12 demektir, `0.12` %0,12 demektir; kesir biçimi (oran/1) kabul edilmez, ayrıca tanınmaz.
- Bedel hücresi F: ondalık metin ve F ≥ 0.
- `-0` sıfırdır ve üç sütunda da geçerlidir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (tam eşleşme): nokta ayraçtır; virgül (`12,5`), baştaki `+`, üs gösterimi (`1e3`), para simgesi, binlik ayraç, `%` işareti, baş/son boşluk geçersizdir; baştaki sıfırlar geçerlidir (`007` = 7).
- Boş hücre (`""`) ya da yalnız boşluklu hücre tutar, oran ya da bedel sütununda geçersizdir; boş bedel ya da boş oran sıfır sayılmaz, varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve olduğu gibi taşınır.
- Satırlar bağımsızdır; yinelenen satır ya da yinelenen sipariş kimliği hata değildir, anahtar teklik denetimi yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.

## Parametreler

- `decimals`: JSON tam sayı yazımı (kesir ya da üs yok; `2.0`, `2e0`, `"2"`, `true` geçersiz), 0 ≤ `decimals` ≤ 8.
- Ad kuralları ve `decimals` satır olmasa da doğrulanır.

## Hesap (her satır ayrı; kesin kesir, Fraction; kayan nokta yok)

1. Kesin komisyon c = A × r / 100.
2. Yazılan komisyon C = c'nin `decimals` kesir basamağına `half_up` yuvarlanmış değeri. Bu, pazar yeri faturasındaki gibi bilinçli bir ara yuvarlamadır; net hesabında kesin c değil yuvarlanmış C kullanılır.
3. Kesin net n = A − C − F (C yuvarlanmış komisyondur).
4. Yazılan net N = n'nin `decimals` kesir basamağına `half_up` yuvarlanmış değeri. A ve F en çok `decimals` kesir basamağı taşıyorsa n zaten bu basamaktadır ve yuvarlama değeri değiştirmez; yalnız A ya da F `decimals`'tan fazla kesir basamağı taşıdığında bu yuvarlama bir şey değiştirir.
- `half_up`: tam yarıda sıfırdan uzağa (`0.025` → `decimals` 2 ile `0.03`; `-0.5` → `decimals` 0 ile `-1`; `-2.125` → `decimals` 2 ile `-2.13`); yarıdan küçük kesir sıfıra doğru atılır, büyük kesir sıfırdan uzağa yuvarlanır. `half_even` (bankacı yuvarlaması) değildir.
- Tutarlılık: A ve F en çok `decimals` kesir basamağı taşıdığında yazılan değerler için A − C − F = N tam olarak sağlanır (örnek 1, `S4` satırı). Net kesin c'den hesaplanıp sonra yuvarlansaydı bu eşitlik bozulabilirdi; bu yüzden net, yuvarlanmış komisyondan hesaplanır.
- Net eksi olabilir (bedel ve komisyon tutardan büyükse) ve geçerlidir; eksi işaretle yazılır (`-2.00`).
- Yazım: C ve N her zaman tam `decimals` kesir basamağıyla yazılır (`12` → `decimals` 2 ile `12.00`); `decimals` 0 ise nokta yazılmaz (`919`). Negatif sıfır yazılmaz: yuvarlanmış değer sıfırsa `0`, `0.00` gibi işaretsiz yazılır (n = −0.004, `decimals` 2 → `0.00`; n = −0.4, `decimals` 0 → `0`).
- 32 tam basamak sınırı: C ve N ortak ondalık desene uymalıdır; yuvarlanmış C ya da N'nin tam kısmı 32 basamağı aşarsa (ör. A = `99999999999999999999999999999999.5`, r = 0, F = 0, `decimals` 0 → N = 10³²; ya da A = 0, r = 0, F = `99999999999999999999999999999999.9`, `decimals` 0 → N = −10³²) bütün girdi INVALID_INPUT'tur. C ≤ A olduğundan C için bu yalnız yukarı yuvarlamada (A × r / 100'ün 10³²'ye yuvarlanmasında) olabilir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (normalleştirme yok; `-0` ya da `007` hücresi aynen kalır), ardından `commission_column`, ardından `net_column`.
- Satır sayısı ve sırası değişmez.
- Satırsız tablo: iki yeni sütun adı eklenmiş, `rows` boş tablo. Ad kuralları ve `decimals` yine denetlenir.
- Satır sayısı için ayrı üst sınır yoktur; sınırı standart §5.2'nin 65.536 baytlık girdi sınırı belirler (aşan girdi INPUT_TOO_LARGE, çıkış 2).
- Bütün hücreler metindir. Yanıt standart §5.2 gereği JCS baytları ve tek LF ile yazılır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat dilimi, ortam değişkeni sonucu etkilemez.

## Hata

- Şemaya ya da bu sözleşmedeki herhangi bir koşula uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bütün geçersizlik durumları aynı yanıtı verdiğinden denetim sırası sonucu değiştirmez.
- Geçersiz durumların tam listesi: eksik ya da fazla alan; `table` ortak tablo değil (sütun yok, sütun adı boş ya da yinelenen, satır genişliği farklı, metin olmayan hücre, `columns`/`rows` dışında alan); ad alanı metin değil ya da boş; `amount_column`, `rate_column` ya da `fee_column` tabloda yok ya da ikisi aynı; `commission_column` ya da `net_column` tabloda var ya da ikisi aynı; tutar, oran ya da bedel hücresi boş, yalnız boşluklu ya da ondalık desene uymuyor; tutar < 0; oran < 0 ya da > 100; bedel < 0; `decimals` tam sayı yazımı değil ya da 0–8 dışında; C ya da N'nin tam kısmı 32 basamağı aşıyor.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir).

## Elle hesaplanmış örnekler

### Örnek 1: `decimals` 2

Girdi:

```json
{"table":{"columns":["siparis","tutar","oran","bedel","not"],"rows":[
 ["S1","100","12","4.99",""],
 ["S2","19.99","15","0","x"],
 ["S3","10.50","17.5","2.50",""],
 ["S4","0.25","10","0",""],
 ["S5","5","20","6",""],
 ["S6","0","0","0",""]]},
 "amount_column":"tutar","rate_column":"oran","fee_column":"bedel",
 "commission_column":"komisyon","net_column":"net","decimals":2}
```

Hesap:
- S1: c = 100 × 12 / 100 = 12 → C `12.00`; n = 100 − 12 − 4.99 = 83.01 → `83.01`.
- S2: c = 19.99 × 15 / 100 = 2.9985 → C `3.00`; n = 19.99 − 3.00 − 0 = 16.99 → `16.99`.
- S3: c = 10.50 × 17.5 / 100 = 1.8375 → C `1.84`; n = 10.50 − 1.84 − 2.50 = 6.16 → `6.16`.
- S4: c = 0.25 × 10 / 100 = 0.025 → tam yarı, `half_up` → C `0.03` (`half_even` olsaydı `0.02`); n = 0.25 − 0.03 − 0 = 0.22 → `0.22`. Yazılan değerlerle 0.25 − 0.03 − 0 = 0.22 tutar. Net kesin c'den hesaplanıp yuvarlansaydı 0.225 → `0.23` çıkardı ve 0.25 − 0.03 ≠ 0.23 olurdu; bu sözleşmede doğru değer `0.22`'dir.
- S5: c = 1 → C `1.00`; n = 5 − 1 − 6 = −2 → `-2.00` (eksi net geçerlidir).
- S6: C `0.00`; N `0.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["siparis","tutar","oran","bedel","not","komisyon","net"],"rows":[
 ["S1","100","12","4.99","","12.00","83.01"],
 ["S2","19.99","15","0","x","3.00","16.99"],
 ["S3","10.50","17.5","2.50","","1.84","6.16"],
 ["S4","0.25","10","0","","0.03","0.22"],
 ["S5","5","20","6","","1.00","-2.00"],
 ["S6","0","0","0","","0.00","0.00"]]}}}
```

### Örnek 2: `decimals` 0; tutar ve bedel `decimals`'tan fazla basamak taşıyor

Girdi:

```json
{"table":{"columns":["id","A","r","F"],"rows":[
 ["1","1000.40","8","1.30"],
 ["2","99.5","0","0"],
 ["3","1","0","1.5"],
 ["4","0","0","0.4"],
 ["5","2.5","10","0"]]},
 "amount_column":"A","rate_column":"r","fee_column":"F",
 "commission_column":"C","net_column":"N","decimals":0}
```

Hesap:
- 1: c = 80.032 → C `80`; n = 1000.40 − 80 − 1.30 = 919.10 → N `919`. Burada A ve F `decimals`'tan fazla basamak taşıdığı için yazılan girdilerle 1000.40 − 80 − 1.30 = 919.10 ≠ 919; eşitlik yalnız yuvarlamadan önceki n için geçerlidir.
- 2: C `0`; n = 99.5 → tam yarı, `half_up` → `100`.
- 3: C `0`; n = 1 − 0 − 1.5 = −0.5 → tam yarı, sıfırdan uzağa → `-1`.
- 4: C `0`; n = −0.4 → yuvarlanmış değer sıfır → `0` (`-0` yazılmaz).
- 5: c = 0.25 → C `0`; n = 2.5 − 0 − 0 = 2.5 → `3`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["id","A","r","F","C","N"],"rows":[
 ["1","1000.40","8","1.30","80","919"],
 ["2","99.5","0","0","0","100"],
 ["3","1","0","1.5","0","-1"],
 ["4","0","0","0.4","0","0"],
 ["5","2.5","10","0","0","3"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: `{"table":{"columns":["tutar","oran","bedel"],"rows":[]},"amount_column":"tutar","rate_column":"oran","fee_column":"bedel","commission_column":"komisyon","net_column":"net","decimals":2}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["tutar","oran","bedel","komisyon","net"],"rows":[]}}}`

### Örnek 4: geçersiz girdiler

Her biri tek başına `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Örnek 2'de `r` hücresi `"100.5"`, `"-1"`, `"8%"`, `"8,5"` ya da `""`.
- Örnek 2'de `A` hücresi `"-0.01"` ya da `" 2.5"`; `F` hücresi `"-1"` ya da `""`.
- `rate_column` `"R"` (tabloda `r` var; harf duyarlı).
- `fee_column` `"A"` (`amount_column` ile aynı).
- `commission_column` `"N"` ile `net_column` `"N"` (aynı ad); `net_column` `"F"` (tabloda zaten var).
- Örnek 3'te `"decimals":9` ya da `"decimals":2.0` (satır olmasa da doğrulanır).
- Fazla alan (ör. `"vat_rate"`) ya da eksik alan (ör. `fee_column` yok).
- A = `99999999999999999999999999999999.5`, r = `0`, F = `0`, `decimals` 0 (N = 10³², 32 tam basamak aşılır).
