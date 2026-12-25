# opendocument-add-toc sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_toc.py` betiğiyle içindekiler tablosu yer tutucusu eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_toc.py`, `main()`; komut satırı karşılığı `python add_toc.py girdi.odt [--at <at>] [--paragraph <paragraph>] [--anchor <anchor>] [--levels <levels>] -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"anchor": {"minLength": 1, "type": "string"}, "at": {"enum": ["start", "end"], "type": "string"}, "levels": {"maximum": 10, "minimum": 1, "type": "integer"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "paragraph": {"minimum": 1, "type": "integer"}}, "required": ["odt_base64"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Kaynak ve saat olduğu gibi kalır (kullanıcı kararı): belge üretildiği anın saatini taşır.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_indexes.py; `test_add_toc_at_start` (ve `test_validate_no_warning_for_toc_with_headings`), `test_add_toc_after_paragraph`, `test_add_toc_with_anchor`, `test_add_toc_levels_clamp`, `test_validate_warns_on_empty_toc`; girdi belgeleri testteki tariften, kaynağın create_minimal_odt ile üretildi).
