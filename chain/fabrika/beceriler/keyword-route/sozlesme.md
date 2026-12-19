# keyword-route 0.1.0 sözleşmesi

Görev: metni anahtar sözcük kurallarına göre sıradaki ilk uyan yola yönlendirir. Kaynak: sıralı kural tabanlı yönlendirme; özgün uygulama.

Girdi: `{"text": metin, "routes": [{"route": metin, "keywords": [metin, ...]}, ...], "default": metin}`; hepsi zorunlu.

- `routes` 1–100 öğe; `route` ve `default` 1–100 karakter; her yolun 1–200 anahtarı; anahtar 1–100 karakter ve en az bir sözcük içerir.
- Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil: `İ` → `i̇`, `I` → `i`). Metin ve her anahtar aynı kuralla sözcüklenir; anahtarın sözcük dizisi metnin sözcük dizisinde art arda geçiyorsa anahtar uyar.
- Yollar listedeki sırayla denenir; anahtarlarından biri uyan ilk yol seçilir; `matched_keyword` o yolun listesinde uyan ilk anahtardır (özgün yazımıyla). Hiçbiri uymazsa yol `default`, `matched_keyword` null.
- Çıktı: `{"ok":true,"result":{"route": metin,"matched_keyword": metin ya da null}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Şifremi unuttum, giriş yapamıyorum","routes":[{"route":"fatura","keywords":["fatura","ödeme"]},{"route":"hesap","keywords":["giriş yapamıyorum","Şifre"]}],"default":"genel"}` → fatura yolu uymaz; hesap: `giriş yapamıyorum` art arda geçer (`Şifre` ≠ `şifremi`) →
`{"route":"hesap","matched_keyword":"giriş yapamıyorum"}`.

Geçersiz: `routes` boş; anahtar `"!!"`; yolda `keywords` yok → INVALID_INPUT, çıkış 2.
