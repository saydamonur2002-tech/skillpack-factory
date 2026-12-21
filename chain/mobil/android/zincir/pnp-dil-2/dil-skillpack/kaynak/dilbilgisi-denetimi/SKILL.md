---
name: skillpack-dil-dilbilgisi-denetimi
description: "Türkçe ya da İngilizce bir tümcede özneyle yüklem arasındaki kişi uyumu hatalarını (ve İngilizcede a/an hatasını) konumuyla ve doğru biçimiyle gösterir. Paket çağırmaz; tümcenin kişi uyumunu denetlemek gerektiğinde seçilir."
---

# skillpack-dil-dilbilgisi-denetimi

## Görev

Özne ile yüklem arasındaki kişi uyumu hatalarını gösterir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `tumce`: tek tümce (en çok 500 karakter).
- `durum`: `kesin` ise `hatalar` (hata yoksa boş liste): her biri `konum` (0'dan başlayan sözcük sırası), `bulunan`, `beklenen`, `kural` (`kisi-uyumu`, `a-an`). `bilmiyorum` ise `neden`: `bilinmeyen-sozcuk` (sözcükler `bilinmeyen` alanında), `ozne-yuklem-yok`, `belirsiz`.

## Kural

- tr: yüklemden önceki ilk yalın zamir (ben, sen, o, biz, siz, onlar) ile son sözcükteki çekimli fiilin kişi eki uyar (ben geldim, sen geldin, biz geldik ...; onlar geldi ve onlar geldiler ikisi de doğru).
- en: he/she/it/tekil ad + yalın fiil (-s eksik), I/you/we/they/çoğul + -s fiil; be (am/is/are, was/were) ve do/does aynı kişi kuralıyla. Geçmiş biçimde uyum aranmaz.
- en a/an: sonraki sözcük ünlü harfle (a, e, i, o, u) başlıyorsa an, yoksa a.
- Hafızada olmayan sözcük varsa `bilmiyorum`.

## Sınırlar

- a/an harfe bakar, sese bakmaz: "a university", "a European", "a one-time" (ünlü harf, ünsüz ses) ve "an hour", "an honest" (ünsüz harf, ünlü ses) yanlış işaretlenir. Hafızadaki "unesco" ([ju] sesiyle başlar, "a UNESCO") bu yüzden yanlış "an" bekler.
- tr özne yalnız zamir; ad özneli (Ahmet geldim) ya da öznesiz tümce `bilmiyorum`. "o + ad" (o kitabı) `belirsiz`.
- tr çekim yalnız dört zaman ve altı kişi; ad yüklemin kişi eki (mutluyum) denetlenmez.
- en özne öbeği (the/a/an)? sıfat* ad; bağlaçlı özne (John and Mary) bulunmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer, boş tümce), `INTERNAL_ERROR`.
