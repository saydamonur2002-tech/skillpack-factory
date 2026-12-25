"""grist-average: fabrika tanımı."""
AD = 'grist-average'
SURUM = '2.1.0'
ACIKLAMA = 'Grist AVERAGE hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the numerical average value in a dataset, ignoring non-numerical values. Bir değer için Grist AVERAGE sonucu gerektiğinde seçilir.'
GOVDE = "## Görev\n\nGrist hesap işlevi `AVERAGE` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the numerical average value in a dataset, ignoring non-numerical values.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz."
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': 'array', 'items': {'type': ['number', 'string']}}, 'more_values': {'type': 'array', 'items': {'type': []}}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-dizi-yok']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-dizi-yok': 'Argüman türleri bu örnekteki gibidir: `{"value":[2,-1,11]}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-dizi-yok'], 'oracle': 'upstream:ornek-1', 'input': {'value': [2, -1, 11]}, 'expected': 4.0}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-dizi-yok'], 'oracle': 'upstream:ornek-2', 'input': {'value': [2, -1, 11, 'Hello']}, 'expected': 4.0}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'value': [2, -1, 11], 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `AVERAGE` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.stats.AVERAGE` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: stats.py: AVERAGE, _average; math.py: _chain, _chain_numeric; info.py: ISLOGICAL, ISNUMBER, numbers.'
OGRETI = 'Sonuç, kaynak `AVERAGE` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/stats.py', 'symbol': 'AVERAGE', 'esleme': "perform, `islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.", 'files': [{'upstream_path': 'sandbox/grist/functions/info.py', 'role': 'code'}, {'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}, {'upstream_path': 'sandbox/grist/functions/stats.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.stats import AVERAGE as islev\nORNEKLER = {\n    \'ornek-1\': {\'value\': [2, -1, 11]},\n    \'ornek-2\': {\'value\': [2, -1, 11, \'Hello\']},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(*(girdi[a] for a in (\'value\',)), *girdi.get(\'more_values\', ()))))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
