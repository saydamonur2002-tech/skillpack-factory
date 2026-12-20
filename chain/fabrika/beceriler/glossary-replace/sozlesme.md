# glossary-replace 0.1.0 sözleşmesi

Görev: metindeki terimleri sözlükteki karşılıklarıyla değiştirir (terim sözlüğüyle çeviri ya da düzeltme). Kaynak: en sol en uzun eşleşmeyle sözlük değiştirme; özgün uygulama.

Girdi: `{"text": metin, "glossary": [{"source": metin, "target": metin}, ...], "ignore_case": mantıksal, "whole_word": mantıksal}`; hepsi zorunlu.

- `glossary` 1–500 öğe; `source` 1–100 kod noktası; `target` 0–200 kod noktası; aynı `source` (karşılaştırma kuralına göre) iki kez geçemez.
- Karşılaştırma kod noktası kod noktasıdır; `ignore_case` doğruysa her kod noktası c, `c.lower()` tek kod noktasıysa ona, değilse kendisine eşlenerek karşılaştırılır (keyword-in-context ile aynı kural).
- `whole_word` doğruysa eşleşmenin hemen öncesi ve hemen sonrası (varsa) Unicode genel kategorisi L ya da N olan karakter ya da `_` olamaz.
- Tarama soldan sağa: her konumda bu konumda başlayan ve kurallara uyan girdiler arasından `source`’u en uzun olan, eşitlikte listede önce gelen seçilir; `target` yazılır ve tarama eşleşmenin sonundan sürer. Uyan yoksa karakter olduğu gibi yazılır ve bir sonraki konuma geçilir. Yazılan `target` yeniden taranmaz.
- Çıktı: `{"ok":true,"result":{"text": metin,"replacements": n}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Fatura ve faturalar, e-fatura.","glossary":[{"source":"fatura","target":"invoice"},{"source":"faturalar","target":"invoices"}],"ignore_case":true,"whole_word":true}` →
`Fatura` → invoice; `faturalar` en uzun → invoices; `e-fatura` içindeki `fatura` öncesi `-` (L/N değil) olduğu için değişir →
`{"text":"invoice ve invoices, e-invoice.","replacements":3}`.

Geçersiz: `source` boş; yinelenen `source`; `whole_word` eksik → INVALID_INPUT, çıkış 2.
