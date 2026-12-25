# opendocument-add-bookmark sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_bookmark.py` betiğiyle adlı bir yer imi eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_bookmark.py`, `main()`; komut satırı karşılığı `python add_bookmark.py girdi.odt --name <name> [--anchor <anchor>] [--start-anchor <start_anchor> --end-anchor <end_anchor>] -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"anchor": {"minLength": 1, "type": "string"}, "end_anchor": {"minLength": 1, "type": "string"}, "name": {"minLength": 1, "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "start_anchor": {"minLength": 1, "type": "string"}}, "required": ["odt_base64", "name"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_cross_refs.py; `test_add_point_bookmark_with_anchor`, `test_add_range_bookmark_intra_paragraph`, `test_add_bookmark_ref_with_chapter_display`, `test_list_refs_json_output`, `test_add_bookmark_cross_paragraph_range`, `test_validate_refs_detects_duplicate_bookmark_names` içindeki add_bookmark çağrıları; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi).
