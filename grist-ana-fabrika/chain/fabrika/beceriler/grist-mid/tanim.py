"""grist-mid: fabrika tanımı."""
AD = 'grist-mid'
SURUM = '2.1.0'
ACIKLAMA = 'Grist MID hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns a segment of a string, starting at start_num. The first character in text has start_num 1. Bir değer için Grist MID sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `MID` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns a segment of a string, starting at start_num. The first character in text has start_num 1.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['text', 'start_num', 'num_chars'], 'properties': {'text': {'type': 'string'}, 'start_num': {'type': 'number'}, 'num_chars': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'string'}
GOMULU = []
BOLUMLER = ['tur-metin-sayi-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-metin-sayi-sayi': 'Argüman türleri bu örnekteki gibidir: `{"num_chars":5,"start_num":1,"text":"Fluid Flow"}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-metin-sayi-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'num_chars': 5, 'start_num': 1, 'text': 'Fluid Flow'}, 'expected': 'Fluid'}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-metin-sayi-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'num_chars': 20, 'start_num': 7, 'text': 'Fluid Flow'}, 'expected': 'Flow'}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-metin-sayi-sayi'], 'oracle': 'upstream:ornek-3', 'input': {'num_chars': 5, 'start_num': 20, 'text': 'Fluid Flow'}, 'expected': ''}, {'id': 'ornek-4', 'case': 'invalid', 'oracle': 'upstream:ornek-4', 'input': {'num_chars': 5, 'start_num': 0, 'text': 'Fluid Flow'}}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'num_chars': 5, 'start_num': 1, 'text': 'Fluid Flow', 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'num_chars': 5, 'start_num': 1}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `MID` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.text.MID` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: text.py: MID.'
OGRETI = 'Sonuç, kaynak `MID` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/text.py', 'symbol': 'MID', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/text.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.text import MID as islev\nORNEKLER = {\n    \'ornek-1\': {\'num_chars\': 5, \'start_num\': 1, \'text\': \'Fluid Flow\'},\n    \'ornek-2\': {\'num_chars\': 20, \'start_num\': 7, \'text\': \'Fluid Flow\'},\n    \'ornek-3\': {\'num_chars\': 5, \'start_num\': 20, \'text\': \'Fluid Flow\'},\n    \'ornek-4\': {\'num_chars\': 5, \'start_num\': 0, \'text\': \'Fluid Flow\'},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
