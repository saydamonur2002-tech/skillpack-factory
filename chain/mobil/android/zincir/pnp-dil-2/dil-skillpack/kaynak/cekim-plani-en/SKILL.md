---
name: skillpack-dil-cekim-plani-en
description: "Dilden bağımsız cevap ağacını (eylem, nesne, kip) İngilizce çağrı listesine çevirir: kavramın İngilizce sözcüğü İngilizce kümeden, fiil fiil-cekimi ile, nesne ad-cekimi ile ve önünde 'the'. İlgi yapısı ve kümede olmayan kavram için bilmiyorum. Paket çağırmaz; cevap ağacını İngilizce yazmak gerektiğinde seçilir."
---

# skillpack-dil-cekim-plani-en

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "50 dil de aynı şeyi yapamaz mıyız? mekanizma bu çünkü."

Tek işi: ağacı İngilizcenin çekim ve dizme çağrılarına çevirmek. Türkçe arka ucun (skillpack-dil-cekim-plani-tr) eşi.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `agac`: skillpack-dil-rol-atama çıktısı.
- `cagrilar`: sırayla {rol, paket, girdi, alan, on}; `on`, çağrının sözcüğünün önüne konacak sözcük ("the ").

## Kodun yaptığı (ustanın kuralı değil)

- 0.2.0 (21 Ara): nesne null olabilir; kip `olumsuz` taşıyabilir.
- Kavram -> İngilizce sözcük: assets/diller/en.json; birden çok sözcük varsa kümede ilk yazılan.
- Eylem: fiil-cekimi (en), kip kişisi ve zamanı; çekim özneyi taşır. Nesne: ad-cekimi (en), önüne "the".
- İlgi varsa (Türkçe tamlayan) ya da kavramın İngilizce sözcüğü yoksa bilmiyorum.

## Sınırlar

"of" yapısını kurmaz; yalnız İngilizce.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
