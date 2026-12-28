**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` → `Matematik` / `Tasarım` / `Veri` (`PAT-260`) · **Kategori:** `13. Mühendislik ve Bilim`
**Görev:** `13.15` — **Robotik sistem kontrolü**

## Doğrulanmış Açık Kaynak Eşlemesi (`SP03`)

| Katman | Doğrulanmış Eşleme ve Lisans |
| -- | -- |
| **SkillPack İçi İzinli Çekirdek (**`SP03` **Uyumlu)** | **ROS 2 (**`rclpy`**)** (`Apache-2.0`), **Pinocchio** (`BSD-2-Clause`, kinematik/dinamik), **OMPL** (`BSD-3-Clause`) |
| **40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması** | **ROS 1** (`BSD-3-Clause`, 2007 Willow Garage), SkillPack `robot_profile.yaml` bağlayıcısı |

## Doğrulama ve Paketleme Kapıları (`SKILLPACK_STANDARDI-v3.0.0.md`)

- [ ] **SP03 Lisans Kapısı (§4.4 / §4.6):** Paket içine (`scope: "skill"`) yalnız izinli lisanslı (`MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0`, `Python-2.0`) bileşenlerin sabit commit/sürüm tam lisans metniyle alınması (`GPL`/`LGPL`/`AGPL` doğrudan gömülmez; yalnız §4.6 ortam katmanında kalabilir)
- [ ] **Şema Sözleşmesi:** Tek iş / tek görev JSON Schema Draft 2020-12 (`input.schema.json`, `output.schema.json`)
- [ ] **SP05 & SP08:** Deterministik `pytest` kabul testleri ve tekrarlanabilir paketleme