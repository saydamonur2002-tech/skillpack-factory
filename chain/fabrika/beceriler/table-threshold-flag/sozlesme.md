# table-threshold-flag 0.1.0 sözleşmesi

Görev: her satırda bir sütunun değerini alt ve/veya üst eşikle karşılaştırır ve sonucu işaret sütunu olarak tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.

Girdi: `{"table": ortak tablo, "column": ad, "lower": ondalık metin, "upper": ondalık metin, "output_column": ad}`; `lower` ve `upper`'dan en az biri bulunur; başka alan yok.

- İşaret: değer < `lower` ise `low`; değer > `upper` ise `high`; aksi halde `ok`. Eşikler dahildir (değer = eşik → `ok`). Karşılaştırma sayısal değerle yapılır (`1.0` = `1`).
- İkisi de verilmişse `lower` ≤ `upper` olmalıdır; değilse girdi geçersizdir. Eşikler satır olmasa da desene uymalıdır.
- Satırsız tablo: yalnız sütun adı eklenir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütun tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
