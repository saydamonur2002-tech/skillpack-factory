# table-column-divide 0.1.0 sözleşmesi

Görev: her satırda `numerator_column` değerini `denominator` ile böler, sonucu `result_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "numerator_column": ad, "denominator": {"column": ad} | {"constant": ondalık metin}, "result_column": ad, "decimals": 0–8 tam sayı, "rounding": "half_up"|"half_even"}`; başka alan yok; `denominator` nesnesinde tam olarak bir alan.

- Bölüm kesin hesaplanır, sonra `decimals` kesir basamağına yuvarlanır ve tam o kadar kesir basamağıyla yazılır. `half_up`: tam yarıda sıfırdan uzağa (`0.125`→`0.13`, `-0.125`→`-0.13`); `half_even`: tam yarıda son basamağı çift olana. `-0` yazılmaz, `0` yazılır.
- Payda sıfırsa (`0`, `0.0`, `-0`) girdi geçersizdir; sabit payda satır olmasa da desene uymalı ve sıfır olmamalıdır.
- Sonuç 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütun tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
