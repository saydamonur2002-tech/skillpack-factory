# opendocument-list-citations sözleşmesi

Görev: Bir ODT belgesindeki kaynakça atıfları Open Document Skills'in `list_citations.py` betiğiyle listelenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/list_citations.py`, `main()`; komut satırı karşılığı `python list_citations.py girdi.odt --json`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Sonuç şeması: `{"items": {"additionalProperties": false, "properties": {"fields": {"additionalProperties": {"type": "string"}, "type": "object"}, "identifier": {"type": ["string", "null"]}, "paragraph_index": {"minimum": 1, "type": "integer"}, "text": {"type": ["string", "null"]}}, "required": ["identifier", "text", "paragraph_index", "fields"], "type": "object"}, "type": "array"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_citations.py; `test_list_citations_json_output`: testin tek paragraflı belgesine add_citation ile `tests/fixtures/refs.csl.json` içindeki `Mueller2020` atıfı eklenir; girdi belgesi aynı adımlarla, saat çıkarılmış create_minimal_odt ve add_citation ile üretildi).
