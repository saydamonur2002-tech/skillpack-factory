---
name: skillpack-dil-olumsuzluk
description: "Bir tümcenin olumlu mu olumsuz mu olduğunu söyler: tr değil, yok ve yüklemde -mA/-mAz eki; en not, n't, never, no, nobody, nothing. Olumsuzluk sayısı ve işaretleri çıktıda; çift olumsuzluk olumludur. Paket çağırmaz; tümcenin olumluluğunu bilmek gerektiğinde seçilir."
---

# skillpack-dil-olumsuzluk

## Görev

Tümcenin olumlu mu olumsuz mu olduğunu söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `tumce`: tek tümce. Sözcükler boşlukla ayrılır, baş/son noktalaması atılır; tr Türkçe küçük harf kuralıyla, en küçük harfe çevrilir.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `kutup` (`olumlu`, `olumsuz`), `olumsuzluk_sayisi`, `isaretler` ([{`sozcuk`, `isaret`}], tümcedeki sırayla). `bilmiyorum` ise `neden`: `sozcuk-yok`.

## Kural (tr)

- "değil" ile başlayan her sözcük (değil, değilim, değildi ...): işaret `değil`.
- "yok" ve biçimleri (yoktu, yoktur, yokmuş, yokum ...): işaret `yok` ("yoksa" sayılmaz).
- Yüklemin fiili (son sözcük; son sözcük "değil..." ise ondan önceki sözcük) -mA'lı bir çekimle ortak Türkçe ek tablosundan yeniden kurulabiliyorsa: işaret `-mA` (gel-me-di, gel-mi-yor, gel-me-z, gel-me-m, gel-me-yeceğ-im, gel-me-miş, gel-me-meli, gel-me-mek). Çıplak -mA (olumsuz emir: gelme) yalnız gövde hafızadaki bir fiilse sayılır; böylece -ma/-me ile biten adlar (dondurma) ayrılır. Sözcük hafızada varsa (yemek, ekmek) olumsuz fiil sayılmaz. Birden çok çözüm varsa gövdesi hafızadaki fiil olanlar, yoksa en kısa gövdeliler alınır; hepsi -mA içeriyorsa sayılır.
- "hiç" tek başına olumsuz sayılmaz.

## Kural (en)

not, never, no, nobody, nothing ve n't ile biten sözcük (don't, isn't, can't, won't); "cannot" `not` sayılır.

## Kutup

Tek sayı -> olumsuz; çift sayı (0 dahil) -> olumlu (çift olumsuzluk: "gelmez değil", "don't know nothing").

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (tr sözcükleri ve fiil gövdeleri). Hafızaya ekleme yapılmaz.

## Sınırlar

- -mA yalnız yüklemde aranır; yan tümcedeki olumsuz fiil (gelmediği için) sayılmaz. "Ali değil, Ayşe gelmedi" çift sayılıp olumlu çıkar.
- -mAz ile biten ad (Yılmaz) yüklemde olumsuz sayılabilir. Ek-eylemli olumsuz (gelmemiştir) -DIr yüzünden çözülemeyebilir.
- en "No, I am here" (ünlem no) sayılır; olumsuz önek (unhappy) ve "hardly", "neither" sayılmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
