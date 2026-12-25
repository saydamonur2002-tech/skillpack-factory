# opendocument-restyle sözleşmesi

Görev: Bir ODT belgesindeki bütün başlıkların biçemi Open Document Skills'in `restyle.py` betiğiyle verilen biçem adına çevrilir.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/restyle.py`, `main()`; komut satırı karşılığı `python restyle.py girdi.odt --headings --style <style> -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "style": {"minLength": 1, "pattern": "^[^-]", "type": "string"}}, "required": ["odt_base64", "style"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_restyle.py; `RestyleTests`: `test_restyle_headings_only`, `test_unknown_style_warns`; girdi belgesi testin `base_odt` tarifinden, saat çıkarılmış create_minimal_odt ile üretildi).
