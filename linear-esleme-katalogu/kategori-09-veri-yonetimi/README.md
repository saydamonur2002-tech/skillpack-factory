**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Veri` (`PAT-259`) · **Görev Aralığı:** `9.1`–`9.15` (15 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (15 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 9.1 | Veri toplama | **dlt (data load tool)** (`Apache-2.0`), **Scrapy** (`BSD-3-Clause`), `httpx` (`BSD-3-Clause`) | **curl** (`MIT`, 1997), **OpenBSD** `ftp` (`BSD-3-Clause`) |
| 9.2 | Veri temizleme | **Polars** (`MIT`), **pandas** (`BSD-3-Clause`), **ftfy** (`Apache-2.0`, bozuk Unicode onarımı) | **OpenRefine** (`BSD-3-Clause`, 2010 Freebase Gridworks veri temizleme klasiği), **One True Awk / BSD** `sed` (`MIT` / `BSD`) |
| 9.3 | Veri ayrıştırma | **Pydantic** (`MIT`), **orjson** (`MIT` / `Apache-2.0`), **Lark** (`MIT`, EBNF ayrıştırıcı) | **Berkeley Yacc (**`byacc`**)** (Public Domain, 1989) + **flex** (`BSD-2-Clause`, 1987), **jq** (`MIT`) |
| 9.4 | Veri doğrulama | **jsonschema** (`MIT`, Draft 2020-12), **Pandera** (`MIT`), **Cerberus** (`ISC`) | **libxml2 (**`xmllint`**)** (`MIT`, 1999 Daniel Veillard şema doğrulama klasiği) |
| 9.5 | Veri dönüştürme | **DuckDB** (`MIT`), **PyArrow** (`Apache-2.0`), **Miller (**`mlr`**)** (`BSD-2-Clause`) | **libxslt (**`xsltproc`**)** (`MIT`, 2001), **Miller (**`mlr`**)** (`BSD-2-Clause`) |
| 9.6 | Veri eşleştirme | **Splink** (`MIT`, olasılıksal varlık eşleştirme), **RapidFuzz** (`MIT`), **recordlinkage** (`BSD-3-Clause`) | **Version 7 Unix / OpenBSD** `join(1)` (`BSD-3-Clause`, 1979 ilişkisel tablo eşleştirici) |
| 9.7 | Veri tabanı oluşturma | **SQLite (**`sqlite3`**)** (Public Domain / `PSF-2.0`, 2000), **DuckDB** (`MIT`) | **PostgreSQL** (`PostgreSQL` BSD-eşdeğeri, **1986 UC Berkeley POSTGRES** — 40 yıllık klasik), **4.4BSD** `db(3)` **(BDB 1.85)** (`BSD-3-Clause`, 1991) |
| 9.8 | Veri tabanı sorgulama | **DuckDB** (`MIT`), **SQLGlot** (`MIT`, saf Python SQL ayrıştırıcı ve sorgu motoru) | **psql** (`PostgreSQL`), **textql** (`MIT`, CSV/TSV üzerinde SQL) |
| 9.9 | Veri tabanı yönetimi | **SQLAlchemy** (`MIT`) + **Alembic** (`MIT`), **litecli / pgcli** (`BSD-3-Clause`) | **Adminer** (`Apache-2.0` dalı, 2007 tek dosya VT yönetim aracı) |
| 9.10 | Veri kümeleme | **scikit-learn** (`BSD-3-Clause`), `scipy.cluster` (`BSD-3-Clause`) | **VLFeat** (`BSD-2-Clause`, 2007 Oxford/UCLA C kümeleme kütüphanesi) |
| 9.11 | Veri görselleştirme | **Altair / Vega-Lite** (`BSD-3-Clause`), **Apache ECharts** (`Apache-2.0`), **Seaborn** (`BSD-3-Clause`) | **Apache Superset** (`Apache-2.0`), **xgraph** (`BSD`, 1989) |
| 9.12 | Veri madenciliği | **mlxtend** (`BSD-3-Clause`, Apriori / FP-Growth), **LightGBM** (`MIT`), **XGBoost** (`Apache-2.0`) | **LIBSVM & LIBLINEAR** (`BSD-3-Clause`, 2000 Chang & Lin klasik C++ veri madenciliği paketleri) |
| 9.13 | Veri anonimleştirme | **Microsoft Presidio** (`MIT`), **OpenDP** (`MIT`), `skillchain/redact.py` (`MIT`) | **ARX Data Anonymization Tool** (`Apache-2.0`, k-anonimlik / l-çeşitlilik klasik aracı) |
| 9.14 | Veri aktarımı | **Apache Arrow Flight** (`Apache-2.0`), **dlt** (`Apache-2.0`) | **openrsync** (`ISC`), **Apache NiFi** (`Apache-2.0`), **OpenBSD** `nc` (`BSD-3-Clause`) |
| 9.15 | Veri bütünlüğü denetimi | Python `hashlib` SHA-256 + **rfc8785** JCS (`Apache-2.0`), **Great Expectations** (`Apache-2.0`) | **4.3BSD-Reno** `mtree(8)` (`BSD-3-Clause`, 1989 dizin ve veri bütünlüğü kriptografik denetim klasiği) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 15 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu