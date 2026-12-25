# opendocument-create-from-markdown sözleşmesi

Görev: Bir Markdown metni Open Document Skills'in `create_from_markdown.py` betiğiyle ODT yazı belgesine çevrilir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/create_from_markdown.py`, `main()`; komut satırı karşılığı `python create_from_markdown.py girdi.md cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"markdown": {"type": "string"}}, "required": ["markdown"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Kaynak ve saat olduğu gibi kalır (kullanıcı kararı): belge üretildiği anın saatini taşır.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_markdown_to_odt.py; `EndToEndTests`, `SAMPLE_MD`).
