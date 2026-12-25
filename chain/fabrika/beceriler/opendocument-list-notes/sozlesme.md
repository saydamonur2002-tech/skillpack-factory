# opendocument-list-notes sözleşmesi

Görev: Bir ODT belgesindeki dipnot ve son notlar Open Document Skills'in `list_notes.py` betiğiyle listelenir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/list_notes.py`, `main()`; komut satırı karşılığı `python list_notes.py girdi.odt --json`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Sonuç şeması: `{"items": {"type": "object"}, "type": "array"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_footnotes.py; `test_list_notes_json_output`: tek paragraflı ("Hello ODT world") belgeye `add_footnote --anchor "Hello ODT" --body "Hello note"` uygulanır, sonra `list_notes --json`; girdi belgesi aynı tarif ve aynı adımla, saat çıkarılmış create_minimal_odt ve add_footnote ile üretildi).
