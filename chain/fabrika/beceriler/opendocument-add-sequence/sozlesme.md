# opendocument-add-sequence sözleşmesi

Görev: Bir ODT belgesine Open Document Skills'in `add_sequence.py` betiğiyle otomatik numaralı bir dizi alanı eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_sequence.py`, `main()`; komut satırı karşılığı `python add_sequence.py girdi.odt --sequence <sequence> --name <name> --anchor <anchor> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"anchor": {"minLength": 1, "type": "string"}, "name": {"minLength": 1, "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "sequence": {"minLength": 1, "type": "string"}}, "required": ["odt_base64", "sequence", "name", "anchor"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_cross_refs.py; `test_add_sequence_creates_decls_if_missing`, `test_add_sequence_reuses_existing_decls` (iki adım), `test_add_sequence_ref` (ilk adım) içindeki `--sequence` çağrıları; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi).
