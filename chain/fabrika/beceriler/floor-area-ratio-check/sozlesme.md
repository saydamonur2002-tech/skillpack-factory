# floor-area-ratio-check 0.1.0 sözleşmesi

Görev: her satırda parsel alanı, taban alanı ve toplam inşaat alanından TAKS ve KAKS'ı hesaplar, her birini aynı satırdaki sınır değeriyle karşılaştırır ve dört yeni sütun olarak en sona ekler. Kaynak: TAKS ve KAKS'ın genel tanımları (Planlı Alanlar İmar Yönetmeliği tanımlar maddesi; resmî mevzuat metni, FSEK md. 31 gereği üzerinde fikrî hak yoktur): TAKS = taban alanı / parsel alanı, KAKS (emsal) = toplam inşaat alanı / parsel alanı. Yönetmelikten yalnız bu iki oran tanımı alınır; hiçbir sınır değeri ya da tablo beceriye gömülmez.

Girdi: `{"table": ortak tablo, "parcel_area_column": ad, "footprint_area_column": ad, "gross_floor_area_column": ad, "taks_limit_column": ad, "kaks_limit_column": ad}`; altı alanın hepsi zorunludur, başka alan yok; beş sütun adı birbirinden farklıdır.

- Bir satır = bir parsel (ya da bir değerlendirme durumu). Sınırlar sabit parametre değil, satır başına sütundur (her parselin plan notu farklı olabilir); bütün parseller aynı sınıra tabiyse aynı değer her satıra yazılır.
- Hangi alanların taban alanına ve emsale (KAKS'a) dahil sayılacağı bu becerinin işi değildir: girdi zaten o tanıma göre hesaplanmış taban alanı ve toplam inşaat (emsale esas) alanıdır. Beceri alanları yalnız böler ve karşılaştırır.
- Birim: üç alan aynı birimdedir (ör. m²); oranlar birimsizdir; birim dönüşümü yoktur, birim denetlenmez.
- Hücre kuralları: parsel alanı ondalık metin ve > 0 (`0` ve negatif değer geçersiz). Taban alanı, toplam inşaat alanı, TAKS sınırı ve KAKS sınırı ondalık metin ve ≥ 0 (sıfır geçerlidir). Taban alanının toplam inşaat alanından ya da parsel alanından büyük olması ve TAKS > 1 olması denetlenmez; bu durumlar geçerli girdidir ve yalnız karşılaştırma sonucuna yansır.
- Hesap: taks = taban / parsel ve kaks = inşaat / parsel kesin hesaplanır (Fraction ya da tablo.py bağlamı; kayan nokta yok).
- Karşılaştırma yuvarlanmamış kesin oranla yapılır: kesin taks ≤ TAKS sınırı ise `taks_ok` = `true`, değilse `false`; kaks için aynı kural `kaks_ok`'a yazılır. **Sınıra eşitlik uygundur** (`true`). Karşılaştırma sayısal değerle yapılır (`0.40` = `0.4`).
- Yazım: `taks` ve `kaks` 4 kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.00005`→`0.0001`) yuvarlanır ve her zaman tam 4 kesir basamağıyla yazılır (`0.4`→`0.4000`, `0`→`0.0000`). `taks_ok` ve `kaks_ok` küçük harfli `true` ya da `false` metnidir. Yuvarlanmış değer sınıra eşit görünse de sonuç kesin değerden gelir (bkz. örnek satır `101/3`).
- Çıkış: girdi tablosunun bütün sütunları ve satırları aynı sırayla aynen kalır; sonuna sırasıyla `taks`, `kaks`, `taks_ok`, `kaks_ok` sütunları eklenir. Bu dört addan biri girdi tablosunda zaten varsa girdi geçersizdir.
- Satırsız tablo: yalnız dört sütun adı eklenir, satır yoktur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır (`Parsel` ≠ `parsel`), kırpma yapılmaz (`"parsel "` ≠ `"parsel"`); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir.
- Adı geçmeyen sütunlar denetlenmez: içerikleri (boş hücre, sayı olmayan metin dahil) olduğu gibi taşınır; yalnız ortak tablo şeması gereği her hücre JSON metnidir. Aynı değerli satırlar (yinelenen parsel kimliği dahil) ayrı ayrı işlenir; tekillik denetlenmez.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar geçerlidir, `0400` = 400). Boş hücre, baştaki/sondaki boşluk, `+` işareti, virgül, binlik ayraç ve üslü gösterim (`1e3`) desene uymaz ve geçersizdir.
- 32 tam basamak sınırı: yuvarlanmış `taks` ya da `kaks` 32'den fazla tam basamak taşıyorsa (ör. çok büyük alan / çok küçük parsel) bütün girdi geçersizdir.
- Her satır başlık genişliğindedir; adı geçen beş sütun tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — girdi:

```json
{"table":{"columns":["ada_parsel","parsel_m2","taban_m2","insaat_m2","taks_sinir","kaks_sinir"],
 "rows":[["101/1","1000","400","1200","0.40","1.20"],
         ["101/2","750","300.5","1500","0.40","2.00"],
         ["101/3","3","1","2","0.3333","0.6667"]]},
 "parcel_area_column":"parsel_m2","footprint_area_column":"taban_m2","gross_floor_area_column":"insaat_m2",
 "taks_limit_column":"taks_sinir","kaks_limit_column":"kaks_sinir"}
```

Hesap:
- `101/1`: taks = 400/1000 = 0.4 → `0.4000`; 0.4 ≤ 0.40 (eşit) → `true`. kaks = 1200/1000 = 1.2 → `1.2000`; 1.2 ≤ 1.20 (eşit) → `true`.
- `101/2`: taks = 300.5/750 = 0.40066… → `0.4007`; 0.40066… > 0.40 → `false`. kaks = 1500/750 = 2 → `2.0000`; 2 ≤ 2.00 → `true`.
- `101/3`: taks = 1/3 = 0.33333… → `0.3333`; kesin 0.33333… > 0.3333 → `false` (yazılan değer sınıra eşit görünse de). kaks = 2/3 = 0.66666… → `0.6667`; 0.66666… ≤ 0.6667 → `true`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["ada_parsel","parsel_m2","taban_m2","insaat_m2","taks_sinir","kaks_sinir","taks","kaks","taks_ok","kaks_ok"],
 "rows":[["101/1","1000","400","1200","0.40","1.20","0.4000","1.2000","true","true"],
         ["101/2","750","300.5","1500","0.40","2.00","0.4007","2.0000","false","true"],
         ["101/3","3","1","2","0.3333","0.6667","0.3333","0.6667","false","true"]]}}}
```

Örnek 2 — tam yarı yuvarlama ve sıfır değerler. Girdi tablosu `{"columns":["p","a","t","k","ts","ks"],"rows":[["X","20000","1","0","0.0001","0"]]}`, sütun parametreleri sırasıyla `a`, `t`, `k`, `ts`, `ks`. taks = 1/20000 = 0.00005 → `half_up` → `0.0001`; 0.00005 ≤ 0.0001 → `true`. kaks = 0/20000 = 0 → `0.0000`; 0 ≤ 0 → `true`. Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["p","a","t","k","ts","ks","taks","kaks","taks_ok","kaks_ok"],
 "rows":[["X","20000","1","0","0.0001","0","0.0001","0.0000","true","true"]]}}}
```

Örnek 3 — satırsız tablo `{"columns":["a","t","k","ts","ks"],"rows":[]}` (parametreler `a`,`t`,`k`,`ts`,`ks`) → `{"ok":true,"result":{"table":{"columns":["a","t","k","ts","ks","taks","kaks","taks_ok","kaks_ok"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): parsel alanı `"0"` ya da `"-5"`; taban alanı `""`; parsel alanı `"1,000"` ya da `" 1000"`; TAKS sınırı `"-0.1"`; tabloda zaten `taks` adlı sütun bulunması; `parcel_area_column` ile `footprint_area_column` aynı ad; tabloda olmayan sütun adı; fazladan girdi alanı (ör. `"decimals"`); eksik `kaks_limit_column`.
