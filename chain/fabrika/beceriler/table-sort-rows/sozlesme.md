# table-sort-rows 0.1.0 sözleşmesi

Görev: ortak tablonun satırlarını bir ya da daha çok sütuna göre sıralar. Sütunlar ve hücre değerleri değişmez.

Girdi: `{"table": ortak tablo, "keys": [{"column": ad, "order": "asc"|"desc", "type": "text"|"decimal"}, ...]}`; `keys` en az bir öğe, aynı sütun iki kez geçmez; başka alan yok.

- Öncelik `keys` sırasıyladır; ilk anahtar eşitse ikinciye bakılır.
- `text`: Unicode kod noktası sırası (yerel ayar yok; `B` < `a` < `ç`). `decimal`: sayısal değer (`2` < `10`, `-1` < `0`, `1.0` = `1`); hücre ondalık metin desenine (`^-?[0-9]{1,32}(\.[0-9]{1,8})?$`) uymazsa INVALID_INPUT.
- Kararlı: bütün anahtarlarda eşit satırlar girdideki sıralarını korur (`desc` için de).
- Kullanılan sütunlar tabloda var. Satırsız tablo satırsız döner.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
