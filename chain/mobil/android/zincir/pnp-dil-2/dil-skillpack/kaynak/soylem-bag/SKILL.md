---
name: skillpack-dil-soylem-bag
description: "Yürütme kaydındaki adımlar arası ilişki türüne göre bağlaç seçer (zamansal, veri; mantıksal ve nedensel yalnız kayıt gösterirse). Paket çağırmaz; dil arayüzünün söylem katmanında seçilir."
---

# skillpack-dil-soylem-bag

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026 09:37): "Sistem sıralılığı nedensellikle karıştırıyor. Ardından: Zamansal sıralılık. Dolayısıyla: Mantıksal çıkarım. Bu yüzden: Nedensel ilişki. Bir paketin diğerinden sonra gelmesi, onun çalışmasına neden olduğunu kanıtlamaz. ... Sıradaki mimari gelişim, paketler arasındaki ilişki türüne göre bağlaç seçen deterministik bir söylem katmanı olmalı."

Tek işi: adımlar arası ilişki türüne göre bağlaç seçmek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

## Kodun yaptığı (ustanın kuralı değil)

- İlişki yalnız kayıttan: kanit nedensel -> "Bu yüzden", kanit cikarim -> "Dolayısıyla", girdisi önceki adımın çıktısından -> veri bağı, değilse zamansal; veri ve zamansal bağ "Ardından" (usta 09:37).
- Bugünkü yürütme kaydı kanit alanı yazmadığı için nedensel ve mantıksal bağ seçilmez.

## Sınırlar

Kaydın göstermediği ilişkiyi kurmaz; tümce kurmaz, yalnız bağ seçer.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
