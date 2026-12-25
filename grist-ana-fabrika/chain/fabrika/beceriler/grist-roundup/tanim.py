"""grist-roundup: fabrika tanımı."""
AD = 'grist-roundup'
SURUM = '2.1.0'
ACIKLAMA = 'Grist ROUNDUP hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Rounds a number to a certain number of decimal places, always rounding up away from zero. Bir değer için Grist ROUNDUP sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `ROUNDUP` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Rounds a number to a certain number of decimal places, always rounding up away from zero.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': 'number'}, 'places': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-sayi-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi-sayi': 'Argüman türleri bu örnekteki gibidir: `{"places":0,"value":3.2}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'places': 0, 'value': 3.2}, 'expected': 4}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'places': 0, 'value': 76.9}, 'expected': 77}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-3', 'input': {'places': 3, 'value': 3.14159}, 'expected': 3.142}, {'id': 'ornek-4', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-4', 'input': {'places': 1, 'value': -3.14159}, 'expected': -3.2}, {'id': 'ornek-5', 'case': 'typical', 'covers': ['tur-sayi-sayi'], 'oracle': 'upstream:ornek-5', 'input': {'places': -2, 'value': 31415.92654}, 'expected': 31500}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'places': 0, 'value': 3.2, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'places': 0}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `ROUNDUP` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.ROUNDUP` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: ROUNDUP, _math, _round_away_from_zero.'
OGRETI = 'Sonuç, kaynak `ROUNDUP` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/math.py', 'symbol': 'ROUNDUP', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.math import ROUNDUP as islev\nORNEKLER = {\n    \'ornek-1\': {\'places\': 0, \'value\': 3.2},\n    \'ornek-2\': {\'places\': 0, \'value\': 76.9},\n    \'ornek-3\': {\'places\': 3, \'value\': 3.14159},\n    \'ornek-4\': {\'places\': 1, \'value\': -3.14159},\n    \'ornek-5\': {\'places\': -2, \'value\': 31415.92654},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
