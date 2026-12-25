"""grist-median: fabrika tanımı."""
AD = 'grist-median'
SURUM = '2.1.0'
ACIKLAMA = 'Grist MEDIAN hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns the median value in a numeric dataset, ignoring non-numerical values. Bir değer için Grist MEDIAN sonucu gerektiğinde seçilir.'
GOVDE = "## Görev\n\nGrist hesap işlevi `MEDIAN` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Returns the median value in a numeric dataset, ignoring non-numerical values.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz."
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['value'], 'properties': {'value': {'type': 'number'}, 'more_values': {'type': 'array', 'items': {'type': 'number'}}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-sayi-dizi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi-dizi': 'Argüman türleri bu örnekteki gibidir: `{"more_values":[2,3,4,5],"value":1}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi-dizi'], 'oracle': 'upstream:ornek-1', 'input': {'more_values': [2, 3, 4, 5], 'value': 1}, 'expected': 3}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi-dizi'], 'oracle': 'upstream:ornek-2', 'input': {'more_values': [5, 1, 4, 2], 'value': 3}, 'expected': 3}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'more_values': [2, 3, 4, 5], 'value': 1, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'more_values': [2, 3, 4, 5]}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `MEDIAN` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.stats.MEDIAN` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: _chain, _chain_numeric; info.py: ISLOGICAL, ISNUMBER, numbers; stats.py: MEDIAN.'
OGRETI = 'Sonuç, kaynak `MEDIAN` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/stats.py', 'symbol': 'MEDIAN', 'esleme': "perform, `islev(*(girdi[a] for a in ('value',)), *girdi.get('more_values', ()))` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.", 'files': [{'upstream_path': 'sandbox/grist/functions/info.py', 'role': 'code'}, {'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}, {'upstream_path': 'sandbox/grist/functions/stats.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.stats import MEDIAN as islev\nORNEKLER = {\n    \'ornek-1\': {\'more_values\': [2, 3, 4, 5], \'value\': 1},\n    \'ornek-2\': {\'more_values\': [5, 1, 4, 2], \'value\': 3},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(*(girdi[a] for a in (\'value\',)), *girdi.get(\'more_values\', ()))))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
