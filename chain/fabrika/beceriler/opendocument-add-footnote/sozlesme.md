# opendocument-add-footnote sözleşmesi

Görev: Bir ODT belgesinin verilen sıradaki paragrafına Open Document Skills'in `add_footnote.py` betiğiyle dipnot eklenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_footnote.py`, `main()`; komut satırı karşılığı `python add_footnote.py girdi.odt --paragraph <paragraph> --body <body> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"body": {"minLength": 1, "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "paragraph": {"minimum": 1, "type": "integer"}}, "required": ["odt_base64", "paragraph", "body"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_corpus.py; `test_odt_edits`: beş korpus belgesine `--paragraph 1 --body "corpus note"`).
