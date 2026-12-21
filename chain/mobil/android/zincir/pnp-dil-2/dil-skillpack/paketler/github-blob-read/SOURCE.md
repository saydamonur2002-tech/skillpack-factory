# Kaynak

Özgün Skillpack uygulaması. Çalışan sembol: perform, tool/main.py.

HTTP istemcisi: CPython standart kütüphanesi `urllib.request` (github.com/python/cpython, PSF-2.0), çalışma ortamının Python'u ile gelir; pakete kopyalanmadı. Seçim gerekçesi: requests ve httpx certifi (MPL-2.0) ister, PyGithub LGPL-3.0'dır; ikisi de §4 izin listesinde yok. urllib3 (MIT) uygun ama ek bağımlılık ve vekil kodu ister.

## Standartla ilişki

§6'nın ikinci paragrafı üretim ve doğrulama ortamını düzenler: orada ağ kapalıdır. Bu yüzden vektörler `recorded_response` ile ağsız koşar ve SHA-256 ile bağlı paket verisinden gelir. §6'nın son maddesine göre kayıtlı yanıtla alınan sonuç gerçek dış kaynak koşusunun yerine geçmez; gerçek GitHub koşusu ayrı kanıttır.

Açık noktalar:

- §1 tanımı paketi "yerel ve ağsız çalıştırılabilen" diye anar. Paket kayıtlı yanıtla ağsız çalışır; asıl işi (canlı okuma) ağ ister.
- §6 birinci paragraf: dış veri örtük girdi olamaz. Hangi blob'un okunacağı açık girdidir ve içerik blob kimliğine bağlıdır; erişim ve hata durumu ise dış duruma bağlıdır.
- Canlı çağrı vekil ve sertifika için çalışma ortamının ayarlarını kullanır.
