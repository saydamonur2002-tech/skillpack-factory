# keyword-in-context 0.1.0 sözleşmesi

Görev: anahtar sözcüğün metindeki her geçişini sağındaki ve solundaki bağlamla verir (KWIC dizini). Kaynak: H. P. Luhn (1960) KWIC; özgün uygulama.

Girdi: `{"text": metin, "keyword": metin, "window": 0–200 tam sayı, "ignore_case": mantıksal}`; hepsi zorunlu. `keyword` 1–100 kod noktası.

- Eşleşme: metin soldan sağa taranır; her konumda anahtar sözcük kadar kod noktası anahtarla karşılaştırılır; eşleşirse kaydedilir ve tarama eşleşmenin sonundan sürer (örtüşmesiz).
- `ignore_case` doğruysa her kod noktası c, `c.lower()` tek kod noktasıysa ona, değilse kendisine eşlenerek karşılaştırılır (Python 3.12, yerel ayarsız: `I` ile `i` eşleşir, `İ` yalnız `İ` ile).
- `left`: eşleşmeden önceki en çok `window` kod noktası; `right`: sonraki en çok `window` kod noktası; `match`: metindeki özgün hâli; `start`: eşleşmenin 0’dan kod noktası konumu.
- Çıktı: `{"ok":true,"result":{"hits": [{"left": metin,"match": metin,"right": metin,"start": n}, ...]}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Ana kara ve anakara.","keyword":"ana","window":3,"ignore_case":true}` → `Ana` 0’da (left `""`, right `" ka"`), `ana` 12’de (left `"ve "`, right `"kar"`) →
`{"hits":[{"left":"","match":"Ana","right":" ka","start":0},{"left":"ve ","match":"ana","right":"kar","start":12}]}`.

Geçersiz: `keyword` boş; `window` 201; `ignore_case` `"evet"` → INVALID_INPUT, çıkış 2.
