# regex-test 0.1.0 sözleşmesi

Görev: düzenli ifadeyi metne uygular ve bütün eşleşmeleri gruplarıyla verir. Kaynak: Python 3.12 `re` modülü sözdizimi ve davranışı; özgün uygulama.

Girdi: `{"pattern": metin, "text": metin, "flags": {"ignorecase": mantıksal, "multiline": mantıksal, "dotall": mantıksal}}`; hepsi zorunlu. `pattern` 1–1000 karakter.

- Desen Python 3.12 `re.compile(pattern, bayraklar)` ile derlenir (Unicode kipi; `re.IGNORECASE`, `re.MULTILINE`, `re.DOTALL` yalnız istenirse). Derlenemeyen desen geçersizdir.
- Eşleşmeler `finditer` sırasıyla (soldan sağa, örtüşmesiz, boş eşleşmeler dahil). En çok 1000 eşleşme yazılır; daha çoksa `truncated` doğrudur.
- Her eşleşme: `match` eşleşen metin; `start`, `end` kod noktası konumları; `groups` numaralı grupların listesi (katılmayan grup `null`).
- Çıktı: `{"ok":true,"result":{"matches":[{"match": metin,"start": n,"end": n,"groups":[metin ya da null, ...]}, ...],"truncated": mantıksal}}`.
- Süre: aşırı geri izleme yapan desenler künyedeki süre sınırına takılabilir.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"pattern":"(\\d+)-(x)?","text":"12- 7-x","flags":{"ignorecase":false,"multiline":false,"dotall":false}}` →
`{"matches":[{"match":"12-","start":0,"end":3,"groups":["12",null]},{"match":"7-x","start":4,"end":7,"groups":["7","x"]}],"truncated":false}`.

Geçersiz: `pattern` `"("`; boş desen; `flags` alanı eksik → INVALID_INPUT, çıkış 2.
