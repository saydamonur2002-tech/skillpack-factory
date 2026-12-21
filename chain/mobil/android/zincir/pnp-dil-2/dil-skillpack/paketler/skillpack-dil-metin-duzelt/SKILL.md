---
name: skillpack-dil-metin-duzelt
description: "Metindeki sözlükte olmayan bir sözcüğü, hafızanın sözlüğünde uzaklığı 1 olan tek bir sözcük varsa onunla değiştirir; boşluk ve noktalamayı korur. Paket çağırmaz; bir metnin yazımı düzeltilecekse seçilir."
---

# skillpack-dil-metin-duzelt

Onay bekliyor (usta onayı yok).

## Görev

Usta (20 Ara 2026 14:43): "metin olusturucu diye bir skilpqck yapalım./metin düzeltici falan."

Tek işi: metnin yazımını sözlüğe göre düzeltmek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `dil`: `tr` ya da `en`. `metin`: en çok 4.000 karakter.
- `metin` (düzeltilmiş), `duzeltmeler` (`sozcuk`, `yerine`), `durum`; boş metinde `bilmiyorum` (`metin-bos`).

## Kodun yaptığı (ustanın kuralı değil)

- Sözlük, küçültme ve Levenshtein uzaklığı skillpack-dil-yazim-denetimi 0.2.0'dan değiştirilmeden kopyalandı.
- Metin boşluklarla ayrılır; sözcüğün başındaki ve sonundaki noktalama ayrılır ve korunur.
- Sözlükte olmayan sözcüğün uzaklığı 1 olan tek sözlük sözcüğü varsa değiştirilir; yoksa ya da birden çoksa olduğu gibi kalır.

## Sınırlar

Sözlük küçüktür (hafızanın tr ve en tek sözcükleri). Çekim ekli biçimleri tanımaz; sözlükte olmayan doğru bir sözcüğün tek yakın adayı varsa onu da değiştirir. Anlamı ya da bağlamı gözetmez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
