**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Yazılım` (`PAT-258`) · **Görev Aralığı:** `8.1`–`8.18` (18 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (18 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 8.1 | Kaynak kod düzenleme | **LibCST** (`MIT`, kayıpsız AST dönüşümü), **tree-sitter** (`MIT`) | **mg (MicroGnuEmacs)** (Public Domain, 1986 Dave Conroy), **nvi** (`BSD-3-Clause`, 1994) |
| 8.2 | Kod derleme | **LLVM / Clang** (`Apache-2.0`), Python `py_compile` (`PSF-2.0`) | **PCC (Portable C Compiler)** (`BSD-3-Clause`, 1979 Stephen C. Johnson Bell Labs mirası), **cproc + QBE** (`ISC` + `MIT`) |
| 8.3 | Kod yorumlama | **CPython** (`PSF-2.0`), **Lua** (`MIT`, 1993), **QuickJS** (`MIT`, Fabrice Bellard) | **Tcl** (`Tcl` BSD-benzeri, 1988 John Ousterhout), **Jim Tcl** (`BSD-2-Clause`), **Chibi-Scheme** (`BSD-3-Clause`) |
| 8.4 | Hata ayıklama | Python `pdb` / `bdb` (`PSF-2.0`), **LLDB** (`Apache-2.0`, GDB GPLv3 yerine) | **FreeBSD** `truss` **/ OpenBSD** `ktrace` (`BSD-3-Clause`, sistem çağrısı izleme) |
| 8.5 | Otomatik test | **pytest** (`MIT`, SkillPack `SP05` standardı), Python `unittest` (`PSF-2.0`) | **NetBSD/FreeBSD ATF & Kyua** (`BSD-3-Clause`), **NIST Expect** (Public Domain, 1990 Don Libes) |
| 8.6 | Statik kod analizi | **Ruff** (`MIT`), **Bandit** (`Apache-2.0`), Python `ast` (`PSF-2.0`) | **OpenBSD** `lint` (`BSD-3-Clause`, 1978 Stephen C. Johnson C `lint` geleneği), **Clang** `scan-build` (`Apache-2.0`) |
| 8.7 | Bağımlılık yönetimi | **uv** (`MIT` / `Apache-2.0`), `pip-tools` (`BSD-3-Clause`), `packaging` (`BSD-2-Clause`) | **pkgconf** (`ISC`, `pkg-config`'in bağımlılıksız C karşılığı) |
| 8.8 | Sürüm kontrolü | **Dulwich** (`Apache-2.0` dalı, saf Python Git — Git GPLv2 yerine) | **Game of Trees (**`got`**)** (`ISC`, OpenBSD C Git), **Fossil** (`BSD-2-Clause`, 2007), **OpenRCS** (`ISC`, RCS klasiği) |
| 8.9 | Paket oluşturma | Deterministik `zipfile` (`PSF-2.0`, SkillPack `SP08`), **hatchling** (`MIT`), **flit-core** (`BSD-3-Clause`) | **libarchive (**`bsdtar`**)** (`BSD-2-Clause`), **fpm** (`MIT`) |
| 8.10 | API oluşturma | **FastAPI** (`MIT`), **Starlette** (`BSD-3-Clause`), Python `http.server` (`PSF-2.0`) | **libevent (**`evhttp`**)** (`BSD-3-Clause`, 2000 Niels Provos C HTTP/olay motoru), **Kore** (`ISC`) |
| 8.11 | API test etme | **httpx** (`BSD-3-Clause`), **Schemathesis** (`MIT`, JSON Schema/OpenAPI testi) | **ApacheBench (**`ab`**)** (`Apache-2.0`, 1996), **wrk** (`Apache-2.0`), **curl** (`MIT`, 1997) |
| 8.12 | Yazılım dokümantasyonu | **Sphinx** (`BSD-2-Clause`), **MkDocs** (`BSD-2-Clause`), **pdoc** (`MIT`) | **mandoc** (`ISC`, man sayfası derleyici), **Docutils** (`BSD-2-Clause`, 2001) |
| 8.13 | Uygulama dağıtımı | **pyinfra** (`MIT`, Ansible GPLv3 yerine saf Python dağıtım), **Fabric** (`BSD-2-Clause`) | **OpenSSH +** `openrsync` (`BSD` / `ISC`, 1999) |
| 8.14 | Konteyner yönetimi | **Podman / Buildah / Skopeo** (`Apache-2.0`), **runc** (`Apache-2.0`), `skillchain/kafes.py` (`MIT`) | **nsjail** (`Apache-2.0`, Linux ad alanı/seccomp kafesi, FreeBSD `jail` geleneği) |
| 8.15 | Sanal makine yönetimi | **AWS Firecracker** (`Apache-2.0`, KVM mikro-VM), **Cloud Hypervisor** (`Apache-2.0`) | **bhyve** (`BSD-2-Clause`, BSD hipervizörü) |
| 8.16 | Otomasyon betiği oluşturma | Python 3.12 (`PSF-2.0`), **Invoke** (`BSD-2-Clause`), **pexpect** (`ISC`) | **Expect** (Public Domain, 1990 NIST etkileşimli terminal otomasyonu) |
| 8.17 | İş akışı tasarlama | **skillchain** (`MIT`), **Prefect** (`Apache-2.0`), **Apache Airflow** (`Apache-2.0`) | **bmake (4.4BSD make)** (`BSD-3-Clause`), **D.J. Bernstein** `redo` (Public Domain / `Apache-2.0`) |
| 8.18 | Kod şablonlama | **Cookiecutter** (`BSD-3-Clause`), **Copier** (`MIT`), **Jinja2** (`BSD-3-Clause`) | **OpenBSD** `m4` (`BSD-3-Clause`, 1977 K&R) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 18 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu