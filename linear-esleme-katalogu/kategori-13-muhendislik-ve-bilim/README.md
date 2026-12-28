**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Diğer görevler` (`PAT-260`) → `Matematik` / `Tasarım` / `Veri` · **Görev Aralığı:** `13.1`–`13.16` (16 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (16 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 13.1 | Bilimsel hesaplama | **NumPy / SciPy** (`BSD-3-Clause`) | **Yorick** (`BSD-3-Clause`, 1995 Dave Munro LLNL C bilimsel hesaplama dili), **Netlib LAPACK** (`BSD-3-Clause`) |
| 13.2 | Fizik simülasyonu | **MuJoCo** (`Apache-2.0`), **Project Chrono (**`pychrono`**)** (`BSD-3-Clause`) | **ODE** (`BSD-3-Clause` dalı, 2001), **Box2D** (`MIT`, 2007 Erin Catto) |
| 13.3 | Kimyasal modelleme | **RDKit** (`BSD-3-Clause`, 2000 cheminformatics standardı), **Cantera** (`BSD-3-Clause`, kimyasal kinetik) | **Cantera** (`BSD-3-Clause`, 2001 Caltech Dave Goodwin) |
| 13.4 | Moleküler modelleme | **Pymatgen** (`MIT`), **Avogadro 2 (**`avogadrolibs`**)** (`BSD-3-Clause`), **cclib** (`BSD-3-Clause`) | **PyMOL açık kaynak çekirdeği** (`BSD`-benzeri CMU/Python izinli lisans, 2000 Warren DeLano) |
| 13.5 | Elektronik devre tasarlama | **Schemdraw** (`MIT`, devre şeması SVG), **kiutils** (`MIT`, KiCad şema/PCB dosya işleyici) | **Magic VLSI** (`MIT` / `BSD`, 1983 John Ousterhout UC Berkeley 43 yıllık tümleşik devre tasarım klasiği) |
| 13.6 | Devre simülasyonu | **ngspice** (`BSD-3-Clause`, paylaşımlı kütüphane / CLI sarmalayıcı) | **UC Berkeley SPICE 3f5** (`BSD`, 1989–1993 bitmiş orijinal C elektronik devre simülatörü), **IRSIM** (`MIT`/`BSD`, 1989) |
| 13.7 | Mekanik tasarım | **manifold3d** (`Apache-2.0`), **ezdxf** (`MIT`), **build123d / CadQuery** (`Apache-2.0`) | **Xfig** (`MIT`, 1985 2B mekanik/teknik çizim) |
| 13.8 | Yapısal analiz | **PyNite** (`MIT`, saf Python 3B yapısal FEM), **scikit-fem** (`BSD-3-Clause`) | **SfePy** (`BSD-3-Clause`, 2006 sonlu elemanlar), **OpenSees** (1997 UC Berkeley yapı/deprem analizi) |
| 13.9 | Akışkan simülasyonu | **PyFR** (`BSD-3-Clause`, yüksek mertebeli CFD), **PhiFlow** (`MIT`) | **Clawpack** (`BSD-3-Clause`, 1994 Randall LeVeque hiperbolik PDE ve akışkan dinamiği klasiği) |
| 13.10 | Isı transferi hesaplama | **ht** (`MIT`, Caleb Bell ısı transferi kütüphanesi), **CoolProp** (`MIT`, termofiziksel özellikler) | **NIST FiPy** (Public Domain, 2005 NIST sonlu hacim ısı/difüzyon PDE çözücüsü) |
| 13.11 | Mimari modelleme | **COMPAS Framework** (`MIT`, ETH Zürich hesaplamalı mimari tasarım), **ezdxf** (`MIT`) | **Radiance** (`BSD`-benzeri LBNL açık lisansı, 1985 Greg Ward mimari aydınlatma ve gün ışığı simülatörü) |
| 13.12 | Üç boyutlu baskı hazırlama | **trimesh** (`MIT`), **lib3mf** (`BSD-2-Clause`), **Mandoline** (`MIT`, saf Python STL→G-code dilimleyici) | **gcodeparser** (`MIT`) + **trimesh** kesit dilimleyici (`MIT`) *(Cura/PrusaSlicer AGPL'dir)* |
| 13.13 | Ölçüm verisi analizi | **uncertainties** (`BSD-3-Clause`, hata yayılımı), **lmfit** (`BSD-3-Clause`), **h5py** (`BSD-3-Clause`) | **NCSA HDF5** (`BSD-3-Clause`, 1988 bilimsel ölçüm verisi saklama standardı) |
| 13.14 | Laboratuvar verisi yönetimi | **PyVISA + pyvisa-py** (`MIT`, saf Python GPIB/USB/Serial cihaz okuma), **h5py** (`BSD-3-Clause`) | **EPICS** (`EPICS` BSD-uyumlu açık lisans, 1988 Argonne & Los Alamos Lab kontrol ve veri standardı) |
| 13.15 | Robotik sistem kontrolü | **ROS 2 (**`rclpy`**)** (`Apache-2.0`), **Pinocchio** (`BSD-2-Clause`, kinematik/dinamik), **OMPL** (`BSD-3-Clause`) | **ROS 1** (`BSD-3-Clause`, 2007 Willow Garage), SkillPack `robot_profile.yaml` bağlayıcısı |
| 13.16 | Coğrafi veri analizi | **GeoPandas** (`BSD-3-Clause`), **PySAL** (`BSD-3-Clause`), **Rasterio** (`BSD-3-Clause`) | **GDAL** (`MIT`, 1998 Frank Warmerdam) & **USGS PROJ** (`MIT`, 1980'ler kartografik projeksiyon klasiği) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 16 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu