"""hotxlfp-abs: fabrika tanımı."""
_COMMIT = '02e56ff60a852ea0a3e984255b8a8b139478a1cd'
AD = 'hotxlfp-abs'
SURUM = '1.0.0'
ACIKLAMA = 'hotxlfp ABS hesap tablosu işlevini çağırır ve bir sayının mutlak değerini verir. Bir sayı için hotxlfp ABS sonucu gerektiğinde seçilir.'
GOVDE = ('## Görev\n\nhotxlfp hesap tablosu işlevi `ABS` çağrılır ve döndürdüğü değer (sayının mutlak değeri) verilir. Paket yalnız bu işi yapar.\n\n'
         '## İşlev\n\nGirdi alanı işlevin argümanıdır: `number`. Çağrı `islev(**girdi)` biçimindedir. Hesap kodu yayımlanmış `hotxlfp` 1.1.5 '
         'dağıtımındaki `hotxlfp.formulas.mathtrig.ABS` işlevidir; pakette kopyası yoktur ve kaynak kodu değiştirilmemiştir.\n\n'
         '## Sınırlar\n\n- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez. `number` yalnız JSON sayısıdır; kaynak işlev metni de '
         'sayıya çevirmeyi dener ve çeviremezse `#VALUE!` hata değeri döndürür, bu paket metin girdisini `INVALID_INPUT` ile reddeder.\n'
         '- Sayılar ikili64 olarak okunur; yuvarlama yoktur, duyarlık kaynak işlevinkidir. Değerler birimsizdir. Saat dilimi, yerel ayar ve varsayılan değer kullanılmaz.\n\n'
         '## Önkoşullar\n\nLinux ve Python 3.12; künyenin `runtime.dependencies` alanındaki bağımlılıklar çalışma ortamında kurulu olmalıdır. '
         'Hesap kodu bunlardan `hotxlfp` 1.1.5 dağıtımındadır; `hotxlfp` içe aktarılırken `ply`, `python-dateutil` ve `six` de yüklenir.')
GIRDI_SEMASI = {'type': 'object', 'additionalProperties': False, 'required': ['number'],
                'properties': {'number': {'type': 'number', 'description': 'Mutlak değeri alınacak sayı; birimsiz, ikili64.'}}}
SONUC_SEMASI = {'type': 'number', 'description': 'Girdinin mutlak değeri; birimsiz, yuvarlama yok.'}
GOMULU = []
BOLUMLER = ['tur-sayi']
SINIRLAR = []
UCLAR = []
KAPSAM = {'tur-sayi': 'Argüman bir JSON sayısıdır, kaynak testindeki gibi: `{"number":1}`.'}
BOS_GEREKCE = {'boundaries': 'kaynak testi bu işlev için sayısal sınır örneği vermez ve paket sınır ilan etmez.',
               'known_edge_cases': 'kaynak testindeki sayı örnekleri girdi sınıfı olarak kapsanır; metin örneği şema reddidir.'}
VEKTORLER = [
    {'id': 'ornek-1', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-1', 'input': {'number': 1}, 'expected': 1},
    {'id': 'ornek-2', 'case': 'typical', 'covers': ['tur-sayi'], 'oracle': 'upstream:ornek-2', 'input': {'number': -1}, 'expected': 1},
    {'id': 'gecersiz-metin', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'number': 'a'}},
    {'id': 'gecersiz-fazla-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {'number': 1, 'ek_alan': 1}},
    {'id': 'gecersiz-eksik-alan', 'case': 'invalid', 'oracle': 'sozlesme', 'input': {}},
]
ORNEK_GECERLI = 'ornek-1'
ORNEK_GECERSIZ = 'gecersiz-fazla-alan'
DOGRULUK = 'sozlesme'
BEKLENEN_MD = ('# Beklenen sonuçlar\n\n`ornek-1` ve `ornek-2` girdileri kaynağın kendi testindeki (`tests/test_mathtrig.py`, `test_abs`) `ABS(1)` ve `ABS(-1)` '
               'örnekleridir. Beklenen değerler commit ' + _COMMIT + ' üzerinde gerçek `hotxlfp.formulas.mathtrig.ABS` sembolünün ayrı süreçte doğrudan '
               'çağrısından alınmıştır (ikisi de `1`); kaynak testinin beklediği değerlerle aynıdır. Aynı testteki `ABS("a")` örneği kaynakta `#VALUE!` '
               'hata değeri verir; bu pakette girdi şeması metni kabul etmediği için `gecersiz-metin` vektörüdür. Öteki `gecersiz-…` girdileri girdi şemasına dayanır.\n')
KAYNAK = ('Kullanılan tanım: `hotxlfp/formulas/mathtrig.py` içindeki `ABS`. Çalışan kod yayımlanmış `hotxlfp-1.1.5-py3-none-any.whl` dağıtımıdır (SHA-256 '
          '`f6802ae191f4850a4f042259d7dd48875b91878fd94e64d672ac51543ba20c0c`); içindeki `hotxlfp/` dizini commit ' + _COMMIT + ' (etiket `1.1.5`) ağacındaki '
          '`hotxlfp/` diziniyle bayt bayt aynıdır, hiçbir satır çıkarılmadı ya da eklenmedi. `hotxlfp` içe aktarılırken yüklenen öteki dağıtımlar, kaynağın '
          '`uv.lock` dosyasındaki sürüm ve özetlerle: `ply` 3.11, `python-dateutil` 2.9.0.post0, `six` 1.17.0. Lisanslar her dağıtımın kendi dosyasından '
          'doğrulandı: hotxlfp MIT (`LICENSE`); six MIT (`LICENSE`); python-dateutil dağıtımı `Dual License` (Apache-2.0 ya da BSD-3-Clause) bildirir, '
          '`LICENSE` dosyası "The above BSD License Applies to all code, even that also covered by Apache 2.0" der, seçilen dal BSD-3-Clause; ply 3.11 '
          'dağıtımında ayrı lisans dosyası yoktur, BSD-3-Clause tam metni kaynak arşivinin (`ply-3.11.tar.gz`, SHA-256 '
          '`00c7c1aaa88358b9c765b6d3000c6eec0ba42abca5351b095321aef446081da3`) `README.md` dosyasında ve `ply/lex.py` başlığındadır, `licenses/ply-3.11-README.md` '
          'o dosyanın ham kopyasıdır. Kaynak kıyası betiği (references/upstream-oracle.py) pypdf kullanmaz; commit ' + _COMMIT + ' çıkarımının kök dizininde, '
          '`ply` 3.11, `python-dateutil` 2.9.0.post0 ve `six` 1.17.0 kurulu Python 3.12 ile `python references/upstream-oracle.py` olarak çalışır.')
OGRETI = 'Sonuç, kaynak `ABS` işlevinin aynı argümanla döndürdüğü değerdir: sayının mutlak değeri. Metin girdisi kabul edilmez.'
EK_BAGIMLILIK = [
    {'ad': 'hotxlfp', 'surum': '1.1.5', 'dagitim': 'hotxlfp-1.1.5-py3-none-any.whl',
     'sha256': 'f6802ae191f4850a4f042259d7dd48875b91878fd94e64d672ac51543ba20c0c', 'spdx': 'MIT',
     'hak_sahibi': 'Copyright (c) AidHound', 'lisans_dosyasi': 'hotxlfp-1.1.5-LICENSE'},
    {'ad': 'ply', 'surum': '3.11', 'dagitim': 'ply-3.11-py2.py3-none-any.whl',
     'sha256': '096f9b8350b65ebd2fd1346b12452efe5b9607f7482813ffca50c22722a807ce', 'spdx': 'BSD-3-Clause',
     'hak_sahibi': 'Copyright (C) 2001-2018 David M. Beazley (Dabeaz LLC)', 'lisans_dosyasi': 'ply-3.11-README.md'},
    {'ad': 'python-dateutil', 'surum': '2.9.0.post0', 'dagitim': 'python_dateutil-2.9.0.post0-py2.py3-none-any.whl',
     'sha256': 'a8b2bc7bffae282281c8140a97d3aa9c14da0b136dfe83f850eea9a5f7470427', 'spdx': 'BSD-3-Clause',
     'hak_sahibi': 'Copyright (c) 2003-2011 Gustavo Niemeyer, 2012-2014 Tomi Pieviläinen, 2014-2016 Yaron de Leeuw, 2015- Paul Ganssle ve dateutil contributors',
     'lisans_dosyasi': 'python-dateutil-2.9.0.post0-LICENSE'},
    {'ad': 'six', 'surum': '1.17.0', 'dagitim': 'six-1.17.0-py2.py3-none-any.whl',
     'sha256': '4721f391ed90541fddacab5acf947aa0d3dc7d27b2e1e8eda2be8970586c3274', 'spdx': 'MIT',
     'hak_sahibi': 'Copyright (c) 2010-2024 Benjamin Peterson', 'lisans_dosyasi': 'six-1.17.0-LICENSE'},
]
UPSTREAM = {'yerel_kok': '../../kaynak/hotxlfp', 'repository': 'https://github.com/aidhound/hotxlfp', 'commit': _COMMIT,
            'entry_path': 'hotxlfp/formulas/mathtrig.py', 'symbol': 'ABS',
            'esleme': 'perform, yayımlanmış `hotxlfp` 1.1.5 dağıtımından aldığı `hotxlfp.formulas.mathtrig.ABS` işlevini `islev(**girdi)` çağırır. '
                      'Kaynak kodu değiştirilmedi; fark yalnız girdi şemasındadır (metin girdisi kabul edilmez).',
            'files': [{'upstream_path': 'hotxlfp/formulas/mathtrig.py', 'role': 'code'},
                      {'upstream_path': 'tests/test_mathtrig.py', 'role': 'test'},
                      {'upstream_path': 'LICENSE', 'role': 'license', 'package_path': 'licenses/hotxlfp-1.1.5-LICENSE'}]}
ORACLE_BETIK = ('"""Gerçek sembolün doğrudan çağrısı. Çalışma dizini: commit ' + _COMMIT + ' çıkarımının kökü;\n'
                'ortam: ply 3.11, python-dateutil 2.9.0.post0, six 1.17.0 kurulu Python 3.12."""\n'
                'import sys\nsys.path.insert(0, ".")\nfrom hotxlfp.formulas.mathtrig import ABS as islev\n'
                'ORNEKLER = {\n    \'ornek-1\': {\'number\': 1},\n    \'ornek-2\': {\'number\': -1},\n}\n'
                'for kimlik, girdi in ORNEKLER.items():\n    try:\n        print(kimlik, repr(islev(**girdi)))\n'
                '    except Exception as hata:\n        print(kimlik, type(hata).__name__)\n')
