# opendocument-delete-block sözleşmesi

Görev: Bir ODT belgesinden Open Document Skills'in `delete_block.py` betiğiyle tek bir blok silinir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/delete_block.py`, `main()`; komut satırı karşılığı `python delete_block.py girdi.odt (--anchor <anchor> | --paragraph <paragraph>) [--type <type>] -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "oneOf": [{"required": ["anchor"]}, {"required": ["paragraph"]}], "properties": {"anchor": {"minLength": 1, "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "paragraph": {"minimum": 1, "type": "integer"}, "type": {"enum": ["table"], "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_block_editing.py; `DeleteBlockTests`: `test_delete_by_anchor`, `test_delete_table_by_type`, `test_delete_by_paragraph_index`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi).
