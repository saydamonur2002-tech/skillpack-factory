---
name: skillpack-dil-sozcuk-cevirisi
description: "Bir sözcüğün 50 dildeki karşılığını Leibniz dil hafızasından verir: kaynak dildeki etiketi bulur, hedef dillerde aynı etiketi taşıyan sözcükleri listeler, karşılığı olmayan dilleri ayrıca söyler. Paket çağırmaz; sözcük çevirisi gerektiğinde seçilir."
---

# skillpack-dil-sozcuk-cevirisi

## Görev

Bir sözcüğün hedef dillerdeki karşılıklarını verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `kaynak_dil`: 50 dilden biri. `sozcuk`: tek sözcük; baş/son boşluk atılır, NFC, kaynak dilin küçük harf kuralı (tr/az: I -> ı, İ -> i).
- `hedef_diller` (isteğe bağlı): 1-50 dil, yinelenmeden. Yoksa 50 dilin hepsi (`_diller` sırası, kaynak dil dahil).
- `kesin`: `etiket`, `leibniz`, `karsiliklar` {dil: [sözcükler, kod noktası sırası]}, `eksik_diller` (hedef sırasıyla, hafızada karşılığı olmayanlar).
- `bilmiyorum`: `neden` = `sozlukte-yok` (sözcük kaynak dilde yok).

## Kural

Anlam = etiket. Kaynak dildeki sözcüğün etiketi, hedef dillerde aynı etiketi taşıyan sözcüklerle eşlenir. Hafıza dil başına sözcük -> tek etiket tuttuğundan, kaynak dil verilince belirsizlik olmaz.

## Sınırlar

Yalnız hafızadaki sözcükler: tr ve en dışındaki dillerde hafıza 10 temel kavram taşır, öteki kavramlar o dillerde `eksik_diller`e düşer. Çekim, bağlam ve anlam ayrımı yapılmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, yinelenen hedef dil), `INTERNAL_ERROR`.
