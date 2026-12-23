---
name: skillpack-dil-cekim-plani-tr
description: "Dilden bağımsız cevap ağacını (eylem, nesne, ilgi, kip) Türkçe çağrı listesine çevirir: hangi kök hangi ekle (ad-cekimi), hangi fiil hangi kişi ve zamanla (fiil-cekimi) çekilecek ve tümcede hangi rolü alacak (tumce-dizme). Paket çağırmaz; cevap ağacını Türkçe yazmak gerektiğinde seçilir."
---

# skillpack-dil-cekim-plani-tr

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "50 dil de aynı şeyi yapamaz mıyız? mekanizma bu çünkü." "Her dilin kendine özgü gramer ve anlam ilişkileri korunacak."

Tek işi: ağacı Türkçenin çekim ve dizme çağrılarına çevirmek. Her dil kendi arka uç paketini alır; bu Türkçeninki.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `agac`: skillpack-dil-rol-atama çıktısı.
- `cagrilar`: sırayla {rol, paket, girdi, alan}; `alan`, paketin çıktısında sözcüğün durduğu alan. `dizme`: tümceyi dizecek paket.

## Kodun yaptığı (ustanın kuralı değil)

- 0.2.0 (21 Ara): nesne null olabilir (nesnesiz tümce); kip `olumsuz` taşıyabilir, fiil-cekimi'ne geçer.
- İlgi: ad-cekimi, tamlayan eki. Nesne: ilgi varsa iyelik 3. tekil + belirtme, yoksa belirtme. Eylem: fiil-cekimi, kip kişisi ve zamanı, olumlu.

## Sınırlar

Çekim yapmaz, sözcük üretmez; yalnız Türkçe.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
