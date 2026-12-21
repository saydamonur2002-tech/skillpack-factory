---
name: skillpack-dil-tumce-turu
description: "Bir tümcenin soru, emir, bildirme ya da ünlem olduğunu söyler ve tutan kuralı (isaret) verir: soru işareti, soru eki (mi, mısın ...) ya da soru sözcüğü; emir (hafızadaki fiilin yalın gövdesi ya da gövde+(y)In); ünlem işareti; öteki bildirme. Paket çağırmaz; tümcenin türünü bilmek gerektiğinde seçilir."
---

# skillpack-dil-tumce-turu

## Görev

Tümcenin türünü (soru, emir, bildirme, ünlem) söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `tumce`: tek tümce. Sözcükler boşlukla ayrılır, baş/son noktalaması atılır; tr Türkçe küçük harf kuralıyla, en küçük harfe çevrilir.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `tur` (`soru`, `emir`, `bildirme`, `unlem`) ve `isaret` (tutan kural). `bilmiyorum` ise `neden`: `sozcuk-yok`.

## Kural ve sıra

1. Tümce (kapanış tırnağı/ayracı atılınca) `?` ile bitiyor -> soru, `soru-isareti`.
2. Emir -> emir. tr: son sözcük (ya da son iki sözcük: nefret et) hafızadaki bir fiilin yalın gövdesi (`emir-govde`), ya da gövde+(y)In (`emir-yIn`: açın, gidin, okuyun, yiyin) ya da gövde+(y)InIz (`emir-yInIz`); gövde+ek ortak Türkçe ek tablosuyla kurulur. en: ilk sözcük (öncesinde "please" olabilir) hafızadaki bir fiilin yalın biçimi (`emir-ilk-sozcuk`).
3. `!` ile bitiyor -> unlem, `unlem-isareti`.
4. tr: soru eki ayrı sözcük olarak mi/mı/mu/mü ya da çekimli biçimi (miyim, misin, miyiz, misiniz, miydi, miymiş, mıysa ...) -> soru, `soru-eki`; soru sözcüğü (ne, neden, niçin, niye, nasıl, nerede, nereye, nereden, nereyi, neresi, kim, kimi, kime, kimden, kimin, kimle, hangi, hangisi, kaç, kaçta, kaçıncı) -> soru, `soru-sozcugu`. en: ilk sözcük what, who, whom, whose, where, when, why, how, which -> soru, `soru-sozcugu`.
5. Öteki -> bildirme, `varsayilan`.

Karar: emir kuralı tutarsa `!` olsa bile emir ("Pencereyi açın!" emir). `!` soru sözcüğünden önce gelir ("Ne güzel bir gün!" ünlem).

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (tr ve en fiiller, tur_fiil etiketi). Hafızaya ekleme yapılmaz.

## Sınırlar

- Emir yalnız hafızadaki fiillerle; hafızada olmayan fiilin emri bildirme sayılır. Gövdesi bir adla aynı olan sözcük (yaz: mevsim) emir sayılır. Olumsuz emir (gelme, gelmeyin) ve 3. kişi emri (gelsin) yok.
- tr "ne ... ne ..." bağlacı soru sayılır. en'de soru işaretsiz yardımcı fiilli soru (Are you ready) bildirme sayılır; ilk sözcüğü yalın fiil olan bildirme (Love is blind) emir sayılır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
