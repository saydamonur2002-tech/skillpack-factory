# gold-fineness-value 0.1.0 sözleşmesi

Görev: her satırda brüt ağırlık ve milyemden (binde saflık) has gramı, istekte verilen has gram fiyatıyla da saf metal değerini hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: milyem (binde incelik) genel ölçü kavramı, yani alaşımın her 1000 kütle biriminde bulunan saf metal kütlesi; değerli metal içeriğinin incelik olarak ifadesi için ABD hükümeti metinleri: 15 U.S.C. §§ 291–300 (National Gold and Silver Stamping Act) ve 16 CFR Part 23 (FTC Guides for the Jewelry, Precious Metals, and Pewter Industries); ABD hükümeti metni, kamu malı. Has kütle = brüt kütle × incelik tanımın kendisidir; telifli standart metni (ör. ISO 9202, TS ayar standartları) ya da piyasa veri sağlayıcısından metin, tablo veya fiyat alınmamıştır. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "gross_column": ad, "fineness_column": ad, "pure_price": ondalık metin, "pure_column": ad, "value_column": ad, "weight_decimals": 0–8 tam sayı, "value_decimals": 0–8 tam sayı}`; sekiz alanın hepsi zorunlu, başka alan yok. `gross_column` ile `fineness_column` birbirinden farklıdır; `pure_column` ile `value_column` birbirinden farklıdır.

## Anlam ve kapsam

- Bir satır = bir ürün ya da bir parti. Brüt ağırlık gramdır; `pure_price` saf metalin bir gramının fiyatıdır. Beceri birim denetlemez ve dönüştürmez (troy ons, kilogram vb. kapsam dışı); brüt ağırlık ile fiyat aynı kütle birimine göre verilmelidir.
- Para birimi istekte belirtilmez ve sonuçta yazılmaz; değer, `pure_price` hangi para birimindeyse o birimdedir.
- Milyem binde saflıktır: `916` = binde 916 saf metal. Beceri değeri olduğu gibi milyem sayar: `22` binde 22 demektir (22 ayar değil), `0.916` binde 0.916 demektir (oran değil); ayar ya da oran algılama, tahmin etme yoktur.
- Sonuç yalnız saf metal değeridir: işçilik, fire, KDV ve diğer vergiler, alış-satış makası ve piyasa (canlı) fiyatı içermez.
- Kapsam dışı: ayar → milyem çevrimi (ör. 22 ayar → 916), fire düşümü, işçilik, vergi, canlı fiyat çekme, para birimi çevrimi. Zincirde başka adımdır: ör. hurda alım marjı için alış bedeli sonraki adımda `table-column-subtract` ile düşülür; toplama `table-group-sum`, yazma `table-xlsx-write`.

## Girdi değerleri

- Brüt ağırlık (G): ondalık metin ve > 0 (`0`, `-0`, `-1` geçersiz).
- Milyem (m): ondalık metin ve 0 < m ≤ 1000 (`1000` ve `1000.0` geçerli; `1000.00000001`, `0`, `-0`, `-5` geçersiz). Ondalıklı olabilir (`999.9`, `585`, `916.5`).
- `pure_price` (p): JSON metni (JSON sayısı `3000` geçersiz), ondalık metin deseninde ve > 0; satır olmasa da doğrulanır.
- `weight_decimals` ve `value_decimals`: JSON tam sayısı, 0 ≤ d ≤ 8 (`2.0`, `"2"`, `true`, `null`, `9`, `-1` geçersiz); satır olmasa da doğrulanır.
- Sütun adı alanları JSON metnidir. `gross_column` ve `fineness_column` tabloda vardır. `pure_column` ve `value_column` boş olmayan metindir ve tabloda yoktur.

## Hesap (satır başına, kesin kesir; kayan nokta yok, ara yuvarlama yok)

- Has gram (kesin): P = G × m / 1000.
- Değer (kesin): V = P × p. V yuvarlanmamış, kesin P'den hesaplanır; yazılmış (yuvarlanmış) has gramdan hesaplanmaz. Bu yüzden V, yazılan has gram × fiyat çarpımından farklı çıkabilir (Örnek 2).
- Yazım: P `weight_decimals`, V `value_decimals` kesir basamağına ayrı ayrı `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.7605`, 3 basamak → `0.761`) ve her zaman tam o sayıda kesir basamağıyla yazılır (basamak 0 ise nokta yazılmaz; `6.87`, 0 basamak → `7`). Üs yazılmaz. Bütün değerler pozitif olduğundan `-0` oluşmaz; çok küçük sonuç sıfıra yuvarlanabilir ve `0.00` gibi yazılır, bu geçerlidir.
- Yuvarlanmış P ya da V'nin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) bütün girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütunlar: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (ör. `12.350` ya da `916.0` aynen kalır), ardından `pure_column`, sonra `value_column`. Satır sayısı ve sırası değişmez.
- Satırlar bağımsızdır: aynı ürün/parti kodu iki kez gelirse ikisi ayrı hesaplanır; birleştirme yok, yinelenme geçersizlik değildir.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır; diğer bütün alan kuralları yine denetlenir.

## Ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `table` nesnesinde yalnız bu iki alan bulunur. En az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir (sayı, `null`, mantıksal değer geçersiz); her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Milyem` ile `milyem` ayrı addır); yalnız boşluktan oluşan ad (`" "`) geçerlidir ve olduğu gibi eşlenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen iki sütunda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e2`, binlik ayraçlı `1.000,5` desene uymaz ve geçersizdir.
- Adı geçmeyen sütunların hücreleri (ör. ürün kodu, ayar notu) denetlenmez, boş olabilir ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur (çıkış 2); yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, saat, yerel ayar ve ağ kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 (`weight_decimals` 3, `value_decimals` 2, fiyat `3000`; ondalıklı milyem, tam yarı, adı geçmeyen boş hücre):

Girdi: `{"table":{"columns":["urun","ayar_notu","brut_g","milyem"],"rows":[["Bilezik-1","22 ayar","12.35","916"],["Kolye","14 ayar","8.4","585"],["Kulce","24","100","999.9"],["Kupe","","1.3","585"]]},"gross_column":"brut_g","fineness_column":"milyem","pure_price":"3000","pure_column":"has_g","value_column":"deger","weight_decimals":3,"value_decimals":2}`

Hesap: Bilezik-1: P = 12.35 × 916 / 1000 = 11.3126 → `11.313`; V = 11.3126 × 3000 = 33937.8 → `33937.80`. Kolye: P = 8.4 × 585 / 1000 = 4.914 → `4.914`; V = 14742 → `14742.00`. Kulce: P = 100 × 999.9 / 1000 = 99.99 → `99.990`; V = 299970 → `299970.00`. Kupe: P = 1.3 × 585 / 1000 = 0.7605 → `0.761` (tam yarı, sıfırdan uzağa); V = 0.7605 × 3000 = 2281.5 → `2281.50` (yazılmış `0.761` × 3000 = 2283 olurdu).

Çıktı: `{"ok":true,"result":{"table":{"columns":["urun","ayar_notu","brut_g","milyem","has_g","deger"],"rows":[["Bilezik-1","22 ayar","12.35","916","11.313","33937.80"],["Kolye","14 ayar","8.4","585","4.914","14742.00"],["Kulce","24","100","999.9","99.990","299970.00"],["Kupe","","1.3","585","0.761","2281.50"]]}}}`

Örnek 2 (değer yuvarlanmamış has gramdan; `weight_decimals` 2, `value_decimals` 2, fiyat `2500.75`):

Girdi: `{"table":{"columns":["parti","gram","binde"],"rows":[["H-1","10.5","585"],["H-2","0.01","999.9"]]},"gross_column":"gram","fineness_column":"binde","pure_price":"2500.75","pure_column":"has","value_column":"tutar","weight_decimals":2,"value_decimals":2}`

Hesap: H-1: P = 10.5 × 585 / 1000 = 6.1425 → `6.14`; V = 6.1425 × 2500.75 = 15360.856875 → `15360.86`. Yazılmış has gramdan hesaplansaydı 6.14 × 2500.75 = 15354.605 → `15354.61` olurdu; doğru sonuç `15360.86`'dır. H-2: P = 0.01 × 999.9 / 1000 = 0.009999 → `0.01`; V = 0.009999 × 2500.75 = 25.00499925 → `25.00` (yazılmış `0.01` × 2500.75 = 25.0075 → `25.01` olurdu).

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","gram","binde","has","tutar"],"rows":[["H-1","10.5","585","6.14","15360.86"],["H-2","0.01","999.9","0.01","25.00"]]}}}`

Örnek 3 (iki basamak da 0; nokta yazılmaz):

Girdi: `{"table":{"columns":["g","m"],"rows":[["7.5","916"]]},"gross_column":"g","fineness_column":"m","pure_price":"2950.5","pure_column":"has_g","value_column":"deger","weight_decimals":0,"value_decimals":0}`

Hesap: P = 7.5 × 916 / 1000 = 6.87 → `7`; V = 6.87 × 2950.5 = 20269.935 → `20270`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["g","m","has_g","deger"],"rows":[["7.5","916","7","20270"]]}}}`

Örnek 4 (satırsız tablo):

Girdi: `{"table":{"columns":["g","m"],"rows":[]},"gross_column":"g","fineness_column":"m","pure_price":"3000","pure_column":"has_g","value_column":"deger","weight_decimals":3,"value_decimals":2}`

Çıktı: `{"ok":true,"result":{"table":{"columns":["g","m","has_g","deger"],"rows":[]}}}`

Örnek 5 (geçersiz): Örnek 1'de bir `milyem` hücresi `"0"`, `"1000.5"` ya da `""` ise; bir `brut_g` hücresi `"0"` ya da `" 12.35"` ise; `"pure_price":"0"`, `"pure_price":3000` ya da `"weight_decimals":9` ise; `"pure_column":"deger"` (iki yeni ad aynı) ya da `"value_column":"milyem"` (tabloda var) ise; `"gross_column":"Brut_g"` (harf farkı, tabloda yok) ise; ya da `{"table":{"columns":["g","m"],"rows":[["99999999999999999999999999999999.9","1000"]]},...,"weight_decimals":0,...}` gibi yuvarlanmış has gramın 10^32'ye ulaştığı bir satır varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
