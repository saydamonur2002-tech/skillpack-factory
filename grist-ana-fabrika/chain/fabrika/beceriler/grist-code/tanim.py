"""grist-code: fabrika tanımı."""
AD = 'grist-code'
SURUM = '2.1.0'
ACIKLAMA = 'Grist CODE hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the numeric Unicode map value of the first character in the string provided. Same as `ord(string[0])`. Bir değer için Grist CODE sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `CODE` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the numeric Unicode map value of the first character in the string provided. Same as `ord(string[0])`.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['string'], 'properties': {'string': {'type': 'string'}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-metin']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-metin': 'Argüman türleri bu örnekteki gibidir: `{"string":"A"}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-1', 'input': {'string': 'A'}, 'expected': 65}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-2', 'input': {'string': '!'}, 'expected': 33}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-3', 'input': {'string': '!A'}, 'expected': 33}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'string': 'A', 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `CODE` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.text.CODE` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: text.py: CODE.'
OGRETI = 'Sonuç, kaynak `CODE` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/text.py', 'symbol': 'CODE', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/text.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.text import CODE as islev\nORNEKLER = {\n    \'ornek-1\': {\'string\': \'A\'},\n    \'ornek-2\': {\'string\': \'!\'},\n    \'ornek-3\': {\'string\': \'!A\'},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
