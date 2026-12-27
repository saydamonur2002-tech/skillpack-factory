**Proje:** `P-PAT-6` — SkillPack v3.0.0 — Açık Lisanslı Linux Eşleme Kataloğu
**Koordinatör Alanı:** `Sistem` (`PAT-253`) · **Görev Aralığı:** `15.1`–`15.14` (14 görev)

> [!NOTE]
> `SKILLPACK_STANDARDI-v3.0.0.md` (§4.4 ve Ek A) uyarınca paket içine (`scope: "skill"`) alınan üçüncü taraf kod/bileşenler yalnız `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`, `PSF-2.0` ve `Python-2.0` lisanslarını taşıyabilir (`GPL`/`LGPL`/`AGPL` yalnız §4.6 sistem/ortam katmanında kalabilir).

## Kategori Görev Eşleme Tablosu (14 Görev)

| \# | Görev | SkillPack İçi İzinli Çekirdek (`SP03` Uyumlu) | 40 Yıllık Klasik / Bitmiş Linux & Unix Uygulaması |
| -- | -- | -- | -- |
| 15.1 | Ağ bağlantısı yönetimi | **pyroute2** (`Apache-2.0` dalı, saf Python Linux Netlink IP/rota yöneticisi) | **wpa_supplicant** (`BSD-3-Clause`, 2003 Jouni Malinen), **dhcpcd** (`BSD-2-Clause`) |
| 15.2 | Ağ tanılama | **dnspython** (`ISC`), **dpkt** (`BSD-3-Clause`, paket ayrıştırma — Scapy GPLv2 yerine) | **Mike Muuss** `ping` (Public Domain, 1983), **Van Jacobson** `traceroute` (`BSD-3-Clause`, 1988), **OpenBSD** `nc` (`BSD-3-Clause`) |
| 15.3 | Ağ trafiği izleme | **libpcap** (`BSD-3-Clause`) + **dpkt** (`BSD-3-Clause`) | **tcpdump** (`BSD-3-Clause`, 1988 LBNL), **Zeek (eski Bro)** (`BSD-3-Clause`, 1995 Vern Paxson), **pktstat** (`BSD-3-Clause`) |
| 15.4 | Uzak masaüstü yönetimi | **FreeRDP** (`Apache-2.0`), **Apache Guacamole** (`Apache-2.0`), **wayvnc** (`ISC`) | **OpenSSH X11 yönlendirme** (`BSD` / `ISC`, 1999) |
| 15.5 | Uzak dosya aktarımı | **curl** (`MIT`, SFTP/SCP/HTTPS), **openrsync** (`ISC`) | **OpenSSH (**`sftp` **/** `scp`**)** (`BSD` / `ISC`, 1999), **NetBSD** `tnftp` (`BSD-3-Clause`) |
| 15.6 | Parola yönetimi | **gopass** (`MIT`), `argon2-cffi` (`MIT`) + `cryptography` AES-256-GCM kasa (`Apache-2.0`) | **apg (Automated Password Generator)** (`BSD-3-Clause`, 1999 Adel Mirzazhanov FIPS-181 bitmiş parola klasiği) |
| 15.7 | Kimlik doğrulama | **Authlib** (`BSD-3-Clause`), **PyJWT** (`MIT`), **pyotp** (`MIT`), **python-fido2** (`BSD-2-Clause`) | **MIT Kerberos V (**`krb5`**)** (`MIT`, 1988 Project Athena), **OpenPAM / Linux-PAM** (`BSD-3-Clause`, 1995), **Cyrus SASL** (`BSD-3-Clause`, 1997) |
| 15.8 | Sertifika yönetimi | `cryptography.x509` (`Apache-2.0` / `BSD-3-Clause`), **acme / Certbot** (`Apache-2.0`) | **OpenSSL / LibreSSL** (`Apache-2.0` / `ISC`, 1998), **OpenBSD** `acme-client` (`ISC`) |
| 15.9 | Güvenlik duvarı yönetimi | **pyroute2** `nftables` Netlink JSON API (`Apache-2.0` dalı — GPL `iptables` ikilisi gerekmez) | **OpenBSD PF (**`pfctl`**)** (`ISC`, 2001 Daniel Hartmeier durum bilgili güvenlik duvarı klasiği) |
| 15.10 | Yetkilendirme | **PyCasbin** (`Apache-2.0`, RBAC/ABAC), **Open Policy Agent (OPA)** (`Apache-2.0`) | **sudo** (`ISC`, 1980 SUNY Buffalo → Todd C. Miller) & **OpenBSD** `doas` (`ISC`, 2015) |
| 15.11 | Sistem güvenliği denetimi | **Trivy** (`Apache-2.0`), **osquery** (`Apache-2.0` dalı, SQL ile sistem güvenlik denetimi), **Bandit** (`Apache-2.0`) | **COPS** (1989 Dan Farmer & Gene Spafford açık Unix denetim klasiği) & **4.3BSD** `mtree` (`BSD-3-Clause`, 1989) |
| 15.12 | Zararlı yazılım tespiti | **YARA / YARA-X (**`yara-python`**)** (`BSD-3-Clause`), **capa** (`Apache-2.0`, Mandiant ikili yetenek analizi) | **YARA** (`BSD-3-Clause`, 2008); dış servis olarak ClamAV (GPLv2) |
| 15.13 | Kayıt analizi | **Drain3** (`MIT`, log şablon madenciliği), **DuckDB** (`MIT`) | **lnav (Logfile Navigator)** (`BSD-2-Clause`, 2007 SQL destekli TUI log analizörü), **GoAccess** (`MIT`) |
| 15.14 | Güvenli iletişim | **PyNaCl / libsodium** (`Apache-2.0` / `ISC`), **age** (`BSD-3-Clause`), **minisign** (`ISC`) | **NetPGP** (`BSD-2/3-Clause`, NetBSD temiz-oda OpenPGP — GnuPG GPLv3 yerine), **OpenSSH** (`BSD`/`ISC`) |

## Doğrulama ve Paketleme Kontrol Listesi

- [ ] **SP03 (§4.4 / §4.6):** 14 görevin sabit commit/sürüm tam lisans metinlerinin doğrulanması
- [ ] **SP05:** Her görev için tek iş/tek görev JSON Schema Draft 2020-12 sözleşmeleri ve deterministik `pytest` kabul testleri
- [ ] **SP08:** Tekrarlanabilir SkillPack paketlemesi ve Koordinatör zincir entegrasyonu