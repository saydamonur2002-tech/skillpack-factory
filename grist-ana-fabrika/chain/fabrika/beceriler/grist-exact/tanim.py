"""grist-exact: fabrika tanımı."""
AD = 'grist-exact'
SURUM = '2.1.0'
ACIKLAMA = 'Grist EXACT hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Tests whether two strings are identical. Same as `string2 == string2`. Bir değer için Grist EXACT sonucu gerektiğinde seçilir.'
GOVDE = '## Görev\n\nGrist hesap işlevi `EXACT` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar.\n\nKaynak dosyadaki açıklama: Tests whether two strings are identical. Same as `string2 == string2`.\n\n## İşlev\n\nGirdi alanları işlevin argümanlarıdır; çağrı `islev(**girdi)` biçimindedir. Hesap kodu Grist deposundaki tanımların değiştirilmemiş kopyasıdır.\n\n## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez; kabul edilen türler kaynak örneklerinde görülenlerdir.\n- Sayılar ikili64 olarak okunur; yuvarlama ve duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi ve yerel ayar kullanılmaz.'
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['string1', 'string2'], 'properties': {'string1': {'type': 'string'}, 'string2': {'type': 'string'}}}
SONUC_SEMASI = {'type': 'boolean'}
GOMULU = []
BOLUMLER = ['tur-metin-metin']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-metin-metin': 'Argüman türleri bu örnekteki gibidir: `{"string1":"word","string2":"word"}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak dosya bu işlev için sınır örneği vermez.', 'known_edge_cases': 'kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.'}
VEKTORLER = [{'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-metin-metin'], 'oracle': 'upstream:ornek-1', 'input': {'string1': 'word', 'string2': 'word'}, 'expected': True}, {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-metin-metin'], 'oracle': 'upstream:ornek-2', 'input': {'string1': 'Word', 'string2': 'word'}, 'expected': False}, {'id': 'ornek-3', 'case': 'typical', 'covers': ['tur-metin-metin'], 'oracle': 'upstream:ornek-3', 'input': {'string1': 'w ord', 'string2': 'word'}, 'expected': False}, {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'string1': 'word', 'string2': 'word', 'ek_alan': 1}}, {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'string2': 'word'}}]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = '# Beklenen sonuçlar\n\n`ornek-…` girdileri kaynak dosyadaki `EXACT` belge örnekleridir. Beklenen değerler commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 üzerinde gerçek `functions.text.EXACT` sembolünün ayrı süreçte doğrudan çağrısından alınmıştır. `gecersiz-…` girdileri girdi şemasına dayanır.\n'
KAYNAK = 'Kopyalanan tanımlar: text.py: EXACT.'
OGRETI = 'Sonuç, kaynak `EXACT` işlevinin aynı argümanlarla döndürdüğü değerdir.'
UPSTREAM = {'yerel_kok': '../../../grist/kaynak/grist-core', 'repository': 'https://github.com/gristlabs/grist-core', 'commit': 'feea36f89ac0a73d72fe7e2e952f8122e7408fc6', 'entry_path': 'sandbox/grist/functions/text.py', 'symbol': 'EXACT', 'esleme': 'perform, `islev(**girdi)` çağırır. Tanımlar satır satır, değiştirilmeden kopyalandı; dosyaların öteki satırları alınmadı.', 'files': [{'upstream_path': 'sandbox/grist/functions/text.py', 'role': 'code'}]}
ORACLE_BETIK = '"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit feea36f89ac0a73d72fe7e2e952f8122e7408fc6 çıkarımındaki sandbox/grist;\nortam: aynı commit\'teki sandbox/requirements.txt kurulu Python 3.12."""\nimport sys\nsys.path.insert(0, ".")\nfrom functions.text import EXACT as islev\nORNEKLER = {\n    \'ornek-1\': {\'string1\': \'word\', \'string2\': \'word\'},\n    \'ornek-2\': {\'string1\': \'Word\', \'string2\': \'word\'},\n    \'ornek-3\': {\'string1\': \'w ord\', \'string2\': \'word\'},\n}\nfor kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n'
