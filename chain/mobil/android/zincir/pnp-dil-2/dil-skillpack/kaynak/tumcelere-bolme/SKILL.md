---
name: skillpack-dil-tumcelere-bolme
description: "Bir metni tümcelerine ayırır: . ! ? … sonrası boşluk ve büyük harf, rakam ya da tırnak geliyorsa ya da metin bitiyorsa böler; hafızadaki kısaltmalarda (Dr., vb., e.g.), tek harf+noktada (A.) ve ondalık sayıda bölmez. Paket çağırmaz; metni tümcelere ayırmak gerektiğinde seçilir."
---

# skillpack-dil-tumcelere-bolme

## Görev

Metni tümcelerine ayırır. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en` (kısaltma listesini seçer).
- `metin`: en çok 20.000 karakter.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `tumceler` (sırayla, baş/son boşluğu atılmış). `bilmiyorum` ise `neden`: `bos-metin` (boşluktan başka bir şey yok).

## Kural

Bitiş işaretleri `.` `!` `?` `…`; art arda gelenler (`?!`, `...`) tek bitiştir ve hemen arkasındaki kapanış tırnağı/ayracı (`" ' ” ’ » ) ]`) tümceye katılır. Ardından boşluk ve büyük harf, rakam ya da açılış tırnağı (`" ' “ ‘ « „ (`) geliyorsa, ya da metin bitiyorsa bölünür.

Bölünmez:
- Bitiş tek `.` ve önündeki sözcük hafızadaki kısaltmalardan biriyse (o dilin küçük harf kuralıyla; tr: dr., prof., vb., vs., örn., bkz., sn., yy., no.; en: dr., mr., mrs., ms., prof., e.g., i.e., etc., vs., no.).
- Önündeki sözcük yalnız tek harf+nokta dizisiyse (A., A.B.D.).
- Ondalık sayıda (3.5): noktadan sonra boşluk olmadığından bölünmez.
- Bitişten sonra küçük harf geliyorsa.

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (`kisaltmalar`). Hafızaya ekleme yapılmaz.

## Sınırlar

- Kısaltma tümce sonundaysa (… vb. Sonra …) bölünmez; listede olmayan kısaltmada (Av. Ali) bölünür.
- Sıra sayısı + büyük harf (3. Selim) bölünür. Tırnak içindeki tümceler ayrıca bölünmez; bitiş işaretsiz satır sonu bölmez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
