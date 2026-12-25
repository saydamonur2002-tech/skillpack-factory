"""grist-seriessum: fabrika tanımı."""
AD = 'grist-seriessum'
SURUM = '2.1.0'
ACIKLAMA = 'Grist SERIESSUM hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Given parameters x, n, m, and a, returns the power series sum a_1*x^n + a_2*x^(n+m) + ... + a_i*x^(n+(i-1)m), where i is the number of entries in range `a`. Bir değer için Grist SERIESSUM sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `SERIESSUM` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Given parameters x, n, m, and a, returns the power series sum a_1*x^n + a_2*x^(n+m) + ... + a_i*x^(n+(i-1)m), where i is the number of entries in range `a`.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['x', 'n', 'm', 'a'], 'properties': {'x': {'type': 'number'}, 'n': {'type': 'number'}, 'm': {'type': 'number'}, 'a': {'type': ['array', 'number'], 'items': {'type': 'number'}}}}
SONUC_SEMASI = {'type': 'number'}
GOMULU = []
BOLUMLER = ['tur-sayi-sayi-sayi-dizi', 'tur-sayi-sayi-sayi-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi-sayi-sayi-sayi': 'Argüman türleri bu örnekteki gibidir: `{"a":1,"m":1,"n":0,"x":1}`.', 'tur-sayi-sayi-sayi-dizi': 'Argüman türleri bu örnekteki gibidir: `{"a":[1,2,3],"m":0,"n":1,"x":2}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi-sayi-sayi-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'a': 1, 'm': 1, 'n': 0, 'x': 1}, 'expected': 1}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi-sayi-sayi-dizi'], 'oracle': 'upstream:ornek-2', 'input': {'a': [1, 2, 3], 'm': 0, 'n': 1, 'x': 2}, 'expected': 12}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-sayi-sayi-sayi-dizi'], 'oracle': 'upstream:ornek-3', 'input': {'a': [2, 4, 6], 'm': 1, 'n': 1, 'x': -3}, 'expected': -132}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'a': 1, 'm': 1, 'n': 0, 'x': 1, 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'a': 1, 'm': 1, 'n': 0}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `SERIESSUM` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.math.SERIESSUM` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: math.py: SERIESSUM, _chain.'
OGRETI = 'Sonuç, kaynak `SERIESSUM` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/math.py', 'symbol': 'SERIESSUM', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/math.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.math import SERIESSUM as islev\nORNEKLER = {\n    \'ornek-1\': {\'a\': 1, \'m\': 1, \'n\': 0, \'x\': 1},\n    \'ornek-2\': {\'a\': [1, 2, 3], \'m\': 0, \'n\': 1, \'x\': 2},\n    \'ornek-3\': {\'a\': [2, 4, 6], \'m\': 1, \'n\': 1, \'x\': -3},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
