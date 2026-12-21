---
name: skillpack-dil-sozcuk-dili
description: "Metindeki her sözcüğün hangi dil kümelerinde bulunduğunu verir (50 ayrı Leibniz dil kümesinde ayrı ayrı arar; birden çok kümede varsa hepsini verir). Paket çağırmaz; iki ya da daha çok dilin karıştığı metinde sözcüklerin dili gerektiğinde seçilir."
---

# skillpack-dil-sozcuk-dili

## Görev

Metindeki her sözcük için, sözcüğün bulunduğu dil kümelerini verir. Tek işi budur; metnin tek bir dilini seçmez.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `metin`: 1-4000 karakter.
- `ogeler`: sözcük sırasıyla `{sozcuk, kumeler: [{dil, etiket}]}`. `etiket` null ise sözcük o kümenin durak sözcüklerindedir.
- `bilinmeyen`: hiçbir kümede bulunmayan sözcükler.
- `dil_sayilari`: her dil kümesinde bulunan sözcük sayısı, `_sira.json` sırasıyla.
- `durum`: en az bir sözcük bir kümede bulunduysa `kesin`, değilse `bilmiyorum`.

## Kural

Harf olmayan her karakter sözcükleri ayırır; kesmeden sonraki ek atılır. Her sözcük her dil kümesinde o dilin küçük harf kuralıyla aranır (tr/az: I -> ı, İ -> i). Kümeler birbirini okumaz.

## Sınırlar

Hafızadaki sözcük sayısı küçüktür (tr ve en yaklaşık 60, öteki diller 10 kavram); çekimli biçimler (geldi, kediyi) bulunmaz. Boşluksuz yazılan dillerde (zh, ja, th) yalnız sözcüğün tamamı aranır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT`, `INTERNAL_ERROR`.
