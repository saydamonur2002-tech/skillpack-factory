"""grist-pi: fabrika tanımı."""
AD = 'grist-pi'
SURUM = '3.1.0'
ACIKLAMA = 'Grist PI hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the value of Pi to 14 decimal places. Bir değer için Grist PI sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `PI` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the value of Pi to 14 decimal places.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımlardır; paket bunları ortak `grist-ortak` 1.0.0 dağıtımından (`grist_ortak` modülü) alır, kendi içinde kopyası yoktur.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.\n\n## Önkoşullar\n\nLinux ve Python 3.12; künyenin `runtime.dependencies` alanındaki bağımlılıklar çalışma ortamında kurulu olmalıdır. Hesap kodu bunlardan `grist-ortak` 1.0.0 dağıtımındadır.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': [], 'properties': {}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-argumansiz']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-argumansiz': 'Argüman türleri bu örnekteki gibidir: `{}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-argumansiz'], 'oracle': 'upstream:ornek-1', 'input': {}, 'expected': 3.141592653589793}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'ek_alan': 1}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `PI` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.PI` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = "Kullanılan tanımlar (grist-ortak 1.0.0 içinde): math.py: PI, _math. Dağıtım `grist_ortak-1.0.0-py3-none-any.whl` (SHA-256 `9c6050d11d97965e30158dd51841f93a87cefbdbbca6fd2a6b2ea20ce65b145f`) aynı commit'in kaynak dosyalarından seçilmiş satırlardır: `grist_ortak` modülündeki her bloğun başlığında kaynak dosya ve satır aralığı yazar; blok, references/upstream/ altındaki aynı dosyanın o satırlarıyla aynıdır."
OGRETI = 'Sonuç, kaynak `PI` işlevinin aynı argümanlarla döndürdüğü değerdir.'
EK_BAGIMLILIK = [{'ad': 'grist-ortak', 'surum': '1.0.0', 'dagitim': 'grist_ortak-1.0.0-py3-none-any.whl', 'sha256': '9c6050d11d97965e30158dd51841f93a87cefbdbbca6fd2a6b2ea20ce65b145f', 'spdx': 'Apache-2.0', 'hak_sahibi': 'Grist Software, Copyright 2014-2022 Grist Labs Inc. (Grist bildirimi licenses/grist-core-NOTICE.txt)', 'lisans_dosyasi': 'grist-core-LICENSE.txt'}]
UPSTREAM = {'yerel_kok': '../../kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/math.py', 'symbol': 'PI', 'esleme': 'perform, `grist_ortak` modülünden aldığı işlevi `islev(**girdi)` çağırır. Modüldeki tanımlar kaynak dosyaların satır satır, değiştirilmemiş kopyasıdır; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}, {'upstream_path': 'LICENSE.txt', 'role': 'license', 'package_path': 'licenses/grist-core-LICENSE.txt'}, {'upstream_path': 'NOTICE.txt', 'role': 'notice', 'package_path': 'licenses/grist-core-NOTICE.txt'}], 'tur': 'upstream_direct', 'tur_adi': 'Doğrudan kaynaklı', 'oracle_ortami': "commit çıkarımındaki sandbox/grist dizininde, o commit'in sandbox/requirements.txt bağımlılıkları kurulu Python 3.12 ortamında"}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.math import PI as islev\nORNEKLER = {\n    \'ornek-1\': {},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
