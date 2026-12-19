# unit-convert 0.1.0 sözleşmesi

Görev: her satırda bir değeri, istekte verilen birim tablosunun çarpanlarıyla kaynak birimden hedef birime orantılı olarak çevirir ve sonucu tek yeni sütun olarak en sona ekler. Kaynak: SI Broşürü (BIPM, 9. baskı) ve NIST SP 811 (ABD hükümeti belgesi, kamu malı) birim tanım ilişkileri; bir birimdeki değer, ortak taban birime çarpanla çevrilir. Tablo ya da metin kopyalanmaz; hiçbir birim çarpanı beceriye gömülü değildir, hepsi istekten gelir.

Girdi: `{"table": ortak tablo, "value_column": ad, "source_unit": {"column": ad} | {"constant": birim adı}, "target_unit": birim adı, "units": {birim adı: ondalık metin, ...}, "output_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunludur; başka alan yok; `source_unit` nesnesinde tam olarak bir alan.

- `units` birim tablosudur: birim adı → aynı ortak taban birime çarpan (1 birim = çarpan × taban). En az 1 birim. Çarpan ondalık metin ve > 0. Tablodaki bütün birimler aynı büyüklüğü (enerji, hacim, kütle …) ve aynı tabanı paylaşmalıdır; beceri bunu denetleyemez, kullanıcının sorumluluğundadır.
- Birim adı boş olmayan metindir ve yalnız boşluk karakterlerinden oluşamaz (Python `str.isspace()` doğru ise geçersiz). Adlar birebir ve harf duyarlı karşılaştırılır; kırpma ve Unicode normalleştirme yoktur (`kWh` ≠ `KWH` ≠ `kwh` ≠ `kWh `).
- JSON nesnesinde yinelenen anahtar (ör. `units` içinde aynı birim iki kez) standart §5.2 gereği `INVALID_JSON` ("Girdi geçerli JSON değil."), çıkış 2'dir.
- `target_unit` ve `source_unit.constant` `units` anahtarlarından biri olmalıdır; satır olmasa da doğrulanır. `source_unit.column` verilirse o sütunun her hücresi `units` anahtarlarından biridir; boş hücre (`""`), yalnız boşluklu hücre ya da tabloda olmayan birim geçersiz girdidir.
- `value_column` hücresi ondalık metindir (negatif olabilir; boş hücre geçersiz).
- Hesap: sonuç = değer × çarpan(kaynak) / çarpan(hedef), kesin kesir (Fraction ya da tam bölme; kayan nokta yok). Kaynak ve hedef aynı birimse sonuç değerin kendisidir (yine yuvarlanır).
- Yazım: sonuç `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.0005`→`0.001`, `-0.0005`→`-0.001`, `decimals` 3) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sıfıra yuvarlanan negatif sonuç `-0.000` değil `0.000` yazılır.
- Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (ondalık metin desenine sığmazsa) bütün girdi geçersizdir.
- Yalnız orantılı (çarpımsal) dönüşüm yapılır. Ötelemeli dönüşümler (°C↔°F, °C↔K mutlak sıcaklık, gösterge↔mutlak basınç) kapsam dışıdır; birim tablosu öteleme ifade edemez. Yakıta özgü ısıl değer (ör. litre → kWh) gibi tanım gereği kesin olmayan çarpanlar kullanıcının verdiği değerlerdir; beceri bunları doğru kabul etmez, yalnız uygular.
- Çıkış: girdi tablosunun bütün sütunları aynı sırada ve değişmeden, en sona `output_column`. Satırlar girdi sırasıyla. `output_column` tabloda bulunmaz; `value_column` ile `source_unit.column` farklıdır.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz). `units`, `target_unit`, `source_unit.constant` ve `decimals` satır olmasa da doğrulanır. Satırsız tablo: yalnız sütun adı eklenir, satırsız sonuç.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem çarpanlar buna uyar.
- Her satır başlık genişliğindedir; hücreler JSON metinleridir (ortak tablo); adı geçen sütunlar tabloda vardır. Adı geçmeyen sütunların içeriği denetlenmez ve aynen kopyalanır.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[[...],...]}}}`.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (birim sütundan; çarpanlar tanım gereği kesin: 1 kWh = 3.6 MJ, 1 GJ = 1000 MJ, taban MJ).

Girdi: `{"table":{"columns":["meter","energy","unit"],"rows":[["M1","1500","kWh"],["M2","2.5","GJ"],["M3","100","MJ"]]},"value_column":"energy","source_unit":{"column":"unit"},"target_unit":"GJ","units":{"MJ":"1","kWh":"3.6","GJ":"1000"},"output_column":"energy_GJ","decimals":4}`

- M1: 1500 × 3.6 / 1000 = 5.4 → `5.4000`; M2: 2.5 × 1000 / 1000 = 2.5 → `2.5000`; M3: 100 × 1 / 1000 = 0.1 → `0.1000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["meter","energy","unit","energy_GJ"],"rows":[["M1","1500","kWh","5.4000"],["M2","2.5","GJ","2.5000"],["M3","100","MJ","0.1000"]]}}}`, çıkış 0.

Örnek 2 (sabit kaynak birim, sonlu olmayan kesir, tam yarı ve negatif sıfır).

Girdi: `{"table":{"columns":["v"],"rows":[["10"],["-1"],["0.0018"],["-0.0018"],["-0.0017"]]},"value_column":"v","source_unit":{"constant":"MJ"},"target_unit":"kWh","units":{"MJ":"1","kWh":"3.6"},"output_column":"v_kWh","decimals":3}`

- 10 / 3.6 = 2.777… → `2.778`; −1 / 3.6 = −0.2777… → `-0.278`; 0.0018 / 3.6 = 0.0005 (tam yarı) → `0.001`; −0.0018 / 3.6 = −0.0005 → `-0.001`; −0.0017 / 3.6 = −0.000472… → `0.000` (`-0.000` değil).

Çıktı: `{"ok":true,"result":{"table":{"columns":["v","v_kWh"],"rows":[["10","2.778"],["-1","-0.278"],["0.0018","0.001"],["-0.0018","-0.001"],["-0.0017","0.000"]]}}}`, çıkış 0.

Örnek 3 (geçersiz). Örnek 1'de M1 satırının birimi `kwh` olursa birim tabloda yoktur (harf duyarlı) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. `units` içinde `"MJ":"0"` olsaydı (çarpan > 0 değil) aynı hata verilirdi.
