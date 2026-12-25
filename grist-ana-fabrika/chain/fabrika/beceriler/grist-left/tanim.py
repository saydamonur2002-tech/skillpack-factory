"""grist-left: fabrika tanımı."""
AD = 'grist-left'
SURUM = '2.1.0'
ACIKLAMA = 'Grist LEFT hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns a substring of length num_chars from the beginning of the given string. If num_chars is omitted, it is assumed to be 1. Same as `string[:num_chars]`. Bir değer için Grist LEFT sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `LEFT` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns a substring of length num_chars from the beginning of the given string. If num_chars is omitted, it is assumed to be 1. Same as `string[:num_chars]`.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['string'], 'properties': {'string': {'type': 'string'}, 'num_chars': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'string'}
GOMULU = []
BOLUMLER = ['tur-metin-sayi', 'tur-metin-yok']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-metin-sayi': 'Argüman türleri bu örnekteki gibidir: `{"num_chars":4,"string":"Sale Price"}`.', 'tur-metin-yok': 'Argüman türleri bu örnekteki gibidir: `{"string":"Swededn"}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-metin-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'num_chars': 4, 'string': 'Sale Price'}, 'expected': 'Sale'}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-metin-yok'], 'oracle': 'upstream:ornek-2', 'input': {'string': 'Swededn'}, 'expected': 'S'}, {'id': 'ornek-3', 'case': 'invalid', 'oracle': 'upstream:ornek-3', 'input': {'num_chars': -1, 'string': 'Text'}}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'num_chars': 4, 'string': 'Sale Price', 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'num_chars': 4}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `LEFT` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.text.LEFT` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: text.py: LEFT.'
OGRETI = 'Sonuç, kaynak `LEFT` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/text.py', 'symbol': 'LEFT', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/text.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.text import LEFT as islev\nORNEKLER = {\n    \'ornek-1\': {\'num_chars\': 4, \'string\': \'Sale Price\'},\n    \'ornek-2\': {\'string\': \'Swededn\'},\n    \'ornek-3\': {\'num_chars\': -1, \'string\': \'Text\'},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
