---
name: skillpack-dil-yazim-denetimi
description: "Türkçe ya da İngilizce bir sözcük hafızadaki sözlükte yoksa Levenshtein uzaklığı en küçük (en çok 2) sözlük sözcüklerini önerir. Paket çağırmaz; yanlış yazılmış olabilecek bir sözcüğe öneri gerektiğinde seçilir."
---

# skillpack-dil-yazim-denetimi

## Görev

Bir sözcüğün sözlükte olup olmadığını söyler; yoksa sözlükteki en yakın sözcükleri önerir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `sozcuk`: boşluksuz tek sözcük. O dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `sozlukte` (true/false); false ise `oneriler` (1 ya da 2 sözcük) ve `uzaklik` (1 ya da 2). `bilmiyorum` ise `neden` (`yakin-sozcuk-yok`) ve `sozlukte` false.

## Kural

- Sözlük: hafızadaki (assets/diller/<dil>.json (dil başına ayrı küme), `sozcukler`) o dilin tek sözcüklü girdileri.
- Uzaklık: Levenshtein (bir harf ekleme, silme ya da değiştirme 1 sayılır; yer değiştirme 2 sayılır).
- En küçük uzaklıktaki sözcükler o dilin abece sırasıyla dizilir, ilk 2'si verilir. Abece: tr a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z; en a-z. Abecede olmayan harf, eşitliği çözmek için abecenin sonuna (kod noktası sırasıyla) konur.
- En küçük uzaklık 2'yi aşarsa `bilmiyorum`.

## Sınırlar

Sözlük küçüktür (hafızada tr ve en için 60'ar tek sözcük); sözlükte olmayan doğru bir sözcük de "sözlükte değil" sayılır. Çekim ekli biçimleri (evler, kitabı) tanımaz. Anlamı ya da bağlamı gözetmez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, boşluklu sözcük, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
