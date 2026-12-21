---
name: skillpack-dil-bildirme-karsilik
description: "Bildirme tümcesine öznel durum önerisiyle ya da persona onay işaretiyle karşılık seçer. Paket çağırmaz; dil arayüzünün sohbet katmanında seçilir."
---

# skillpack-dil-bildirme-karsilik

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".

Tek işi: bildirme tümcesine öznel durum önerisiyle ya da persona onay işaretiyle karşılık seçer.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- Öznel paket nedensellik dışı öneri verdiyse karşılık o öneri tümcesidir (değiştirilmez).
- Vermediyse karşılık persona şemasının bildirme işaretidir; persona_yuvasi "bildirme".

## Sınırlar

Bildirilen olguyu doğrulamaz, kayda geçirmez; yalnız karşılığın türünü seçer.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
