"""KUDÜS bağımsız test tanımı; beklentiler upstream çağrısından önce sabitlendi."""

AD = 'watson-filter-frames'

SURUM = '0.2.0'

GOMULU = ['kaynaklar/watson-ab71f36439fb13df0c8168e7f68dfead9057893e/watson/frames.py']

DOGRULUK = 'sozlesme'

EK_BAGIMLILIK = [{'ad': 'arrow',
  'surum': '1.4.0',
  'dagitim': 'arrow-1.4.0-py3-none-any.whl',
  'sha256': '749f0769958ebdc79c173ff0b0670d59051a535fa26e8eba02953dc19eb43205',
  'spdx': 'Apache-2.0',
  'effective_spdx': ['Apache-2.0'],
  'declared_expression': 'Apache-2.0',
  'hak_sahibi': 'arrow contributors',
  'lisans_dosyalari': ['arrow-1.4.0-0-LICENSE']},
 {'ad': 'python-dateutil',
  'surum': '4.0.0',
  'dagitim': 'python_dateutil-4.0.0-py3-none-any.whl',
  'sha256': 'a5e246f79eb80475e691bf93862cead98decd8a498cf53ba0516fcdc0f50dc1c',
  'spdx': 'BSD-3-Clause',
  'effective_spdx': ['BSD-3-Clause'],
  'declared_expression': 'BSD-3-Clause',
  'hak_sahibi': 'python-dateutil contributors',
  'lisans_dosyalari': ['python-dateutil-4.0.0-0-AUTHORS.md', 'python-dateutil-4.0.0-1-LICENSE']},
 {'ad': 'tzdata',
  'surum': '2026.6',
  'dagitim': 'tzdata-2026.6-py2.py3-none-any.whl',
  'sha256': '0a10eec6e13ef16b627fabed9a5f2ba61a62b1c67f327305f4e7e412a70b4aec',
  'spdx': 'Apache-2.0',
  'effective_spdx': ['Apache-2.0'],
  'declared_expression': 'Apache-2.0',
  'hak_sahibi': 'Python Software Foundation',
  'lisans_dosyalari': ['tzdata-2026.6-0-LICENSE', 'tzdata-2026.6-1-LICENSE_APACHE']}]

UPSTREAM = {'repository': 'https://github.com/jazzband/Watson',
 'commit': 'ab71f36439fb13df0c8168e7f68dfead9057893e',
 'entry_path': 'watson/frames.py',
 'symbol': 'Frames.filter',
 'yerel_kok': 'kaynaklar/watson-ab71f36439fb13df0c8168e7f68dfead9057893e',
 'esleme': 'Girdi: tam olarak `{"frames": [...], "projects": [string,...] | null, "tags": [string,...] | '
           'null}`. Ortak frame kuralları. Filtre listeleri 0..100 benzersiz öğe; null kısıt yok, boş liste '
           'hiçbir eşleşme yok. Proje eşitliği, etiketlerden herhangi biri eşleşirse ve proje kısıtını '
           'sağlarsa frame seçilir. Çıktı `{"ids":[string,...]}`; giriş sırasını korur. Kaynak '
           '`watson/frames.py`, `Frames.filter`; oracle doğrudan aynı sembol. Proje, tag, birleşik, null, '
           'boş filtre, eşleşme yok, boş frame, ters tarih, yinelenen ID, eksik/ek alanlar.',
 'files': [{'upstream_path': 'LICENSE', 'role': 'license'},
           {'upstream_path': 'watson/frames.py', 'role': 'code'}],
 'component': {'id': 'watson-source',
               'spdx': 'MIT',
               'hak_sahibi': 'Tailordev (2015), Julien Maupetit (2026)'},
 'oracle_environment': 'Watson 3.0.2 sabit wheel; TZ=UTC; PYTHONPATH Watson oracle-site dizini'}

ACIKLAMA = 'Select Watson frame IDs matching project and tag constraints.'

GOVDE = ('Girdi: tam olarak `{"frames": [...], "projects": [string,...] | null, "tags": [string,...] | null}`. Ortak '
 'frame kuralları. Filtre listeleri 0..100 benzersiz öğe; null kısıt yok, boş liste hiçbir eşleşme yok. '
 'Proje eşitliği, etiketlerden herhangi biri eşleşirse ve proje kısıtını sağlarsa frame seçilir. Çıktı '
 '`{"ids":[string,...]}`; giriş sırasını korur. Kaynak `watson/frames.py`, `Frames.filter`; oracle doğrudan '
 'aynı sembol. Proje, tag, birleşik, null, boş filtre, eşleşme yok, boş frame, ters tarih, yinelenen ID, '
 'eksik/ek alanlar.\n'
 '\n'
 'Kaynak: https://github.com/jazzband/Watson sabit commit ab71f36439fb13df0c8168e7f68dfead9057893e (Watson '
 '3.0.2, MIT). Upstream kaynak kanıtı `fabrika/kaynaklar/watson-ab71f36439fb13df0c8168e7f68dfead9057893e/` '
 'içinde. Fabrikanın otomatik ürettiği kilit `design/locks.json` (arrow, python-dateutil, tzdata). İşçi '
 'ağsız, saate, diske ve uygulamanın konfigürasyonuna bağımlı çalışma yok. Kaynak kıyası ayrı süreçte, sabit '
 "wheel ile kurulu Watson 3.0.2'nin gerçek Frame/Frames.filter/Watson.report sembolüyle yapılır. Oracle "
 'ortamı `TZ=UTC`, `PYTHONPATH=.../factory-retest-20261225/watson-oracle-site`, Python '
 '`/tmp/skillpack-vendor-venv/bin/python`. Kaynak ve wheel dosyalarının ilgili sembolleri birebir '
 'eşleşmiştir.\n'
 '\n'
 'Girdi ve çıktı dil bağımsız JSON. Timestamp: epoch saniye tam sayı, 1..4102444800; stop >= start. Bir '
 'frame nesnesinde `id`, `project`, `tags`, `start`, `stop` zorunlu; ek alan yasak. id/project/tag: 1..100 '
 "karakter string; tags dizisi 0..100 öğe, benzersiz; frames dizisi 0..100, tüm frame ID'leri benzersiz. "
 'Tekrarlanan ID, ters tarih veya diğer sözleşme ihlali INVALID_INPUT (2). Her hesap tamamlanmış frame ile, '
 'UTC epoch saniyeleriyle; updated_at explicit stop, id explicit, saat/RNG yok. Integer çıktı saniyesi. '
 'Girdi sırası filter dışında sonucu değiştirmez; rapor/project/tag çıktıları Unicode kod noktası sırası ve '
 'duplicate etiket yok. Her skill bir ayrı paket, GOMULU kaynak modülü '
 '`kaynaklar/watson-ab71f36439fb13df0c8168e7f68dfead9057893e/watson/frames.py`; upstream bileşeni id '
 '`watson-source`, SPDX MIT, hak sahibi `Tailordev (2015), Julien Maupetit (2026)`, oracle ortamı Watson '
 '3.0.2 UTC ve sabit wheel. `UPSTREAM.files` için LICENSE ve gerekli kod dosyaları (role code; otomatik '
 'hedef yollar), `entry_path` gerçek sembol dosyası. Eski deneme arşivinin kimliğiyle çakışmamak için filtre '
 '0.2.0, diğerleri 0.1.0.')

GIRDI_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['frames', 'projects', 'tags'],
 'properties': {'frames': {'type': 'array',
                           'minItems': 0,
                           'maxItems': 100,
                           'items': {'type': 'object',
                                     'additionalProperties': False,
                                     'required': ['id', 'project', 'tags', 'start', 'stop'],
                                     'properties': {'id': {'type': 'string',
                                                           'minLength': 1,
                                                           'maxLength': 100},
                                                    'project': {'type': 'string',
                                                                'minLength': 1,
                                                                'maxLength': 100},
                                                    'tags': {'type': 'array',
                                                             'minItems': 0,
                                                             'maxItems': 100,
                                                             'items': {'type': 'string',
                                                                       'minLength': 1,
                                                                       'maxLength': 100},
                                                             'uniqueItems': True},
                                                    'start': {'type': 'integer',
                                                              'minimum': 1,
                                                              'maximum': 4102444800},
                                                    'stop': {'type': 'integer',
                                                             'minimum': 1,
                                                             'maximum': 4102444800}}},
                           'uniqueItems': False,
                           'description': 'Tüm ID değerleri benzersiz olmalı; her stop >= start.'},
                'projects': {'anyOf': [{'type': 'array',
                                        'minItems': 0,
                                        'maxItems': 100,
                                        'items': {'type': 'string', 'minLength': 1, 'maxLength': 100},
                                        'uniqueItems': True},
                                       {'type': 'null'}]},
                'tags': {'anyOf': [{'type': 'array',
                                    'minItems': 0,
                                    'maxItems': 100,
                                    'items': {'type': 'string', 'minLength': 1, 'maxLength': 100},
                                    'uniqueItems': True},
                                   {'type': 'null'}]}}}

SONUC_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['ids'],
 'properties': {'ids': {'type': 'array',
                        'minItems': 0,
                        'maxItems': 100,
                        'items': {'type': 'string', 'minLength': 1, 'maxLength': 100},
                        'uniqueItems': True}}}

BOLUMLER = ['project', 'tag', 'both', 'unrestricted']

SINIRLAR = ['filter-count', 'frame-count', 'tag-count', 'text-length', 'timestamp']

UCLAR = ['empty-filter', 'no-match', 'order', 'empty-frames', 'duplicate-id', 'reversed-frame']

KAPSAM = {'project': 'Proje eşitliği.',
 'tag': 'Herhangi bir etiket eşleşmesi.',
 'both': 'Proje ve etiket kesişimi.',
 'unrestricted': 'Null filtre kısıt koymaz.',
 'filter-count': 'Filtre listesi 0..100.',
 'frame-count': 'Frame sayısı 0..100.',
 'tag-count': 'Frame başına 0..100 benzersiz etiket.',
 'text-length': 'Metin uzunluğu 1..100 Unicode karakteri.',
 'timestamp': 'Epoch 1..4102444800 saniye.',
 'empty-filter': 'Boş filtre eşleşmez.',
 'no-match': 'Eşleşme yok.',
 'order': 'Girdi sırası korunur.',
 'empty-frames': 'Boş frame dizisi geçerli.',
 'duplicate-id': 'Tekrarlanan ID reddedilir.',
 'reversed-frame': 'stop < start reddedilir.'}

ORNEK_GECERLI = 'project'

ORNEK_GECERSIZ = 'frame-over-count'

OGRETI = ('Girdi: tam olarak `{"frames": [...], "projects": [string,...] | null, "tags": [string,...] | null}`. Ortak '
 'frame kuralları. Filtre listeleri 0..100 benzersiz öğe; null kısıt yok, boş liste hiçbir eşleşme yok. '
 'Proje eşitliği, etiketlerden herhangi biri eşleşirse ve proje kısıtını sağlarsa frame seçilir. Çıktı '
 '`{"ids":[string,...]}`; giriş sırasını korur. Kaynak `watson/frames.py`, `Frames.filter`; oracle doğrudan '
 'aynı sembol. Proje, tag, birleşik, null, boş filtre, eşleşme yok, boş frame, ters tarih, yinelenen ID, '
 'eksik/ek alanlar.')

KAYNAK = ('Sabit Watson 3.0.2 kaynağı: Frames.filter. Oracle tarafından gerçek upstream sembolü çağrılır. Tüm başarı '
 'sonuçları beklenen JSON nesnesiyle karşılaştırılır. UTC zaman dilimi kullanılır.')

KAPSANMAYAN = 'Watson uygulaması, CLI, zaman konfigürasyonu ve devam eden kayıtlar bu sözleşme dışında.'

BEKLENEN_MD = ('# Önceden belirlenmiş sonuçlar\n'
 '\n'
 'Girdiler ve sonuçlar el hesabıyla belirlendi. Süre farkı stop-start, toplamlar ilgili frame sürelerinin '
 'toplamıdır. Geçersizler sözleşmeye göre INVALID_INPUT, çıkış 2. Gerçek Frames.filter çağrısı ile bütün '
 'başarı beklentileri ayrı süreçte doğrulanır.\n'
 '\n'
 '- project: {"ids":["b","c"]}\n'
 '- tag: {"ids":["b","a","d"]}\n'
 '- both: {"ids":["b"]}\n'
 '- unrestricted: {"ids":["b","a","c","d","e"]}\n'
 '- empty-project: {"ids":[]}\n'
 '- empty-tag: {"ids":[]}\n'
 '- no-match: {"ids":[]}\n'
 '- empty-frames: {"ids":[]}\n'
 '- input-order: {"ids":["a","b","c"]}\n'
 '- max-frames: '
 '{"ids":["0","1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","43","44","45","46","47","48","49","50","51","52","53","54","55","56","57","58","59","60","61","62","63","64","65","66","67","68","69","70","71","72","73","74","75","76","77","78","79","80","81","82","83","84","85","86","87","88","89","90","91","92","93","94","95","96","97","98","99"]}\n'
 '- max-tags: {"ids":["1"]}\n'
 '- max-project-filter: {"ids":["1"]}\n'
 '- max-text: '
 '{"ids":["éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé"]}\n'
 '- frame-over-count: {"error":"INVALID_INPUT"}\n'
 '- frame-tags-over-count: {"error":"INVALID_INPUT"}\n'
 '- long-id: {"error":"INVALID_INPUT"}\n'
 '- long-project: {"error":"INVALID_INPUT"}\n'
 '- long-tag: {"error":"INVALID_INPUT"}\n'
 '- empty-id: {"error":"INVALID_INPUT"}\n'
 '- empty-frame-project: {"error":"INVALID_INPUT"}\n'
 '- empty-frame-tag: {"error":"INVALID_INPUT"}\n'
 '- frame-min-out: {"error":"INVALID_INPUT"}\n'
 '- frame-max-out: {"error":"INVALID_INPUT"}\n'
 '- frame-reversed: {"error":"INVALID_INPUT"}\n'
 '- duplicate-id: {"error":"INVALID_INPUT"}\n'
 '- duplicate-tags: {"error":"INVALID_INPUT"}\n'
 '- frame-extra: {"error":"INVALID_INPUT"}\n'
 '- frame-missing: {"error":"INVALID_INPUT"}\n'
 '- frame-type: {"error":"INVALID_INPUT"}\n'
 '- start-bool: {"error":"INVALID_INPUT"}\n'
 '- stop-string: {"error":"INVALID_INPUT"}\n'
 '- start-fraction: {"error":"INVALID_INPUT"}\n'
 '- tags-type: {"error":"INVALID_INPUT"}\n'
 '- tags-item-type: {"error":"INVALID_INPUT"}\n'
 '- project-type: {"error":"INVALID_INPUT"}\n'
 '- missing-frames: {"error":"INVALID_INPUT"}\n'
 '- extra-top: {"error":"INVALID_INPUT"}\n'
 '- frames-type: {"error":"INVALID_INPUT"}\n'
 '- projects-over-count: {"error":"INVALID_INPUT"}\n'
 '- projects-duplicate: {"error":"INVALID_INPUT"}\n'
 '- projects-empty-item: {"error":"INVALID_INPUT"}\n'
 '- projects-long-item: {"error":"INVALID_INPUT"}\n'
 '- projects-wrong-type: {"error":"INVALID_INPUT"}\n'
 '- projects-wrong-item: {"error":"INVALID_INPUT"}\n'
 '- missing-projects: {"error":"INVALID_INPUT"}\n'
 '- tags-over-count: {"error":"INVALID_INPUT"}\n'
 '- tags-duplicate: {"error":"INVALID_INPUT"}\n'
 '- tags-empty-item: {"error":"INVALID_INPUT"}\n'
 '- tags-long-item: {"error":"INVALID_INPUT"}\n'
 '- tags-wrong-type: {"error":"INVALID_INPUT"}\n'
 '- tags-wrong-item: {"error":"INVALID_INPUT"}\n'
 '- missing-tags: {"error":"INVALID_INPUT"}')

VEKTORLER = [{'id': 'project',
  'case': 'typical',
  'covers': ['project'],
  'oracle': 'upstream:project',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': None},
  'expected': {'ids': ['b', 'c']}},
 {'id': 'tag',
  'case': 'typical',
  'covers': ['tag'],
  'oracle': 'upstream:tag',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': None,
            'tags': ['z', 'x']},
  'expected': {'ids': ['b', 'a', 'd']}},
 {'id': 'both',
  'case': 'typical',
  'covers': ['both'],
  'oracle': 'upstream:both',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': ['x', 'y']},
  'expected': {'ids': ['b']}},
 {'id': 'unrestricted',
  'case': 'typical',
  'covers': ['unrestricted'],
  'oracle': 'upstream:unrestricted',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': None,
            'tags': None},
  'expected': {'ids': ['b', 'a', 'c', 'd', 'e']}},
 {'id': 'empty-project',
  'case': 'edge',
  'covers': ['empty-filter'],
  'oracle': 'upstream:empty-project',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': [],
            'tags': None},
  'expected': {'ids': []}},
 {'id': 'empty-tag',
  'case': 'edge',
  'covers': ['empty-filter'],
  'oracle': 'upstream:empty-tag',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': None,
            'tags': []},
  'expected': {'ids': []}},
 {'id': 'no-match',
  'case': 'edge',
  'covers': ['no-match'],
  'oracle': 'upstream:no-match',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['missing'],
            'tags': None},
  'expected': {'ids': []}},
 {'id': 'empty-frames',
  'case': 'edge',
  'covers': ['empty-frames'],
  'oracle': 'upstream:empty-frames',
  'input': {'frames': [], 'projects': None, 'tags': None},
  'expected': {'ids': []}},
 {'id': 'input-order',
  'case': 'edge',
  'covers': ['order'],
  'oracle': 'upstream:input-order',
  'input': {'frames': [{'id': 'a', 'project': 'é', 'tags': ['z', 'a'], 'start': 1, 'stop': 11},
                       {'id': 'b', 'project': 'A', 'tags': ['z', 'é'], 'start': 1, 'stop': 11},
                       {'id': 'c', 'project': 'é', 'tags': ['a'], 'start': 1, 'stop': 1}],
            'projects': None,
            'tags': None},
  'expected': {'ids': ['a', 'b', 'c']}},
 {'id': 'max-frames',
  'case': 'boundary',
  'covers': ['frame-count'],
  'oracle': 'upstream:max-frames',
  'input': {'frames': [{'id': '0', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '1', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '2', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '3', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '4', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '5', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '6', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '7', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '8', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '9', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '10', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '11', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '12', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '13', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '14', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '15', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '16', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '17', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '18', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '19', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '20', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '21', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '22', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '23', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '24', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '25', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '26', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '27', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '28', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '29', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '30', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '31', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '32', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '33', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '34', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '35', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '36', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '37', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '38', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '39', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '40', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '41', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '42', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '43', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '44', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '45', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '46', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '47', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '48', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '49', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '50', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '51', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '52', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '53', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '54', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '55', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '56', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '57', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '58', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '59', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '60', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '61', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '62', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '63', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '64', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '65', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '66', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '67', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '68', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '69', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '70', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '71', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '72', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '73', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '74', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '75', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '76', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '77', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '78', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '79', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '80', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '81', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '82', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '83', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '84', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '85', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '86', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '87', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '88', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '89', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '90', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '91', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '92', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '93', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '94', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '95', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '96', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '97', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '98', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},
                       {'id': '99', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2}],
            'projects': None,
            'tags': None},
  'expected': {'ids': ['0',
                       '1',
                       '2',
                       '3',
                       '4',
                       '5',
                       '6',
                       '7',
                       '8',
                       '9',
                       '10',
                       '11',
                       '12',
                       '13',
                       '14',
                       '15',
                       '16',
                       '17',
                       '18',
                       '19',
                       '20',
                       '21',
                       '22',
                       '23',
                       '24',
                       '25',
                       '26',
                       '27',
                       '28',
                       '29',
                       '30',
                       '31',
                       '32',
                       '33',
                       '34',
                       '35',
                       '36',
                       '37',
                       '38',
                       '39',
                       '40',
                       '41',
                       '42',
                       '43',
                       '44',
                       '45',
                       '46',
                       '47',
                       '48',
                       '49',
                       '50',
                       '51',
                       '52',
                       '53',
                       '54',
                       '55',
                       '56',
                       '57',
                       '58',
                       '59',
                       '60',
                       '61',
                       '62',
                       '63',
                       '64',
                       '65',
                       '66',
                       '67',
                       '68',
                       '69',
                       '70',
                       '71',
                       '72',
                       '73',
                       '74',
                       '75',
                       '76',
                       '77',
                       '78',
                       '79',
                       '80',
                       '81',
                       '82',
                       '83',
                       '84',
                       '85',
                       '86',
                       '87',
                       '88',
                       '89',
                       '90',
                       '91',
                       '92',
                       '93',
                       '94',
                       '95',
                       '96',
                       '97',
                       '98',
                       '99']}},
 {'id': 'max-tags',
  'case': 'boundary',
  'covers': ['tag-count', 'filter-count'],
  'oracle': 'upstream:max-tags',
  'input': {'frames': [{'id': '1',
                        'project': 'P',
                        'tags': ['t00',
                                 't01',
                                 't02',
                                 't03',
                                 't04',
                                 't05',
                                 't06',
                                 't07',
                                 't08',
                                 't09',
                                 't10',
                                 't11',
                                 't12',
                                 't13',
                                 't14',
                                 't15',
                                 't16',
                                 't17',
                                 't18',
                                 't19',
                                 't20',
                                 't21',
                                 't22',
                                 't23',
                                 't24',
                                 't25',
                                 't26',
                                 't27',
                                 't28',
                                 't29',
                                 't30',
                                 't31',
                                 't32',
                                 't33',
                                 't34',
                                 't35',
                                 't36',
                                 't37',
                                 't38',
                                 't39',
                                 't40',
                                 't41',
                                 't42',
                                 't43',
                                 't44',
                                 't45',
                                 't46',
                                 't47',
                                 't48',
                                 't49',
                                 't50',
                                 't51',
                                 't52',
                                 't53',
                                 't54',
                                 't55',
                                 't56',
                                 't57',
                                 't58',
                                 't59',
                                 't60',
                                 't61',
                                 't62',
                                 't63',
                                 't64',
                                 't65',
                                 't66',
                                 't67',
                                 't68',
                                 't69',
                                 't70',
                                 't71',
                                 't72',
                                 't73',
                                 't74',
                                 't75',
                                 't76',
                                 't77',
                                 't78',
                                 't79',
                                 't80',
                                 't81',
                                 't82',
                                 't83',
                                 't84',
                                 't85',
                                 't86',
                                 't87',
                                 't88',
                                 't89',
                                 't90',
                                 't91',
                                 't92',
                                 't93',
                                 't94',
                                 't95',
                                 't96',
                                 't97',
                                 't98',
                                 't99'],
                        'start': 1,
                        'stop': 4102444800}],
            'projects': ['P'],
            'tags': ['t00',
                     't01',
                     't02',
                     't03',
                     't04',
                     't05',
                     't06',
                     't07',
                     't08',
                     't09',
                     't10',
                     't11',
                     't12',
                     't13',
                     't14',
                     't15',
                     't16',
                     't17',
                     't18',
                     't19',
                     't20',
                     't21',
                     't22',
                     't23',
                     't24',
                     't25',
                     't26',
                     't27',
                     't28',
                     't29',
                     't30',
                     't31',
                     't32',
                     't33',
                     't34',
                     't35',
                     't36',
                     't37',
                     't38',
                     't39',
                     't40',
                     't41',
                     't42',
                     't43',
                     't44',
                     't45',
                     't46',
                     't47',
                     't48',
                     't49',
                     't50',
                     't51',
                     't52',
                     't53',
                     't54',
                     't55',
                     't56',
                     't57',
                     't58',
                     't59',
                     't60',
                     't61',
                     't62',
                     't63',
                     't64',
                     't65',
                     't66',
                     't67',
                     't68',
                     't69',
                     't70',
                     't71',
                     't72',
                     't73',
                     't74',
                     't75',
                     't76',
                     't77',
                     't78',
                     't79',
                     't80',
                     't81',
                     't82',
                     't83',
                     't84',
                     't85',
                     't86',
                     't87',
                     't88',
                     't89',
                     't90',
                     't91',
                     't92',
                     't93',
                     't94',
                     't95',
                     't96',
                     't97',
                     't98',
                     't99']},
  'expected': {'ids': ['1']}},
 {'id': 'max-project-filter',
  'case': 'boundary',
  'covers': ['filter-count'],
  'oracle': 'upstream:max-project-filter',
  'input': {'frames': [{'id': '1', 'project': 't99', 'tags': [], 'start': 1, 'stop': 1}],
            'projects': ['t00',
                         't01',
                         't02',
                         't03',
                         't04',
                         't05',
                         't06',
                         't07',
                         't08',
                         't09',
                         't10',
                         't11',
                         't12',
                         't13',
                         't14',
                         't15',
                         't16',
                         't17',
                         't18',
                         't19',
                         't20',
                         't21',
                         't22',
                         't23',
                         't24',
                         't25',
                         't26',
                         't27',
                         't28',
                         't29',
                         't30',
                         't31',
                         't32',
                         't33',
                         't34',
                         't35',
                         't36',
                         't37',
                         't38',
                         't39',
                         't40',
                         't41',
                         't42',
                         't43',
                         't44',
                         't45',
                         't46',
                         't47',
                         't48',
                         't49',
                         't50',
                         't51',
                         't52',
                         't53',
                         't54',
                         't55',
                         't56',
                         't57',
                         't58',
                         't59',
                         't60',
                         't61',
                         't62',
                         't63',
                         't64',
                         't65',
                         't66',
                         't67',
                         't68',
                         't69',
                         't70',
                         't71',
                         't72',
                         't73',
                         't74',
                         't75',
                         't76',
                         't77',
                         't78',
                         't79',
                         't80',
                         't81',
                         't82',
                         't83',
                         't84',
                         't85',
                         't86',
                         't87',
                         't88',
                         't89',
                         't90',
                         't91',
                         't92',
                         't93',
                         't94',
                         't95',
                         't96',
                         't97',
                         't98',
                         't99'],
            'tags': None},
  'expected': {'ids': ['1']}},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['text-length', 'timestamp'],
  'oracle': 'upstream:max-text',
  'input': {'frames': [{'id': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                        'project': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                        'tags': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
                        'start': 1,
                        'stop': 2}],
            'projects': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
            'tags': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé']},
  'expected': {'ids': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé']}},
 {'id': 'frame-over-count',
  'case': 'invalid',
  'covers': ['frame-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '0', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '1', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '2', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '3', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '4', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '5', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '6', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '7', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '8', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '9', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '10', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '11', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '12', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '13', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '14', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '15', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '16', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '17', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '18', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '19', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '20', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '21', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '22', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '23', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '24', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '25', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '26', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '27', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '28', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '29', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '30', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '31', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '32', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '33', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '34', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '35', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '36', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '37', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '38', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '39', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '40', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '41', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '42', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '43', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '44', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '45', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '46', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '47', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '48', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '49', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '50', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '51', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '52', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '53', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '54', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '55', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '56', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '57', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '58', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '59', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '60', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '61', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '62', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '63', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '64', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '65', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '66', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '67', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '68', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '69', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '70', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '71', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '72', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '73', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '74', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '75', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '76', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '77', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '78', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '79', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '80', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '81', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '82', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '83', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '84', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '85', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '86', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '87', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '88', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '89', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '90', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '91', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '92', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '93', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '94', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '95', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '96', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '97', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '98', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '99', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1},
                       {'id': '100', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-tags-over-count',
  'case': 'invalid',
  'covers': ['tag-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1',
                        'project': 'P',
                        'tags': ['t00',
                                 't01',
                                 't02',
                                 't03',
                                 't04',
                                 't05',
                                 't06',
                                 't07',
                                 't08',
                                 't09',
                                 't10',
                                 't11',
                                 't12',
                                 't13',
                                 't14',
                                 't15',
                                 't16',
                                 't17',
                                 't18',
                                 't19',
                                 't20',
                                 't21',
                                 't22',
                                 't23',
                                 't24',
                                 't25',
                                 't26',
                                 't27',
                                 't28',
                                 't29',
                                 't30',
                                 't31',
                                 't32',
                                 't33',
                                 't34',
                                 't35',
                                 't36',
                                 't37',
                                 't38',
                                 't39',
                                 't40',
                                 't41',
                                 't42',
                                 't43',
                                 't44',
                                 't45',
                                 't46',
                                 't47',
                                 't48',
                                 't49',
                                 't50',
                                 't51',
                                 't52',
                                 't53',
                                 't54',
                                 't55',
                                 't56',
                                 't57',
                                 't58',
                                 't59',
                                 't60',
                                 't61',
                                 't62',
                                 't63',
                                 't64',
                                 't65',
                                 't66',
                                 't67',
                                 't68',
                                 't69',
                                 't70',
                                 't71',
                                 't72',
                                 't73',
                                 't74',
                                 't75',
                                 't76',
                                 't77',
                                 't78',
                                 't79',
                                 't80',
                                 't81',
                                 't82',
                                 't83',
                                 't84',
                                 't85',
                                 't86',
                                 't87',
                                 't88',
                                 't89',
                                 't90',
                                 't91',
                                 't92',
                                 't93',
                                 't94',
                                 't95',
                                 't96',
                                 't97',
                                 't98',
                                 't99',
                                 'extra'],
                        'start': 86400,
                        'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'long-id',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
                        'project': 'P',
                        'tags': ['t'],
                        'start': 86400,
                        'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'long-project',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1',
                        'project': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
                        'tags': ['t'],
                        'start': 86400,
                        'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'long-tag',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1',
                        'project': 'P',
                        'tags': ['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'],
                        'start': 86400,
                        'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'empty-id',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'empty-frame-project',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': '', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'empty-frame-tag',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': [''], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-min-out',
  'case': 'invalid',
  'covers': ['timestamp'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 0, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-max-out',
  'case': 'invalid',
  'covers': ['timestamp'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 4102444801}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-reversed',
  'case': 'invalid',
  'covers': ['reversed-frame'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86399}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'duplicate-id',
  'case': 'invalid',
  'covers': ['duplicate-id'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '1', 'project': 'Q', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'duplicate-tags',
  'case': 'invalid',
  'covers': ['tag-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t', 't'], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-extra',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401, 'extra': 1}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-missing',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'frame-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [None], 'projects': ['Z'], 'tags': None}},
 {'id': 'start-bool',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': True, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'stop-string',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': '86401'}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'start-fraction',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400.5, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'tags-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': 't', 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'tags-item-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': [1], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'project-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': True, 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'projects': ['Z'],
            'tags': None}},
 {'id': 'missing-frames',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'projects': ['Z'], 'tags': None}},
 {'id': 'extra-top',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': None,
            'extra': 1}},
 {'id': 'frames-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': 'bad', 'projects': ['Z'], 'tags': None}},
 {'id': 'projects-over-count',
  'case': 'invalid',
  'covers': ['filter-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['t00',
                         't01',
                         't02',
                         't03',
                         't04',
                         't05',
                         't06',
                         't07',
                         't08',
                         't09',
                         't10',
                         't11',
                         't12',
                         't13',
                         't14',
                         't15',
                         't16',
                         't17',
                         't18',
                         't19',
                         't20',
                         't21',
                         't22',
                         't23',
                         't24',
                         't25',
                         't26',
                         't27',
                         't28',
                         't29',
                         't30',
                         't31',
                         't32',
                         't33',
                         't34',
                         't35',
                         't36',
                         't37',
                         't38',
                         't39',
                         't40',
                         't41',
                         't42',
                         't43',
                         't44',
                         't45',
                         't46',
                         't47',
                         't48',
                         't49',
                         't50',
                         't51',
                         't52',
                         't53',
                         't54',
                         't55',
                         't56',
                         't57',
                         't58',
                         't59',
                         't60',
                         't61',
                         't62',
                         't63',
                         't64',
                         't65',
                         't66',
                         't67',
                         't68',
                         't69',
                         't70',
                         't71',
                         't72',
                         't73',
                         't74',
                         't75',
                         't76',
                         't77',
                         't78',
                         't79',
                         't80',
                         't81',
                         't82',
                         't83',
                         't84',
                         't85',
                         't86',
                         't87',
                         't88',
                         't89',
                         't90',
                         't91',
                         't92',
                         't93',
                         't94',
                         't95',
                         't96',
                         't97',
                         't98',
                         't99',
                         'extra'],
            'tags': None}},
 {'id': 'projects-duplicate',
  'case': 'invalid',
  'covers': ['filter-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['x', 'x'],
            'tags': None}},
 {'id': 'projects-empty-item',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': [''],
            'tags': None}},
 {'id': 'projects-long-item',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'],
            'tags': None}},
 {'id': 'projects-wrong-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': 'x',
            'tags': None}},
 {'id': 'projects-wrong-item',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': [False],
            'tags': None}},
 {'id': 'missing-projects',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'tags': None}},
 {'id': 'tags-over-count',
  'case': 'invalid',
  'covers': ['filter-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': ['t00',
                     't01',
                     't02',
                     't03',
                     't04',
                     't05',
                     't06',
                     't07',
                     't08',
                     't09',
                     't10',
                     't11',
                     't12',
                     't13',
                     't14',
                     't15',
                     't16',
                     't17',
                     't18',
                     't19',
                     't20',
                     't21',
                     't22',
                     't23',
                     't24',
                     't25',
                     't26',
                     't27',
                     't28',
                     't29',
                     't30',
                     't31',
                     't32',
                     't33',
                     't34',
                     't35',
                     't36',
                     't37',
                     't38',
                     't39',
                     't40',
                     't41',
                     't42',
                     't43',
                     't44',
                     't45',
                     't46',
                     't47',
                     't48',
                     't49',
                     't50',
                     't51',
                     't52',
                     't53',
                     't54',
                     't55',
                     't56',
                     't57',
                     't58',
                     't59',
                     't60',
                     't61',
                     't62',
                     't63',
                     't64',
                     't65',
                     't66',
                     't67',
                     't68',
                     't69',
                     't70',
                     't71',
                     't72',
                     't73',
                     't74',
                     't75',
                     't76',
                     't77',
                     't78',
                     't79',
                     't80',
                     't81',
                     't82',
                     't83',
                     't84',
                     't85',
                     't86',
                     't87',
                     't88',
                     't89',
                     't90',
                     't91',
                     't92',
                     't93',
                     't94',
                     't95',
                     't96',
                     't97',
                     't98',
                     't99',
                     'extra']}},
 {'id': 'tags-duplicate',
  'case': 'invalid',
  'covers': ['filter-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': ['x', 'x']}},
 {'id': 'tags-empty-item',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': ['']}},
 {'id': 'tags-long-item',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': ['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa']}},
 {'id': 'tags-wrong-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': 'x'}},
 {'id': 'tags-wrong-item',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z'],
            'tags': [False]}},
 {'id': 'missing-tags',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'projects': ['Z']}}]

ORACLE_BETIK = ('"""Watson 3.0.2 upstream oracle; fixed expected values from independent manual calculations."""\n'
 'import json\n'
 'import os\n'
 'from importlib.metadata import version\n'
 'import arrow\n'
 'from watson.frames import Frame, Frames\n'
 'from watson.watson import Watson\n'
 '\n'
 'def rows(g):\n'
 '    return [(x["start"],x["stop"],x["project"],x["id"],x["tags"],x["stop"]) for x in g["frames"]]\n'
 '\n'
 'def calc(g):\n'
 '    frames = Frames(rows(g))\n'
 '    return {"ids": [f.id for f in frames.filter(projects=g["projects"], tags=g["tags"])]}\n'
 '\n'
 "VECTORS = {'project': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': "
 '86440},\n'
 "                         {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                         {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                         {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': "
 '172815},\n'
 "                         {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "              'projects': ['Z'],\n"
 "              'tags': None},\n"
 "             {'ids': ['b', 'c']}),\n"
 " 'tag': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                     {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                     {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                     {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},\n"
 "                     {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "          'projects': None,\n"
 "          'tags': ['z', 'x']},\n"
 "         {'ids': ['b', 'a', 'd']}),\n"
 " 'both': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                      {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                      {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                      {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},\n"
 "                      {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "           'projects': ['Z'],\n"
 "           'tags': ['x', 'y']},\n"
 "          {'ids': ['b']}),\n"
 " 'unrestricted': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': "
 '86440},\n'
 "                              {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                              {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                              {'id': 'd',\n"
 "                               'project': 'Á',\n"
 "                               'tags': ['z', 'y'],\n"
 "                               'start': 172810,\n"
 "                               'stop': 172815},\n"
 "                              {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': "
 '172820}],\n'
 "                   'projects': None,\n"
 "                   'tags': None},\n"
 "                  {'ids': ['b', 'a', 'c', 'd', 'e']}),\n"
 " 'empty-project': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': "
 '86440},\n'
 "                               {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                               {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                               {'id': 'd',\n"
 "                                'project': 'Á',\n"
 "                                'tags': ['z', 'y'],\n"
 "                                'start': 172810,\n"
 "                                'stop': 172815},\n"
 "                               {'id': 'e',\n"
 "                                'project': 'A',\n"
 "                                'tags': ['zero'],\n"
 "                                'start': 172820,\n"
 "                                'stop': 172820}],\n"
 "                    'projects': [],\n"
 "                    'tags': None},\n"
 "                   {'ids': []}),\n"
 " 'empty-tag': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': "
 '86440},\n'
 "                           {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                           {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                           {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': "
 '172815},\n'
 "                           {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': "
 '172820}],\n'
 "                'projects': None,\n"
 "                'tags': []},\n"
 "               {'ids': []}),\n"
 " 'no-match': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                          {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                          {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                          {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': "
 '172815},\n'
 "                          {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': "
 '172820}],\n'
 "               'projects': ['missing'],\n"
 "               'tags': None},\n"
 "              {'ids': []}),\n"
 " 'empty-frames': ({'frames': [], 'projects': None, 'tags': None}, {'ids': []}),\n"
 " 'input-order': ({'frames': [{'id': 'a', 'project': 'é', 'tags': ['z', 'a'], 'start': 1, 'stop': 11},\n"
 "                             {'id': 'b', 'project': 'A', 'tags': ['z', 'é'], 'start': 1, 'stop': 11},\n"
 "                             {'id': 'c', 'project': 'é', 'tags': ['a'], 'start': 1, 'stop': 1}],\n"
 "                  'projects': None,\n"
 "                  'tags': None},\n"
 "                 {'ids': ['a', 'b', 'c']}),\n"
 " 'max-frames': ({'frames': [{'id': '0', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '1', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '2', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '3', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '4', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '5', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '6', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '7', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '8', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '9', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '10', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '11', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '12', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '13', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '14', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '15', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '16', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '17', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '18', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '19', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '20', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '21', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '22', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '23', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '24', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '25', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '26', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '27', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '28', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '29', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '30', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '31', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '32', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '33', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '34', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '35', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '36', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '37', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '38', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '39', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '40', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '41', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '42', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '43', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '44', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '45', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '46', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '47', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '48', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '49', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '50', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '51', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '52', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '53', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '54', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '55', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '56', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '57', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '58', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '59', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '60', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '61', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '62', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '63', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '64', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '65', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '66', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '67', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '68', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '69', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '70', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '71', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '72', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '73', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '74', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '75', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '76', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '77', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '78', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '79', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '80', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '81', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '82', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '83', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '84', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '85', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '86', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '87', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '88', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '89', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '90', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '91', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '92', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '93', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '94', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '95', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '96', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '97', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '98', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2},\n"
 "                            {'id': '99', 'project': 'P', 'tags': ['t'], 'start': 1, 'stop': 2}],\n"
 "                 'projects': None,\n"
 "                 'tags': None},\n"
 "                {'ids': ['0',\n"
 "                         '1',\n"
 "                         '2',\n"
 "                         '3',\n"
 "                         '4',\n"
 "                         '5',\n"
 "                         '6',\n"
 "                         '7',\n"
 "                         '8',\n"
 "                         '9',\n"
 "                         '10',\n"
 "                         '11',\n"
 "                         '12',\n"
 "                         '13',\n"
 "                         '14',\n"
 "                         '15',\n"
 "                         '16',\n"
 "                         '17',\n"
 "                         '18',\n"
 "                         '19',\n"
 "                         '20',\n"
 "                         '21',\n"
 "                         '22',\n"
 "                         '23',\n"
 "                         '24',\n"
 "                         '25',\n"
 "                         '26',\n"
 "                         '27',\n"
 "                         '28',\n"
 "                         '29',\n"
 "                         '30',\n"
 "                         '31',\n"
 "                         '32',\n"
 "                         '33',\n"
 "                         '34',\n"
 "                         '35',\n"
 "                         '36',\n"
 "                         '37',\n"
 "                         '38',\n"
 "                         '39',\n"
 "                         '40',\n"
 "                         '41',\n"
 "                         '42',\n"
 "                         '43',\n"
 "                         '44',\n"
 "                         '45',\n"
 "                         '46',\n"
 "                         '47',\n"
 "                         '48',\n"
 "                         '49',\n"
 "                         '50',\n"
 "                         '51',\n"
 "                         '52',\n"
 "                         '53',\n"
 "                         '54',\n"
 "                         '55',\n"
 "                         '56',\n"
 "                         '57',\n"
 "                         '58',\n"
 "                         '59',\n"
 "                         '60',\n"
 "                         '61',\n"
 "                         '62',\n"
 "                         '63',\n"
 "                         '64',\n"
 "                         '65',\n"
 "                         '66',\n"
 "                         '67',\n"
 "                         '68',\n"
 "                         '69',\n"
 "                         '70',\n"
 "                         '71',\n"
 "                         '72',\n"
 "                         '73',\n"
 "                         '74',\n"
 "                         '75',\n"
 "                         '76',\n"
 "                         '77',\n"
 "                         '78',\n"
 "                         '79',\n"
 "                         '80',\n"
 "                         '81',\n"
 "                         '82',\n"
 "                         '83',\n"
 "                         '84',\n"
 "                         '85',\n"
 "                         '86',\n"
 "                         '87',\n"
 "                         '88',\n"
 "                         '89',\n"
 "                         '90',\n"
 "                         '91',\n"
 "                         '92',\n"
 "                         '93',\n"
 "                         '94',\n"
 "                         '95',\n"
 "                         '96',\n"
 "                         '97',\n"
 "                         '98',\n"
 "                         '99']}),\n"
 " 'max-tags': ({'frames': [{'id': '1',\n"
 "                           'project': 'P',\n"
 "                           'tags': ['t00',\n"
 "                                    't01',\n"
 "                                    't02',\n"
 "                                    't03',\n"
 "                                    't04',\n"
 "                                    't05',\n"
 "                                    't06',\n"
 "                                    't07',\n"
 "                                    't08',\n"
 "                                    't09',\n"
 "                                    't10',\n"
 "                                    't11',\n"
 "                                    't12',\n"
 "                                    't13',\n"
 "                                    't14',\n"
 "                                    't15',\n"
 "                                    't16',\n"
 "                                    't17',\n"
 "                                    't18',\n"
 "                                    't19',\n"
 "                                    't20',\n"
 "                                    't21',\n"
 "                                    't22',\n"
 "                                    't23',\n"
 "                                    't24',\n"
 "                                    't25',\n"
 "                                    't26',\n"
 "                                    't27',\n"
 "                                    't28',\n"
 "                                    't29',\n"
 "                                    't30',\n"
 "                                    't31',\n"
 "                                    't32',\n"
 "                                    't33',\n"
 "                                    't34',\n"
 "                                    't35',\n"
 "                                    't36',\n"
 "                                    't37',\n"
 "                                    't38',\n"
 "                                    't39',\n"
 "                                    't40',\n"
 "                                    't41',\n"
 "                                    't42',\n"
 "                                    't43',\n"
 "                                    't44',\n"
 "                                    't45',\n"
 "                                    't46',\n"
 "                                    't47',\n"
 "                                    't48',\n"
 "                                    't49',\n"
 "                                    't50',\n"
 "                                    't51',\n"
 "                                    't52',\n"
 "                                    't53',\n"
 "                                    't54',\n"
 "                                    't55',\n"
 "                                    't56',\n"
 "                                    't57',\n"
 "                                    't58',\n"
 "                                    't59',\n"
 "                                    't60',\n"
 "                                    't61',\n"
 "                                    't62',\n"
 "                                    't63',\n"
 "                                    't64',\n"
 "                                    't65',\n"
 "                                    't66',\n"
 "                                    't67',\n"
 "                                    't68',\n"
 "                                    't69',\n"
 "                                    't70',\n"
 "                                    't71',\n"
 "                                    't72',\n"
 "                                    't73',\n"
 "                                    't74',\n"
 "                                    't75',\n"
 "                                    't76',\n"
 "                                    't77',\n"
 "                                    't78',\n"
 "                                    't79',\n"
 "                                    't80',\n"
 "                                    't81',\n"
 "                                    't82',\n"
 "                                    't83',\n"
 "                                    't84',\n"
 "                                    't85',\n"
 "                                    't86',\n"
 "                                    't87',\n"
 "                                    't88',\n"
 "                                    't89',\n"
 "                                    't90',\n"
 "                                    't91',\n"
 "                                    't92',\n"
 "                                    't93',\n"
 "                                    't94',\n"
 "                                    't95',\n"
 "                                    't96',\n"
 "                                    't97',\n"
 "                                    't98',\n"
 "                                    't99'],\n"
 "                           'start': 1,\n"
 "                           'stop': 4102444800}],\n"
 "               'projects': ['P'],\n"
 "               'tags': ['t00',\n"
 "                        't01',\n"
 "                        't02',\n"
 "                        't03',\n"
 "                        't04',\n"
 "                        't05',\n"
 "                        't06',\n"
 "                        't07',\n"
 "                        't08',\n"
 "                        't09',\n"
 "                        't10',\n"
 "                        't11',\n"
 "                        't12',\n"
 "                        't13',\n"
 "                        't14',\n"
 "                        't15',\n"
 "                        't16',\n"
 "                        't17',\n"
 "                        't18',\n"
 "                        't19',\n"
 "                        't20',\n"
 "                        't21',\n"
 "                        't22',\n"
 "                        't23',\n"
 "                        't24',\n"
 "                        't25',\n"
 "                        't26',\n"
 "                        't27',\n"
 "                        't28',\n"
 "                        't29',\n"
 "                        't30',\n"
 "                        't31',\n"
 "                        't32',\n"
 "                        't33',\n"
 "                        't34',\n"
 "                        't35',\n"
 "                        't36',\n"
 "                        't37',\n"
 "                        't38',\n"
 "                        't39',\n"
 "                        't40',\n"
 "                        't41',\n"
 "                        't42',\n"
 "                        't43',\n"
 "                        't44',\n"
 "                        't45',\n"
 "                        't46',\n"
 "                        't47',\n"
 "                        't48',\n"
 "                        't49',\n"
 "                        't50',\n"
 "                        't51',\n"
 "                        't52',\n"
 "                        't53',\n"
 "                        't54',\n"
 "                        't55',\n"
 "                        't56',\n"
 "                        't57',\n"
 "                        't58',\n"
 "                        't59',\n"
 "                        't60',\n"
 "                        't61',\n"
 "                        't62',\n"
 "                        't63',\n"
 "                        't64',\n"
 "                        't65',\n"
 "                        't66',\n"
 "                        't67',\n"
 "                        't68',\n"
 "                        't69',\n"
 "                        't70',\n"
 "                        't71',\n"
 "                        't72',\n"
 "                        't73',\n"
 "                        't74',\n"
 "                        't75',\n"
 "                        't76',\n"
 "                        't77',\n"
 "                        't78',\n"
 "                        't79',\n"
 "                        't80',\n"
 "                        't81',\n"
 "                        't82',\n"
 "                        't83',\n"
 "                        't84',\n"
 "                        't85',\n"
 "                        't86',\n"
 "                        't87',\n"
 "                        't88',\n"
 "                        't89',\n"
 "                        't90',\n"
 "                        't91',\n"
 "                        't92',\n"
 "                        't93',\n"
 "                        't94',\n"
 "                        't95',\n"
 "                        't96',\n"
 "                        't97',\n"
 "                        't98',\n"
 "                        't99']},\n"
 "              {'ids': ['1']}),\n"
 " 'max-project-filter': ({'frames': [{'id': '1', 'project': 't99', 'tags': [], 'start': 1, 'stop': 1}],\n"
 "                         'projects': ['t00',\n"
 "                                      't01',\n"
 "                                      't02',\n"
 "                                      't03',\n"
 "                                      't04',\n"
 "                                      't05',\n"
 "                                      't06',\n"
 "                                      't07',\n"
 "                                      't08',\n"
 "                                      't09',\n"
 "                                      't10',\n"
 "                                      't11',\n"
 "                                      't12',\n"
 "                                      't13',\n"
 "                                      't14',\n"
 "                                      't15',\n"
 "                                      't16',\n"
 "                                      't17',\n"
 "                                      't18',\n"
 "                                      't19',\n"
 "                                      't20',\n"
 "                                      't21',\n"
 "                                      't22',\n"
 "                                      't23',\n"
 "                                      't24',\n"
 "                                      't25',\n"
 "                                      't26',\n"
 "                                      't27',\n"
 "                                      't28',\n"
 "                                      't29',\n"
 "                                      't30',\n"
 "                                      't31',\n"
 "                                      't32',\n"
 "                                      't33',\n"
 "                                      't34',\n"
 "                                      't35',\n"
 "                                      't36',\n"
 "                                      't37',\n"
 "                                      't38',\n"
 "                                      't39',\n"
 "                                      't40',\n"
 "                                      't41',\n"
 "                                      't42',\n"
 "                                      't43',\n"
 "                                      't44',\n"
 "                                      't45',\n"
 "                                      't46',\n"
 "                                      't47',\n"
 "                                      't48',\n"
 "                                      't49',\n"
 "                                      't50',\n"
 "                                      't51',\n"
 "                                      't52',\n"
 "                                      't53',\n"
 "                                      't54',\n"
 "                                      't55',\n"
 "                                      't56',\n"
 "                                      't57',\n"
 "                                      't58',\n"
 "                                      't59',\n"
 "                                      't60',\n"
 "                                      't61',\n"
 "                                      't62',\n"
 "                                      't63',\n"
 "                                      't64',\n"
 "                                      't65',\n"
 "                                      't66',\n"
 "                                      't67',\n"
 "                                      't68',\n"
 "                                      't69',\n"
 "                                      't70',\n"
 "                                      't71',\n"
 "                                      't72',\n"
 "                                      't73',\n"
 "                                      't74',\n"
 "                                      't75',\n"
 "                                      't76',\n"
 "                                      't77',\n"
 "                                      't78',\n"
 "                                      't79',\n"
 "                                      't80',\n"
 "                                      't81',\n"
 "                                      't82',\n"
 "                                      't83',\n"
 "                                      't84',\n"
 "                                      't85',\n"
 "                                      't86',\n"
 "                                      't87',\n"
 "                                      't88',\n"
 "                                      't89',\n"
 "                                      't90',\n"
 "                                      't91',\n"
 "                                      't92',\n"
 "                                      't93',\n"
 "                                      't94',\n"
 "                                      't95',\n"
 "                                      't96',\n"
 "                                      't97',\n"
 "                                      't98',\n"
 "                                      't99'],\n"
 "                         'tags': None},\n"
 "                        {'ids': ['1']}),\n"
 " 'max-text': ({'frames': [{'id': "
 "'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',\n"
 "                           'project': "
 "'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',\n"
 "                           'tags': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],\n"
 "                           'start': 1,\n"
 "                           'stop': 2}],\n"
 "               'projects': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],\n"
 "               'tags': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé']},\n"
 "              {'ids': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé']})}\n"
 'def main():\n'
 '    assert version("td-watson") == "3.0.2"\n'
 '    assert os.environ.get("TZ") == "UTC"\n'
 '    results = {}\n'
 '    for name,(given,expected) in VECTORS.items():\n'
 '        result = calc(given)\n'
 '        assert result == expected, (name, result, expected)\n'
 '        results[name] = result\n'
 '    print(json.dumps(results, sort_keys=True, separators=(",",":")))\n'
 '\n'
 'if __name__ == "__main__":\n'
 '    main()\n')
