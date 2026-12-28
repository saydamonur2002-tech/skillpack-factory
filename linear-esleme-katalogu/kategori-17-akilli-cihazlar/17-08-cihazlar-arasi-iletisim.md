**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Sistem` (`PAT-253`) · **Kategori:** `17. Akıllı Cihazlar`
**Görev:** `17.8` — **Cihazlar arası iletişim**

## Doğrulanmış Açık Kaynak Eşlemesi (`SP03`)

| Katman | Doğrulanmış Eşleme ve Lisans |
| -- | -- |
| **SkillPack İçi İzinli Çekirdek (**`SP03` **Uyumlu)** | **paho-mqtt** (`EDL-1.0` = `BSD-3-Clause`), **aiocoap** (`MIT`, CoAP), **NNG / nanomsg** (`MIT`), **Eclipse Zenoh** (`Apache-2.0` dalı) |
| **40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması** | **4.2BSD Unix Domain Sockets & Sun ONC RPC (**`libtirpc`**)** (`BSD-3-Clause`, 1983–1985 cihazlar/süreçler arası iletişim klasiği) |

## Doğrulama ve Paketleme Kapıları (`SKILLPACK_STANDARDI-v3.0.0.md`)

- [ ] **SP03 Lisans Kapısı (§4.4 / §4.6):** Paket içine (`scope: "skill"`) yalnız izinli lisanslı (`MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0`, `Python-2.0`) bileşenlerin sabit commit/sürüm tam lisans metniyle alınması (`GPL`/`LGPL`/`AGPL` doğrudan gömülmez; yalnız §4.6 ortam katmanında kalabilir)
- [ ] **Şema Sözleşmesi:** Tek iş / tek görev JSON Schema Draft 2020-12 (`input.schema.json`, `output.schema.json`)
- [ ] **SP05 & SP08:** Deterministik `pytest` kabul testleri ve tekrarlanabilir paketleme