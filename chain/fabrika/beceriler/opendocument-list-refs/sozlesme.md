# opendocument-list-refs sözleşmesi

Görev: Bir ODT belgesindeki yer imleri, başvuru işaretleri, dizi alanları ve başvurular Open Document Skills'in `list_refs.py` betiğiyle listelenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/list_refs.py`, `main()`; komut satırı karşılığı `python list_refs.py girdi.odt --json`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"bookmarks": {"items": {"type": "object"}, "type": "array"}, "reference_marks": {"items": {"type": "object"}, "type": "array"}, "references": {"items": {"type": "object"}, "type": "array"}, "sequences": {"items": {"type": "object"}, "type": "array"}}, "required": ["bookmarks", "reference_marks", "sequences", "references"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_cross_refs.py; `test_list_refs_json_output`; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi, yer imi ve başvuru testteki add_bookmark ve add_reference adımlarıyla eklendi).
