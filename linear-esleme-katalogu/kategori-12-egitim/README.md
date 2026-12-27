**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` (`PAT-260`) → `Ofis` / `Matematik` · **Görev Aralığı:** `12.1`–`12.12` (12 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (12 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 12.1 | Ders içeriği hazırlama | **Jupyter Book / MyST** (`BSD-3-Clause` / `MIT`), **Typst** (`Apache-2.0`) | **S5** (Public Domain, 2005 Eric Meyer tek dosya ders slayt standardı), **Docutils** (`BSD-2-Clause`, 2001) |
| 12.2 | Soru oluşturma | **PrairieLearn** (`BSD-3-Clause`, UIUC parametrik soru üreteci), **SymPy** (`BSD-3-Clause`) | **PrairieLearn** (`BSD-3-Clause`) |
| 12.3 | Sınav oluşturma | **Typst** (`Apache-2.0`) + **OpenCV** (`Apache-2.0`, optik cevap kağıdı OMR okuma), IMS QTI XML (`MIT`) | **ReportLab** (`BSD-3-Clause`, 2000 sınav kağıdı ve optik form üretimi) |
| 12.4 | Alıştırma hazırlama | **nbgrader** (`BSD-3-Clause`, otomatik testli alıştırma), **PrairieLearn** (`BSD-3-Clause`) | **4.4BSD** `arithmetic(6)` **&** `quiz(6)` (`BSD-3-Clause`, 1979–1993 klasik terminal alıştırma araçları) |
| 12.5 | Öğrenme kartı oluşturma | **genanki** (`MIT`, saf Python Anki `.apkg` üretici) + **py-fsrs** (`MIT`, aralıklı tekrar algoritması) | **BSD** `quiz(6)` düz metin soru-cevap kart kütükleri (`BSD-3-Clause`) |
| 12.6 | Öğrenme ilerlemesini takip etme | **pyBKT (Bayesian Knowledge Tracing)** (`MIT`, UC Berkeley), **py-fsrs** (`MIT`) | **Sakai LMS** (`ECL-2.0` / `Apache-2.0` uyumlu, 2004 kurumsal açık kaynak öğrenme sistemi) |
| 12.7 | Dil öğrenme | **wordfreq** (`Apache-2.0`) + **py-fsrs** (`MIT`) + **Piper** (`MIT`) + **Zemberek** (`Apache-2.0`) | **CMU Flite** (`BSD`, 1999 telaffuz) + **Ispell** (`BSD`, 1987) |
| 12.8 | Matematik öğretimi | **SymPy** adım adım çözüm (`BSD-3-Clause`), **Manim Community** (`MIT`) | **JSXGraph** (`MIT` dalı, 2008 Bayreuth Üniv. etkileşimli Öklid geometrisi ve grafik tahtası) |
| 12.9 | Bilimsel deney simülasyonu | **MuJoCo** (`Apache-2.0`), **PyBullet** (`Zlib`), **PhET** (`MIT` HTML5 simülasyon çekirdekleri) | **ODE (Open Dynamics Engine)** (`BSD-3-Clause` dalı, 2001 Russell Smith C katı cisim fizik motoru) |
| 12.10 | Eğitim materyali arşivleme | **PyMARC** (`BSD-2-Clause`), IMS Common Cartridge paketleyici (`MIT`) | **DSpace** (`BSD-3-Clause`, 2002 MIT & HP Labs kurumsal açık ders/akademik arşiv sistemi) |
| 12.11 | Ödev yönetimi | **nbgrader** (`BSD-3-Clause`), **Otter-Grader** (`BSD-3-Clause`, UC Berkeley) | **Submitty** (`BSD-3-Clause`, RPI otomatik ödev teslim ve değerlendirme sistemi) |
| 12.12 | Eğitim programı planlama | **OR-Tools CP-SAT** (`Apache-2.0`), **Timefold** (`Apache-2.0`) | **UniTime** (`Apache-2.0`, 2007 Purdue Üniv. derslik ve sınav programı çizelgeleme klasiği) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 12 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu