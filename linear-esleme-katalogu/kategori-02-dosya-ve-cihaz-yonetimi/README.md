**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Sistem` (`PAT-253`) · **Görev Aralığı:** `2.1`–`2.16` (16 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (16 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 2.1 | Dosya arama | Python `pathlib` (`PSF-2.0`), **fd** (`MIT` / `Apache-2.0`) | **4.4BSD / FreeBSD** `find` **&** `locate` (`BSD-3-Clause`, 1980'ler) |
| 2.2 | Dosya düzenleme | Python `shutil` / `os` (`PSF-2.0`) | **BSD** `cp`**/**`mv`**/**`rm` (`BSD-3-Clause`), **nnn** (`BSD-2-Clause` TUI), **rover** (Public Domain TUI) |
| 2.3 | Dosya sınıflandırma | `python-magic` (`MIT`) + **libmagic** (`BSD-2-Clause`) | **Ian Darwin** `file(1)` (`BSD-2-Clause`, 1986 sihirli bayt tabanlı dosya sınıflandırıcı) |
| 2.4 | Dosya sıkıştırma ve açma | **libarchive (**`bsdtar`**)** (`BSD-2-Clause`), **zstd** (`BSD-3-Clause`), **lz4** (`BSD-2-Clause`), `zlib` | **ncompress** (Public Domain, 1984 LZW), **Info-ZIP (**`zip`**/**`unzip`**)** (`Info-ZIP` BSD-tarzı, 1989) |
| 2.5 | Dosya dönüştürme | Python `codecs` (`PSF-2.0`), **dos2unix** (`BSD-2-Clause`, 1989) | **NetBSD Citrus** `iconv` (`BSD-2-Clause`), **BSD** `dd` **/** `tr` (`BSD-3-Clause`) |
| 2.6 | Dosya şifreleme | **age** (`BSD-3-Clause`), `cryptography` (`Apache-2.0` / `BSD-3-Clause`), **libsodium** (`ISC`) | **LibreSSL / OpenSSL** `enc` (`ISC` / `Apache-2.0`), **NetBSD** `bdes` (`BSD-3-Clause`) |
| 2.7 | Dosya eşitleme | **openrsync** (`ISC`, OpenBSD temiz-oda rsync uygulaması) | **openrsync** (`ISC`, 2019; GNU rsync GPLv3 yerine), dış ortamda **Syncthing** (`MPL-2.0`) |
| 2.8 | Yedekleme | **restic** (`BSD-2-Clause`), **Kopia** (`Apache-2.0`) | **4.4BSD** `dump` **/** `restore` **/** `pax` (`BSD-3-Clause`, 1980'ler–1994 arşiv klasiği) |
| 2.9 | Veri kurtarma | **The Sleuth Kit (**`pytsk3`**)** (`Apache-2.0` / `CPL-1.0` parçalı; paket içi kazıyıcı `MIT`) | **foremost** (Public Domain, 2001 USAF bitmiş dosya başlık/altlık kazıma klasiği) |
| 2.10 | Depolama analizi | **ncdu** (`MIT`, 2007 Yoran Heling), **dust** (`Apache-2.0`) | **4.4BSD** `du` **/** `df` (`BSD-3-Clause`), **xdu** (`MIT`/X11, 1991 Phil Dykstra X11 disk ağacı) |
| 2.11 | Disk yönetimi | Linux `/sys/block` & `/proc/mounts` JSON okuyucu (`PSF-2.0` / `MIT`) | **FreeBSD/NetBSD** `fdisk` **&** `disklabel` (`BSD-3-Clause`) |
| 2.12 | Sistem kaynaklarını izleme | **psutil** (`BSD-3-Clause`), **btop** (`Apache-2.0`) | **top** (`BSD`, 1984 William LeFebvre), **xload** (`MIT`, 1988 X11 Athena), **BSD** `vmstat`**/**`iostat` (`BSD-3-Clause`) |
| 2.13 | Uygulama kurma ve kaldırma | **uv** (`MIT` / `Apache-2.0`), **FreeBSD** `pkg` (`BSD-2-Clause`) | **NetBSD** `pkg_install` (`BSD-2-Clause`, 1993 Jordan Hubbard paket yöneticisi) |
| 2.14 | Güncelleme yönetimi | **python-tuf (The Update Framework)** (`MIT` / `Apache-2.0`) | **freebsd-update** (`BSD-2-Clause`, ikili yama ve geri alma aracı) |
| 2.15 | Donanım tanılama | **hwloc** (`BSD-3-Clause`, Inria CPU/bellek/PCI topolojisi), `pciids`/`usbids` (`BSD-3-Clause`) | **hwloc (**`lstopo`**)** (`BSD-3-Clause`), Linux `sysfs` DMI/donanım okuyucu (`MIT`) |
| 2.16 | Çevre birimlerini yönetme | **pyserial** (`BSD-3-Clause`), **pyusb** (`BSD-3-Clause`), **python-evdev** (`BSD-3-Clause`) | **CUPS** (`Apache-2.0`, 1999 yazdırma sistemi), **OpenBSD** `stty` **/** `usbhidctl` (`BSD-3-Clause`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 16 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu

## Üretim ve kabul ilerlemesi — 27 Aralık 2026

* `7c2cdf9e` temelinde Kategori 02’ye bağlı **28/28 mevcut SkillPack** kalite kapısından engelleyici bulgu olmadan geçti. Çevrimdışı yeniden üretimde 28 arşiv SHA-256 düzeyinde eşit.
* Gerçek Linux Runner [kabul koşusu #52080384692](<https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52080384692>) tamamlandı. **804/804 kabul vektörü**, sekiz parçanın her birinde **19/19 izolasyon denetimi** başarılı.
* 2.1, 2.2, 2.7, 2.8, 2.10 için açık çalışma alanına bağlı yerel dosya ortam adaptörü geliştirildi. Geçici dosya sistemi üzerinde **14 otomatik test** ve beş gerçek Runner zinciri [#52083470846](<https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52083470846>) ile başarıyla doğrulandı. Görev dokümanlarına kanıtlar eklendi.
* 2.6, 2.9 ve 2.11 için anahtar sağlayıcı, doğrulanmış XChaCha20-Poly1305 dosya işlemleri ve düzenli disk görüntüsü üzerinde MBR ve ZIP kurtarma adaptörleri geliştirildi. Toplam 24 yerel ortam testi başarılı. [Gerçek Runner zincir koşusu #52086938576](<https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52086938576>) başlatıldı; tamamlanması bekleniyor.
* Kalan kaynak ölçümü, kurulum/güncelleme, donanım ve çevre birimleri için üretim sürüyor. Kategori için yukarıdaki son kabul kapıları açık tutuluyor.