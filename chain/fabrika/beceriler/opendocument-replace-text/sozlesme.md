# opendocument-replace-text sözleşmesi

Görev: Bir ODT belgesindeki metin Open Document Skills'in `replace_text.py` betiğiyle başka bir metinle değiştirilir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/replace_text.py`, `main()`; komut satırı karşılığı `python replace_text.py girdi.odt <old> <new> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"new": {"type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "old": {"minLength": 1, "type": "string"}}, "required": ["odt_base64", "old", "new"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_smoke.py; `test_odt_smoke`: odt_document.json tarifinden üretilen belgede "Hello ODT" → "Hello Writer"; girdi belgesi aynı tariften, saat çıkarılmış create_minimal_odt ile üretildi).
