# lexicon-label 0.1.0 sözleşmesi

Görev: metni etiket sözlüğüne göre en çok terim geçen etiketle sınıflandırır. Kaynak: sözlük tabanlı sınıflandırma (terim sayımı); özgün uygulama.

Girdi: `{"text": metin, "lexicon": {etiket: [terim, ...]}, "default": metin}`; hepsi zorunlu.

- `lexicon` 1–50 etiket; etiket ve `default` 1–100 karakter; her etiket 1–200 terim; terim 1–100 karakter ve en az bir sözcük içerir.
- Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil: `İ` → `i̇`, `I` → `i`). Metin ve her terim aynı kuralla sözcüklenir.
- Bir terimin geçişi: terimin sözcük dizisinin metnin sözcük dizisinde art arda geçtiği her konum (aynı terimin geçişleri örtüşebilir; `a a` terimi `a a a` içinde 2 kez). Etiket puanı = etiketin terimlerinin bütün geçişlerinin toplamı (aynı terim etikette iki kez yazılmışsa iki kez sayılır).
- Sonuç etiketi: puanı en büyük etiket; eşitlikte Unicode kod noktası sırasında önce gelen; en büyük puan 0 ise `default`.
- Çıktı: `{"ok":true,"result":{"label": metin,"scores":[{"label": etiket,"score": n}, ...]}}`; `scores` etiket kod noktası sırasıyla.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Fatura ödemesi gecikti, FATURA tekrar","lexicon":{"muhasebe":["fatura","ödeme"],"destek":["gecikti","hata"]},"default":"diğer"}` → sözcükler fatura, ödemesi, gecikti, fatura, tekrar; muhasebe 2 (ödeme ≠ ödemesi), destek 1 →
`{"label":"muhasebe","scores":[{"label":"destek","score":1},{"label":"muhasebe","score":2}]}`.

Geçersiz: `lexicon` boş; terim `"..."` (sözcüksüz); `default` boş → INVALID_INPUT, çıkış 2.
