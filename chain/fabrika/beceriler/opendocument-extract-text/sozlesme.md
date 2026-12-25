# opendocument-extract-text sözleşmesi

Görev: Bir ODT belgesinin metni Open Document Skills'in `extract_text.py` betiğiyle bloklar halinde çıkarılır.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/extract_text.py`, `main()`; komut satırı karşılığı `python extract_text.py girdi.odt --json`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Sonuç şeması: `{"items": {"type": "object"}, "type": "array"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_corpus.py; `test_odt_edits`, `tests/fixtures/corpus/` altındaki beş ODT belgesi).
