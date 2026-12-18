# ip-in-cidr 0.1.0 sözleşmesi

Görev: her satırda bir IPv4 adresinin istekte verilen etiketli CIDR bloklarından hangisine düştüğünü en uzun önek eşleşmesiyle bulur ve eşleşen etiketi ve normalize bloğu iki yeni sütun olarak en sona ekler. Kaynak: RFC 4632 (CIDR yazımı, önek maskesi ve en uzun önek eşleşmesi; atıf bellekten, doğrulanmadı). IETF RFC metinleri herkese açık yayımlanır; kod kopyalanmaz, yalnız aşağıdaki tanım ve formüller kullanılır. Adres ve CIDR dilbilgisi fabrikadaki `subnet-calc` sözleşmesiyle aynıdır.

Girdi: `{"table": ortak tablo, "address_column": ad, "blocks": [{"cidr": metin, "label": metin}, ...], "no_match_label": metin, "label_column": ad, "match_column": ad}`; altı alan da zorunludur; başka alan yok.

## Kapsam

- Zincir: siber güvenlik sektöründe 090-09 (IP aralığı eşleştirme) uygulaması; önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Beceri yalnız adres–blok eşleştirmesini yapar; alt ağ hesabı (`subnet-calc`), sayım, filtreleme ya da rapor bu becerinin işi değildir.
- Hiçbir çıktı güvenlik denetimi, sızma testi raporu, uyum belgesi, güvenlik duvarı kuralı onayı ya da resmî zafiyet değerlendirmesi değildir; yalnız aritmetik adres eşleştirmesidir.
- Yalnız IPv4. IPv6 kapsam dışıdır (`:` içeren adres ya da blok geçersizdir). Özel/genel adres sınıflandırması, sınıflı ağ, ters maske ve aralık (`a-b`) yazımı yoktur; bütün IPv4 adresleri (ayrılmış, çok noktaya yayın, geri döngü dahil) aynı formülle işlenir. Kip (`mode`, `action`) alanı yoktur (standart §3).
- Blok listesi kararı: bloklar istekte `blocks` listesiyle verilir, ikinci bir tabloyla verilmez. Gerekçe: ortak tablo girdisi tek tablodur; blok listesi kısa ve sabit bir başvuru kümesidir, isteğin parçasıdır.

## Dilbilgisi

Her iki dilbilgisinde de tam eşleşme gerekir (başta ve sonda hiçbir ek karakter yok, satır sonu dahil).

- `sekizli`: `0` ya da `1`–`9` ile başlayan en çok 3 ASCII rakam; değeri 0–255. Baştaki sıfırlı sekizli (`00`, `010`, `001`) geçersizdir (sekizlik taban yorum belirsizliği); 256 ve üstü geçersizdir.
- Adres hücresi: `sekizli "." sekizli "." sekizli "." sekizli`. Önek yazılmaz: `10.20.1.9/32` adres hücresinde geçersizdir.
- `blocks[].cidr`: `sekizli "." sekizli "." sekizli "." sekizli "/" önek`. `önek`: `0` ya da `1`–`9` ile başlayan en çok 2 ASCII rakam; değeri 0–32. Baştaki sıfırlı önek (`/08`, `/024`), 33 ve üstü, işaretli önek ve öneksiz yazım (`10.20.0.0` ya da `10.20.0.0/`) geçersizdir.
- İzinli karakterler yalnız ASCII rakam, `.` ve (yalnız CIDR'da) `/`'dir. Boşluk (baş, son, ara), sekme, satır sonu, harf, `:`, tam genişlikli ya da başka yazı sistemi rakamı ve başka her karakter geçersizdir; kırpma ya da Unicode normalizasyonu yapılmaz. Eksik ya da fazla sekizli, boş sekizli geçersizdir. Boş dizgi (`""`) geçersizdir.
- Dil kütüphanelerinin adres ayrıştırıcısının sürüme bağlı kabul davranışına dayanılmaz; geçerlilik yalnız bu dilbilgisiyle belirlenir.

## Kararlar

- Konak bitleri dolu blok: `172.16.200.130/20` gibi konak bitleri sıfır olmayan CIDR geçerlidir (`subnet-calc` ile aynı); blok, ağ adresi maskelenerek bulunur (172.16.192.0/20) ve `match_column`'a normalize biçimiyle yazılır. Gerekçe: dilbilgisi `subnet-calc` ile aynı kalır; normalize sütun gerçek bloğu gösterdiğinden yazım hatası görünür olur.
- Yinelenen blok: normalize ağ adresi ve öneki aynı olan iki blok (aynı metin iki kez, ya da `10.20.0.0/16` ile `10.20.9.9/16`) etiketleri aynı ya da farklı olsa da bütün girdiyi INVALID_INPUT yapar. Gerekçe: hangi etiketin kazanacağı belirsizdir; "ilk kazanır" kuralı bir etiketi sessizce yok eder. Bu kuralla, bir adresi içeren bloklar arasında en uzun önekli blok her zaman tektir; eşitlik bozma kuralı gerekmez.
- Farklı bloklar aynı etiketi taşıyabilir (iki ayrı blok `ofis`): geçerlidir.
- Geçersiz adres hücresi bütün girdiyi INVALID_INPUT yapar; satır etiketi üretilmez (`subnet-calc` ile tutarlı). Gerekçe: beceri denetleyici değil eşleştiricidir; bozuk bir adresin "eşleşme yok" olarak görünmesi, kapsam dışı bir varlıkla karışır.

## Hesap (yalnız tamsayı; kayan nokta yok)

- Adres a.b.c.d için A = a·2^24 + b·2^16 + c·2^8 + d (0 ≤ A ≤ 2^32 − 1). Blok a.b.c.d/n için aynı biçimde B, maske M = 2^32 − 2^(32−n) (n = 0 ise M = 0, n = 32 ise M = 2^32 − 1) ve ağ adresi N = B AND M (bit düzeyinde VE).
- Adres A, (N, n) bloğuna düşer ⇔ A AND M = N. /0 bloğu her adresi içerir; /32 bloğu yalnız kendi adresini içerir. Blok sınırları dahildir: ağ adresi N ve son (yayın) adresi N + 2^(32−n) − 1 bloğa düşer.
- En uzun önek eşleşmesi: adresi içeren bloklar arasında n'si en büyük olan seçilir (en özgül blok). Liste sırası sonucu etkilemez.
- Hiçbir blok adresi içermiyorsa satır "eşleşme yok" olur.

## Çıktı

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütunlar: girdi tablosunun bütün sütunları aynı sırayla, hücreleri değişmeden; en sona sırasıyla `label_column`, `match_column`.
- Eşleşen satır: `label_column` = seçilen bloğun `label` değeri, birebir; `match_column` = seçilen bloğun normalize yazımı `N/n`: N'nin dört sekizlisi ⌊N / 2^24⌋ mod 256, ⌊N / 2^16⌋ mod 256, ⌊N / 2^8⌋ mod 256, N mod 256, her biri baştaki sıfırsız ondalık (`0` tek rakam), aralarında `.`, ardından `/` ve baştaki sıfırsız önek (ör. `10.20.0.0/16`, `0.0.0.0/0`). İstekteki özgün blok yazımı çıktıya yazılmaz.
- Eşleşmeyen satır: `label_column` = `no_match_label`, birebir; `match_column` = `""`.
- Bu becerinin sayısal hesap sonucu yoktur; ondalık metin deseni ve 32 tam basamak sınırı çıktıya uygulanmaz; yuvarlama yoktur.
- Satırlar girdi sırasıyla; her girdi satırına bir çıktı satırı. Yinelenen anahtar: aynı adres birden çok satırda geçebilir; her satır ayrı eşleştirilir, birleştirilmez, yinelenme denetlenmez.
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır. Satır olmasa da `blocks`, etiket ve ad kuralları doğrulanır.

## Geçerli girdi koşulları

- `table` ortak tablodur: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON dizgileri; her satır başlık genişliğinde; her hücre JSON dizgisidir (adı geçmeyen sütunlarda da).
- `blocks` en az bir öğeli JSON dizisidir (`[]` geçersiz). Her öğe tam olarak `cidr` ve `label` alanlarını taşıyan nesnedir (eksik ya da fazla alan geçersiz). `cidr` yukarıdaki dilbilgisine uyar; uymayan tek öğe bütün girdiyi INVALID_INPUT yapar. Normalize (N, n) değerleri birbirinden farklıdır.
- `address_column`, `label_column`, `match_column`, `no_match_label` ve her `blocks[].label` JSON dizgisidir, boş değildir ve en az bir boşluk dışı karakter içerir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan değer geçersizdir). Kırpılmazlar; eşleşme ve yazım birebir ve harf duyarlıdır (`Adres` ile `adres` farklı sütundur; `Ofis` ile `ofis` farklı etikettir).
- `no_match_label` hiçbir `blocks[].label` değerine birebir eşit değildir (eşleşme yok ile bir blok ayırt edilebilsin diye).
- `address_column` tabloda vardır. `label_column` ve `match_column` tabloda yoktur ve birbirinden farklıdır.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; kısmi sonuç yazılmaz. Aynı JSON nesnesinde yinelenen anahtar standart §5.2 gereği `INVALID_JSON` olur.
- Belirlenimli: yalnız tamsayı ve bit aritmetiği; saat, yerel ayar ve ortam değişkeni kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek adresler yalnız RFC 5737 belgeleme aralıklarından (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) ve RFC 1918 özel aralıklarından (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16) seçilmiştir; varlık kimlikleri ve etiketler uydurmadır.

Örnek 1 (tek blok, iç içe bloklar, /32, blok sınırları, eşleşme yok):

Girdi:

```json
{"table":{"columns":["varlik","adres"],"rows":[["AS-11","10.20.1.9"],["AS-12","10.20.30.40"],["AS-13","10.21.0.1"],["AS-14","192.168.8.0"],["AS-16","192.168.11.255"],["AS-17","192.168.12.0"],["AS-18","198.51.100.7"],["AS-19","198.51.100.8"],["AS-20","203.0.113.64"],["AS-21","203.0.113.127"],["AS-22","203.0.113.128"]]},"address_column":"adres","blocks":[{"cidr":"10.20.0.0/16","label":"ofis"},{"cidr":"10.20.30.0/24","label":"sunucu"},{"cidr":"192.168.8.0/22","label":"lab"},{"cidr":"198.51.100.7/32","label":"tekil"},{"cidr":"203.0.113.64/26","label":"dmz"}],"no_match_label":"eşleşme yok","label_column":"blok_etiketi","match_column":"blok"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["varlik","adres","blok_etiketi","blok"],"rows":[["AS-11","10.20.1.9","ofis","10.20.0.0/16"],["AS-12","10.20.30.40","sunucu","10.20.30.0/24"],["AS-13","10.21.0.1","eşleşme yok",""],["AS-14","192.168.8.0","lab","192.168.8.0/22"],["AS-16","192.168.11.255","lab","192.168.8.0/22"],["AS-17","192.168.12.0","eşleşme yok",""],["AS-18","198.51.100.7","tekil","198.51.100.7/32"],["AS-19","198.51.100.8","eşleşme yok",""],["AS-20","203.0.113.64","dmz","203.0.113.64/26"],["AS-21","203.0.113.127","dmz","203.0.113.64/26"],["AS-22","203.0.113.128","eşleşme yok",""]]}}}
```

Elle hesap:

1. AS-11, tek bloğa düşen: /16 maske 255.255.0.0; 10.20.1.9 AND maske = 10.20.0.0 = N → `ofis`. /24 bloğu için 10.20.1.9 AND 255.255.255.0 = 10.20.1.0 ≠ 10.20.30.0 → düşmez.
2. AS-12, iç içe bloklar: 10.20.30.40 hem /16 (10.20.0.0) hem /24 (10.20.30.40 AND 255.255.255.0 = 10.20.30.0) bloğuna düşer; en uzun önek 24 > 16 → `sunucu`, `10.20.30.0/24`.
3. AS-13, hiçbirine düşmeyen: 10.21.0.1 AND 255.255.0.0 = 10.21.0.0 ≠ 10.20.0.0; öteki bloklar da tutmaz → `eşleşme yok`, `""`.
4. AS-14, /22 bloğunun ağ adresi: /22 maske 255.255.252.0; üçüncü sekizli 8 = 00001000, 252 = 11111100, VE = 00001000 = 8 → 192.168.8.0 = N → `lab`.
5. AS-16, /22 bloğunun son (yayın) adresi: blok 2^10 = 1024 adres, son adres 192.168.11.255; 11 = 00001011 AND 11111100 = 00001000 = 8 → 192.168.8.0 = N → `lab`.
6. AS-17, bloğun hemen dışı: 12 = 00001100 AND 11111100 = 00001100 = 12 → 192.168.12.0 ≠ 192.168.8.0 → `eşleşme yok`.
7. AS-18, /32 blok: maske 255.255.255.255; 198.51.100.7 = N → `tekil`, `198.51.100.7/32`.
8. AS-19, /32 bloğun yanı: 198.51.100.8 ≠ 198.51.100.7 → `eşleşme yok`.
9. AS-20, /26 bloğunun ağ adresi: /26 son sekizli maskesi 256 − 64 = 192; 64 = 01000000 AND 11000000 = 64 → `dmz`.
10. AS-21, /26 bloğunun son (yayın) adresi: 127 = 01111111 AND 11000000 = 01000000 = 64 → `dmz`.
11. AS-22, bloğun hemen dışı: 128 = 10000000 AND 11000000 = 128 ≠ 64 → `eşleşme yok`.

Örnek 2 (/0 blok, konak bitleri dolu blok, liste sırası):

Girdi:

```json
{"table":{"columns":["varlik","adres"],"rows":[["AS-31","10.1.2.3"],["AS-32","203.0.113.9"],["AS-33","172.16.207.1"],["AS-34","172.16.208.1"]]},"address_column":"adres","blocks":[{"cidr":"0.0.0.0/0","label":"varsayılan"},{"cidr":"10.0.0.0/8","label":"iç"},{"cidr":"172.16.200.130/20","label":"yönetim"}],"no_match_label":"yok","label_column":"blok_etiketi","match_column":"blok"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["varlik","adres","blok_etiketi","blok"],"rows":[["AS-31","10.1.2.3","iç","10.0.0.0/8"],["AS-32","203.0.113.9","varsayılan","0.0.0.0/0"],["AS-33","172.16.207.1","yönetim","172.16.192.0/20"],["AS-34","172.16.208.1","varsayılan","0.0.0.0/0"]]}}}
```

Elle hesap:

1. /0 bloğunda M = 0, her A için A AND 0 = 0 = N: her adres düşer.
2. AS-31: /0 ve /8 (10.1.2.3 AND 255.0.0.0 = 10.0.0.0) bloklarına düşer; 8 > 0 → `iç`. /0 listede önce gelse de sonuç değişmez.
3. AS-32: yalnız /0 bloğuna düşer → `varsayılan`, `0.0.0.0/0`.
4. AS-33: blok `172.16.200.130/20` normalize edilir: /20 üçüncü sekizli maskesi 256 − 16 = 240; 200 = 11001000 AND 11110000 = 11000000 = 192; dördüncü sekizli maskesi 0 → N = 172.16.192.0. Adres 172.16.207.1: 207 = 11001111 AND 11110000 = 11000000 = 192 → 172.16.192.0 = N → düşer; 20 > 0 → `yönetim`, `172.16.192.0/20`.
5. AS-34: 208 = 11010000 AND 11110000 = 11010000 = 208 ≠ 192 → /20 bloğuna düşmez; yalnız /0 → `varsayılan`.
6. /0 her adresi kapsadığından bu istekte `no_match_label` hiç yazılmaz; yine de zorunludur ve doğrulanır.

Örnek 3 (satırsız tablo):

Girdi:

```json
{"table":{"columns":["varlik","adres"],"rows":[]},"address_column":"adres","blocks":[{"cidr":"10.20.0.0/16","label":"ofis"}],"no_match_label":"eşleşme yok","label_column":"blok_etiketi","match_column":"blok"}
```

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["varlik","adres","blok_etiketi","blok"],"rows":[]}}}
```

Örnek 4 (geçersiz adres): Örnek 1'deki tabloda tek bir adres hücresi aşağıdakilerden biri olursa (öteki satırlar geçerli olsa da) sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Baştaki sıfırlı sekizli: `10.020.1.9`.
- 255'ten büyük sekizli: `10.20.1.256`.
- Önekli yazım: `10.20.1.9/32`.
- Eksik sekizli: `10.20.1`.
- Baştaki boşluk: ` 10.20.1.9`.
- IPv6 benzeri, `:` içeren değer: `::1`.
- Boş hücre: `""`.

Örnek 5 (geçersiz istek; hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2; satırsız tabloda da):

- Yinelenen blok: `"blocks":[{"cidr":"10.20.0.0/16","label":"ofis"},{"cidr":"10.20.9.9/16","label":"misafir"}]` (ikisi de 10.20.0.0/16'ya normalize olur).
- Boş liste: `"blocks":[]`.
- Geçersiz blok: `{"cidr":"10.20.0.0/33","label":"ofis"}`, `{"cidr":"10.20.0.0/08","label":"ofis"}`, `{"cidr":"10.20.0.0","label":"ofis"}`.
- Blok nesnesinde fazladan alan: `{"cidr":"10.20.0.0/16","label":"ofis","not":"x"}`; ya da `label` `" "`.
- `no_match_label` `"ofis"` ve bir bloğun etiketi `"ofis"`.
- `address_column` `"Adres"` (harf duyarlı, tabloda yok); `label_column` `"varlik"` (tabloda var); `label_column` ile `match_column` aynı ad.
- İstekte fazladan alan (ör. `"mode"`) ya da eksik `match_column`.
