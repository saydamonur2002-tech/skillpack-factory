# egress-width-calc 0.1.0 sözleşmesi

Görev: her satırda kullanıcı yükünü kişi başı genişlik katsayısıyla çarparak gerekli kaçış genişliğini hesaplar, en küçük genişlikle büyüğünü alır ve iki yeni sütun olarak en sona ekler. Kaynak: kaçış kapasitesi yönteminin genel tanımı (gerekli genişlik = kullanıcı yükü × kişi başı genişlik; kaçış yolu en küçük genişlikten dar olamaz); kamu malı dayanak: ABD 29 CFR 1910.36(g) (OSHA çıkış yolları, federal düzenleme, kamu malı): çıkış yolu izin verilen en büyük kullanıcı yükünü karşılayacak genişlikte olmalı ve en küçük genişliğin altına inmemelidir. Katsayı ve en küçük genişlik değerleri girdidir; Yangından Korunma Yönetmeliği, IBC ya da NFPA 101 tablolarından hiçbir değer beceriye gömülmez.

Girdi: `{"table": ortak tablo, "occupant_load_column": ad, "width_per_person_mm": ondalık metin, "min_width_mm": ondalık metin}`; dört alanın hepsi zorunludur, başka alan yok.

- Bir satır = bir kaçış bileşeni (kapı, koridor, merdiven vb.). Katsayı ve en küçük genişlik çağrı başına tek sabittir; farklı bileşen türleri (ör. merdiven ve kapı) farklı katsayı istiyorsa ayrı çağrı yapılır.
- **Kullanıcı yükü doğrudan sütundan okunur.** Kullanıcı yükünün alandan (⌈alan / kişi başı alan⌉) hesaplanması bu becerinin işi değildir; o ayrı bir adımdır ve bu beceriye hazır kişi sayısı verilir.
- Birimler: kullanıcı yükü kişi; `width_per_person_mm` mm/kişi; `min_width_mm` ve bütün çıkışlar mm. Birim dönüşümü yoktur.
- Hücre kuralı: kullanıcı yükü ondalık metin, tam sayı değerli (`120.0` tam sayıdır ve 120 sayılır; `12.5` geçersiz) ve ≥ 0 (`0` geçerlidir).
- Parametre kuralları: `width_per_person_mm` ondalık metin ve > 0; `min_width_mm` ondalık metin ve ≥ 0 (`0` en küçük genişlik denetimini etkisiz kılar). İkisi de JSON metnidir (sayı ya da `null` geçersiz) ve satır olmasa da doğrulanır.
- Hesap: `computed_width_mm` = yük × `width_per_person_mm`; `egress_width_mm` = max(`computed_width_mm`, `min_width_mm`) (eşitlikte aynı değer). Hesap kesindir (Decimal ya da Fraction; kayan nokta yok).
- **Yuvarlama yapılmaz:** tam sayı ile en çok 8 kesir basamaklı ondalığın çarpımı kesindir ve en çok 8 kesir basamağı taşır; bu yüzden `half_up` dahil hiçbir yuvarlama kuralı uygulanmaz. Yukarı yuvarlama (ör. tam 10 mm'ye) isteniyorsa zincirde ayrı adımdır.
- Yazım: iki çıkış değeri de en kısa ondalık biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır (`900.0`→`900`, `757.50`→`757.5`), tam kısımda baştaki sıfır yazılmaz (`0` dışında), negatif sıfır yazılmaz. `min_width_mm` seçildiğinde de aynı biçim uygulanır (`"0900.00"` verilmişse `900` yazılır).
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla aynen kalır; sonuna sırasıyla `computed_width_mm`, `egress_width_mm` eklenir. Bu iki addan biri girdi tablosunda zaten varsa girdi geçersizdir.
- Satırsız tablo: parametreler doğrulanır, yalnız iki sütun adı eklenir, satır yoktur.
- Sütun adı birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad (ör. `" "`) tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir.
- Adı geçmeyen sütunlar denetlenmez (boş hücre, sayı olmayan metin dahil) ve olduğu gibi taşınır; yalnız ortak tablo şeması gereği her hücre JSON metnidir. Aynı değerli satırlar (yinelenen bileşen kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar geçerlidir, `007` = 7); hem hücreler hem iki parametre buna uyar. Boş hücre, baştaki/sondaki boşluk, `+`, virgül, binlik ayraç ve üslü gösterim geçersizdir.
- 32 tam basamak sınırı: `computed_width_mm` 32'den fazla tam basamak taşıyorsa (ör. 10²⁰ kişi × 10¹³ mm) bütün girdi geçersizdir.
- Her satır başlık genişliğindedir; `occupant_load_column` tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — katsayı 7.5 mm/kişi, en küçük genişlik 900 mm (yalnız örnek değerleri, yönetmelik değeri değildir):

```json
{"table":{"columns":["cikis","yuk"],
 "rows":[["K1","100"],["K2","250"],["K3","0"],["K4","120.0"],["K5","101"]]},
 "occupant_load_column":"yuk","width_per_person_mm":"7.5","min_width_mm":"900"}
```

Hesap:
- `K1`: 100 × 7.5 = 750; max(750, 900) = 900.
- `K2`: 250 × 7.5 = 1875; max(1875, 900) = 1875.
- `K3`: 0 × 7.5 = 0; max(0, 900) = 900.
- `K4`: 120 × 7.5 = 900; max(900, 900) = 900 (eşitlik).
- `K5`: 101 × 7.5 = 757.5; max(757.5, 900) = 900.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["cikis","yuk","computed_width_mm","egress_width_mm"],
 "rows":[["K1","100","750","900"],
         ["K2","250","1875","1875"],
         ["K3","0","0","900"],
         ["K4","120.0","900","900"],
         ["K5","101","757.5","900"]]}}}
```

Örnek 2 — kesirli katsayı, en küçük genişlik 0. Tablo `{"columns":["id","n","not"],"rows":[["M","333",""],["D","3","x"]]}`, `occupant_load_column` `n`, `width_per_person_mm` `"5.08"`, `min_width_mm` `"0"`. `M`: 333 × 5.08 = 1691.64 → max(1691.64, 0) = 1691.64. `D`: 3 × 5.08 = 15.24 → 15.24. `not` sütunu denetlenmez. Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","n","not","computed_width_mm","egress_width_mm"],
 "rows":[["M","333","","1691.64","1691.64"],["D","3","x","15.24","15.24"]]}}}
```

Örnek 3 — satırsız tablo `{"columns":["yuk"],"rows":[]}` (`"7.5"`, `"900"`) → `{"ok":true,"result":{"table":{"columns":["yuk","computed_width_mm","egress_width_mm"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): yük `"12.5"`, `"-1"`, `""` ya da `" 100"`; `width_per_person_mm` `"0"` ya da `"-7.5"` (satırsız tabloda da); `min_width_mm` `"-1"`; `width_per_person_mm` JSON sayısı `7.5`; tabloda zaten `egress_width_mm` sütunu bulunması; tabloda olmayan `occupant_load_column`; fazladan alan (ör. `"area_per_person"`).
