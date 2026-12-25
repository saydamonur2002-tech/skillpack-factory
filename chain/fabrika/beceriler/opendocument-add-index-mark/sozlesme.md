# opendocument-add-index-mark sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_index_mark.py` betiğiyle bir alfabetik dizin işareti eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_index_mark.py`, `main()`; komut satırı karşılığı `python add_index_mark.py girdi.odt [--anchor <anchor>] [--paragraph <paragraph>] --key1 <key1> [--key2 <key2>] [--string-value <string_value>] -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"anchor": {"minLength": 1, "type": "string"}, "key1": {"minLength": 1, "type": "string"}, "key2": {"minLength": 1, "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "paragraph": {"minimum": 1, "type": "integer"}, "string_value": {"minLength": 1, "type": "string"}}, "required": ["odt_base64", "key1"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_indexes.py; `test_add_index_mark_with_anchor`, `test_add_index_mark_with_key2_and_string_value`, `test_add_index_mark_by_paragraph`; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi).
