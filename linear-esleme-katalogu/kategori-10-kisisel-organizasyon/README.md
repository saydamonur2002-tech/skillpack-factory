**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` (`PAT-260`) → `Ofis` / `Sistem` · **Görev Aralığı:** `10.1`–`10.12` (12 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (12 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 10.1 | Takvim yönetimi | **icalendar** (`BSD-2-Clause`), **khal** (`MIT`), **vdirsyncer** (`BSD-3-Clause`) | **Version 7 Unix / 4.4BSD** `cal`**,** `ncal` **&** `calendar(1)` (`BSD-3-Clause`, 1979 düz metin takvim klasiği) |
| 10.2 | Hatırlatıcı oluşturma | `icalendar` VALARM (`BSD-2-Clause`), deterministik tetikleyici şeması (`MIT`) | **V7 Unix** `at(1)` **& UC Berkeley** `leave(1)` (`BSD-3-Clause`, 1979–1980 terminal hatırlatıcıları) |
| 10.3 | Görev planlama | **Taskwarrior** (`MIT`, 2006 yerel JSON/metin görev motoru), **todoman** (`ISC`) | **Taskwarrior** (`MIT`), `todotxtio` (`MIT`) |
| 10.4 | Not tutma | **SilverBullet** (`MIT`), **nb** (`MIT`, CLI düz metin Markdown not/yer imi aracı) | **nvi** + düz metin dizini (`BSD-3-Clause`, 1994) |
| 10.5 | Günlük tutma | `python-frontmatter` (`MIT`) + tarih dizinli Markdown günlük paketi (`MIT`), **nb** (`MIT`) | **BSD** `calendar` + tarih-damgalı metin kütüğü geleneği (`BSD-3-Clause`) |
| 10.6 | Alışkanlık takibi | **Beaver Habits** (`MIT`, Python/FastAPI alışkanlık takibi), SQLite seri motoru (`PSF-2.0`) | **Taskwarrior** yinelenen görev ve seri raporları (`MIT`) |
| 10.7 | Zaman ölçme | **Timewarrior** (`MIT`, C++ CLI zaman ölçüm), **Watson** (`MIT`, Python CLI zaman takibi) | **titrax / xtimer** (`MIT`/X11, 1990'lar X11 proje zaman sayacı klasiği) |
| 10.8 | Kişi rehberi yönetimi | **vobject** (`Apache-2.0`, vCard `.vcf`), **vdirsyncer** (`BSD-3-Clause`) | **OpenLDAP** (`OLDAP-2.8` BSD-tarzı, 1998 Univ. of Michigan 1992 `ldapd` mirası) |
| 10.9 | Bilgi arşivi oluşturma | **SQLite FTS5** (Public Domain) + **Gollum** (`MIT`, Git tabanlı yerel Markdown/AsciiDoc wiki) | **Fossil Wiki** (`BSD-2-Clause`, 2007 tek ikili yerel bilgi deposu) |
| 10.10 | Proje yönetimi | **Focalboard** (`MIT` / `Apache-2.0`, bitmiş/arşivlenmiş açık kaynak Kanban proje panosu), **Mermaid Gantt** (`MIT`) | **Trac** (`BSD-3-Clause`, 2004 Edgewall Python proje ve yol haritası klasiği) |
| 10.11 | İş takibi | **Roundup Issue Tracker** (`MIT` / `PSF-2.0`, 2001 saf Python bilet sistemi) | **Fossil Tickets** (`BSD-2-Clause`, 2007), **Trac** (`BSD-3-Clause`, 2004) |
| 10.12 | Randevu planlama | `icalendar` VFREEBUSY (`BSD-2-Clause`), `python-dateutil` (`Apache-2.0` / `BSD-3-Clause`) | **Apple Darwin CalendarServer** (`Apache-2.0`, 2006 bitmiş Python Twisted CalDAV randevu sunucusu), **SabreDAV** (`BSD-3-Clause`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 12 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu