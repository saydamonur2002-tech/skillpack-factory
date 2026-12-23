---
name: skillpack-dil-rol-atama
description: "Dört yuvanın çıktısından (dil oyunu, tümce türü, istenen nesne) ve sözcük köklerinden dilden bağımsız cevap ağacı kurar: eylemler, nesne, nesnenin ilgisi, kip. Kavram ve kök değişmez. Paket çağırmaz; cevabın hangi dilde olursa olsun yapısı gerektiğinde seçilir."
---

# skillpack-dil-rol-atama

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "C ye bak <kod diline> ... dil burada işlevsel bir mekanizma ... 50 dil de aynı şeyi yapamaz mıyız? mekanizma bu çünkü." "Aksiyon+mekanizma+bağlam => hepsi işlevdir. Kökü aynı kalan."

Tek işi: dilden bağımsız cevap ağacını kurmak. Ağacı bir dile çevirmek o dilin arka uç paketinindir.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `oyun`, `tur`: V1 (skillpack-dil-oyun) çıktısı. `nesne`: bağlam sürekliliğinden geçmiş nesne. `kokler`: sözcük -> kök (kök bulma).
- `kesin`: `agac` = `eylemler` [{kavram}], `nesne` {kavram, kok}, `ilgi` [{kavram, kok}], `kip` {kisi, zaman}.

## Kodun yaptığı (ustanın kuralı değil)

- 0.2.0 (21 Ara, usta "informal dil ... sohbet buyruğu olması gerek"): ağaç her tümce türünde kurulur; kip yalnız emir için, öteki türlerde null (kipi türün kendi paketi koyar).
- Eylem: işlevi "-is" ile biten öğeler. İlgi: işlevi "konu" taşıyan, nesne olmayan ve 3. kişi zamiri olmayan öğeler.
- Kip: emre konuşan 1. tekil, şimdiki zamanda cevap verir (usta 21 Ara 07:46: "Kalsın"). Başka tür için açıklama istenir.
- Nesne ya da eylem yoksa açıklama; kök yoksa bilmiyorum.

## Sınırlar

Ağacı bir dile çevirmez, sözcük çekmez; yalnız emir türüne cevap kurar.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
