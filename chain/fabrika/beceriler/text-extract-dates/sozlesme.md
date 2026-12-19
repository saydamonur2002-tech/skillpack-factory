# text-extract-dates 0.1.0 sözleşmesi

Görev: metindeki tarihleri dört yazımda bulur, geçerli Gregoryen tarihleri ISO 8601 biçimine çevirip ortak tablo olarak verir. Kaynak: ISO 8601 takvim tarihi (YYYY-MM-DD), Türkçe gün.ay.yıl yazımı; özgün uygulama.

Girdi: `{"text": metin}`; tek alan, zorunlu, boş olabilir.

- Yazımlar (yıl her zaman 4 ASCII rakam, 1000–9999):
  1. ISO: `YYYY-MM-DD` (ay ve gün tam 2 rakam).
  2. Noktalı: `G.A.YYYY` (gün ve ay 1 ya da 2 rakam).
  3. Eğik çizgili: `G/A/YYYY` (gün önce; ABD sırası tanınmaz).
  4. Adlı: `G Ay YYYY`; gün 1 ya da 2 rakam, araya tam bir U+0020; ay adları `Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık` ya da tamamen küçük harfli biçimleri (`ocak … aralık`, `şubat`, `mayıs`, `ağustos`, `eylül`, `kasım`, `aralık`).
- Sınır: eşleşmenin hemen öncesi ve hemen sonrası ASCII rakam olamaz; adlı yazımda ay adının ardından gelen yıl için de bu geçer.
- Tarama soldan sağa: her konumda yazımlar 1, 2, 3, 4 sırasıyla denenir; biçime uyan ve takvimde geçerli olan (ay 1–12, gün o ayın gün sayısını aşmaz, 29 Şubat yalnız artık yılda: 4’e bölünen, 100’e bölünüyorsa 400’e de bölünen yıl) ilk eşleşme alınır ve tarama ondan sonra sürer. Takvimde geçersiz eşleşme yazılmaz ve tarama bir sonraki karakterden sürer.
- Çıktı: `{"ok":true,"result":{"table":{"columns":["text","date","start"],"rows":[[bulunan metin, YYYY-MM-DD, start], ...]}}}`.
- `start`: bulgunun metindeki ilk karakterinin 0’dan sayılan Unicode kod noktası konumu, ondalık metin (`"0"`, `"17"`). Satırlar metindeki sırayla yazılır; aynı değer birden çok kez geçerse her biri ayrı satırdır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar. Başka alan yok. Bulgu yoksa tablo satırsızdır (hata değildir).
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Teslim 19.12.2026, fatura 2026-02-30, ödeme 5 Ocak 2027 ve 29/02/2024."}` → `19.12.2026` 7’de; `2026-02-30` geçersiz gün; `5 Ocak 2027` 44’te; `29/02/2024` 59’da (2024 artık yıl) →
`{"table":{"columns":["text","date","start"],"rows":[["19.12.2026","2026-12-19","7"],["5 Ocak 2027","2027-01-05","44"],["29/02/2024","2024-02-29","59"]]}}`.

Geçersiz: `text` metin değil (`[]`); `text` alanı yok → INVALID_INPUT, çıkış 2.
