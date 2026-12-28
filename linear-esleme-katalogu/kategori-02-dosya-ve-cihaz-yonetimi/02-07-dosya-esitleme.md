**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Sistem` (`PAT-253`) · **Kategori:** `2. Dosya ve Cihaz Yönetimi`
**Görev:** `2.7` — **Dosya eşitleme**

## Doğrulanmış Açık Kaynak Eşlemesi (`SP03`)

| Katman | Doğrulanmış Eşleme ve Lisans |
| -- | -- |
| **SkillPack İçi İzinli Çekirdek (**`SP03` **Uyumlu)** | **openrsync** (`ISC`, OpenBSD temiz-oda rsync uygulaması) |
| **40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması** | **openrsync** (`ISC`, 2019; GNU rsync GPLv3 yerine), dış ortamda **Syncthing** (`MPL-2.0`) |

## Doğrulama ve Paketleme Kapıları (`SKILLPACK_STANDARDI-v3.0.0.md`)

- [ ] **SP03 Lisans Kapısı (§4.4 / §4.6):** Paket içine (`scope: "skill"`) yalnız izinli lisanslı (`MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0`, `Python-2.0`) bileşenlerin sabit commit/sürüm tam lisans metniyle alınması (`GPL`/`LGPL`/`AGPL` doğrudan gömülmez; yalnız §4.6 ortam katmanında kalabilir)
- [ ] **Şema Sözleşmesi:** Tek iş / tek görev JSON Schema Draft 2020-12 (`input.schema.json`, `output.schema.json`)
- [ ] **SP05 & SP08:** Deterministik `pytest` kabul testleri ve tekrarlanabilir paketleme

### Üretim kabul kanıtı — 27 Aralık 2026

`file-sync-plan` ile SHA-256 bağlantılı kopyalama, mevcut hedefi ve hedefe özgü dosyaları koruma zinciri, sentetik geçici dosyalar kullanılarak doğrulandı. [GitHub Actions Linux Runner zincir koşusu #52083470846](<https://github.com/saydamonur2002-tech/skillpack-factory/actions/runs/52083470846>) tüm sekiz parçayı başarıyla tamamladı. Ortam adaptörü `factory/category-02-production` dalında (`890c2f6e`); kategori PR incelemesi ve kapsamın nihai kabulü bekleniyor.