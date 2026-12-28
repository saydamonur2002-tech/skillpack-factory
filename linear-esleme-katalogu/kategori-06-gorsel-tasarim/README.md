**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Tasarım` (`PAT-257`) · **Görev Aralığı:** `6.1`–`6.16` (16 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (16 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 6.1 | Görüntü oluşturma | **Pillow** (`MIT-CMU`), **skia-python** (`BSD-3-Clause`), **stable-diffusion.cpp** (`MIT`) | **Netpbm (**`ppmmake`**)** (`BSD`/`MIT`/Public Domain, 1988 Jef Poskanzer `Pbmplus`), **libgd** (1994) |
| 6.2 | Görüntü düzenleme | **Pillow** (`MIT-CMU`), **OpenCV (**`opencv-python-headless`**)** (`Apache-2.0`) | **GraphicsMagick** (`MIT`, 2002 ImageMagick 5.5.2 kararlı C çatalı) |
| 6.3 | Fotoğraf iyileştirme | **OpenCV** (`Apache-2.0`), **scikit-image** (`BSD-3-Clause`), **OpenImageIO** (`Apache-2.0` / `BSD-3-Clause`) | **GraphicsMagick** (`MIT`), **Netpbm (**`pnmnlfilt`**/**`pnmconvol`**)** (Public Domain / `BSD`, 1988) |
| 6.4 | Görüntü kırpma | **Pillow** (`MIT-CMU`), [**smartcrop.py**](<http://smartcrop.py>) (`MIT`, içerik duyarlı kırpma) | **libjpeg-turbo** `jpegtran -crop` (`BSD-3-Clause` / `IJG` kayıpsız kırpma), **Netpbm** `pamcut` (1988) |
| 6.5 | Renk düzenleme | **colour-science** (`BSD-3-Clause`, CIE/ICC renk matematiği) | **LittleCMS (**`lcms2`**)** (`MIT`, 1998 Marti Maria ICC renk profili C klasiği) |
| 6.6 | Vektörel çizim | **drawsvg** (`MIT`), **vpype** (`MIT`), **Shapely** (`BSD-3-Clause`) | **Xfig (**`xfig` **+** `fig2dev`**)** (`MIT`/X11, 1985 Supoj Sutanthavibul 41 yıllık vektörel çizim klasiği) |
| 6.7 | Teknik çizim | **ezdxf** (`MIT`, saf Python AutoCAD DXF R12–R2018 okuma/yazma/çizim) | **Xfig** (`MIT`, 1985 ölçekli teknik çizim ve LaTeX/EPS aktarımı) |
| 6.8 | Logo tasarlama | **drawsvg** (`MIT`) + **vtracer** (`MIT`, raster→SVG vektörleştirici — Potrace GPL yerine) | **Xfig** (`MIT`, 1985) |
| 6.9 | Tipografi düzenleme | **fontTools** (`MIT`, 1999 Just van Rossum TTF/OTF), **HarfBuzz (**`uharfbuzz`**)** (`MIT`) | **X11** `bdftopcf` **/** `mkfontscale` (`MIT`, 1988 X11 yazı tipi araçları), **FreeType** (`FTL` BSD-uyumlu dal) |
| 6.10 | Sayfa tasarlama | **Typst** (`Apache-2.0`), **WeasyPrint** (`BSD-3-Clause`), **ReportLab** (`BSD-3-Clause`) | **mandoc / roff** (`ISC`) & **TeX** (Knuth 1978 dizgi motoru, ortam katmanı) |
| 6.11 | Diyagram oluşturma | **Pikchr** (`0BSD`, D. Richard Hipp tek C dosyası PIC diyagram motoru), **Mermaid** (`MIT`), **nwdiag** (`Apache-2.0`) | **Plan 9** `pic` (`MIT`, Brian Kernighan 1982 metinden diyagram dilinin MIT lisanslı orijinali) |
| 6.12 | İnfografik hazırlama | **Altair / Vega-Lite** (`BSD-3-Clause`) + **drawsvg** (`MIT`) | **libgd** (`BSD`-tarzı, 1994), dış ortamda **resvg** (`MPL-2.0`) |
| 6.13 | Arayüz tasarlama | JSON Schema → **JSON Forms** (`MIT`), dış tasarım ortamında **Penpot** (`MPL-2.0`) | **Tcl/Tk (**`wish`**)** (`Tcl` BSD-benzeri, 1991 dinamik GUI prototipleme klasiği) |
| 6.14 | Üç boyutlu modelleme | **manifold3d** (`Apache-2.0`, katı CSG — CGAL GPL yerine), **trimesh** (`MIT`), **CadQuery** (`Apache-2.0`) | **Wings 3D** (`BSD-3-Clause`, 2001 Björn Gustavsson poligon 3B modelleme klasiği) |
| 6.15 | Animasyon oluşturma | **Manim Community** (`MIT`), **Pillow** APNG/GIF (`MIT-CMU`) | **libwebp (**`img2webp`**)** (`BSD-3-Clause`), **apngasm** (`Zlib`/`BSD`) |
| 6.16 | Görüntü formatı dönüştürme | **Pillow** (`MIT-CMU`), **imageio** (`BSD-2-Clause`) | **Netpbm** (`BSD`/`MIT`/Public Domain, 1988 `anytopnm` 100+ format boru hattı), **GraphicsMagick** (`MIT`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 16 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu