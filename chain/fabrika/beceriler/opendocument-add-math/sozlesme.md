# opendocument-add-math sözleşmesi

Görev: MathML olarak verilen bir formül Open Document Skills'in `add_math.py` betiğiyle bir ODT belgesine formül nesnesi olarak gömülür.

Kaynak: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b, `skills/odt/scripts/add_math.py`, `main()`; komut satırı karşılığı `python add_math.py girdi.odt --mathml formul.mml [--anchor <anchor>] [--paragraph <paragraph>] -o cikti.odt`. Kaynak dosyalar değiştirilmez.

Girdi şeması: `{"additionalProperties": false, "properties": {"anchor": {"minLength": 1, "type": "string"}, "mathml": {"minLength": 1, "type": "string"}, "odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}, "paragraph": {"minimum": 1, "type": "integer"}}, "required": ["odt_base64", "mathml"], "type": "object"}`

Sonuç şeması: `{"additionalProperties": false, "properties": {"odt_base64": {"pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$", "type": "string"}}, "required": ["odt_base64"], "type": "object"}`

Uyarlama (kullanıcı kararı): saat çıktıya yazılmaz; oluşturma ve değiştirme zamanı satırları çıkarılır, arşiv tarihleri sabitlenir.

Örnekler: yalnız kaynağın kendi testlerinden (tests/test_math.py; `test_add_math_mathml_file`, `test_add_math_creates_two_manifest_entries`, `test_add_math_two_consecutive_uses_object_1_and_object_2` (ilk adım), `test_validate_refs_passes_with_math`; formül `tests/fixtures/sample_formula.mml`; girdi belgeleri testteki tariften, saat çıkarılmış create_minimal_odt ile üretildi).
