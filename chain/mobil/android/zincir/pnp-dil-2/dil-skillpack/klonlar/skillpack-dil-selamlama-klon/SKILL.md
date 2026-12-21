---
name: skillpack-dil-selamlama-klon
description: "Tümcenin selamlaşma olup olmadığını MASSIVE selam sözcükleriyle bulur. Paket çağırmaz; dil arayüzünün sohbet katmanında seçilir. skillpack-dil-metin-karsilastirma klonu; işlev bu dosyada tanımlı."
---

# skillpack-dil-selamlama-klon

Onay bekliyor (usta onayı yok). Usta (21 Ara 2026): "Metin karşılaştırma yeterli. Klonla, yeni işlev tanımla, yeter."
İşlev, değerler ve şemalar skillpack-dil-selamlama 0.1.0'dan değiştirilmeden alındı.

## Görev

Tek işi: tümcenin selamlaşma olup olmadığını MASSIVE selam sözcükleriyle bulur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json). `dil`: `tr` ya da `en`. `tumce`: 1-1000 karakter.
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json).
- `kesin`: `selam` (true/false), `ifade` (selam sözcüğü ya da null). `bilmiyorum`: `neden` = `dil-kapsam-disi` | `bos`.

## Kural

1. `dil` `tr` değilse: `{durum: "bilmiyorum", neden: "dil-kapsam-disi"}`.
2. Tümcede `I` -> `ı`, `İ` -> `i` yapılır, sonra Unicode küçük harfe indirilir.
3. Tümce boşluklara (boşluk, sekme, satır sonu) göre sözcüklere ayrılır; her sözcüğün başından ve sonundan `IM` karakterleri atılır.
4. Boş kalan sözcükler ve `olly` sözcüğü atılır. Hiç sözcük kalmazsa: `{durum: "bilmiyorum", neden: "bos"}`.
5. İlk sözcük `SELAM` listesindeyse `{durum: "kesin", selam: true, ifade: <ilk sözcük>}`, değilse `{durum: "kesin", selam: false, ifade: null}`.

## Değerler

- `SELAM` (sözcük: MASSIVE'de ilk sözcük olma sayısı; çıktıyı yalnız sözcük belirler): hey 5, merhaba 4, selam 3, naber 2, nasılsın 2, günaydın 2.
- `IM` (atılan karakterler): boşluk, sekme, satır sonu, `.` `,` `!` `?` `;` `:` `'` `"` `(` `)`.
- Kaynak: Amazon MASSIVE 1.1 (CC BY 4.0, Copyright Amazon.com Inc. or its affiliates), 1.1/data/tr-TR.jsonl, intent general_greet (28 ifade); sözcük = ifadenin ilk sözcüğü (asistan adı "olly" atıldı). Seçim (Claude'un, onay bekliyor): ilk sözcük olarak en az 2 kez geçen ve UD Turkish-BOUN'da çoğunlukla sıfat, belirteç ya da fiil olmayan sözcükler.

## Sınırlar

Yalnız tr; yalnız ilk sözcüğe bakar. "iyi günler" gibi iki sözcüklü selamları tanımaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
