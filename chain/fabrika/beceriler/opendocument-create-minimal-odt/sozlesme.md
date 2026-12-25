# opendocument-create-minimal-odt sözleşmesi

Görev: Bir blok tarifinden Open Document Skills'in `create_minimal_odt.py` betiğiyle yeni bir ODT belgesi üretilir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/create_minimal_odt.py`, `main()`; komut satırı karşılığı `python create_minimal_odt.py spec.json cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"spec": {"type": "object"}}, "required": ["spec"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_smoke.py; `test_odt_smoke`, `tests/fixtures/odt_document.json`).
