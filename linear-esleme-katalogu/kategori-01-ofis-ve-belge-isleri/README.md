**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Ofis` (`PAT-252`) · **Görev Aralığı:** `1.1`–`1.18` (18 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (18 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 1.1 | Metin yazma ve düzenleme | `python-docx` (`MIT`), `markdown-it-py` (`MIT`) | **nvi** (`BSD-3-Clause`, 1994 4.4BSD vi), **OpenBSD ed** (`BSD-3-Clause`, 1973/1993) |
| 1.2 | Belge biçimlendirme | **Typst** (`Apache-2.0`), **WeasyPrint** (`BSD-3-Clause`) | **mandoc (mdocml)** (`ISC`, 2008 OpenBSD roff/mdoc dizgi derleyicisi) |
| 1.3 | Belge karşılaştırma | Python `difflib` (`PSF-2.0`), `diff-match-patch` (`Apache-2.0`) | **4.4BSD / OpenBSD** `diff` (`BSD-3-Clause`, 1976–1994) |
| 1.4 | Belge birleştirme | `pypdf` (`BSD-3-Clause`), `docxcompose` (`MIT`) | **OpenBSD** `diff3` **/** `merge` (`BSD-3-Clause`, 4.4BSD üç yollu birleştirici) |
| 1.5 | Belge dönüştürme | **mammoth** (`BSD-2-Clause`, DOCX→HTML/MD), **comrak** (`BSD-2-Clause`) | **Docutils** (`BSD-2-Clause` / `PSF-2.0`, 2001 reStructuredText dönüşüm çatısı) |
| 1.6 | PDF oluşturma ve düzenleme | `pypdf` (`BSD-3-Clause`), **ReportLab** (`BSD-3-Clause`, 2000), **qpdf** (`Apache-2.0`) | **Apache PDFBox** (`Apache-2.0`, 2002), **PDFium** (`BSD-3-Clause`) *(MuPDF AGPL'dir, kaçınılır)* |
| 1.7 | PDF imzalama | **pyHanko** (`MIT`), `cryptography` (`Apache-2.0` / `BSD-3-Clause`) | **OpenSSL / LibreSSL (**`cms` **/** `pkcs7`**)** (`Apache-2.0` / `ISC`, 1998) |
| 1.8 | Elektronik tablo oluşturma | `openpyxl` (`MIT`), `XlsxWriter` (`BSD-2-Clause`) | **sc (Spreadsheet Calculator)** (Public Domain, 1981 James Gosling / Mark Weiser), **sc-im** (`BSD`) |
| 1.9 | Formül hesaplama | `xlcalculator` (`MIT`) veya özgün deterministik formül AST (`MIT`) | **Gavin Howard** `bc` **/ OpenBSD** `dc` (`BSD-2-Clause` / `BSD-3-Clause`, 1975 mirası) |
| 1.10 | Veri tablosu düzenleme | **pandas** (`BSD-3-Clause`), **Polars** (`MIT`), Python `csv` (`PSF-2.0`) | **One True Awk (**`nawk`**)** (`MIT`, 1985 Brian Kernighan, Aho, Weinberger) |
| 1.11 | Pivot tablo oluşturma | `openpyxl-pivots` (`MIT`), `pandas.pivot_table` (`BSD-3-Clause`) | **Miller (**`mlr`**)** (`BSD-2-Clause`, klasik Unix tablo gruplama ve özetleme aracı) |
| 1.12 | Sunum hazırlama | `python-pptx` (`MIT`), **Marp** (`MIT`), **reveal.js** (`MIT`) | **MagicPoint (**`mgp`**)** (`BSD-3-Clause`, 1997 WIDE Project X11 düz metin sunum klasiği), **sent** (`ISC`) |
| 1.13 | Grafik oluşturma | **matplotlib** (`PSF-2.0` türevi), **Altair / Vega-Lite** (`BSD-3-Clause`) | **libgd / gdchart** (`BSD` benzeri / Public Domain, 1994 Thomas Boutell C grafik üretici) |
| 1.14 | Form ve anket hazırlama | `jsonschema` (`MIT`) → JSON Forms (`MIT`), `ReportLab` AcroForm (`BSD-3-Clause`) | **Tcl/Tk (**`wish`**)** form betikleri (`Tcl` BSD-benzeri, 1991) |
| 1.15 | Optik karakter tanıma (OCR) | **Tesseract OCR** (`Apache-2.0`, 1985 HP Labs → 2005 açık kaynak), `pytesseract` (`Apache-2.0`) | **Cuneiform OCR** (`BSD-3-Clause`, 1993 Cognitive Tech → 2008 açık kaynak bitmiş klasik OCR) |
| 1.16 | Belge şablonu oluşturma | **Jinja2** (`BSD-3-Clause`), **chevron** (Mustache, `MIT`) | **OpenBSD** `m4` (`BSD-3-Clause`, 1977 Kernighan & Ritchie makro şablon işlemcisi) |
| 1.17 | Rapor hazırlama | **Typst** (`Apache-2.0`) + **Jinja2** (`BSD-3-Clause`) | **mandoc +** `tbl` (`ISC`, OpenBSD tablo ve teknik rapor dizgisi) |
| 1.18 | Kaynakça düzenleme | **pybtex** (`MIT`), **citeproc-py** (`BSD-2-Clause`, CSL motoru) | **BibTeX** (1985 Oren Patashnik TeX ekosistemi), **JabRef** (`MIT`, güncel sürümler) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 18 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu