**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Sistem` (`PAT-253`) · **Görev Aralığı:** `17.1`–`17.8` (8 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (8 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 17.1 | Sensör verisi okuma | **pymodbus** (`BSD-3-Clause`, Modbus RTU/TCP), **smbus2** (`MIT`, I2C), **pyserial** (`BSD-3-Clause`) | Linux `/sys/bus/iio` & `/sys/class/hwmon` düz dosya sensör arayüzü (`MIT` okuyucu) |
| 17.2 | Cihaz kontrolü | **python-periphery** (`MIT`, saf Python GPIO/PWM/SPI/I2C/MMIO), **pymodbus** (`BSD-3-Clause`) | **OpenBSD/POSIX** `termios` **&** `ioctl` seri röle/cihaz kontrolü (`BSD-3-Clause`) |
| 17.3 | Ev otomasyonu | **Home Assistant Core** (`Apache-2.0`, 2013 Python yerel ev otomasyonu platformu) | **Home Assistant** (`Apache-2.0`) |
| 17.4 | Enerji tüketimi izleme | **nilmtk** (`Apache-2.0`, yük ayrıştırma), **pymodbus** (`BSD-3-Clause`, sayaç okuma), Linux RAPL okuyucu (`MIT`) | **InfluxDB 1.x** (`MIT`, zaman serisi enerji telemetri kaydı) |
| 17.5 | Zamanlanmış cihaz kontrolü | **APScheduler** (`MIT`), **astral** (`Apache-2.0`, güneş doğuş/batış tetikleme) | **Paul Vixie** `cron` (`ISC` / `BSD`, 1987 klasik Unix zamanlayıcısı) & **V7 Unix** `at(1)` (`BSD-3-Clause`, 1979) |
| 17.6 | Nesnelerin interneti yönetimi | **ThingsBoard** (`Apache-2.0`), **Zephyr / MCUmgr** (`Apache-2.0`) | **Eclipse Mosquitto** (`EDL-1.0` = `BSD-3-Clause` dalı, 2009 hafif C MQTT broker), **Contiki-NG** (`BSD-3-Clause`, 2003 IoT OS) |
| 17.7 | Olay tabanlı otomasyon | **Node-RED** (`Apache-2.0`), **transitions** (`MIT`, Python durum makinesi) | **entr (Event Notify Test Runner)** (`ISC`, `kqueue`/`inotify` olay tetikleyici klasiği) |
| 17.8 | Cihazlar arası iletişim | **paho-mqtt** (`EDL-1.0` = `BSD-3-Clause`), **aiocoap** (`MIT`, CoAP), **NNG / nanomsg** (`MIT`), **Eclipse Zenoh** (`Apache-2.0` dalı) | **4.2BSD Unix Domain Sockets & Sun ONC RPC (**`libtirpc`**)** (`BSD-3-Clause`, 1983–1985 cihazlar/süreçler arası iletişim klasiği) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 8 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu