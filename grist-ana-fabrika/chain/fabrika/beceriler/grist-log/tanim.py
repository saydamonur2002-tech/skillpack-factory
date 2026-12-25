"""grist-log: fabrika tanımı."""
AD = 'grist-log'
SURUM = '2.1.0'
ACIKLAMA = 'Grist LOG hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the the logarithm of a number given a base. Bir değer için Grist LOG sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `LOG` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the the logarithm of a number given a base.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': 'number'}, 'base': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-sayi-sayi', 'tur-sayi-yok']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi-yok': 'Argüman türleri bu örnekteki gibidir: `{"value":10}`.', 'tur-sayi-sayi': 'Argüman türleri bu örnekteki gibidir: `{"base":2,"value":8}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi-yok'], 'oracle': 'upstream:ornek-1', 'input': {'value': 10}, 'expected': 1.0}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'base': 2, 'value': 8}, 'expected': 3.0}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-3', 'input': {'base': 2.7182818, 'value': 86}, 'expected': 4.454347342888286}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'value': 10, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `LOG` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.LOG` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: LOG, _math.'
OGRETI = 'Sonuç, kaynak `LOG` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/math.py', 'symbol': 'LOG', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.math import LOG as islev\nORNEKLER = {\n    \'ornek-1\': {\'value\': 10},\n    \'ornek-2\': {\'base\': 2, \'value\': 8},\n    \'ornek-3\': {\'base\': 2.7182818, \'value\': 86},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
