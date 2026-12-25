# opendocument-add-alphabetical-index sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_alphabetical_index.py` betiğiyle alfabetik dizin yer tutucusu eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_alphabetical_index.py`, `main()`; komut satırı karşılığı `python add_alphabetical_index.py girdi.odt --at <at> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"at": {"enum": ["start", "end"], "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64", "at"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_indexes.py; `test_add_alphabetical_index` (ve `test_validate_warns_on_alphabetical_index_without_marks`); girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi).
