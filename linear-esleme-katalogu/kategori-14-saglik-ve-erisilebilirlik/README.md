**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` (`PAT-260`) → `Veri` / `Sistem` · **Görev Aralığı:** `14.1`–`14.12` (12 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (12 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 14.1 | Sağlık kayıtlarını düzenleme | **fhir.resources** (`BSD-3-Clause`, HL7 FHIR), **pydicom** (`MIT`, DICOM), **python-hl7** (`BSD-2-Clause`) | **OFFIS DCMTK** (`BSD-3-Clause`, 1993 C++ tıbbi görüntü ve DICOM kayıt klasiği) |
| 14.2 | Randevu takibi | `fhir.resources` (`Appointment`/`Schedule`, `BSD-3-Clause`) + `icalendar` (`BSD-2-Clause`) | **Darwin CalendarServer** (`Apache-2.0`, 2006) |
| 14.3 | İlaç hatırlatma | `fhir.resources` (`MedicationRequest`, `BSD-3-Clause`) + `icalendar` VALARM (`BSD-2-Clause`) | **OpenBSD** `at(1)` **/** `calendar(1)` (`BSD-3-Clause`, 1979) |
| 14.4 | Uyku takibi | **YASA** (`BSD-3-Clause`, UC Berkeley EEG/uyku evresi analizi), **MNE-Python** (`BSD-3-Clause`, EDF) | **MIT PhysioNet** `wfdb` **(Python)** (`MIT`, 1980'ler George Moody WFDB fizyolojik sinyal geleneği) |
| 14.5 | Fiziksel aktivite takibi | **actipy** (`BSD-3-Clause`, Oxford ivmeölçer aktivite analizi), **gpxpy** (`Apache-2.0`), `fitparse` (`BSD-3-Clause`) | **PhysioNet** `wfdb` (`MIT`) |
| 14.6 | Sağlık ölçümlerini kaydetme | `fhir.resources` (`Observation` LOINC/UCUM, `BSD-3-Clause`) + **SQLite** (Public Domain) | **SQLite** (Public Domain, 2000) |
| 14.7 | Ekran okuma | **Piper** (`MIT`, yerel hızlı seslendirme) + metin/UI ağacı okuma | **CMU Flite** (`BSD`, 1999 konsol seslendirme klasiği); dış sistemde **Orca** (`LGPL-2.1`) |
| 14.8 | Ekran büyütme | **OpenCV / Pillow** yüksek kontrastlı bölge büyütücü (`Apache-2.0` / `MIT-CMU`) | **X11** `xmag` (`MIT`, 1988 X Consortium bitmiş klasik ekran büyüteci), **xzoom** (`MIT`/X11, 1995) |
| 14.9 | Sesli cihaz kontrolü | **Vosk** (`Apache-2.0`, düşük gecikmeli çevrimdışı komut tanıma), **whisper.cpp** (`MIT`) | **CMU PocketSphinx** (`BSD-2-Clause`, çevrimdışı anahtar sözcük/komut motoru) |
| 14.10 | Alternatif klavye kullanımı | **MediaPipe** (`Apache-2.0`, bakış/jest girdisi) + **python-evdev** (`BSD-3-Clause`, Linux `uinput`) | **svkbd (suckless virtual keyboard)** (`MIT`, yalın X11 ekran üstü alternatif klavye) |
| 14.11 | Renk ve kontrast uyarlama | **colour-science** (`BSD-3-Clause`, WCAG kontrast denetimi ve renk körlüğü Daltonizasyonu) | **sct (set color temperature)** (Public Domain, Ted Unangst 80 satırlık C X11 RandR renk/kontrast aracı) |
| 14.12 | Erişilebilir belge oluşturma | **Typst** (`Apache-2.0`, PDF/UA etiketli PDF), **W3C EPUBCheck** (`BSD-3-Clause`, erişilebilir EPUB) | **lxml** WCAG/ARIA HTML5 doğrulayıcı (`BSD-3-Clause`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 12 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu