# stair-dimension-check 0.1.0 sözleşmesi

Görev: her satırda kat yüksekliğini rıht sayısına bölerek rıht yüksekliğini, basamak genişliğiyle Blondel değerini (2r + g) hesaplar, bu değerin verilen aralıkta olup olmadığını denetler ve üç yeni sütun olarak en sona ekler. Kaynak: Blondel adım bağıntısı 2r + g (François Blondel, *Cours d'architecture*, Paris 1675–1683; kamu malı), r = H / n tanımı genel geometri bilgisidir. Aralık sınırları (ör. yönetmelikteki değerler) beceriye gömülmez, parametredir.

Girdi: `{"table": ortak tablo, "height_column": ad, "riser_count_column": ad, "tread_column": ad, "blondel_min": ondalık metin, "blondel_max": ondalık metin}`; altı alanın hepsi zorunludur, başka alan yok; üç sütun adı birbirinden farklıdır.

- Bir satır = bir merdiven kolu. H = `height_column` (çıkılan toplam yükseklik, kat yüksekliği), n = `riser_count_column` (rıht, yani yükseklik adımı sayısı), g = `tread_column` (basamak genişliği, basış derinliği). Basamak (basış) sayısı genelde n − 1'dir; beceri onu hesaplamaz ve kullanmaz.
- Birim: H, g, `blondel_min` ve `blondel_max` aynı uzunluk birimindedir (ör. hepsi cm); r ve 2r + g da o birimdedir. Birim dönüşümü yoktur, birim denetlenmez.
- Hücre kuralları: H ondalık metin ve > 0. n ondalık metin, tam sayı değerli (`18.0` tam sayıdır ve 18 sayılır; `17.5` geçersiz) ve ≥ 1. g ondalık metin ve > 0.
- Parametre kuralları: `blondel_min` ve `blondel_max` ondalık metin, ikisi de > 0 ve `blondel_min` ≤ `blondel_max` (eşitlik geçerlidir, tek noktalı aralık). Satır olmasa da doğrulanır.
- Hesap: r = H / n ve b = 2 × r + g kesin hesaplanır (Fraction ya da tablo.py bağlamı; kayan nokta yok). b, yuvarlanmış r'den değil kesin r'den hesaplanır.
- Denetim: `blondel_min` ≤ b ≤ `blondel_max` ise `blondel_ok` = `true`, değilse `false`. **İki uç da dahildir.** Karşılaştırma yuvarlanmamış kesin b ile yapılır (`64.00` görünen ama kesin değeri 64'ten büyük olan b `false` olur; bkz. `M4`).
- Tek işlev: yalnız Blondel aralığı denetlenir. En büyük rıht yüksekliği, en küçük basamak genişliği, sahanlık ya da baş yüksekliği gibi başka bir denetim yoktur; bunlar gerekiyorsa zincirde ayrı adımdır (ör. table-threshold-flag).
- Yazım: `riser_height` (r) ve `blondel_value` (b) 2 kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `50.005`→`50.01`) yuvarlanır ve her zaman tam 2 kesir basamağıyla yazılır (`17`→`17.00`). `blondel_ok` küçük harfli `true` ya da `false` metnidir.
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla aynen kalır; sonuna sırasıyla `riser_height`, `blondel_value`, `blondel_ok` eklenir. Bu üç addan biri girdi tablosunda zaten varsa girdi geçersizdir.
- Satırsız tablo: parametreler doğrulanır, yalnız üç sütun adı eklenir, satır yoktur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre dahil) olduğu gibi taşınır; yalnız ortak tablo şeması gereği her hücre JSON metnidir. Aynı değerli satırlar (yinelenen merdiven kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar geçerlidir, `018` = 18); hem hücreler hem `blondel_min`/`blondel_max` buna uyar. Boş hücre, baştaki/sondaki boşluk, `+`, virgül, binlik ayraç ve üslü gösterim geçersizdir. `blondel_min`/`blondel_max` JSON metni olmalıdır (`60` sayısı ya da `null` geçersiz).
- 32 tam basamak sınırı: yuvarlanmış r ya da b 32'den fazla tam basamak taşıyorsa bütün girdi geçersizdir.
- Her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — girdi (birimler cm; aralık 60–64 yalnız örnek değeridir):

```json
{"table":{"columns":["merdiven","H_cm","n","g_cm"],
 "rows":[["M1","300","18","28"],
         ["M2","280","14","30"],
         ["M3","272","16","30"],
         ["M4","51.005","3","30"]]},
 "height_column":"H_cm","riser_count_column":"n","tread_column":"g_cm",
 "blondel_min":"60","blondel_max":"64"}
```

Hesap:
- `M1`: r = 300/18 = 16.6666… → `16.67`; b = 2 × 16.6666… + 28 = 61.3333… → `61.33`; 60 ≤ 61.33… ≤ 64 → `true`.
- `M2`: r = 280/14 = 20 → `20.00`; b = 40 + 30 = 70 → `70.00`; 70 > 64 → `false`.
- `M3`: r = 272/16 = 17 → `17.00`; b = 34 + 30 = 64 → `64.00`; 64 = üst uç (dahil) → `true`.
- `M4`: r = 51.005/3 = 17.001666… → `17.00`; b = 34.003333… + 30 = 64.003333… → `64.00`; kesin b > 64 → `false`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["merdiven","H_cm","n","g_cm","riser_height","blondel_value","blondel_ok"],
 "rows":[["M1","300","18","28","16.67","61.33","true"],
         ["M2","280","14","30","20.00","70.00","false"],
         ["M3","272","16","30","17.00","64.00","true"],
         ["M4","51.005","3","30","17.00","64.00","false"]]}}}
```

Örnek 2 — tam yarı yuvarlama ve tam sayı değerli n. Girdi tablosu `{"columns":["k","H","n","g"],"rows":[["A","100.01","2.0","10"]]}`, `height_column` `H`, `riser_count_column` `n`, `tread_column` `g`, `blondel_min` `"110"`, `blondel_max` `"110.01"`. n = 2.0 = 2; r = 100.01/2 = 50.005 → `half_up` → `50.01`; b = 100.01 + 10 = 110.01 → `110.01`; 110 ≤ 110.01 ≤ 110.01 → `true`. Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["k","H","n","g","riser_height","blondel_value","blondel_ok"],
 "rows":[["A","100.01","2.0","10","50.01","110.01","true"]]}}}
```

Örnek 3 — satırsız tablo `{"columns":["H","n","g"],"rows":[]}` (parametreler `H`,`n`,`g`, `"60"`, `"64"`) → `{"ok":true,"result":{"table":{"columns":["H","n","g","riser_height","blondel_value","blondel_ok"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): n `"0"`, `"-2"` ya da `"17.5"`; H `"0"`; g `"0"` ya da `""`; `blondel_min` `"65"` ile `blondel_max` `"64"` (satırsız tabloda da); `blondel_min` `"0"`; `blondel_min` JSON sayısı `60`; tabloda zaten `blondel_ok` sütunu bulunması; `height_column` ile `tread_column` aynı ad; fazladan alan (ör. `"max_riser"`).
