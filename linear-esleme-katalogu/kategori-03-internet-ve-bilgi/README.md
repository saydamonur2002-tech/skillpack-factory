**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `İnternet` (`PAT-254`) · **Görev Aralığı:** `3.1`–`3.14` (14 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (14 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 3.1 | İnternet tarama | `httpx` (`BSD-3-Clause`), **Playwright** (`Apache-2.0`), **litehtml** (`BSD-3-Clause`) | **w3m** (`MIT`, 1995 Akinori Ito terminal tarayıcı), **NetSurf** `hubbub`**/**`libdom` (`MIT`), **curl** (`MIT`, 1997) |
| 3.2 | Bilgi arama | **Whoosh** (`BSD-2-Clause`, saf Python tam metin), **Tantivy** (`MIT`) | **Apache Lucene** (`Apache-2.0`, 1999 Doug Cutting) |
| 3.3 | Kaynak doğrulama | **dnspython** (`ISC`), `cryptography` TLS/X.509 (`Apache-2.0` / `BSD-3-Clause`) | **NLnet Labs** `ldns` **/** `drill` (`BSD-3-Clause`, DNSSEC doğrulama), **OpenBSD** `signify` (`ISC`) |
| 3.4 | Akademik araştırma | **habanero** (Crossref, `MIT`), `arxiv.py` (`MIT`), `pybtex` (`MIT`) | **JabRef** (`MIT`), **YAZ** (`BSD-3-Clause`, 1995 akademik katalog istemcisi) |
| 3.5 | İnternet sayfasından veri çıkarma | **trafilatura** (`Apache-2.0`), **Scrapy** (`BSD-3-Clause`), **BeautifulSoup4** (`MIT`), **lexbor** (`Apache-2.0`) | **Google** `gumbo-parser` (`Apache-2.0`, 2013 bitmiş/arşivlenmiş saf C99 HTML5 ayrıştırıcı) |
| 3.6 | Haber takibi | **trafilatura** (`Apache-2.0`) + **feedparser** (`BSD-2-Clause`) | **sfeed** (`ISC`, suckless C haber/akış ayrıştırıcı, sıfır dış bağımlılık) |
| 3.7 | RSS takibi | **feedparser** (`BSD-2-Clause`, 2002 Mark Pilgrim) | **sfeed +** `sfeed_curses` (`ISC`, klasik Unix dosya/boru tabanlı RSS okuyucu) |
| 3.8 | İçerik arşivleme | **warcio** (`Apache-2.0`, ISO 28500 WARC), **ArchiveBox** (`MIT`), **monolith** (`CC0-1.0`) | **FreeBSD** `fetch` **(**`libfetch`**)** (`BSD-3-Clause`, 1998) |
| 3.9 | İnternet sayfası karşılaştırma | `lxml.html.diff` (`BSD-3-Clause`), `difflib` (`PSF-2.0`) | **urlwatch** (`BSD-3-Clause`, 2008 Thomas Perl sayfa değişim izleme klasiği) |
| 3.10 | Açık veri kümelerine erişme | **frictionless-py** (`MIT`), **ckanapi** (`MIT`), **PyArrow** (`Apache-2.0`) | **curl** (`MIT`, 1997) + **jq** (`MIT`, 2012 C JSON filtreleyici) |
| 3.11 | Kamusal kayıtlarda arama | `python-whois` (`MIT`), RDAP JSON istemcisi (`MIT`), `skillchain/servis.py` izinli adaptör | **4.3BSD / OpenBSD** `whois` (`BSD-3-Clause`, 1980'ler sicil sorgulayıcı) |
| 3.12 | Kütüphane kataloglarında arama | **PyMARC** (`BSD-2-Clause`, 2005 MARC21 kütüphane kaydı işleyici) | **Index Data YAZ** (`BSD-3-Clause`, 1995 Z39.50 / SRU dünya kütüphaneleri C protokol kütüphanesi) |
| 3.13 | Bilgi sınıflandırma | **scikit-learn** (`BSD-3-Clause`), **fastText** (`MIT`) | **LIBLINEAR** (`BSD-3-Clause`, 2007 Chih-Jen Lin yüksek boyutlu metin sınıflandırıcı) |
| 3.14 | Kaynak güvenilirliği değerlendirme | `trafilatura` üstveri çıkarımı (`Apache-2.0`) + kural tabanlı puanlayıcı (`MIT`) | **Apache SpamAssassin** (`Apache-2.0`, 2001 ağırlıklı kural ve itibar puanlama motoru) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 14 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu