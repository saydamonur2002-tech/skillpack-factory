"""grist-atanh: fabrika tanımı."""
AD = 'grist-atanh'
SURUM = '2.2.0'
ACIKLAMA = 'Grist ATANH hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the inverse hyperbolic tangent of a number. Bir değer için Grist ATANH sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `ATANH` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the inverse hyperbolic tangent of a number.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi': 'Argüman türleri bu örnekteki gibidir: `{"value":0.76159416}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'value': 0.76159416}, 'expected': 1.0000000096297197}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'value': -0.1}, 'expected': -0.10033534773107558}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'value': 0.76159416, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `ATANH` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.ATANH` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: ATANH, _math.'
OGRETI = 'Sonuç, kaynak `ATANH` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/math.py', 'symbol': 'ATANH', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}, {'upstream_path': 'LICENSE.txt', 'role': 'license', 'package_path': 'licenses/grist-core-LICENSE.txt'}, {'upstream_path': 'NOTICE.txt', 'role': 'notice', 'package_path': 'licenses/grist-core-NOTICE.txt'}], 'bilesen': 'grist-core', 'spdx': 'Apache-2.0', 'bildirim': "Skillpack contributors · MIT\nBu pakette üçüncü taraf malzeme vardır: hesap kodu Grist'ten alınmıştır (https://github.com/gristlabs/grist-core commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6, Apache-2.0).\nGrist Software\nCopyright 2014-2022 Grist Labs Inc.\nThis product includes software developed at\nGrist Labs Inc. (https://www.getgrist.com/).\nKopyalanan tanımlar değiştirilmemiştir. Değişmemiş kaynak dosyalar references/upstream/ altında, lisans metni licenses/grist-core-LICENSE.txt, Grist bildirimi licenses/grist-core-NOTICE.txt içindedir.\nOrtam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.math import ATANH as islev\nORNEKLER = {\n    \'ornek-1\': {\'value\': 0.76159416},\n    \'ornek-2\': {\'value\': -0.1},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
