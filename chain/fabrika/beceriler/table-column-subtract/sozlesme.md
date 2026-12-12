# table-column-subtract 0.1.0 sözleşmesi

Görev: her satırda `minuend_column` değerinden `subtrahend` değerini çıkarır, sonucu `result_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "minuend_column": ad, "subtrahend": {"column": ad} | {"constant": ondalık metin}, "result_column": ad}`; başka alan yok; `subtrahend` nesnesinde tam olarak bir alan.

- Sonuç = eksilen − çıkan, kesin hesaplanır; yuvarlama yoktur. `subtrahend.column` `minuend_column` ile aynı sütun olabilir.
- Yazım: sonuç, o satırdaki iki işlenenin yazılı kesir basamağı sayısının büyüğü kadar kesir basamağıyla yazılır (`5.50` − `1` → `4.50`; `3` − `1.0` → `2.0`; `2` − `5` → `-3`). Negatif sıfır yazılmaz (`1.0` − `1.00` → `0.00`, `-0` − `0` → `0`).
- Sonuç 32 tam basamağı aşarsa girdi geçersizdir.
- `subtrahend.constant` satır olmasa da desene uymalıdır. Satırsız tablo: yalnız sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `result_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
