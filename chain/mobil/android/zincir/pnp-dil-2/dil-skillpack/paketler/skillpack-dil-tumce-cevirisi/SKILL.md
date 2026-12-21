---
name: skillpack-dil-tumce-cevirisi
description: "Üç kalıptan birine uyan kısa bir tümceyi (Ad sıfat / Ad fiil-Iyor / Ad fiil-DI) dil hafızasındaki kavram eşlemesi ve dilbilgisi kuralıyla Türkçeden İngilizceye ya da İngilizceden Türkçeye çevirir. Paket çağırmaz."
---

# skillpack-dil-tumce-cevirisi

## Görev

Kalıp bir tümceyi sözlükle ve dilbilgisi kuralıyla öteki dile çevirir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `kaynak`, `hedef`: `tr` ya da `en`, birbirinden farklı (aynıysa `INVALID_INPUT`). `tumce`: en çok 300 karakter.
- `durum`: `kesin` ise `tumce`, `kalip` (`a`, `b`, `c`) ve `sozcukler` (`{kaynak, kavram, hedef}`). `bilmiyorum` ise `neden`: `bilinmeyen-sozcuk` (sözcükler `bilinmeyen` alanında), `kalip-disi`, `belirsiz`.

## Kural

- (a) tr "Ad sıfat." / "Ad sıfattır." <-> en "The ad is sıfat."
- (b) tr "Ad fiil-Iyor." <-> en "The ad is fiil-ing."
- (c) tr "Ad fiil-DI." <-> en "The ad fiil(geçmiş)."
- Ad yalın, tekil cins ad; fiil 3. tekil, olumlu. Sözcükler hafızadaki aynı kavram üzerinden çevrilir. Hedefte kavramın birden çok sözcüğü varsa o dilin abece sırasıyla ilki (tr: a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z; en: a-z). tr fiil kuralla çekilir; en fiil biçimi en_fiil_bicimleri'nden, yoksa -ed/-ing kuralı. tr hedefte -DIr eksiz kısa biçim.

## Sınırlar

- Yalnız bu üç kalıp; özel adlı, çoğul, belirteçli, nesneli tümce `kalip-disi`.
- Abece kuralı anlamı gözetmez: ev -> "home" (house değil), hızlı -> "çabuk", insan -> "human" seçilir.
- Hafızada biçimi olmayan düzensiz İngilizce fiil -ed kuralıyla yanlış çekilebilir.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer, kaynak = hedef), `INTERNAL_ERROR`.
