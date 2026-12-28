**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Matematik` (`PAT-256`) · **Görev Aralığı:** `5.1`–`5.15` (15 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (15 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 5.1 | Temel aritmetik | Python `decimal` & `fractions` (`PSF-2.0`, kayıpsız ondalık/kesir) | **OpenBSD** `dc` **& Gavin Howard** `bc` (`BSD-3-Clause` / `BSD-2-Clause`, 1975 keyfi duyarlıklı aritmetik) |
| 5.2 | Cebirsel işlemler | **SymPy** (`BSD-3-Clause`) | **REDUCE CAS** (`BSD-2-Clause`, 1968 Anthony C. Hearn — 2008'de BSD ile açılan 40+ yıllık cebir sistemi) |
| 5.3 | Denklem çözme | **SymPy** (`BSD-3-Clause`), `scipy.optimize` (`BSD-3-Clause`) | **MINPACK** (`BSD-3-Clause` benzeri, 1980 Argonne Lab) & **SUNDIALS KINSOL** (`BSD-3-Clause`, LLNL) |
| 5.4 | Geometrik hesaplama | **Shapely** (`BSD-3-Clause`), `trimesh` (`MIT`), `SymPy.geometry` (`BSD-3-Clause`) | **Qhull** (`Qhull` BSD-tarzı izinli, 1993 konveks zarf, Delaunay ve Voronoi C klasiği) |
| 5.5 | Matris işlemleri | **NumPy** (`BSD-3-Clause`), **OpenBLAS** (`BSD-3-Clause`) | **BLAS & LAPACK** (`BSD-3-Clause`, 1979–1992 Netlib doğrusal cebir standardı) |
| 5.6 | İstatistiksel hesaplama | **statsmodels** (`BSD-3-Clause`), `scipy.stats` (`BSD-3-Clause`), Python `statistics` (`PSF-2.0`) | **Cephes Mathematical Library** (`BSD` açık izinli, 1984 Stephen Moshier C özel istatistik fonksiyonları) |
| 5.7 | Olasılık hesaplama | `scipy.stats` (`BSD-3-Clause`), **PyMC** (`Apache-2.0`) | **Netlib CDFLIB / RANLIB** (Public Domain, 1990'lar kümülatif olasılık dağılım C/Fortran rutinleri) |
| 5.8 | Kombinasyon ve permütasyon | Python `itertools` / `math.comb` / `math.perm` (`PSF-2.0`), `SymPy` (`BSD-3-Clause`) | **NetworkX** (`BSD-3-Clause`), Knuth **Stanford GraphBase** geleneği |
| 5.9 | Sayısal analiz | **SciPy** (`BSD-3-Clause`), **pocketfft** (`BSD-3-Clause`, FFTW GPL yerine) | **QUADPACK & ODEPACK** (Public Domain, 1983 Netlib sayısal integrasyon ve ODE çözücüleri) |
| 5.10 | Sembolik matematik | **SymPy** (`BSD-3-Clause`), **SymEngine** (`MIT`, hızlı C++ sembolik çekirdek) | **REDUCE** (`BSD-2-Clause`, 1968–2008) |
| 5.11 | Optimizasyon | **HiGHS** (`MIT`, LP/MIP çözücü — GLPK GPL yerine), **CVXPY** (`Apache-2.0`), **OR-Tools** (`Apache-2.0`) | **L-BFGS-B** (`BSD-3-Clause`, 1997 Nocedal & Zhu kısıtlı optimizasyon klasiği), **SCS** (`MIT`) |
| 5.12 | Birim dönüştürme | **Pint** (`BSD-3-Clause`, saf Python boyut ve birim analizi) | **FreeBSD / OpenBSD** `units(1)` (`BSD-2-Clause` / `BSD-3-Clause`, 1979 Bell Labs V7 Unix `units` karşılığı) |
| 5.13 | Grafik çizme | **matplotlib** (`PSF-2.0` türevi), [**Plotly.py**](<http://Plotly.py>) (`MIT`) | **xgraph** (`BSD`, 1989 David Harrison UC Berkeley bitmiş X11 bilimsel fonksiyon/veri çizici) |
| 5.14 | Simülasyon | **SimPy** (`MIT`, ayrık olay simülasyonu), `scipy.integrate` (`BSD-3-Clause`) | **SUNDIALS CVODE / IDA** (`BSD-3-Clause`, LLNL sürekli zamanlı dinamik simülasyon C paketi) |
| 5.15 | Mantıksal çıkarım | **Z3 (**`z3-solver`**)** (`MIT`), **Clingo (Potassco ASP)** (`MIT`), **PySAT** (`MIT`) | **MiniSat** (`MIT`, 2003 Eén & Sörensson 2000 satır C++ SAT klasiği), **Otter** (Public Domain, 1988 Argonne teorem ispatlayıcı) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 15 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu