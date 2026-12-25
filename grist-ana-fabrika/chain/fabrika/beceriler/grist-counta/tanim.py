"""grist-counta: fabrika tanımı."""
AD = 'grist-counta'
SURUM = '2.1.0'
ACIKLAMA = 'Grist COUNTA hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the count of all values in a dataset, including non-numerical values. Bir değer için Grist COUNTA sonucu gerektiğinde seçilir.'
GOVDE = "## Görev\n\nGrist hesap işlevi `COUNTA` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the count of all values in a dataset, including non-numerical values.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz."
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': ['array', 'boolean'], 'items': {'type': ['number', 'string']}}, 'more_values': {'type': 'array', 'items': {'type': 'boolean'}}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-dizi-yok', 'tur-mantik-dizi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-dizi-yok': 'Argüman türleri bu örnekteki gibidir: `{"value":[2,-1,11]}`.', 'tur-mantik-dizi': 'Argüman türleri bu örnekteki gibidir: `{"more_values":[true],"value":false}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-dizi-yok'], 'oracle': 'upstream:ornek-1', 'input': {'value': [2, -1, 11]}, 'expected': 3}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-dizi-yok'], 'oracle': 'upstream:ornek-2', 'input': {'value': [2, -1, 11, 'Hello']}, 'expected': 4}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-mantik-dizi'], 'oracle': 'upstream:ornek-3', 'input': {'more_values': [True], 'value': False}, 'expected': 2}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'value': [2, -1, 11], 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `COUNTA` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.stats.COUNTA` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: _chain; stats.py: COUNTA.'
OGRETI = 'Sonuç, kaynak `COUNTA` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/stats.py', 'symbol': 'COUNTA', 'esleme': "perform, `islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.", 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}, {'upstream_path': 'sandbox/grist/functions/stats.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.stats import COUNTA as islev\nORNEKLER = {\n    \'ornek-1\': {\'value\': [2, -1, 11]},\n    \'ornek-2\': {\'value\': [2, -1, 11, \'Hello\']},\n    \'ornek-3\': {\'more_values\': [True], \'value\': False},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(*(girdi[a] for a in (\'value\',)), *girdi.get(\'more_values\', ()))))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
