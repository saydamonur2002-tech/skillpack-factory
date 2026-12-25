# sile-utf8-to-utf16be-hexencoded sözleşmesi

Görev: Bir metin SILE dizgi motorunun `SU.utf8_to_utf16be_hexencoded` işleviyle BOM'lu UTF-16BE baytlarının onaltılık yazımına çevrilir.

Kaynak: https://github.com/sile-typesetter/sile commit d07956942c26b56625c92cdcc46f3124efb54db8, `core/utilities/init.lua`, `utilities.utf8_to_utf16be_hexencoded`. Kaynak Lua olarak, değişmeden, ayrı bağımlılıktan çalışır.

Girdi şeması: `{"additionalProperties": false, "properties": {"str": {"type": "string"}}, "required": ["str"], "type": "object"}`

Sonuç şeması: `{"type": "string"}`

Örnekler: yalnız kaynağın `core/utilities/init_spec.lua` dosyasından (`utf8_to_utf16be_hexencoded` bölümü).
