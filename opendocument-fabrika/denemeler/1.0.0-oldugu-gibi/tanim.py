"""opendocument-create-from-markdown: fabrika tanımı (kaynak olduğu gibi). Beklenen değer gerçek betiğin bir koşusundan alındı."""
COMMIT = "5c9986b360e1e318fd8eff5d3538509dfad62a3b"
AD = "opendocument-create-from-markdown"
SURUM = "1.0.0"
ACIKLAMA = ("Open Document Skills create_from_markdown betiğiyle Markdown metninden ODT yazı belgesi üretir ve belgeyi Base64 "
            "olarak verir. Başlık, liste, tablo, bağlantı ve dipnot içeren bir Markdown metninin ODT belgesine çevrilmesi "
            "gerektiğinde seçilir.")
GOVDE = """## Görev

Bir Markdown metni Open Document Skills'in `create_from_markdown.py` betiğiyle ODT yazı belgesine çevrilir. Paket yalnız
bu işi yapar.

Kaynak dosyadaki açıklama: Create an ODT file from a Markdown document (headings, bold/italic, links, nested lists,
tables, footnotes).

## İşlev

`markdown` metni geçici bir dosyaya yazılır ve betiğin kendi `main()` işlevi çağrılır; `result.odt_base64` üretilen ODT
dosyasının Base64 metnidir. Kaynak kod değiştirilmemiştir ve paketin `references/upstream/` dizininden çalışır.

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
- **Standart §6'ya uymaz:** kaynak her belgeye o anki saati yazar (`meta:creation-date`) ve arşiv girdilerine dosyanın
  yazılma anını damgalar. Aynı girdi iki koşuda farklı `odt_base64` verir; belgenin içeriği (content.xml, styles.xml) aynıdır.
- Markdown içindeki yerel resim dosyaları pakette bulunmaz; örnek resimsizdir."""
GIRDI_SEMASI = {"type": "object", "additionalProperties": False, "required": ["markdown"],
                "properties": {"markdown": {"type": "string"}}}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["odt_base64"], "properties": {
    "odt_base64": {"type": "string", "pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"}}}
GOMULU = []
BOLUMLER = ["zengin-markdown"]
SINIRLAR = []
UCLAR = []
KAPSAM = {"zengin-markdown": "Başlık, vurgu, bağlantı, liste, tablo ve dipnot içeren Markdown metni (kaynağın SAMPLE_MD örneği)."}
BOS_GEREKCE = {"boundaries": "kaynağın testi bu iş için sınır değeri örneği vermez.",
               "known_edge_cases": "kaynağın uçtan uca testi tek örnek (SAMPLE_MD) kullanır."}
VEKTORLER = [
    {"id": "sample-md", "case": "typical", "covers": ["zengin-markdown"], "oracle": "upstream:sample-md",
     "input": {"markdown": '# Report Title\n\nA paragraph with **bold**, *italic*, `code`, and a [link](https://example.org).\nA footnote follows.[^a]\n\n## Section Two\n\n- one\n- two\n  - nested\n\n1. first\n2. second\n\n> a quoted line\n\n```python\nprint("hi")\n```\n\n| Name | Score |\n|:-----|------:|\n| Alice | 42 |\n\n---\n\nDone.\n\n[^a]: The footnote text.\n'}, "expected": {'odt_base64': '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'}},
    {"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": "# a", "ek_alan": 1}},
    {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": 1}},
]
ORNEK_GECERLI = "sample-md"
ORNEK_GECERSIZ = "gecersiz-fazla-alan"
DOGRULUK = "sozlesme"
BEKLENEN_MD = f"""# Beklenen sonuçlar

`sample-md` girdisi kaynağın kendi testindeki örnektir (`tests/test_markdown_to_odt.py`, `SAMPLE_MD`). Beklenen değer
commit {COMMIT} üzerindeki değiştirilmemiş betiğin ayrı süreçteki bir koşusundan alınmıştır (references/upstream-oracle.py).
Kaynak belgeye o anki saati yazdığı için bu değer yalnız o koşuya aittir; başka bir koşu farklı baytlar verir.
"""
KAYNAK = ("Kaynak dosyalar değiştirilmeden references/upstream/ altındadır ve oradan çalışır. Etiket: sürüm 1.15.0. "
          "Ortak kitaplık odf_lib de aynı dizindedir: betikler odf_lib'i kendi üst dizinlerinde arar.")
OGRETI = "Sonuç, kaynak betiğin aynı Markdown metniyle ürettiği ODT dosyasıdır."
UPSTREAM = {
    "yerel_kok": f"kaynaklar/open-document-skills-{COMMIT}",
    "repository": "https://github.com/leiverkus/open-document-skills",
    "commit": COMMIT,
    "entry_path": "skills/odt/scripts/create_from_markdown.py",
    "symbol": "main",
    "calisma_yolu": "kaynak dosyalar paketin references/upstream/ dizininden değiştirilmeden yüklenir; ayrı kurulum yoktur.",
    "kiyas_ortami": "Python 3.12 standart kitaplığıyla; argüman olarak commit çıkarımının kökü verilir",
    "kopya_yollari": [],
    "esleme": ("perform, `markdown` metnini geçici dosyaya yazar, `create_from_markdown.main()` işlevini `girdi.md cikti.odt` "
               "argümanlarıyla çağırır ve üretilen dosyayı Base64 olarak verir. Kaynak kod değiştirilmedi."),
    "files": [{"upstream_path": y, "role": "code"} for y in (
        "skills/odt/scripts/create_from_markdown.py", "skills/odt/scripts/md_parser.py",
        "skills/odt/scripts/create_minimal_odt.py", "skills/odt/scripts/odt_common.py",
        "odf_lib/__init__.py", "odf_lib/odf_common.py", "odf_lib/themes.py", "odf_lib/citation_mapping.py")] + [
        {"upstream_path": "tests/test_markdown_to_odt.py", "role": "test"},
        {"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/open-document-skills-LICENSE"}],
    "bilesen": "open-document-skills",
    "spdx": "MIT",
    "bildirim": (
        "Skillpack contributors · MIT\n"
        "Bu pakette üçüncü taraf malzeme vardır: Open Document Skills (https://github.com/leiverkus/open-document-skills "
        f"commit {COMMIT}, MIT).\n"
        "Copyright (c) 2026 Patrick Leiverkus\n"
        "Kaynak dosyalar değiştirilmemiştir ve references/upstream/ altındadır; lisans metni "
        "licenses/open-document-skills-LICENSE içindedir.\n"
        "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
}
ORACLE_BETIK = '"""Gerçek betiğin doğrudan çağrısı. Ortam: Python 3.12 standart kitaplığı. Kullanım:\n    python upstream-oracle.py <open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b çıkarımının kökü>\nGirdi eşlemesi: markdown metni geçici bir dosyaya yazılır ve skills/odt/scripts/create_from_markdown.py main() işlevi\n`girdi.md cikti.odt` argümanlarıyla çağrılır. Çıktı eşlemesi: üretilen ODT dosyasının baytları Base64 metni olur.\nUyarı: kaynak belgeye o anki saati yazar; bu betiğin çıktısı her koşuda farklıdır."""\nimport base64, contextlib, io, json, sys, tempfile\nfrom pathlib import Path\nsys.path.insert(0, str(Path(sys.argv[1]) / "skills/odt/scripts"))\nimport create_from_markdown\nORNEKLER = {"sample-md": {"markdown": "# Report Title\\n\\nA paragraph with **bold**, *italic*, `code`, and a [link](https://example.org).\\nA footnote follows.[^a]\\n\\n## Section Two\\n\\n- one\\n- two\\n  - nested\\n\\n1. first\\n2. second\\n\\n> a quoted line\\n\\n```python\\nprint(\\"hi\\")\\n```\\n\\n| Name | Score |\\n|:-----|------:|\\n| Alice | 42 |\\n\\n---\\n\\nDone.\\n\\n[^a]: The footnote text.\\n"}}\nfor kimlik, girdi in ORNEKLER.items():\n    with tempfile.TemporaryDirectory() as gecici:\n        kaynak, hedef = Path(gecici) / "girdi.md", Path(gecici) / "cikti.odt"\n        kaynak.write_text(girdi["markdown"], encoding="utf-8")\n        sys.argv = ["create_from_markdown.py", str(kaynak), str(hedef)]\n        with contextlib.redirect_stdout(io.StringIO()):\n            create_from_markdown.main()\n        print(kimlik, repr({"odt_base64": base64.b64encode(hedef.read_bytes()).decode("ascii")}))\n'
