"""grist-islogical: fabrika tanımı."""
AD = 'grist-islogical'
SURUM = '2.1.0'
ACIKLAMA = 'Grist ISLOGICAL hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Checks whether a value is `True` or `False`. Bir değer için Grist ISLOGICAL sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `ISLOGICAL` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Checks whether a value is `True` or `False`.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': ['boolean', 'null', 'string']}}}
SONUC_SEMASI = {'type': 'boolean'}
GOMULU = []
BOLUMLER = ['tur-bos', 'tur-mantik', 'tur-metin']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-mantik': 'Argüman türleri bu örnekteki gibidir: `{"value":true}`.', 'tur-bos': 'Argüman türleri bu örnekteki gibidir: `{"value":null}`.', 'tur-metin': 'Argüman türleri bu örnekteki gibidir: `{"value":"Test"}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-mantik'], 'oracle': 'upstream:ornek-1', 'input': {'value': True}, 'expected': True}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-mantik'], 'oracle': 'upstream:ornek-2', 'input': {'value': False}, 'expected': True}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-bos'], 'oracle': 'upstream:ornek-3', 'input': {'value': None}, 'expected': False}, {'id': 'ornek-4', 'case': 'typical', 'covers': ['tur-metin'], 'oracle': 'upstream:ornek-4', 'input': {'value': 'Test'}, 'expected': False}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'value': True, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `ISLOGICAL` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.info.ISLOGICAL` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: info.py: ISLOGICAL.'
OGRETI = 'Sonuç, kaynak `ISLOGICAL` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/info.py', 'symbol': 'ISLOGICAL', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/info.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.info import ISLOGICAL as islev\nORNEKLER = {\n    \'ornek-1\': {\'value\': True},\n    \'ornek-2\': {\'value\': False},\n    \'ornek-3\': {\'value\': None},\n    \'ornek-4\': {\'value\': \'Test\'},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
