**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `İletişim` (`PAT-255`) · **Görev Aralığı:** `4.1`–`4.15` (15 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (15 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 4.1 | Çeviri | **Argos Translate** (`MIT`, CTranslate2 `MIT`), **Marian NMT** (`MIT`, C++ çevrimdışı NMT) | **dictd / RFC 2229 DICT** istemci-sunucu sözlük çeviri geleneği (`BSD`/`MIT` istemciler) |
| 4.2 | Yazım denetimi | **Spylls** (`MIT`, saf Python Hunspell), **SymSpellPy** (`MIT`), **Zemberek-NLP** (`Apache-2.0`, TR) | **International Ispell** (`BSD` benzeri açık lisans, 1971 Ralph Gorin → 1987 Geoff Kuenning) |
| 4.3 | Dilbilgisi denetimi | **Harper** (`Apache-2.0`), **Zemberek-NLP** (`Apache-2.0`, Türkçe) | **proselint** (`BSD-3-Clause`), 1980 AT&T Writer's Workbench `style`/`diction` fikrinin izinli karşılığı |
| 4.4 | Sözcük çözümleme | **Zemberek-NLP** (`Apache-2.0`), **Zeyrek** (`MIT`), **spaCy** (`MIT`), **NLTK** (`Apache-2.0`) | **Snowball (**`libstemmer`**)** (`BSD-3-Clause`, 1980/2001 Martin Porter kök bulucu C klasiği) |
| 4.5 | Cümle çözümleme | **Stanza** (`Apache-2.0`, Stanford NLP), **spaCy** (`MIT`) | **CMU Link Grammar** (`BSD-3-Clause`, 1991 Sleator & Temperley C sözdizimsel cümle ayrıştırıcı) |
| 4.6 | Sözlük arama | SQLite FTS5 + Wiktionary/Kaikki JSON (`MIT` / `PSF-2.0`) | **Version 7 Unix / OpenBSD** `look(1)` (`BSD-3-Clause`, 1979 ikili sözlük arama), **WordNet** (1985) |
| 4.7 | Eş anlamlı sözcük bulma | **Princeton WordNet** (Princeton `BSD`-benzeri lisans), Türkçe **KeNet** (`MIT`) | **Moby Thesaurus II** (Public Domain, 1996 Grady Ward 30.000 kök bitmiş eş anlamlılar hazinesi) |
| 4.8 | Metni seslendirme (TTS) | **Piper** (`MIT`, hızlı yerel ONNX TTS, Türkçe ses destekli) | **CMU Flite (Festival Lite)** (`BSD` tarzı izinli lisans, 1999 saf C küçük TTS motoru) |
| 4.9 | Sesi metne dönüştürme (STT) | **whisper.cpp** (`MIT`), **faster-whisper** (`MIT`), **Vosk** (`Apache-2.0`) | **CMU PocketSphinx / Sphinx** (`BSD-2-Clause`, 1988–2000'ler klasik konuşma tanıma motoru) |
| 4.10 | Altyazı oluşturma | **pysubs2** (`MIT`, SRT/ASS/VTT) + `whisper.cpp` (`MIT`) | **libass** (`ISC`, 2006 taşınabilir C ASS/SSA altyazı dizgi ve çizim motoru) |
| 4.11 | E-posta yönetimi | Python `imaplib`/`smtplib`/`email` (`PSF-2.0`), **aerc** (`MIT`) | **nmh (New Mail Handler)** (`BSD-3-Clause`, 1979 RAND MH mirası: her ileti ayrı dosya, her iş ayrı komut), **Alpine** (`Apache-2.0`) |
| 4.12 | Mesajlaşma | **matrix-nio** (`ISC`, Matrix), **slixmpp** (`MIT`, XMPP) | **ii (irc it) / sic** (`MIT`, suckless FIFO dosya sistemi tabanlı klasik mesajlaşma istemcisi), **senpai** (`ISC`) |
| 4.13 | Sesli görüşme | **baresip** (`BSD-3-Clause`, C SIP/RTP), **aiortc** (`BSD-3-Clause`) | **Mumble** (`BSD-3-Clause`, 2005 düşük gecikmeli ses), **UCL RAT (Robust Audio Tool)** (`BSD-3-Clause`, 1995 Mbone) |
| 4.14 | Görüntülü görüşme | **aiortc** (`BSD-3-Clause`), **LiveKit SDK** (`Apache-2.0`), **Jitsi (**`lib-jitsi-meet`**)** (`Apache-2.0`) | **baresip** video modülleri (`BSD-3-Clause`), **LBNL VIC** (`BSD`, 1995 Van Jacobson & Steven McCanne video aracı) |
| 4.15 | Ekran paylaşımı | **wayvnc + neatvnc** (`ISC`), **aiortc** (`BSD-3-Clause`) | **noVNC** (`MPL-2.0` / `BSD-3-Clause` RFB bileşenleri), X11 `XShm` yakalayıcı (`MIT`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 15 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu