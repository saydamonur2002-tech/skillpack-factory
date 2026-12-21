---
name: skillpack-dil-tumce-donusturme
description: "Türkçe ya da İngilizce bir tümceyi olumsuza, olumluya ya da etkenden edilgene çevirir (ek ve yardımcı fiil kuralı; sözcük bilgisi dil hafızasından). Paket çağırmaz; tümcenin olumsuz, olumlu ya da edilgen biçimi gerektiğinde seçilir."
---

# skillpack-dil-tumce-donusturme

## Görev

Bir tümceyi istenen biçime çevirir: `olumsuz`, `olumlu` ya da `edilgen`. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `tumce`: tek tümce (en çok 500 karakter). `donusum`: `olumsuz`, `olumlu`, `edilgen`.
- `durum`: `kesin` ise `tumce` (yeni tümce). `bilmiyorum` ise `neden`: `bilinmeyen-sozcuk` (sözcükler `bilinmeyen` alanında), `kalip-disi`, `zaten-olumsuz`, `zaten-olumlu`, `belirsiz`.

## Kural

- tr olumsuz: yüklem fiilin zaman ekinden önce -mA (geldi -> gelmedi, geliyor -> gelmiyor, gelecek -> gelmeyecek, gelir -> gelmez); ad/sıfat yüklemde "değil" (küçüktür -> küçük değildir). Olumlu tersi; zaman ve kişi korunur.
- tr edilgen: "Özne Nesne-I Fiil-dI." -> "Nesne Fiil-(I)l/(I)n-dI." Özne atılır, belirtme eki atılır, yumuşama geri alınır (kitabı -> kitap); ünlüyle biten gövdeye -n, l ile bitene -In, ötekine -Il.
- en olumsuz: is/are/was/were/am/will + not; öteki fiillerde does not / did not / do not + yalın. Olumlu tersi (kısaltmalar isn't, doesn't, didn't ... açılır).
- en edilgen: "S V(geçmiş) (the) O." -> "The O was V(ortaç) by S."; çoğul nesnede were; özne zamiri nesne biçimine geçer (he -> him).
- Tümcenin geri kalanı (boşluk, noktalama) korunur. Hafızada olmayan sözcük varsa `bilmiyorum`.

## Sınırlar

- tr çekim yalnız dört zaman (geçmiş, şimdiki, gelecek, geniş) ve altı kişi; -mIş, gereklilik, istek kipleri, soru eki yok.
- tr edilgen yalnız üç sözcüklü "Özne Nesne-I Fiil-dI" kalıbı; fiilin geçişli olduğu denetlenmez (hafızada geçişlilik bilgisi yok).
- en edilgen yalnız geçmiş zaman ve ad öbeği nesne (zamir nesne kalıp dışı). "read" gibi yalın ve geçmiş biçimi aynı fiil 3. tekil olmayan öznede `belirsiz`.
- Düzensiz ortaç hafızada yoksa -ed kuralı uygulanır (yanlış olabilir).

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer), `INTERNAL_ERROR`.
