# opendocument-insert-blocks sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `insert_blocks.py` betiğiyle, verilen konuma yeni bloklar eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/insert_blocks.py`, `main()`; komut satırı karşılığı `python insert_blocks.py girdi.odt --blocks blocks.json (--after-anchor <after_anchor> | --before-anchor <before_anchor> | --at <at>) -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "oneOf": [{"required": ["after_anchor"]}, {"required": ["before_anchor"]}, {"required": ["at"]}], "properties": {"after_anchor": {"minLength": 1, "type": "string"}, "at": {"enum": ["end"], "type": "string"}, "before_anchor": {"minLength": 1, "type": "string"}, "blocks": {"items": {"type": "object"}, "minItems": 1, "type": "array"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64", "blocks"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_block_editing.py; `InsertBlocksTests`: `test_insert_after_anchor`, `test_insert_before_anchor`, `test_insert_at_end`, `test_insert_rejects_image_block`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi).
