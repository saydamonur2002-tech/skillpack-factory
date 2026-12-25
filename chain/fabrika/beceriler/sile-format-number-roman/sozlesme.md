# sile-format-number-roman sözleşmesi

Görev: Bir tamsayı SILE dizgi motorunun `SU.formatNumber` işleviyle Roma rakamı olarak yazılır.

Kaynak: https://github.com/sile-typesetter/sile commit d07956942c26b56625c92cdcc46f3124efb54db8, `core/utilities/init.lua`, `utilities.formatNumber`. Kaynak Lua olarak, değişmeden, ayrı bağımlılıktan çalışır.

Girdi şeması: `{"additionalProperties": false, "properties": {"number": {"maximum": 3999, "minimum": 1, "type": "integer"}, "system": {"enum": ["roman", "ROMAN"]}}, "required": ["number", "system"], "type": "object"}`

Sonuç şeması: `{"type": "string"}`

Örnekler: yalnız kaynağın `core/utilities/numbers_spec.lua` dosyasından (`Numbering systems` bölümü).
