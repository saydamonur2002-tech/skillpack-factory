**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` (`PAT-260`) → `Veri` / `Matematik` / `Ofis` · **Görev Aralığı:** `11.1`–`11.15` (15 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (15 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 11.1 | Gelir-gider takibi | Python `decimal` (`PSF-2.0`) + düz metin yevmiye ayrıştırıcı (`MIT`) | **Ledger (**`ledger-cli`**)** (`BSD-3-Clause`, 2003 John Wiegley C++ düz metin çift taraflı muhasebe klasiği) |
| 11.2 | Bütçe oluşturma | **Ledger** periyodik bütçe kuralları (`BSD-3-Clause`), `openpyxl` (`MIT`) | **sc** (Public Domain, 1981 tablo bütçe modeli) |
| 11.3 | Muhasebe işlemleri | **Ledger** (`BSD-3-Clause`) | **Apache OFBiz Accounting** (`Apache-2.0`, 2001 açık kaynak kurumsal muhasebe/ERP klasiği) |
| 11.4 | Fatura oluşturma | **factur-x** (`BSD-3-Clause`, EN 16931 / UBL e-fatura) + **Typst** (`Apache-2.0`) | **xmlsec1 (**`libxmlsec`**)** (`MIT`, 2002 Aleksey Sanin UBL/XML dijital imzalama C klasiği) |
| 11.5 | Stok yönetimi | **InvenTree** (`MIT`, Python açık kaynak stok, depo, parça ve sapma yönetimi) | **Apache OFBiz Inventory** (`Apache-2.0`, 2001) |
| 11.6 | Sipariş yönetimi | **InvenTree** (`MIT`), **Medusa** (`MIT`) | **Apache OFBiz Order Manager** (`Apache-2.0`, 2001) |
| 11.7 | Maliyet hesaplama | Python `decimal` (`PSF-2.0`) + **InvenTree** BOM ürün ağacı maliyetlendirme (`MIT`) | **Ledger** emtia ve lot birim maliyet muhasebesi (`BSD-3-Clause`, 2003) |
| 11.8 | Nakit akışı hesaplama | **numpy-financial** (`BSD-3-Clause`, NPV/IRR/MIRR/PMT) | **QuantLib** (`BSD-3-Clause`, 2000 C++/Python iskonto ve nakit akışı finans klasiği) |
| 11.9 | Finansal veri analizi | **pandas** (`BSD-3-Clause`, 2008 finansal zaman serisi için doğdu), **statsmodels** (`BSD-3-Clause`) | **TA-Lib** (`BSD-2-Clause`, 1999 Mario Fortier C finansal analiz kütüphanesi), **QuantLib** (`BSD-3-Clause`) |
| 11.10 | Vergi hesaplama | Bölge kodlu (`bolge: ["TR"]`) `decimal` dilim/matrah JSON kural motoru (`MIT` / `PSF-2.0`), **PolicyEngine-core** (`Apache-2.0`) | Deterministik tablo/oran hesaplayıcı (`bc` `BSD-2-Clause` / `Ledger` otomatik vergi kuralları `BSD-3-Clause`) |
| 11.11 | Müşteri yönetimi | **Corteza CRM** (`Apache-2.0`), **Django-CRM** (`BSD-3-Clause`) | **Apache OFBiz Party/SFA** (`Apache-2.0`, 2001), **Roundup** (`MIT`, 2001 müşteri talep takibi) |
| 11.12 | Satış analizi | **DuckDB** (`MIT`) + **pandas** (`BSD-3-Clause`) *(mevcut* `sales-monthly-total` *paketiyle uyumlu)* | **Miller (**`mlr`**)** (`BSD-2-Clause`) |
| 11.13 | Tedarik yönetimi | **InvenTree** tedarikçi modülü (`MIT`), **OR-Tools** ağ akışı (`Apache-2.0`) | **Apache OFBiz Procurement** (`Apache-2.0`, 2001) |
| 11.14 | Üretim planlama | **frePPLe** (`MIT`, sonlu kapasite üretim çizelgeleme C++/Python motoru), **OR-Tools CP-SAT** (`Apache-2.0`) | **HiGHS** (`MIT`, MRP doğrusal programlama) |
| 11.15 | Kaynak planlama | **Timefold / OptaPlanner** (`Apache-2.0`, vardiya ve kapasite kısıt çözücü), **OR-Tools** (`Apache-2.0`) | **Apache OFBiz ERP** (`Apache-2.0`, 2001) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 15 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu