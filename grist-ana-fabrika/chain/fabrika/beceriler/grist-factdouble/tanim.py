"""grist-factdouble: fabrika tanımı."""
AD = 'grist-factdouble'
SURUM = '2.1.0'
ACIKLAMA = "Grist FACTDOUBLE hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the 'double factorial' of a number. Bir değer için Grist FACTDOUBLE sonucu gerektiğinde seçilir."
GOVDE = "## Görev\n\nGrist hesap işlevi `FACTDOUBLE` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the 'double factorial' of a number.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz."
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi': 'Argüman türleri bu örnekteki gibidir: `{"value":6}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'value': 6}, 'expected': 48}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'value': 7}, 'expected': 105}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-3', 'input': {'value': 3}, 'expected': 3}, {'id': 'ornek-4', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-4', 'input': {'value': 4}, 'expected': 8}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'value': 6, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `FACTDOUBLE` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.FACTDOUBLE` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: FACTDOUBLE, operator, reduce.'
OGRETI = 'Sonuç, kaynak `FACTDOUBLE` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/math.py', 'symbol': 'FACTDOUBLE', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.math import FACTDOUBLE as islev\nORNEKLER = {\n    \'ornek-1\': {\'value\': 6},\n    \'ornek-2\': {\'value\': 7},\n    \'ornek-3\': {\'value\': 3},\n    \'ornek-4\': {\'value\': 4},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
