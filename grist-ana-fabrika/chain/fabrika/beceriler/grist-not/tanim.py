"""grist-not: fabrika tanımı."""
AD = 'grist-not'
SURUM = '2.1.0'
ACIKLAMA = 'Grist NOT hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the opposite of a logical value: `NOT(True)` returns `False`; `NOT(False)` returns `True`. Same as `not logical_expression`. Bir değer için Grist NOT sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `NOT` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the opposite of a logical value: `NOT(True)` returns `False`; `NOT(False)` returns `True`. Same as `not logical_expression`.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['logical_expression'], 'properties': {'logical_expression': {'type': 'number'}}}
SONUC_SEMASI = {'type': 'boolean'}
GOMULU = []
BOLUMLER = ['tur-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi': 'Argüman türleri bu örnekteki gibidir: `{"logical_expression":123}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'logical_expression': 123}, 'expected': False}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'logical_expression': 0}, 'expected': True}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'logical_expression': 123, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `NOT` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.logical.NOT` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: logical.py: NOT.'
OGRETI = 'Sonuç, kaynak `NOT` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/logical.py', 'symbol': 'NOT', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/logical.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.logical import NOT as islev\nORNEKLER = {\n    \'ornek-1\': {\'logical_expression\': 123},\n    \'ornek-2\': {\'logical_expression\': 0},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
