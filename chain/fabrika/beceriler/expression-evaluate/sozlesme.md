# expression-evaluate 0.1.0 sözleşmesi

Görev: her satırda `expression_column` hücresindeki aritmetik ifadeyi kesin rasyonel aritmetikle hesaplar, sonucu `decimals` basamağa yuvarlayıp `result_column` adıyla tablonun sonuna ekler. Kaynak: okul aritmetiğinin işlem önceliği kuralları (üs, işaret, çarpma/bölme, toplama/çıkarma); özgün uygulama.

Girdi: `{"table": ortak tablo, "expression_column": ad, "result_column": ad, "decimals": 0–8, "rounding": "half_up"|"half_even"}`; beşi de zorunlu.

İfade dilbilgisi (tam ve kapalı; başka karakter yok):
- Sayı: `[0-9]{1,32}(\.[0-9]{1,8})?` (işaretsiz; `.5`, `1.`, `1e3`, `1,5` geçersiz).
- İşleçler: `+` `-` `*` `/` `^`, ayraçlar `(` `)`. Belirteçler arasında yalnız boşluk karakteri (U+0020) olabilir; sayının içinde boşluk olamaz (`1 2` iki sayı yan yana, geçersiz). Sekme, satır sonu ve öteki boşluk türleri geçersiz.
- Öncelik, yüksekten düşüğe: (1) ayraç; (2) `^` sağdan birleşir (`2^3^2` = `2^9` = 512); (3) tekli `-` ve tekli `+` (`-2^2` = -4, `2^-1` = 0.5, `--3` = 3, `2*-3` = -6); (4) `*` `/` soldan birleşir (`8/4/2` = 1); (5) ikili `+` `-` soldan birleşir (`1-2-3` = -4).
- Üs: `^` işlecinin sağ işleneni hesaplandığında tam sayı olmalı ve -64 ile 64 arasında (dahil) olmalıdır; değilse girdi geçersizdir (`2^0.5`, `2^65` geçersiz; `2^(4/2)` = 4 geçerli). `0^0` = 1. `0` tabanı negatif üsle geçersizdir.
- Sıfıra bölme geçersizdir. Ara değerlerin herhangi birinde sadeleşmiş kesrin payı ya da paydası mutlak değerce 10^100’ü aşarsa girdi geçersizdir.
- İfade en az 1, en çok 256 karakterdir; ayraç iç içeliği en çok 32’dir. Boş ya da yalnız boşluktan oluşan ifade, eşleşmeyen ayraç, boş ayraç `()`, art arda ikili işleç (`1*/2`), sonda işleç geçersizdir.

- Yuvarlama: `rounding` `"half_up"` (tam yarıda sıfırdan uzağa: `0.125`→`0.13`, `-0.125`→`-0.13`) ya da `"half_even"` (tam yarıda son basamak çift: `0.125`→`0.12`, `0.135`→`0.14`). Sonuç tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); sıfıra inen sonuç işaretsiz yazılır (`-0.001`, 2 basamak → `0.00`). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir. `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz).

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adı geçen sütunlar tabloda vardır; yeni yazılacak sütun adları tabloda yoktur ve birbirinden farklıdır. Sütun adları harf duyarlı, kırpmasız birebir karşılaştırılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; `+1`, `1.`, `.5`, `1e3`, boşluklu metin, boş hücre geçersiz).
- Yeni sütunlar tablonun sonuna belirtilen sırayla eklenir; öteki sütunlar, hücreler ve satır sırası değişmez. Satırsız tablo: yalnız parametreler ve adlar doğrulanır, yeni sütun adları eklenir, satır yoktur.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Başarı yanıtı `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`.

## Elle hesaplanmış örnekler

`{"table":{"columns":["id","ifade"],"rows":[["a","1 + 2*3"],["b","(1+2)*3"],["c","2^3^2"],["d","-2^2"],["e","7/3"]]},"expression_column":"ifade","result_column":"sonuc","decimals":2,"rounding":"half_up"}`
→ 7.00, 9.00, 512.00, -4.00, 2.33 (7/3 = 2.333…).

`{"table":{"columns":["ifade"],"rows":[["1/8"],["3/8"]]},"expression_column":"ifade","result_column":"s","decimals":2,"rounding":"half_even"}` → 0.12 (0.125 tam yarı, 2 çift), 0.38 (0.375 → 8 çift).

Geçersiz: `"1/0"`, `"2^0.5"`, `"(1+2"`, `"1e3"`, `"abc"` → INVALID_INPUT, çıkış 2.
