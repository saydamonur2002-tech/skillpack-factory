# table-bucketize 0.1.0 sözleşmesi

Görev: her satırda sayısal bir sütunun değerini verilen sınırlara göre bir aralık etiketine çevirir ve etiketi tek yeni sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "column": ad, "breaks": [ondalık metin, ...], "labels": [metin, ...], "output_column": ad}`; başka alan yok.

- Aralık tablosu `breaks` ve `labels` ile verilir: `breaks` en az 1 öğe, sayısal değerce kesin artan (`1` ile `1.0` eşittir → geçersiz); `labels` tam olarak `breaks` sayısı + 1 öğe, her biri boş olmayan ve birbirinden farklı metin.
- k sınır b1 < … < bk için: `labels[0]`: x < b1; `labels[i]` (1 ≤ i < k): bi ≤ x < b(i+1); `labels[k]`: x ≥ bk. Alt sınır dahil, üst sınır hariçtir; aralıklar boşluksuz ve örtüşmesizdir, her değer tam bir etikete düşer.
- Örnek: `breaks` `["30","90"]`, `labels` `["0-29","30-89","90+"]`: `29.99`→`0-29`, `30`→`30-89`, `89.5`→`30-89`, `90`→`90+`, `-5`→`0-29`.
- Karşılaştırma sayısal değerle yapılır (`30.0` = `30`, `-0` = `0`). Etiket hücreye birebir yazılır.
- `breaks` ve `labels` satır olmasa da doğrulanır. Satırsız tablo: yalnız sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `breaks` öğeleri buna uyar.
- Her satır başlık genişliğindedir; `column` tabloda vardır; `output_column` tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
