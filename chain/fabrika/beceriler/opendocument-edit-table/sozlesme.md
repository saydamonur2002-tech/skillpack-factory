# opendocument-edit-table sözleşmesi

Görev: Bir ODT belgesindeki adı verilen tablonun sonuna Open Document Skills'in `edit_table.py` betiğiyle bir satır eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/edit_table.py`, `main()`; komut satırı karşılığı `python edit_table.py girdi.odt --table <table> --add-row <values...> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "table": {"minLength": 1, "type": "string"}, "values": {"items": {"pattern": "^[^-]", "type": "string"}, "type": "array"}}, "required": ["odt_base64", "table", "values"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_table_editing.py; `TableEditingTests`: `test_add_row`, `test_unknown_table_errors`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi).
