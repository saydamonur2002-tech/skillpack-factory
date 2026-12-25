"""opendocument-create-from-markdown: fabrika tanımı (saat çıkarılmış uyarlama). Beklenen değer gerçek betiğin koşusundan, saat çıkarılarak alındı."""
COMMIT = "5c9986b360e1e318fd8eff5d3538509dfad62a3b"
AD = "opendocument-create-from-markdown"
SURUM = "1.1.0"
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
dosyasının Base64 metnidir. Kaynak dosyalar değiştirilmeden paketin `references/upstream/` dizininden çalışır; yalnız iki
tanımın uyarlanmış kopyası özgününün yerine bağlanır (aşağıda).

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
- Kaynaktan kasıtlı fark (standart §6 için): belgeye oluşturma zamanı yazılmaz (`meta:creation-date` öğesi yoktur) ve
  arşiv girdilerinin tarihi sabit 1980-01-01'dir. Belgenin öteki bütün baytları kaynağın ürettiğiyle aynıdır. Aynı girdi
  her koşuda aynı `odt_base64` değerini verir.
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
commit {COMMIT} üzerindeki değiştirilmemiş betiğin ayrı süreçteki koşusundan alınmış, sonra yalnız saat çıkarılmıştır
(references/upstream-oracle.py): `meta:creation-date` öğesi ile kullanılmayan `xmlns:meta` bildirimi silinir ve arşiv
aynı üyelerle sabit 1980-01-01 tarihiyle yeniden yazılır. Kıyas betiği iki ayrı koşuda aynı çıktıyı verir.
"""
KAYNAK = ("Kaynak dosyalar değiştirilmeden references/upstream/ altındadır ve oradan çalışır. Sürüm 1.15.0. Ortak kitaplık "
          "odf_lib de aynı dizindedir: betikler odf_lib'i kendi üst dizinlerinde arar. Uyarlanmış iki tanım tool/main.py "
          "içindedir: `build_meta` (create_minimal_odt.py satır 185-193 ve 196; 194-195 çıkarıldı) ve `pack_dir_as_odf` "
          "(odf_lib/odf_common.py satır 119-143; 134 ve 138-142 sabit tarihli `writestr` ile değiştirildi).")
OGRETI = ("Sonuç, kaynak betiğin aynı Markdown metniyle ürettiği ODT dosyasıdır; yalnız oluşturma zamanı ve arşiv "
          "tarihleri taşımaz.")
UPSTREAM = {
    "yerel_kok": f"kaynaklar/open-document-skills-{COMMIT}",
    "repository": "https://github.com/leiverkus/open-document-skills",
    "commit": COMMIT,
    "entry_path": "skills/odt/scripts/create_from_markdown.py",
    "symbol": "main",
    "calisma_yolu": ("kaynak dosyalar paketin references/upstream/ dizininden değiştirilmeden yüklenir; iki tanımın "
                     "uyarlanmış kopyası tool/main.py içindedir. Ayrı kurulum yoktur."),
    "kiyas_ortami": "Python 3.12 standart kitaplığıyla; argüman olarak commit çıkarımının kökü verilir",
    "kopya_yollari": ["tool/main.py"],
    "esleme": ("perform, `markdown` metnini geçici dosyaya yazar, `create_from_markdown.main()` işlevini `girdi.md cikti.odt` "
               "argümanlarıyla çağırır ve üretilen dosyayı Base64 olarak verir. Değişiklikler: (1) `build_meta` kopyasından "
               "belgeye o anki saati yazan iki satır çıkarıldı; (2) `pack_dir_as_odf` kopyasında iki `archive.write` çağrısı "
               "sabit 1980-01-01 tarihli `archive.writestr` ile değiştirildi. Başka satır değişmedi."),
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
        "Kaynak dosyalar değiştirilmeden references/upstream/ altındadır; saat çıktıya girmesin diye iki tanımın "
        "uyarlanmış kopyası tool/main.py içindedir (değişiklik kaydı SOURCE.md). Lisans metni "
        "licenses/open-document-skills-LICENSE içindedir.\n"
        "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"),
}
ORACLE_BETIK = '"""Gerçek betiğin doğrudan çağrısı ve sabit çıktı eşlemesi. Ortam: Python 3.12 standart kitaplığı. Kullanım:\n    python upstream-oracle.py <open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b çıkarımının kökü>\nGirdi eşlemesi: markdown metni geçici dosyaya yazılır; değiştirilmemiş skills/odt/scripts/create_from_markdown.py main()\nişlevi `girdi.md cikti.odt` argümanlarıyla çağrılır.\nÇıktı eşlemesi (saatin çıkarılması; beceri de aynı sonucu verecek biçimde uyarlanmıştır):\n  1) meta.xml metninden <meta:creation-date>…</meta:creation-date> öğesi ve artık kullanılmayan xmlns:meta bildirimi silinir;\n  2) arşiv, üyelerin sırası, içeriği ve sıkıştırma türü korunarak sabit 1980-01-01 tarihiyle yeniden yazılır;\n  3) sonuç baytları Base64 metni olur."""\nimport base64, contextlib, io, re, sys, tempfile, zipfile\nfrom pathlib import Path\nsys.path.insert(0, str(Path(sys.argv[1]) / "skills/odt/scripts"))\nimport create_from_markdown\nORNEKLER = {"sample-md": {"markdown": "# Report Title\\n\\nA paragraph with **bold**, *italic*, `code`, and a [link](https://example.org).\\nA footnote follows.[^a]\\n\\n## Section Two\\n\\n- one\\n- two\\n  - nested\\n\\n1. first\\n2. second\\n\\n> a quoted line\\n\\n```python\\nprint(\\"hi\\")\\n```\\n\\n| Name | Score |\\n|:-----|------:|\\n| Alice | 42 |\\n\\n---\\n\\nDone.\\n\\n[^a]: The footnote text.\\n"}}\nfor kimlik, girdi in ORNEKLER.items():\n    with tempfile.TemporaryDirectory() as gecici:\n        kaynak, hedef = Path(gecici) / "girdi.md", Path(gecici) / "cikti.odt"\n        kaynak.write_text(girdi["markdown"], encoding="utf-8")\n        sys.argv = ["create_from_markdown.py", str(kaynak), str(hedef)]\n        with contextlib.redirect_stdout(io.StringIO()):\n            create_from_markdown.main()\n        ozgun = zipfile.ZipFile(hedef)\n        sabit = io.BytesIO()\n        with zipfile.ZipFile(sabit, "w") as arsiv:\n            for uye in ozgun.infolist():\n                veri = ozgun.read(uye)\n                if uye.filename == "meta.xml":\n                    veri = re.sub(rb"<meta:creation-date>[^<]*</meta:creation-date>", b"", veri)\n                    veri = veri.replace(b\' xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0"\', b"")\n                arsiv.writestr(zipfile.ZipInfo(uye.filename, (1980, 1, 1, 0, 0, 0)), veri, compress_type=uye.compress_type)\n        print(kimlik, repr({"odt_base64": base64.b64encode(sabit.getvalue()).decode("ascii")}))\n'
