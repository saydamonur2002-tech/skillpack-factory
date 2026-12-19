# table-pivot 0.1.0 sözleşmesi

Görev: uzun biçimli tabloyu geniş biçime çevirir: anahtar sütunları satırı, bir sütunun değerleri yeni sütun adlarını, bir değer sütunu hücreleri verir. Toplama yapmaz. Kaynak: uzun/geniş tablo dönüşümü (pivot, toplamasız); özgün uygulama.

Girdi: `{"table": ortak tablo, "index_columns": [ad, ...], "pivot_column": ad, "value_column": ad, "fill": metin}`; beşi de zorunlu.

- `index_columns` 1–16 öğeli, birbirinden farklı adlar; `pivot_column` ve `value_column` ayrı adlardır ve `index_columns` içinde değildir. Hepsi tabloda bulunur. Bu üç gruba girmeyen sütunlar yok sayılır.
- Yeni sütunlar: `pivot_column` değerlerinin ilk görülme sırasıyla; her değer bir sütun adı olur. Boş değer ya da `index_columns` adlarından biriyle aynı değer geçersizdir. Yeni sütun sayısı 1–256 (satırsız tabloda 0).
- Satırlar: `index_columns` değer birleşiminin ilk görülme sırasıyla; her birleşim bir satır.
- Aynı (birleşim, pivot değeri) çifti iki kez geçerse geçersizdir (toplama yok).
- Olmayan çiftin hücresi `fill` metnidir (boş metin olabilir).
- Çıktı: `{"ok":true,"result":{"table":{"columns": index_columns + yeni sütunlar, "rows": [...]}}}`. Satırsız tabloda sütunlar yalnız `index_columns`, satır yok.

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başlık adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON metni. Adlar harf duyarlı, kırpmasız birebir karşılaştırılır.
- Kurala uymayan tek bir alan, satır ya da hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"table":{"columns":["bolge","ay","tutar"],"rows":[["K","Oca","10"],["K","Şub","12"],["G","Oca","7"]]},"index_columns":["bolge"],"pivot_column":"ay","value_column":"tutar","fill":"0"}`
→ `{"table":{"columns":["bolge","Oca","Şub"],"rows":[["K","10","12"],["G","7","0"]]}}`.

Geçersiz: aynı (K, Oca) iki kez; pivot değeri `bolge`; boş pivot değeri; `value_column` `index_columns` içinde → INVALID_INPUT, çıkış 2.
