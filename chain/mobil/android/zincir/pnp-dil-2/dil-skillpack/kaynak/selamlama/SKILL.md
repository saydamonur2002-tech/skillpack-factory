---
name: skillpack-dil-selamlama
description: "Tümcenin selamlaşma olup olmadığını MASSIVE selam sözcükleriyle bulur. Paket çağırmaz; dil arayüzünün sohbet katmanında seçilir."
---

# skillpack-dil-selamlama

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".

Tek işi: tümcenin selamlaşma olup olmadığını MASSIVE selam sözcükleriyle bulur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Tümceyi küçük harfe indirir (tr: I -> ı, İ -> i), noktalamayı atar, asistan adı "olly"yi çıkarır; ilk sözcük selam listesindeyse selamdır.
- Liste MASSIVE 1.1 tr-TR general_greet ifadelerinden; seçim ölçütü Claude'un (onay bekliyor).

## Sınırlar

Yalnız tr; yalnız ilk sözcüğe bakar. "iyi günler" gibi iki sözcüklü selamları tanımaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
