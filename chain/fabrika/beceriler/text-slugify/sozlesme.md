# text-slugify 0.1.0 sözleşmesi

Görev: metinden URL’de kullanılabilir ASCII kısa ad (slug) üretir. Özgün uygulama.

Girdi: `{"text": metin, "separator": "-"|"_", "max_length": 0–256 tam sayı}`; hepsi zorunlu. `max_length` 0 sınırsız demektir.

İşlem sırası:
1. Tablo: ı→i, İ→i, ß→ss, ẞ→ss, æ→ae, Æ→ae, œ→oe, Œ→oe, ø→o, Ø→o, đ→d, Đ→d, ł→l, Ł→l, þ→th, Þ→th, ð→d, Ð→d.
2. Unicode 15.0.0 NFKD ayrıştırması (ç → c + U+0327, ² → 2, ﬁ → fi).
3. ASCII olmayan (U+007F üstü) bütün karakterler silinir.
4. A–Z küçük harfe (a–z) döner.
5. a–z ve 0–9 dışındaki her kesintisiz karakter dizisi tek `separator` olur.
6. Baştaki ve sondaki `separator` silinir.
7. `max_length` > 0 ve sonuç daha uzunsa ilk `max_length` karakter alınır, sonra sondaki `separator` silinir.

- Sonuç boş olabilir (`"!!"` → `""`).
- Çıktı: `{"ok":true,"result":{"slug": metin}}`.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz. Unicode işlemleri işçi ortamının Python 3.12 sürümüne (Unicode 15.0.0) göredir.

## Elle hesaplanmış örnek

`{"text":"Çağrı Ödemesi: %50 İndirim!","separator":"-","max_length":0}` → tablo ı, İ → i; NFKD ve ASCII dışı silme `Cagri Odemesi: %50 indirim!`; küçük harf ve ayırıcı `cagri-odemesi-50-indirim-` → `{"slug":"cagri-odemesi-50-indirim"}`.
`max_length` 12 → `cagri-odemes`; 6 → `cagri-` → `cagri`.

Geçersiz: `separator` `"."`; `max_length` 257 ya da -1 → INVALID_INPUT, çıkış 2.
