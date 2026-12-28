**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Tasarım` (`PAT-257`) · **Görev Aralığı:** `7.1`–`7.15` (15 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (15 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 7.1 | Ses kaydetme | **python-sounddevice** (`MIT`) + **PortAudio** (`MIT`, 1999 C ses G/Ç) | **OpenBSD** `aucat` **/** `sndioctl` (`ISC`, yalın C ses kayıt ve yönlendirme aracı) |
| 7.2 | Ses düzenleme | **pydub** (`MIT`), `scipy.signal` (`BSD-3-Clause`), **miniaudio / dr_libs** (`MIT-0` / Public Domain) | **Lance Norskog orijinal** `ST/SoX` **tabanı** (1989 Public Domain kökeni; modern paket içi `dr_wav` `MIT-0`) |
| 7.3 | Gürültü temizleme | **RNNoise** (`BSD-3-Clause`, [Xiph.org](<http://Xiph.org>) C gürültü bastırma), **noisereduce** (`MIT`) | **SpeexDSP** (`BSD-3-Clause`, 2002 [Xiph.org](<http://Xiph.org>) C gürültü bastırma ve yankı giderme klasiği) |
| 7.4 | Ses karıştırma | **pydub** (`MIT`), **NumPy** çok kanallı miksaj (`BSD-3-Clause`), **miniaudio** (`MIT-0`) | **OpenBSD** `sndiod` **/** `aucat` (`ISC`, çoklu ses akışı karıştırıcı) |
| 7.5 | Ses sentezleme | **TinySoundFont** (`MIT`, tek dosya C SF2 sentezleyici) | **Stanford CCRMA STK (Synthesis ToolKit)** (`MIT`-benzeri açık lisans, 1996 Perry Cook C++ ses sentezi) |
| 7.6 | Müzik besteleme | **music21** (`BSD-3-Clause`, MIT algoritmik besteleme), **mido** (`MIT`, MIDI) | **CMU Nyquist** (`BSD`-tarzı, 1993 Roger Dannenberg ses ve müzik besteleme dili) |
| 7.7 | Nota düzenleme | **music21** (`BSD-3-Clause`, MusicXML/ABC/MIDI), **Abjad** (`MIT`) | **Arkkra Mup** (`BSD-3-Clause`, 1992–2012 bitmiş C düz metin → PostScript müzik notası dizgi klasiği) |
| 7.8 | Video kaydetme | **PyAV** (`BSD-3-Clause`), **OpenCV VideoWriter** (`Apache-2.0`) | **OpenBSD** `video(1)` (`ISC`, V4L2 yalın C video yakalama aracı) |
| 7.9 | Video kesme ve birleştirme | **OpenTimelineIO** (`Apache-2.0`, Pixar zaman çizelgesi), **PyAV** (`BSD-3-Clause`) | **FFmpeg** (`LGPL-2.1+` GPL'siz sistem ortamı derlemesi, 2000 Fabrice Bellard) |
| 7.10 | Video montajlama | **MoviePy** (`MIT`), **OpenTimelineIO** (`Apache-2.0`) | **FFmpeg** `libavfilter` (`LGPL-2.1+` sistem ortamı) |
| 7.11 | Video dönüştürme | **OpenH264** (`BSD-2-Clause`), **libvpx** (`BSD-3-Clause`), **SVT-AV1 / dav1d** (`BSD-2-Clause`) | [**Xiph.org**](<http://Xiph.org>) `libogg` **/** `libvorbis` **/** `libtheora` **/** `libopus` (Tamamı `BSD-3-Clause`, 1998–2012) |
| 7.12 | Ekran kaydetme | **python-mss** (`MIT`), **wf-recorder** (`MIT`, Wayland kaydedici) | **X11** `xwd` **(X Window Dump)** (`MIT`, 1987 X11R1 ekran yakalama klasiği) |
| 7.13 | Canlı yayın | **MediaMTX** (`MIT`, RTSP/RTMP/HLS/WebRTC), **aiortc** (`BSD-3-Clause`) | **nginx-rtmp-module** (`BSD-2-Clause`, 2012 klasik C canlı yayın modülü) |
| 7.14 | Altyazı eşitleme | **ffsubsync** (`MIT`, ses izinden otomatik zaman hizalama), **pysubs2** (`MIT`) | **Aegisub** zamanlama motoru (`BSD-3-Clause`, 2005 altyazı eşitleme klasiği) |
| 7.15 | Görsel ve ses eşitleme | **PyAV** PTS/DTS hizalama (`BSD-3-Clause`), `scipy.signal.correlate` (`BSD-3-Clause`) | **FFmpeg** `aresample` **/** `setpts` (`LGPL-2.1+` sistem ortamı) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 15 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu