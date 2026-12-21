---
name: skillpack-dil-noktalama-denetimi
description: "Türkçe ya da İngilizce bir metindeki eksik ya da yanlış noktalama işaretlerini (bitirme eksik, soru noktayla bitmiş, işaret çevresinde boşluk, küçük harfle başlayan tümce, yinelenen işaret) karakter konumuyla ve öneriyle gösterir. Paket çağırmaz."
---

# skillpack-dil-noktalama-denetimi

## Görev

Metindeki noktalama hatalarını gösterir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `metin`: en çok 5.000 karakter.
- `durum`: `kesin` ise `hatalar` (hata yoksa boş liste): her biri `konum` (0'dan başlayan karakter sırası), `kural`, `oneri`. `bilmiyorum` ise `neden`: `harf-yok`.

## Kural

Metin . ! ? … işaretleriyle tümcelere bölünür (işaretten sonra boşluk ya da metin sonu gelirse; hafızadaki kısaltmaların noktası bitirmez).

- `bitirme-isareti-yok`: son tümce bitirme işaretiyle bitmiyor (soruysa öneri '?').
- `soru-noktayla-bitmis`: soru tümcesi tek nokta ile bitmiş. tr: mi/mı/mu/mü eki ya da soru sözcüğü (kim, ne, nere-, nasıl, niçin, niye, neden, kaç, hangi ve çekimleri); en: soru sözcüğüyle (who, what, where ...) ya da yardımcı fiille (is, do, can ...) başlayan tümce.
- `isaretten-once-bosluk`: , . ; : ! ? işaretinden önce boşluk (konum boşluğun başı).
- `isaretten-sonra-bosluk-yok`: virgül ya da noktadan sonra boşluksuz harf (sayı içi 3.5, 1,5 ve kısaltma içi e.g. hariç).
- `kucuk-harfle-baslama`: tümcenin ilk harfi küçük (üç noktadan sonraki devam hariç).
- `ardisik-ayni-isaret`: aynı işaret art arda (tam üç nokta ... ve … hariç); konum ikinci işaret.

## Sınırlar

- Kısaltma listesi hafızadakilerle sınırlı; listede olmayan kısaltmanın noktası tümce sonu sayılır, kısaltmayla biten tümce bitmiş sayılmaz.
- tr "ne" ünlem tümcesinde de geçer (Ne güzel.) ve soru sayılır; en buyruk tümcesi yardımcı fiille başlarsa (Do it now.) soru sayılır.
- Adres, e-posta (example.com) içindeki nokta boşluk hatası sayılır. Satır sonu tümce bitirmez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer), `INTERNAL_ERROR`.
