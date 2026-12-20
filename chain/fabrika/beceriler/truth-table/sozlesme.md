# truth-table 0.1.0 sözleşmesi

Görev: önermeler mantığı ifadesinin doğruluk tablosunu verir. Kaynak: klasik iki değerli önermeler mantığı (Boole cebiri); özgün uygulama.

Girdi: `{"expression": metin}`; zorunlu, 1–1000 karakter.

- Sözdizimi: değişken `[a-z][a-z0-9_]*` (ASCII); sabitler `0` ve `1`; işleçler önceliği yüksekten düşüğe: `!` (değil, önek), `&` (ve), `^` (dışlayan veya), `|` (veya), `->` (gerektirir), `<->` (ancak ve ancak); parantez `(` `)`. `&`, `^`, `|`, `<->` soldan, `->` sağdan birleşir (`a->b->c` = `a->(b->c)`). Belirteçler arasında yalnız U+0020 boşluk olabilir. Başka karakter, boş parantez, eksik işlenen ya da dengesiz parantez geçersizdir.
- En çok 12 ayrı değişken; fazlası geçersizdir.
- Tablo: sütunlar değişken adları Unicode kod noktası sırasıyla, sonra `result`. Satırlar bütün atamalar; ilk sütun en anlamlı bit olmak üzere ikili sayı sırasıyla, hepsi 0’dan hepsi 1’e. Hücreler `"0"` ya da `"1"`. Değişken yoksa tek `result` sütunlu tek satır.
- Çıktı: `{"ok":true,"result":{"table": ortak tablo,"true_count": n}}`; `true_count` sonucu 1 olan satır sayısıdır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"expression":"a -> !b"}` → sütunlar `a`, `b`, `result`; satırlar `0 0 1`, `0 1 1`, `1 0 1`, `1 1 0` →
`{"table":{"columns":["a","b","result"],"rows":[["0","0","1"],["0","1","1"],["1","0","1"],["1","1","0"]]},"true_count":3}`.
`{"expression":"1 ^ 1"}` → `{"table":{"columns":["result"],"rows":[["0"]]},"true_count":0}`.

Geçersiz: `a &`; `(a`; `A & b` (büyük harf); 13 değişkenli ifade → INVALID_INPUT, çıkış 2.
