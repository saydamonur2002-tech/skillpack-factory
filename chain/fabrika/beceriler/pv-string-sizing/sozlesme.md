# pv-string-sizing 0.1.0 sözleşmesi

Görev: her satırda modülün STC gerilimleri, sıcaklık katsayıları, hücre sıcaklığı aralığı ve inverter gerilim sınırlarından bir dizideki (string) en çok ve en az seri modül sayısını hesaplar ve dört yeni sütun olarak en sona ekler. Kaynak: genel tanım; modül veri sayfasındaki STC (25 °C hücre sıcaklığı) gerilimlerinin doğrusal sıcaklık katsayısıyla düzeltilmesi ve dizi geriliminin seri modül gerilimlerinin toplamı olması. Belirli bir yönetmelik ya da standart tablosu uygulanmaz.

Girdi: `{"table": ortak tablo, "voc_column": ad, "vmp_column": ad, "beta_voc_column": ad, "beta_vmp_column": ad, "t_min_column": ad, "t_max_column": ad, "inverter_max_voltage_column": ad, "mppt_min_voltage_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; dokuzu da zorunludur; sekiz sütun adı birbirinden farklıdır (aynı katsayı iki alana verilecekse tabloda iki ayrı sütun olmalıdır).

- Birimler: Voc ve Vmp V (STC, tek modül); βVoc ve βVmp %/°C (yüzde olarak: −0,27 %/°C için `-0.27`); Tmin ve Tmax °C (hücre sıcaklığı; ortam sıcaklığından hücre sıcaklığına dönüşüm yapılmaz, kullanıcı hücre sıcaklığını verir); inverter azami DC giriş gerilimi Vinv_max ve MPPT alt gerilimi Vmppt_min V. Birim dönüşümü yoktur.
- Değer koşulları (her satırda; hepsi ondalık metin): 0 < Vmp < Voc; Tmin ≤ Tmax; 0 < Vmppt_min < Vinv_max; βVoc ve βVmp herhangi bir işaretle verilebilir; aşağıdaki Voc_max > 0 ve Vmp_min > 0 olmalıdır (aşırı katsayı ya da sıcaklık gerilimi sıfıra ya da altına düşürürse girdi geçersizdir).
- Hesap (kesin; Fraction ya da yeterli duyarlıklı Decimal, ara yuvarlama yok, kayan nokta yok):
  - Voc_max = Voc · (1 + βVoc/100 · (Tmin − 25))
  - Vmp_min = Vmp · (1 + βVmp/100 · (Tmax − 25))
  - n_max = floor(Vinv_max / Voc_max)
  - n_min = ceil(Vmppt_min / Vmp_min)
- Formül yazıldığı gibi uygulanır: Voc_max her zaman Tmin'de, Vmp_min her zaman Tmax'ta hesaplanır. Katsayı pozitif verilirse bu en kötü durum olmayabilir; beceri sıcaklıkları ya da katsayıları yer değiştirmez.
- floor ve ceil kesin bölümden alınır, yuvarlanmış gerilimden değil. Bölüm tam sayıysa floor ve ceil o sayıdır (1000 / 50 = 20 → n_max 20).
- Uygulanamaz dizi: n_max < 1 ya da n_min > n_max ise satır geçersiz sayılmaz, hata verilmez; o satırda `n_max` ve `n_min` hücreleri boş dizgi `""` yazılır, `voc_max` ve `vmp_min` yine yazılır. Böylece karışık bir tabloda uygun satırlar kaybolmaz; boş hücre "bu inverterle uygun seri sayısı yok" demektir. (n_min her zaman ≥ 1'dir, çünkü Vmppt_min > 0 ve Vmp_min > 0.)
- Çıkış sütunları (bu sırayla en sona eklenir): `voc_max`, `vmp_min` (V; kesin değerden `decimals` kesir basamağına `half_up`, tam yarıda sıfırdan uzağa: `54.17775`, `decimals` 2 → `54.18`; her zaman tam `decimals` kesir basamağıyla, `decimals` 0 ise nokta yok), `n_max`, `n_min` (ondalıksız tam sayı metni, ör. `18`; ya da yukarıdaki durumda `""`).
- Yazılan hücrelerden biri desenin tam basamak sınırını (32) aşarsa (gerilimde yuvarlamadan doğan elde dahil) bütün girdi INVALID_INPUT olur; boş yazılan `n_max`/`n_min` için bu denetim yapılmaz.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true`, `null` geçersiz), 0 ≤ `decimals` ≤ 8, ve satır olmasa da doğrulanır.
- Satırlar birbirinden bağımsızdır; anahtar ya da gruplama yoktur. Paralel dizi sayısı, akım sınırı (Isc, inverter giriş akımı) ve DC/AC oranı bu becerinin kapsamı dışındadır.
- Çıktı `{"ok":true,"result":{"table":{"columns":[...], "rows":[...]}}}`: girdi tablosunun bütün sütunları aynı sırada ve aynı içerikle, ardından dört yeni sütun; satır sırası değişmez.
- Satırsız tablo: yalnız dört sütun adı eklenir (`rows` boş dizi).
- Yeni sütun adları (`voc_max`, `vmp_min`, `n_max`, `n_min`) girdi tablosunda birebir eşitlikle bulunursa girdi geçersizdir; harf duyarlıdır (`Voc_max` adlı bir sütun çakışma değildir).
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz. Yalnız boşluktan oluşan ad (ör. `" "`) boş değildir ve sıradan bir ad gibi kullanılır; boş ad `""` geçersizdir. Adı geçen her sütun tabloda bulunmalıdır.
- Ortak tablo: `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz dizgiler (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON dizgisidir.
- Yalnız adı geçen sekiz sütunun hücreleri denetlenir; diğer sütunların hücreleri (boş dahil, herhangi bir dizgi) denetlenmez ve aynen kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Boş hücre `""`, baştaki ya da sondaki boşluk, `+` işareti, `.5` ya da `5.` biçimi, üs gösterimi ve virgül ayraç desene uymaz.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz (yukarıdaki uygulanamaz dizi durumu kural ihlali değildir).
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Belirlenimli: aynı girdi her işletim sisteminde, saat diliminde ve yerel ayarda bayt bayt aynı çıktıyı verir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Ortak girdi (`decimals` 2); sütunlar: `id`, `voc`, `vmp`, `bvoc`, `bvmp`, `tmin`, `tmax`, `vinv`, `vmppt`:

```json
{"table":{"columns":["id","voc","vmp","bvoc","bvmp","tmin","tmax","vinv","vmppt"],"rows":[["S1","49.5","41.7","-0.27","-0.35","-10","70","1000","200"],["S2","49.5","41.7","-0.27","-0.35","-10","70","600","550"],["S3","50","40","0","0","25","25","1000","200"]]},"voc_column":"voc","vmp_column":"vmp","beta_voc_column":"bvoc","beta_vmp_column":"bvmp","t_min_column":"tmin","t_max_column":"tmax","inverter_max_voltage_column":"vinv","mppt_min_voltage_column":"vmppt","decimals":2}
```

- S1: Voc_max = 49.5 · (1 + (−0.27/100) · (−10 − 25)) = 49.5 · (1 + 0.0945) = 49.5 · 1.0945 = 54.17775 → `54.18`. Vmp_min = 41.7 · (1 + (−0.35/100) · (70 − 25)) = 41.7 · (1 − 0.1575) = 41.7 · 0.8425 = 35.13225 → `35.13`. n_max = floor(1000 / 54.17775) = floor(18.4577…) = `18`. n_min = ceil(200 / 35.13225) = ceil(5.6927…) = `6`.
- S2 (uygulanamaz): gerilimler S1 ile aynı. n_max = floor(600 / 54.17775) = floor(11.0746…) = 11; n_min = ceil(550 / 35.13225) = ceil(15.6551…) = 16; 16 > 11 → `n_max` ve `n_min` `""`.
- S3 (tam bölüm sınırı): katsayı 0 ve sıcaklık 25 °C → Voc_max = 50 → `50.00`, Vmp_min = 40 → `40.00`; n_max = floor(1000 / 50) = `20`; n_min = ceil(200 / 40) = `5`.

```json
{"ok":true,"result":{"table":{"columns":["id","voc","vmp","bvoc","bvmp","tmin","tmax","vinv","vmppt","voc_max","vmp_min","n_max","n_min"],"rows":[["S1","49.5","41.7","-0.27","-0.35","-10","70","1000","200","54.18","35.13","18","6"],["S2","49.5","41.7","-0.27","-0.35","-10","70","600","550","54.18","35.13","",""],["S3","50","40","0","0","25","25","1000","200","50.00","40.00","20","5"]]}}}
```

Örnek 2 (`decimals` 0; n_max < 1 durumu ve tam yarı yuvarlama):

```json
{"table":{"columns":["id","voc","vmp","bvoc","bvmp","tmin","tmax","vinv","vmppt"],"rows":[["K1","49.5","41.7","-0.27","-0.35","-10","70","50","40"],["K2","40.5","32.5","0","0","25","25","1000","200"]]},"voc_column":"voc","vmp_column":"vmp","beta_voc_column":"bvoc","beta_vmp_column":"bvmp","t_min_column":"tmin","t_max_column":"tmax","inverter_max_voltage_column":"vinv","mppt_min_voltage_column":"vmppt","decimals":0}
```

- K1: Voc_max = 54.17775 → `54`; Vmp_min = 35.13225 → `35`; n_max = floor(50 / 54.17775) = floor(0.9228…) = 0 < 1 → `n_max` ve `n_min` `""` (n_min = ceil(40 / 35.13225) = 2 hesaplanır ama yazılmaz).
- K2: Voc_max = 40.5 → tam yarı, `half_up` → `41` (`half_even` olsaydı `40`); Vmp_min = 32.5 → `33`; n_max = floor(1000 / 40.5) = floor(24.6913…) = `24` (yuvarlanmış 41'den değil, kesin 40.5'ten); n_min = ceil(200 / 32.5) = ceil(6.1538…) = `7`.

```json
{"ok":true,"result":{"table":{"columns":["id","voc","vmp","bvoc","bvmp","tmin","tmax","vinv","vmppt","voc_max","vmp_min","n_max","n_min"],"rows":[["K1","49.5","41.7","-0.27","-0.35","-10","70","50","40","54","35","",""],["K2","40.5","32.5","0","0","25","25","1000","200","41","33","24","7"]]}}}
```

Örnek 3 (geçersiz): Örnek 1'in S1 satırında `tmin` `"80"` (Tmin > Tmax) ya da `vmp` `"49.5"` (Vmp < Voc değil) ya da `vmppt` `"1000"` (Vmppt_min < Vinv_max değil) olursa sonuç `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
