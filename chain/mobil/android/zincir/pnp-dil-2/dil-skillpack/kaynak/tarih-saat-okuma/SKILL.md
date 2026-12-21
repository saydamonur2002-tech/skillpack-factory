---
name: skillpack-dil-tarih-saat-okuma
description: "Türkçe ya da İngilizce metindeki tarihi (19 Aralık 2026, 19.12.2026, 12/19/2026, December 19, 2026, 2026-12-19...) YYYY-MM-DD, saati (14:30, 14.30, 2:30 pm) HH:MM biçiminde verir; geçersiz tarihte bilmiyorum der. Paket çağırmaz; metindeki tarih ve saati tek biçimde okumak gerektiğinde seçilir."
---

# skillpack-dil-tarih-saat-okuma

## Görev

Metindeki tarihi ve saati bulur ve tek bir biçimde verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `metin`: en çok 4096 karakter. O dilin küçük harf kuralıyla küçültülür (ay adları büyük-küçük harf duyarsız).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `tarih_sayisi`, `saat_sayisi`, ve bulunduysa `tarih` ("YYYY-MM-DD", metindeki ilk tarih) ve `saat` ("HH:MM", metindeki ilk saat). `bilmiyorum` ise `neden` (`gecersiz-tarih`, `gecersiz-saat`, `kalip-yok`).

## Kural

- Tarih kalıpları. tr: "19 Aralık 2026", "19.12.2026", "19/12/2026" (gün.ay.yıl), "2026-12-19". en: "December 19, 2026" (virgül isteğe bağlı), "19 December 2026", "12/19/2026" (ay/gün/yıl), "2026-12-19". Gün ve ay bir ya da iki rakam, yıl dört rakam.
- Saat kalıpları. "14:30" (iki dil). en: "2:30 pm", "2:30 PM", "2:30pm" (saat 1-12; 12 am = 00:xx, 12 pm = 12:xx). tr: "14.30" yalnız saat bağlamında.
- "14.30" için saat bağlamı kuralı (yalnız tr): hemen önünde, boşlukla ayrılmış "saat" sözcüğü varsa ya da tanınan bir tarihin hemen ardındaysa (arada yalnız boşluk ya da tek virgül). Başka yerde "14.30" ondalık sayı sayılır, saat değildir.
- Kalıbın önünde ya da ardında rakam (ya da kalıbın ayracı ve rakam) varsa kalıp sayılmaz (ör. "14:30:15" saniyeli biçim tanınmaz).
- Önce tarihler bulunur; saatler tarihlerin dışında kalan metinde aranır.
- Geçerlilik: Gregoryen takvim (artık yıl: 4'e bölünür, 100'e bölünmez ya da 400'e bölünür); saat 0-23, dakika 0-59. Bulunan tarihlerden biri geçersizse `gecersiz-tarih`, saat kalıplarından biri geçersizse `gecersiz-saat`.
- Birden çok tarih ya da saat varsa metindeki ilki verilir, sayıları bildirilir. Hiçbiri yoksa `kalip-yok`.

## Sınırlar

Göreli tarihler (yarın, next Friday), kısaltılmış ay adları (Dec, Ara.), iki rakamlı yıl, yılsız tarih (19 Aralık), saniyeli saat, saat dilimi, "öğleden sonra" gibi sözle anlatılan saat ve yazıyla yazılmış tarih (on dokuz Aralık) tanınmaz. Tarih ve saat eşleştirilmez: ilk tarih ve ilk saat ayrı ayrı verilir.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
