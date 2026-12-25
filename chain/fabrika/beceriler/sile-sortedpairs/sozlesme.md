# sile-sortedpairs sözleşmesi

Görev: Anahtar-değer çiftleri SILE dizgi motorunun `SU.sortedpairs` işleviyle sıralanmış anahtar sırasına dizilir.

Kaynak: https://github.com/sile-typesetter/sile commit d07956942c26b56625c92cdcc46f3124efb54db8, `core/utilities/init.lua`, `utilities.sortedpairs`. Kaynak Lua olarak, değişmeden, ayrı bağımlılıktan çalışır.

Girdi şeması: `{"additionalProperties": false, "properties": {"pairs": {"items": {"maxItems": 2, "minItems": 2, "prefixItems": [{"maximum": 9007199254740991, "minimum": -9007199254740991, "type": ["string", "integer"]}, {"type": "string"}], "type": "array"}, "type": "array"}}, "required": ["pairs"], "type": "object"}`

Sonuç şeması: `{"items": {"maxItems": 2, "minItems": 2, "type": "array"}, "type": "array"}`

Örnekler: yalnız kaynağın `core/utilities/init_spec.lua` dosyasından (`sortedpairs` bölümü).
