---
name: skillpack-dil-soru-turu
description: "Türkçe ya da İngilizce bir sorunun ne sorduğunu söyler: kim, ne, nerede, ne zaman, nasıl, neden, kaç, hangi ya da evet-hayır (soru sözcüğü ve soru eki kuralı). Paket çağırmaz; bir sorunun türünü bilmek gerektiğinde seçilir."
---

# skillpack-dil-soru-turu

## Görev

Bir sorunun türünü söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `soru`: tek tümce (en çok 500 karakter).
- `durum`: `kesin` ise `tur` (`kim`, `ne`, `nerede`, `ne_zaman`, `nasil`, `neden`, `kac`, `hangi`, `evet_hayir`) ve `ipucu` (türü belirleyen sözcük). `bilmiyorum` ise `neden`: `ipucu-yok`.

## Kural

- tr: tümcedeki ilk soru sözcüğü türü belirler, çekimli biçimleriyle: kim (kimi, kime, kimin ...), ne (neyi, neye ...), nerede (nere- ile başlayan her biçim), ne zaman, nasıl, neden/niçin/niye, kaç (kaçta, kaçıncı ...; ne kadar), hangi (hangisi ...). Soru sözcüğü yoksa ayrı yazılmış soru eki (mi, mı, mu, mü ve misin, mıydı, midir ...) -> `evet_hayir`.
- en: ilk sözcük: who/whom/whose -> kim, what -> ne, where -> nerede, when -> ne_zaman, why -> neden, which -> hangi, how many/how much -> kac, how -> nasil; yardımcı fiil (is, do, did, can, will ...) -> `evet_hayir`.
- Tür yalnız bu kapalı sözcük kümesinden çıkar; öteki sözcükler hafızada aranmaz.

## Sınırlar

- Birden çok soru sözcüğünde yalnız ilki (Kim nereye gitti? -> kim).
- tr "ne" ünlemde de geçer (Ne güzel!) ve `ne` sayılır; "neden" ayrılma ekli "ne"yi (neden yapılmış) de kapsar.
- en soru sözcüğü yalnız ilk sözcükse tanınır (You went where? ve "Do you know where ..." gibi gömülü sorular); "What time" `ne` sayılır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer), `INTERNAL_ERROR`.
