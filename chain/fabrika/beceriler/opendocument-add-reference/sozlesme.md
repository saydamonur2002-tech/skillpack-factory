# opendocument-add-reference sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_reference.py` betiğiyle bir hedefe giden çapraz başvuru alanı eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_reference.py`, `main()`; komut satırı karşılığı `python add_reference.py girdi.odt --ref-to <ref_to> --kind <kind> --anchor <anchor> [--display <display>] -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"anchor": {"minLength": 1, "type": "string"}, "display": {"enum": ["page", "chapter", "direction", "number", "text"], "type": "string"}, "kind": {"enum": ["bookmark", "reference"], "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "ref_to": {"minLength": 1, "type": "string"}}, "required": ["odt_base64", "ref_to", "kind", "anchor"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_cross_refs.py; `test_list_refs_json_output`, `test_add_bookmark_ref_with_chapter_display`, `test_validate_refs_detects_dangling_bookmark_ref` içindeki add_reference çağrıları; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi, yer imi testteki add_bookmark adımıyla eklendi).
