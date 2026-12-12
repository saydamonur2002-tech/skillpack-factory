# panel-sheet-requirement 0.1.0 sözleşmesi

Görev: her satırda toplam parça alanı, levha ölçüsü (en × boy, mm) ve fire oranından gereken tam levha sayısını alan bazlı tahminle (yukarı yuvarlayarak) hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: tanım gereği dikdörtgen alanı = en × boy; birim eşdeğerliği 1 m² = 1 000 000 mm² (NIST SP 811, ABD federal yayını, kamu malı); tavan işlevi ⌈x⌉ = x'ten küçük olmayan en küçük tam sayı (matematiksel tanım). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "area_column": ad, "area_unit": "m2" | "mm2", "sheet_length_mm": {"column": ad} | {"constant": ondalık metin}, "sheet_width_mm": {"column": ad} | {"constant": ondalık metin}, "waste_percent": {"column": ad} | {"constant": ondalık metin}, "output_column": ad}`; altı alanın hepsi zorunlu, başka alan yok; `sheet_length_mm`, `sheet_width_mm`, `waste_percent` nesnelerinde tam olarak bir alan. Sütun olarak verilen bütün adlar (`area_column` ve `column` biçimindekiler) birbirinden farklıdır.

Kapsam: yalnız levha sayısı. Parça alanının hesabı (en × boy × adet, table-column-multiply) ve malzeme başına toplanması (table-group-sum) önceki adımlardır; bu beceri her satırı hazır bir toplam alan olarak alır. Yerleşim (nesting), kesim (testere) payı, damar/desen yönü, levha kenar kırpması ve artık parçaların yeniden kullanımı modellenmez; sonuç alan bazlı tahmindir ve gerçek yerleşim daha fazla levha gerektirebilir.

## Girdi değerleri ve birimler

- `area_unit` tam olarak `"m2"` ya da `"mm2"` metnidir (harf duyarlı; `"M2"`, `"m²"`, `"mm^2"`, `" m2"` geçersiz) ve bütün satırlara uygulanır. Satır olmasa da doğrulanır.
- Alan (`area_column`): ondalık metin, ≥ 0, `area_unit` biriminde. `-0` sıfırdır ve geçerlidir.
- Levha boyu ve eni: ondalık metin, > 0, milimetre. Boy ile en arasında sıra koşulu yoktur (çarpım değişmez). `-0` geçersizdir.
- Fire: yüzde (`10` = %10), 0 ≤ fire ≤ 100 (`0` ve `100` dahil); `-0` sıfırdır ve geçerlidir. Fire net alana eklenen paydır: brüt alan = net alan × (1 + fire / 100). Fire verim kaybı olarak (net / (1 − f)) tanımlanmaz; öyle bir oran kullanılacaksa önceden çevrilmelidir.
- Sabit (`constant`) değerler JSON metni olmalıdır (`{"constant": 2800}` geçersiz) ve satır olmasa da desene ve değer kurallarına uyar.

## Hesap

- k = 1 000 000 (`area_unit` `"m2"` ise) ya da 1 (`"mm2"` ise).
- Satır başına x = alan × k × (100 + fire) / (100 × levha boyu × levha eni); x kesin kesirdir (Fraction ya da eşdeğer kesin ondalık; kayan nokta yok, ara yuvarlama yok).
- Levha sayısı N = ⌈x⌉: x tam sayıysa değişmez (`3` → `3`, `4` değil), değilse bir üst tam sayı (`1.0001` → `2`). Alan 0 ise N = 0. Yuvarlama yalnız bu tavan kuralıdır; `half_up` ya da başka yuvarlama uygulanmaz.
- Yazım: N ondalıksız tam sayı metni olarak yazılır (nokta yok, baştaki sıfır yok: `0`, `2`, `15`); `-0` yazılmaz.
- N 32 basamağı aşarsa (N ≥ 10^32) girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`10.50` yine `10.50`), ardından `output_column` adlı tek sütun. Satır sayısı ve sırası değişmez.
- `output_column` boş olmayan metindir ve girdi tablosunda zaten varsa girdi geçersizdir.
- Satırlar bağımsızdır: aynı malzeme kodu ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; birleştirme ya da toplama yapılmaz (alan toplamı table-group-sum'ın işidir, levha sayıları toplanmaz).
- Satırsız tablo: yalnız `output_column` adı eklenir, `rows` boş kalır. Adı geçen sütunların tabloda bulunması, `area_unit`, sabitler ve `output_column` yine denetlenir.

## Ortak kurallar ve geçersizlik

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 10.5"`), `+5`, `.5`, `5.`, `5,5`, `1e2` desene uymaz ve geçersizdir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`Alan` ile `alan` farklı adlardır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı geçersizdir.
- Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik, tek yuvarlama kuralı (tavan); aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (alan m², levha ve fire sabit; tam sayıya denk gelen sonuç yukarı kaymaz):

Girdi: `{"table":{"columns":["malzeme","alan_m2"],"rows":[["MDF18","17.388"],["SUNTA18","10.5"],["HDF3","0"]]},"area_column":"alan_m2","area_unit":"m2","sheet_length_mm":{"constant":"2800"},"sheet_width_mm":{"constant":"2070"},"waste_percent":{"constant":"0"},"output_column":"levha"}`

Hesap: levha alanı = 2800 × 2070 = 5 796 000 mm². MDF18: 17.388 × 10^6 × 100 / (100 × 5 796 000) = 17 388 000 / 5 796 000 = 3 (tam) → `3`. SUNTA18: 10 500 000 / 5 796 000 = 125/69 ≈ 1.81 → `2`. HDF3: 0 → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["malzeme","alan_m2","levha"],"rows":[["MDF18","17.388","3"],["SUNTA18","10.5","2"],["HDF3","0","0"]]}}}`

Örnek 2 (alan mm², levha ölçüsü ve fire sütundan):

Girdi: `{"table":{"columns":["malzeme","alan","boy","en","fire"],"rows":[["A","3660000","2440","1220","10"],["B","4762880","2440","1220","25"],["C","25000000","3660","1830","12.5"]]},"area_column":"alan","area_unit":"mm2","sheet_length_mm":{"column":"boy"},"sheet_width_mm":{"column":"en"},"waste_percent":{"column":"fire"},"output_column":"levha_adet"}`

Hesap: A: levha 2440 × 1220 = 2 976 800 mm²; 3 660 000 × 110 / (100 × 2 976 800) = 4 026 000 / 2 976 800 = 165/122 ≈ 1.352 → `2`. B: 4 762 880 × 125 / 100 = 5 953 600; / 2 976 800 = 2 (tam) → `2`. C: levha 3660 × 1830 = 6 697 800 mm²; 25 000 000 × 112.5 / 100 = 28 125 000; / 6 697 800 = 15625/3721 ≈ 4.199 → `5`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["malzeme","alan","boy","en","fire","levha_adet"],"rows":[["A","3660000","2440","1220","10","2"],["B","4762880","2440","1220","25","2"],["C","25000000","3660","1830","12.5","5"]]}}}`

Örnek 3 (geçersiz): Örnek 1'de `"area_unit":"M2"` ise; ya da SUNTA18 alanı `"-1"` ya da `""` ise; ya da `"waste_percent":{"constant":"100.5"}` ise; ya da `"sheet_width_mm":{"constant":"0"}` ise; ya da `"output_column":"alan_m2"` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
