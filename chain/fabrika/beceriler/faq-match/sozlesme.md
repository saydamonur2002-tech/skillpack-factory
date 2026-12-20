# faq-match 0.1.0 sözleşmesi

Görev: soruyu sık sorulan sorular listesindeki en benzer soruyla eşleştirir ve yanıtını verir. Kaynak: Jaccard benzerliği (P. Jaccard 1901) sözcük kümeleri üzerinde; özgün uygulama. Yanıt üretmez, yalnız listedeki yanıtı seçer.

Girdi: `{"question": metin, "faq": [{"question": metin, "answer": metin}, ...], "min_score": ondalık metin}`; hepsi zorunlu.

- `faq` 1–500 öğe; sorular 1–1000, yanıtlar 1–5000 karakter. `min_score` `0`, `1` ya da `0\.[0-9]{1,6}` biçiminde (0–1 arası).
- Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil). Her soru yinelenmesiz sözcük kümesine çevrilir.
- Benzerlik = |A ∩ B| ÷ |A ∪ B| (kesin kesir); iki küme de boşsa 0.
- En yüksek benzerlikli öğe seçilir (eşitlikte listede önce gelen); benzerliği `min_score`’dan küçükse ya da 0 ise eşleşme yoktur.
- `score`: seçilen benzerliğin 6 ondalık basamağa yuvarlanmış yazımı (yarım yukarı: ⌊x·10⁶ + ½⌋ / 10⁶; örn. `0.666667`); eşleşme yoksa en yüksek benzerliğin aynı yazımı.
- Çıktı: `{"ok":true,"result":{"matched": mantıksal,"index": n ya da null,"question": metin ya da null,"answer": metin ya da null,"score": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"question":"Şifremi nasıl değiştiririm?","faq":[{"question":"Şifre nasıl değiştirilir?","answer":"Ayarlar > Güvenlik."},{"question":"Şifremi nasıl değiştiririm","answer":"Profil > Şifre."}],"min_score":"0.5"}` → ilk öğe {şifre, nasıl, değiştirilir} ile 1/5 = 0,2; ikinci öğe kümeler aynı: 1 →
`{"matched":true,"index":1,"question":"Şifremi nasıl değiştiririm","answer":"Profil > Şifre.","score":"1.000000"}`.

Geçersiz: `faq` boş; `min_score` `"1.5"` ya da `"0,5"` → INVALID_INPUT, çıkış 2.
