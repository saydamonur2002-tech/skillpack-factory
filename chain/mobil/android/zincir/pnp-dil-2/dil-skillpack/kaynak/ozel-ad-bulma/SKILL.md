---
name: skillpack-dil-ozel-ad-bulma
description: "Türkçe ya da İngilizce metindeki kişi, yer ve kurum adlarını Leibniz dil hafızasına bakarak seçer (ozel_kisi, ozel_yer, ozel_kurum özellikleri); hafızada olmayan büyük harfli sözcükleri ayrıca türsüz listeler. Paket çağırmaz; metinden özel adlar gerektiğinde seçilir."
---

# skillpack-dil-ozel-ad-bulma

## Görev

Metindeki özel adları bulur ve türlerini söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `metin`: 1-10.000 karakter.
- `kesin`: `adlar` [{metin, etiket, tur (kisi|yer|kurum), konum, leibniz}], `bilinmeyen_buyuk_harfli` [{metin, konum}]. Hiç ad yoksa boş listeler.
- `bilmiyorum`: `neden` = `sozcuk-yok` (metinde hiç harf dizisi yok).

## Kural

1. Sözcükler: harf dizileri; sözcük içindeki kesme işareti (' ya da ’) sözcükte kalır.
2. tr: kesmeden sonraki ek atılır (İstanbul'a -> İstanbul). en: sondaki 's / ’s atılır.
3. Sözcük o dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i). Hafızada ise ve etiketi `ozel_kisi` / `ozel_yer` / `ozel_kurum` taşıyorsa ad sayılır (tur kisi / yer / kurum).
4. Hafızada olmayan, büyük harfle başlayan ve tümce başında olmayan sözcük `bilinmeyen_buyuk_harfli` listesine girer.
5. Tümce başı: metnin ilk sözcüğü ya da önündeki metin (boşluk ve açılış tırnak/ayraçları atılarak) . ! ? ile biten sözcük. Nokta hafızadaki bir kısaltmanın (`kisaltmalar`, ör. Dr.) noktasıysa tümce başı sayılmaz; kısaltmanın kendisi sözcük sayılmaz.
6. `konum`: sözcüğün metindeki başlangıç karakter sırası (0'dan). Sıra metin sırasıdır.

## Sınırlar

Yalnız hafızadaki 12 özel adı türüyle tanır; çok sözcüklü adları (New York) birleştirmez. Tümce başındaki bilinmeyen adları listelemez. Leibniz sayısı aynı türdeki adları ayırt etmez (ahmet/ayse/john/mary 38; ankara/londra/paris 1695698; nato/unesco 58): ayrım etiketle yapılır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
