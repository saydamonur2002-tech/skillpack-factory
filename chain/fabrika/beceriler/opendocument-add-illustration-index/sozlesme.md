# opendocument-add-illustration-index sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_illustration_index.py` betiğiyle şekil ya da tablo dizini yer tutucusu eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_illustration_index.py`, `main()`; komut satırı karşılığı `python add_illustration_index.py girdi.odt --at <at> --sequence <sequence> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"at": {"enum": ["start", "end"], "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "sequence": {"minLength": 1, "type": "string"}}, "required": ["odt_base64", "at", "sequence"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_indexes.py; `test_add_illustration_index_figure` (ve `test_validate_warns_on_illustration_index_without_sequence`), `test_add_illustration_index_table`; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi).
