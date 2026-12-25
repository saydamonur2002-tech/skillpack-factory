"""grist-len: fabrika tanımı."""
AD = 'grist-len'
SURUM = '2.1.0'
ACIKLAMA = 'Grist LEN hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the number of characters in a text string, or the number of items in a list. Same as [`len`](https://docs.python.org/3/library/functions.html#len) in python. See [Record Set](#recordset) for an example of using `len` on a list of records. Bir değer için Grist LEN sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `LEN` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the number of characters in a text string, or the number of items in a list. Same as [`len`](https://docs.python.org/3/library/functions.html#len) in python. See [Record Set](#recordset) for an example of using `len` on a list of records.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['text'], 'properties': {'text': {'type': 'string'}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-metin']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-metin': 'Argüman türleri bu örnekteki gibidir: `{"text":"Phoenix, AZ"}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-1', 'input': {'text': 'Phoenix, AZ'}, 'expected': 11}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-2', 'input': {'text': ''}, 'expected': 0}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-3', 'input': {'text': '     One   '}, 'expected': 11}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'text': 'Phoenix, AZ', 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `LEN` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.text.LEN` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: text.py: LEN.'
OGRETI = 'Sonuç, kaynak `LEN` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/text.py', 'symbol': 'LEN', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/text.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.text import LEN as islev\nORNEKLER = {\n    \'ornek-1\': {\'text\': \'Phoenix, AZ\'},\n    \'ornek-2\': {\'text\': \'\'},\n    \'ornek-3\': {\'text\': \'     One   \'},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
