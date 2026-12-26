"""KUDÜS bağımsız test tanımı; beklentiler upstream çağrısından önce sabitlendi."""

AD = 'watson-report'

SURUM = '0.1.0'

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
 'entry_path': 'watson/watson.py',
 'symbol': 'Watson.report',
 'yerel_kok': 'kaynaklar/watson-ab71f36439fb13df0c8168e7f68dfead9057893e',
 'esleme': 'Girdi tam olarak '
           '`{"frames":[...],"from_day":epoch,"to_day":epoch,"projects":[string,...]|null,"tags":[string,...]|null}`. '
           "Ortak frame kuralları. from_day/to_day 86400'e tam bölünen, ortak timestamp sınırlarındaki UTC "
           'gece yarısı epoch saniyeleri; from_day <= to_day. Gün aralığı dahil, yalnız tamamen içinde olan '
           "frame'ler: start >= from_day ve stop < to_day+86400. Kısmi frame dahil edilmez. Filtreler null "
           "veya 0..100 benzersiz öğe; Watson.report'un `projects or None`, `tags or None` semantiği "
           'nedeniyle boş liste de kısıt yok. Projeler ve tagler kesişim; bir frame en az bir seçili etiketi '
           'taşımalı; seçili etiketler verilmişse raporda yalnız bu etiketler listelenir. Proje süresinde '
           'her eşleşen frame bir kez sayılır; her tag kendi frame süresinin tamamını alır. Çıktı '
           '`{"from_day":integer,"to_day":integer,"total_seconds":integer,"projects":[{"project":string,"seconds":integer,"tags":[{"tag":string,"seconds":integer}]}]}`. '
           'Proje/etiket sıralı; boş aralıkta total 0, projects []. Sıfır süreli frame/proje/etiket geçerli. '
           'Kaynak `watson/watson.py`, `Watson.report`; `watson/frames.py` ve `watson/utils.py` da kanıt. '
           'Oracle doğrudan Watson.report(arrow.get(from_day), '
           'arrow.get(to_day),current=False,projects=...,tags=...,include_partial_frames=False), name/time '
           've timespan çıktı alanları eşlenir. Üretim, aynı algoritmanın dosyasız çekirdek uyarlamasını '
           "kullanır. Açık UTC günleri, uygulama saatini ve config'i ortadan kaldırır.",
 'files': [{'upstream_path': 'LICENSE', 'role': 'license'},
           {'upstream_path': 'watson/frames.py', 'role': 'code'},
           {'upstream_path': 'watson/watson.py', 'role': 'code'},
           {'upstream_path': 'watson/utils.py', 'role': 'code'}],
 'component': {'id': 'watson-source',
               'spdx': 'MIT',
               'hak_sahibi': 'Tailordev (2015), Julien Maupetit (2026)'},
 'oracle_environment': 'Watson 3.0.2 sabit wheel; TZ=UTC; PYTHONPATH Watson oracle-site dizini'}

ACIKLAMA = 'Report completed Watson frame project and tag totals within inclusive UTC calendar days.'

GOVDE = ('Girdi tam olarak '
 '`{"frames":[...],"from_day":epoch,"to_day":epoch,"projects":[string,...]|null,"tags":[string,...]|null}`. '
 "Ortak frame kuralları. from_day/to_day 86400'e tam bölünen, ortak timestamp sınırlarındaki UTC gece yarısı "
 "epoch saniyeleri; from_day <= to_day. Gün aralığı dahil, yalnız tamamen içinde olan frame'ler: start >= "
 'from_day ve stop < to_day+86400. Kısmi frame dahil edilmez. Filtreler null veya 0..100 benzersiz öğe; '
 "Watson.report'un `projects or None`, `tags or None` semantiği nedeniyle boş liste de kısıt yok. Projeler "
 've tagler kesişim; bir frame en az bir seçili etiketi taşımalı; seçili etiketler verilmişse raporda yalnız '
 'bu etiketler listelenir. Proje süresinde her eşleşen frame bir kez sayılır; her tag kendi frame süresinin '
 'tamamını alır. Çıktı '
 '`{"from_day":integer,"to_day":integer,"total_seconds":integer,"projects":[{"project":string,"seconds":integer,"tags":[{"tag":string,"seconds":integer}]}]}`. '
 'Proje/etiket sıralı; boş aralıkta total 0, projects []. Sıfır süreli frame/proje/etiket geçerli. Kaynak '
 '`watson/watson.py`, `Watson.report`; `watson/frames.py` ve `watson/utils.py` da kanıt. Oracle doğrudan '
 'Watson.report(arrow.get(from_day), '
 'arrow.get(to_day),current=False,projects=...,tags=...,include_partial_frames=False), name/time ve timespan '
 'çıktı alanları eşlenir. Üretim, aynı algoritmanın dosyasız çekirdek uyarlamasını kullanır. Açık UTC '
 "günleri, uygulama saatini ve config'i ortadan kaldırır.\n"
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
 'required': ['frames', 'from_day', 'to_day', 'projects', 'tags'],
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
                'from_day': {'type': 'integer', 'minimum': 1, 'maximum': 4102444800, 'multipleOf': 86400},
                'to_day': {'type': 'integer', 'minimum': 1, 'maximum': 4102444800, 'multipleOf': 86400},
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
 'required': ['from_day', 'to_day', 'total_seconds', 'projects'],
 'properties': {'from_day': {'type': 'integer', 'minimum': 1, 'maximum': 4102444800, 'multipleOf': 86400},
                'to_day': {'type': 'integer', 'minimum': 1, 'maximum': 4102444800, 'multipleOf': 86400},
                'total_seconds': {'type': 'integer', 'minimum': 0},
                'projects': {'type': 'array',
                             'minItems': 0,
                             'maxItems': 100,
                             'items': {'type': 'object',
                                       'additionalProperties': False,
                                       'required': ['project', 'seconds', 'tags'],
                                       'properties': {'project': {'type': 'string',
                                                                  'minLength': 1,
                                                                  'maxLength': 100},
                                                      'seconds': {'type': 'integer', 'minimum': 0},
                                                      'tags': {'type': 'array',
                                                               'minItems': 0,
                                                               'maxItems': 10000,
                                                               'items': {'type': 'object',
                                                                         'additionalProperties': False,
                                                                         'required': ['tag', 'seconds'],
                                                                         'properties': {'tag': {'type': 'string',
                                                                                                'minLength': 1,
                                                                                                'maxLength': 100},
                                                                                        'seconds': {'type': 'integer',
                                                                                                    'minimum': 0}}},
                                                               'uniqueItems': False}}},
                             'uniqueItems': False}}}

BOLUMLER = ['all', 'project', 'tag', 'both']

SINIRLAR = ['day', 'filter-count', 'frame-count', 'tag-count', 'text-length', 'timestamp']

UCLAR = ['empty-filter',
 'no-match',
 'partial',
 'zero',
 'overlap',
 'unicode',
 'empty-frames',
 'duplicate-id',
 'reversed-frame']

KAPSAM = {'all': 'Tüm frame ve etiketler.',
 'project': 'Proje filtresi.',
 'tag': 'Etiket filtresi ve yalnız seçilen etiketler.',
 'both': 'Proje ve etiket kesişimi.',
 'day': 'UTC gece yarısı, ilk ve son gün sınırları.',
 'filter-count': 'Filtre 0..100 benzersiz öğe.',
 'frame-count': 'Frame sayısı 0..100.',
 'tag-count': 'Frame başına 0..100 benzersiz etiket.',
 'text-length': 'Metin uzunluğu 1..100 Unicode karakteri.',
 'timestamp': 'Epoch 1..4102444800 saniye.',
 'empty-filter': 'Boş filtre kısıt koymaz.',
 'no-match': 'Eşleşme yok.',
 'partial': 'Kısmen çakışan zaman dilimleri atlanır.',
 'zero': 'Sıfır süreli proje ve etiket döner.',
 'overlap': 'Çakışan bağımsız frame süreleri toplanır.',
 'unicode': 'Unicode sıralaması.',
 'empty-frames': 'Boş frame dizisi geçerli.',
 'duplicate-id': 'Tekrarlanan ID reddedilir.',
 'reversed-frame': 'stop < start reddedilir.'}

ORNEK_GECERLI = 'all'

ORNEK_GECERSIZ = 'day-zero'

OGRETI = ('Girdi tam olarak '
 '`{"frames":[...],"from_day":epoch,"to_day":epoch,"projects":[string,...]|null,"tags":[string,...]|null}`. '
 "Ortak frame kuralları. from_day/to_day 86400'e tam bölünen, ortak timestamp sınırlarındaki UTC gece yarısı "
 "epoch saniyeleri; from_day <= to_day. Gün aralığı dahil, yalnız tamamen içinde olan frame'ler: start >= "
 'from_day ve stop < to_day+86400. Kısmi frame dahil edilmez. Filtreler null veya 0..100 benzersiz öğe; '
 "Watson.report'un `projects or None`, `tags or None` semantiği nedeniyle boş liste de kısıt yok. Projeler "
 've tagler kesişim; bir frame en az bir seçili etiketi taşımalı; seçili etiketler verilmişse raporda yalnız '
 'bu etiketler listelenir. Proje süresinde her eşleşen frame bir kez sayılır; her tag kendi frame süresinin '
 'tamamını alır. Çıktı '
 '`{"from_day":integer,"to_day":integer,"total_seconds":integer,"projects":[{"project":string,"seconds":integer,"tags":[{"tag":string,"seconds":integer}]}]}`. '
 'Proje/etiket sıralı; boş aralıkta total 0, projects []. Sıfır süreli frame/proje/etiket geçerli. Kaynak '
 '`watson/watson.py`, `Watson.report`; `watson/frames.py` ve `watson/utils.py` da kanıt. Oracle doğrudan '
 'Watson.report(arrow.get(from_day), '
 'arrow.get(to_day),current=False,projects=...,tags=...,include_partial_frames=False), name/time ve timespan '
 'çıktı alanları eşlenir. Üretim, aynı algoritmanın dosyasız çekirdek uyarlamasını kullanır. Açık UTC '
 "günleri, uygulama saatini ve config'i ortadan kaldırır.")

KAYNAK = ('Sabit Watson 3.0.2 kaynağı: Watson.report. Oracle tarafından gerçek upstream sembolü çağrılır. Tüm başarı '
 'sonuçları beklenen JSON nesnesiyle karşılaştırılır. UTC zaman dilimi kullanılır.')

KAPSANMAYAN = 'Watson uygulaması, CLI, zaman konfigürasyonu ve devam eden kayıtlar bu sözleşme dışında.'

BEKLENEN_MD = ('# Önceden belirlenmiş sonuçlar\n'
 '\n'
 'Girdiler ve sonuçlar el hesabıyla belirlendi. Süre farkı stop-start, toplamlar ilgili frame sürelerinin '
 'toplamıdır. Geçersizler sözleşmeye göre INVALID_INPUT, çıkış 2. Gerçek Watson.report çağrısı ile bütün '
 'başarı beklentileri ayrı süreçte doğrulanır.\n'
 '\n'
 '- all: '
 '{"from_day":86400,"to_day":172800,"total_seconds":65,"projects":[{"project":"A","seconds":10,"tags":[{"tag":"x","seconds":10},{"tag":"zero","seconds":0}]},{"project":"Z","seconds":50,"tags":[{"tag":"x","seconds":30},{"tag":"y","seconds":30}]},{"project":"Á","seconds":5,"tags":[{"tag":"y","seconds":5},{"tag":"z","seconds":5}]}]}\n'
 '- project: '
 '{"from_day":86400,"to_day":172800,"total_seconds":50,"projects":[{"project":"Z","seconds":50,"tags":[{"tag":"x","seconds":30},{"tag":"y","seconds":30}]}]}\n'
 '- tag: '
 '{"from_day":86400,"to_day":172800,"total_seconds":40,"projects":[{"project":"A","seconds":10,"tags":[{"tag":"x","seconds":10}]},{"project":"Z","seconds":30,"tags":[{"tag":"x","seconds":30}]}]}\n'
 '- both: '
 '{"from_day":86400,"to_day":172800,"total_seconds":30,"projects":[{"project":"Z","seconds":30,"tags":[{"tag":"x","seconds":30},{"tag":"y","seconds":30}]}]}\n'
 '- empty-filters: '
 '{"from_day":86400,"to_day":172800,"total_seconds":65,"projects":[{"project":"A","seconds":10,"tags":[{"tag":"x","seconds":10},{"tag":"zero","seconds":0}]},{"project":"Z","seconds":50,"tags":[{"tag":"x","seconds":30},{"tag":"y","seconds":30}]},{"project":"Á","seconds":5,"tags":[{"tag":"y","seconds":5},{"tag":"z","seconds":5}]}]}\n'
 '- no-match: {"from_day":86400,"to_day":172800,"total_seconds":0,"projects":[]}\n'
 '- empty-frames: {"from_day":86400,"to_day":172800,"total_seconds":0,"projects":[]}\n'
 '- single-day: '
 '{"from_day":86400,"to_day":86400,"total_seconds":2,"projects":[{"project":"P","seconds":2,"tags":[{"tag":"x","seconds":1},{"tag":"y","seconds":1},{"tag":"z","seconds":0}]}]}\n'
 '- max-day: '
 '{"from_day":4102444800,"to_day":4102444800,"total_seconds":0,"projects":[{"project":"Z","seconds":0,"tags":[{"tag":"x","seconds":0}]}]}\n'
 '- max-frames: '
 '{"from_day":86400,"to_day":172800,"total_seconds":100,"projects":[{"project":"P","seconds":100,"tags":[{"tag":"t","seconds":100}]}]}\n'
 '- max-tags: '
 '{"from_day":86400,"to_day":172800,"total_seconds":1,"projects":[{"project":"P","seconds":1,"tags":[{"tag":"t00","seconds":1},{"tag":"t01","seconds":1},{"tag":"t02","seconds":1},{"tag":"t03","seconds":1},{"tag":"t04","seconds":1},{"tag":"t05","seconds":1},{"tag":"t06","seconds":1},{"tag":"t07","seconds":1},{"tag":"t08","seconds":1},{"tag":"t09","seconds":1},{"tag":"t10","seconds":1},{"tag":"t11","seconds":1},{"tag":"t12","seconds":1},{"tag":"t13","seconds":1},{"tag":"t14","seconds":1},{"tag":"t15","seconds":1},{"tag":"t16","seconds":1},{"tag":"t17","seconds":1},{"tag":"t18","seconds":1},{"tag":"t19","seconds":1},{"tag":"t20","seconds":1},{"tag":"t21","seconds":1},{"tag":"t22","seconds":1},{"tag":"t23","seconds":1},{"tag":"t24","seconds":1},{"tag":"t25","seconds":1},{"tag":"t26","seconds":1},{"tag":"t27","seconds":1},{"tag":"t28","seconds":1},{"tag":"t29","seconds":1},{"tag":"t30","seconds":1},{"tag":"t31","seconds":1},{"tag":"t32","seconds":1},{"tag":"t33","seconds":1},{"tag":"t34","seconds":1},{"tag":"t35","seconds":1},{"tag":"t36","seconds":1},{"tag":"t37","seconds":1},{"tag":"t38","seconds":1},{"tag":"t39","seconds":1},{"tag":"t40","seconds":1},{"tag":"t41","seconds":1},{"tag":"t42","seconds":1},{"tag":"t43","seconds":1},{"tag":"t44","seconds":1},{"tag":"t45","seconds":1},{"tag":"t46","seconds":1},{"tag":"t47","seconds":1},{"tag":"t48","seconds":1},{"tag":"t49","seconds":1},{"tag":"t50","seconds":1},{"tag":"t51","seconds":1},{"tag":"t52","seconds":1},{"tag":"t53","seconds":1},{"tag":"t54","seconds":1},{"tag":"t55","seconds":1},{"tag":"t56","seconds":1},{"tag":"t57","seconds":1},{"tag":"t58","seconds":1},{"tag":"t59","seconds":1},{"tag":"t60","seconds":1},{"tag":"t61","seconds":1},{"tag":"t62","seconds":1},{"tag":"t63","seconds":1},{"tag":"t64","seconds":1},{"tag":"t65","seconds":1},{"tag":"t66","seconds":1},{"tag":"t67","seconds":1},{"tag":"t68","seconds":1},{"tag":"t69","seconds":1},{"tag":"t70","seconds":1},{"tag":"t71","seconds":1},{"tag":"t72","seconds":1},{"tag":"t73","seconds":1},{"tag":"t74","seconds":1},{"tag":"t75","seconds":1},{"tag":"t76","seconds":1},{"tag":"t77","seconds":1},{"tag":"t78","seconds":1},{"tag":"t79","seconds":1},{"tag":"t80","seconds":1},{"tag":"t81","seconds":1},{"tag":"t82","seconds":1},{"tag":"t83","seconds":1},{"tag":"t84","seconds":1},{"tag":"t85","seconds":1},{"tag":"t86","seconds":1},{"tag":"t87","seconds":1},{"tag":"t88","seconds":1},{"tag":"t89","seconds":1},{"tag":"t90","seconds":1},{"tag":"t91","seconds":1},{"tag":"t92","seconds":1},{"tag":"t93","seconds":1},{"tag":"t94","seconds":1},{"tag":"t95","seconds":1},{"tag":"t96","seconds":1},{"tag":"t97","seconds":1},{"tag":"t98","seconds":1},{"tag":"t99","seconds":1}]}]}\n'
 '- max-project-filter: '
 '{"from_day":86400,"to_day":172800,"total_seconds":1,"projects":[{"project":"t99","seconds":1,"tags":[]}]}\n'
 '- max-text: '
 '{"from_day":86400,"to_day":172800,"total_seconds":1,"projects":[{"project":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé","seconds":1,"tags":[{"tag":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé","seconds":1}]}]}\n'
 '- overlap-unicode: '
 '{"from_day":86400,"to_day":172800,"total_seconds":20,"projects":[{"project":"A","seconds":10,"tags":[{"tag":"z","seconds":10},{"tag":"é","seconds":10}]},{"project":"é","seconds":10,"tags":[{"tag":"a","seconds":10},{"tag":"z","seconds":10}]}]}\n'
 '- day-zero: {"error":"INVALID_INPUT"}\n'
 '- day-fraction: {"error":"INVALID_INPUT"}\n'
 '- day-too-high: {"error":"INVALID_INPUT"}\n'
 '- day-reversed: {"error":"INVALID_INPUT"}\n'
 '- day-boolean: {"error":"INVALID_INPUT"}\n'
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
 '- missing-tags: {"error":"INVALID_INPUT"}\n'
 '- partial-frame: '
 '{"from_day":86400,"to_day":86400,"total_seconds":2,"projects":[{"project":"P","seconds":2,"tags":[{"tag":"x","seconds":1},{"tag":"y","seconds":1},{"tag":"z","seconds":0}]}]}\n'
 '- frame-min: {"from_day":86400,"to_day":86400,"total_seconds":0,"projects":[]}\n'
 '- missing-from: {"error":"INVALID_INPUT"}\n'
 '- missing-to: {"error":"INVALID_INPUT"}')

VEKTORLER = [{'id': 'all',
  'case': 'typical',
  'covers': ['all'],
  'oracle': 'upstream:all',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 65,
               'projects': [{'project': 'A',
                             'seconds': 10,
                             'tags': [{'tag': 'x', 'seconds': 10}, {'tag': 'zero', 'seconds': 0}]},
                            {'project': 'Z',
                             'seconds': 50,
                             'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]},
                            {'project': 'Á',
                             'seconds': 5,
                             'tags': [{'tag': 'y', 'seconds': 5}, {'tag': 'z', 'seconds': 5}]}]}},
 {'id': 'project',
  'case': 'typical',
  'covers': ['project'],
  'oracle': 'upstream:project',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': ['Z'],
            'tags': None},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 50,
               'projects': [{'project': 'Z',
                             'seconds': 50,
                             'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]}]}},
 {'id': 'tag',
  'case': 'typical',
  'covers': ['tag'],
  'oracle': 'upstream:tag',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': ['x']},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 40,
               'projects': [{'project': 'A', 'seconds': 10, 'tags': [{'tag': 'x', 'seconds': 10}]},
                            {'project': 'Z', 'seconds': 30, 'tags': [{'tag': 'x', 'seconds': 30}]}]}},
 {'id': 'both',
  'case': 'typical',
  'covers': ['both'],
  'oracle': 'upstream:both',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': ['Z'],
            'tags': ['y', 'x']},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 30,
               'projects': [{'project': 'Z',
                             'seconds': 30,
                             'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]}]}},
 {'id': 'empty-filters',
  'case': 'edge',
  'covers': ['empty-filter'],
  'oracle': 'upstream:empty-filters',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': [],
            'tags': []},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 65,
               'projects': [{'project': 'A',
                             'seconds': 10,
                             'tags': [{'tag': 'x', 'seconds': 10}, {'tag': 'zero', 'seconds': 0}]},
                            {'project': 'Z',
                             'seconds': 50,
                             'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]},
                            {'project': 'Á',
                             'seconds': 5,
                             'tags': [{'tag': 'y', 'seconds': 5}, {'tag': 'z', 'seconds': 5}]}]}},
 {'id': 'no-match',
  'case': 'edge',
  'covers': ['no-match'],
  'oracle': 'upstream:no-match',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': ['missing'],
            'tags': None},
  'expected': {'from_day': 86400, 'to_day': 172800, 'total_seconds': 0, 'projects': []}},
 {'id': 'empty-frames',
  'case': 'edge',
  'covers': ['empty-frames'],
  'oracle': 'upstream:empty-frames',
  'input': {'frames': [], 'from_day': 86400, 'to_day': 172800, 'projects': None, 'tags': None},
  'expected': {'from_day': 86400, 'to_day': 172800, 'total_seconds': 0, 'projects': []}},
 {'id': 'single-day',
  'case': 'boundary',
  'covers': ['day', 'partial', 'zero'],
  'oracle': 'upstream:single-day',
  'input': {'frames': [{'id': 'before', 'project': 'skip', 'tags': ['x'], 'start': 86399, 'stop': 86400},
                       {'id': 'first', 'project': 'P', 'tags': ['x'], 'start': 86400, 'stop': 86401},
                       {'id': 'last', 'project': 'P', 'tags': ['y'], 'start': 172798, 'stop': 172799},
                       {'id': 'next', 'project': 'skip', 'tags': ['x'], 'start': 172800, 'stop': 172800},
                       {'id': 'partial', 'project': 'skip', 'tags': ['x'], 'start': 172799, 'stop': 172800},
                       {'id': 'midnight-zero', 'project': 'P', 'tags': ['z'], 'start': 86400, 'stop': 86400}],
            'from_day': 86400,
            'to_day': 86400,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 86400,
               'to_day': 86400,
               'total_seconds': 2,
               'projects': [{'project': 'P',
                             'seconds': 2,
                             'tags': [{'tag': 'x', 'seconds': 1},
                                      {'tag': 'y', 'seconds': 1},
                                      {'tag': 'z', 'seconds': 0}]}]}},
 {'id': 'max-day',
  'case': 'boundary',
  'covers': ['day', 'timestamp'],
  'oracle': 'upstream:max-day',
  'input': {'frames': [{'id': 'a', 'project': 'Z', 'tags': ['x'], 'start': 4102444800, 'stop': 4102444800}],
            'from_day': 4102444800,
            'to_day': 4102444800,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 4102444800,
               'to_day': 4102444800,
               'total_seconds': 0,
               'projects': [{'project': 'Z', 'seconds': 0, 'tags': [{'tag': 'x', 'seconds': 0}]}]}},
 {'id': 'max-frames',
  'case': 'boundary',
  'covers': ['frame-count'],
  'oracle': 'upstream:max-frames',
  'input': {'frames': [{'id': '0', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '2', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '3', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '4', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '5', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '6', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '7', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '8', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '9', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '10', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '11', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '12', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '13', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '14', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '15', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '16', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '17', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '18', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '19', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '20', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '21', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '22', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '23', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '24', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '25', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '26', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '27', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '28', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '29', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '30', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '31', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '32', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '33', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '34', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '35', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '36', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '37', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '38', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '39', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '40', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '41', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '42', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '43', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '44', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '45', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '46', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '47', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '48', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '49', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '50', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '51', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '52', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '53', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '54', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '55', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '56', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '57', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '58', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '59', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '60', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '61', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '62', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '63', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '64', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '65', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '66', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '67', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '68', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '69', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '70', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '71', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '72', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '73', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '74', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '75', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '76', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '77', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '78', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '79', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '80', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '81', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '82', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '83', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '84', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '85', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '86', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '87', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '88', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '89', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '90', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '91', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '92', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '93', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '94', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '95', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '96', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '97', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '98', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '99', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 100,
               'projects': [{'project': 'P', 'seconds': 100, 'tags': [{'tag': 't', 'seconds': 100}]}]}},
 {'id': 'max-tags',
  'case': 'boundary',
  'covers': ['tag-count', 'filter-count'],
  'oracle': 'upstream:max-tags',
  'input': {'frames': [{'id': 'a',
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
                        'start': 86400,
                        'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 1,
               'projects': [{'project': 'P',
                             'seconds': 1,
                             'tags': [{'tag': 't00', 'seconds': 1},
                                      {'tag': 't01', 'seconds': 1},
                                      {'tag': 't02', 'seconds': 1},
                                      {'tag': 't03', 'seconds': 1},
                                      {'tag': 't04', 'seconds': 1},
                                      {'tag': 't05', 'seconds': 1},
                                      {'tag': 't06', 'seconds': 1},
                                      {'tag': 't07', 'seconds': 1},
                                      {'tag': 't08', 'seconds': 1},
                                      {'tag': 't09', 'seconds': 1},
                                      {'tag': 't10', 'seconds': 1},
                                      {'tag': 't11', 'seconds': 1},
                                      {'tag': 't12', 'seconds': 1},
                                      {'tag': 't13', 'seconds': 1},
                                      {'tag': 't14', 'seconds': 1},
                                      {'tag': 't15', 'seconds': 1},
                                      {'tag': 't16', 'seconds': 1},
                                      {'tag': 't17', 'seconds': 1},
                                      {'tag': 't18', 'seconds': 1},
                                      {'tag': 't19', 'seconds': 1},
                                      {'tag': 't20', 'seconds': 1},
                                      {'tag': 't21', 'seconds': 1},
                                      {'tag': 't22', 'seconds': 1},
                                      {'tag': 't23', 'seconds': 1},
                                      {'tag': 't24', 'seconds': 1},
                                      {'tag': 't25', 'seconds': 1},
                                      {'tag': 't26', 'seconds': 1},
                                      {'tag': 't27', 'seconds': 1},
                                      {'tag': 't28', 'seconds': 1},
                                      {'tag': 't29', 'seconds': 1},
                                      {'tag': 't30', 'seconds': 1},
                                      {'tag': 't31', 'seconds': 1},
                                      {'tag': 't32', 'seconds': 1},
                                      {'tag': 't33', 'seconds': 1},
                                      {'tag': 't34', 'seconds': 1},
                                      {'tag': 't35', 'seconds': 1},
                                      {'tag': 't36', 'seconds': 1},
                                      {'tag': 't37', 'seconds': 1},
                                      {'tag': 't38', 'seconds': 1},
                                      {'tag': 't39', 'seconds': 1},
                                      {'tag': 't40', 'seconds': 1},
                                      {'tag': 't41', 'seconds': 1},
                                      {'tag': 't42', 'seconds': 1},
                                      {'tag': 't43', 'seconds': 1},
                                      {'tag': 't44', 'seconds': 1},
                                      {'tag': 't45', 'seconds': 1},
                                      {'tag': 't46', 'seconds': 1},
                                      {'tag': 't47', 'seconds': 1},
                                      {'tag': 't48', 'seconds': 1},
                                      {'tag': 't49', 'seconds': 1},
                                      {'tag': 't50', 'seconds': 1},
                                      {'tag': 't51', 'seconds': 1},
                                      {'tag': 't52', 'seconds': 1},
                                      {'tag': 't53', 'seconds': 1},
                                      {'tag': 't54', 'seconds': 1},
                                      {'tag': 't55', 'seconds': 1},
                                      {'tag': 't56', 'seconds': 1},
                                      {'tag': 't57', 'seconds': 1},
                                      {'tag': 't58', 'seconds': 1},
                                      {'tag': 't59', 'seconds': 1},
                                      {'tag': 't60', 'seconds': 1},
                                      {'tag': 't61', 'seconds': 1},
                                      {'tag': 't62', 'seconds': 1},
                                      {'tag': 't63', 'seconds': 1},
                                      {'tag': 't64', 'seconds': 1},
                                      {'tag': 't65', 'seconds': 1},
                                      {'tag': 't66', 'seconds': 1},
                                      {'tag': 't67', 'seconds': 1},
                                      {'tag': 't68', 'seconds': 1},
                                      {'tag': 't69', 'seconds': 1},
                                      {'tag': 't70', 'seconds': 1},
                                      {'tag': 't71', 'seconds': 1},
                                      {'tag': 't72', 'seconds': 1},
                                      {'tag': 't73', 'seconds': 1},
                                      {'tag': 't74', 'seconds': 1},
                                      {'tag': 't75', 'seconds': 1},
                                      {'tag': 't76', 'seconds': 1},
                                      {'tag': 't77', 'seconds': 1},
                                      {'tag': 't78', 'seconds': 1},
                                      {'tag': 't79', 'seconds': 1},
                                      {'tag': 't80', 'seconds': 1},
                                      {'tag': 't81', 'seconds': 1},
                                      {'tag': 't82', 'seconds': 1},
                                      {'tag': 't83', 'seconds': 1},
                                      {'tag': 't84', 'seconds': 1},
                                      {'tag': 't85', 'seconds': 1},
                                      {'tag': 't86', 'seconds': 1},
                                      {'tag': 't87', 'seconds': 1},
                                      {'tag': 't88', 'seconds': 1},
                                      {'tag': 't89', 'seconds': 1},
                                      {'tag': 't90', 'seconds': 1},
                                      {'tag': 't91', 'seconds': 1},
                                      {'tag': 't92', 'seconds': 1},
                                      {'tag': 't93', 'seconds': 1},
                                      {'tag': 't94', 'seconds': 1},
                                      {'tag': 't95', 'seconds': 1},
                                      {'tag': 't96', 'seconds': 1},
                                      {'tag': 't97', 'seconds': 1},
                                      {'tag': 't98', 'seconds': 1},
                                      {'tag': 't99', 'seconds': 1}]}]}},
 {'id': 'max-project-filter',
  'case': 'boundary',
  'covers': ['filter-count'],
  'oracle': 'upstream:max-project-filter',
  'input': {'frames': [{'id': 'a', 'project': 't99', 'tags': [], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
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
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 1,
               'projects': [{'project': 't99', 'seconds': 1, 'tags': []}]}},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['text-length'],
  'oracle': 'upstream:max-text',
  'input': {'frames': [{'id': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                        'project': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                        'tags': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
                        'start': 86400,
                        'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
            'tags': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé']},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 1,
               'projects': [{'project': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                             'seconds': 1,
                             'tags': [{'tag': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                                       'seconds': 1}]}]}},
 {'id': 'overlap-unicode',
  'case': 'edge',
  'covers': ['overlap', 'unicode'],
  'oracle': 'upstream:overlap-unicode',
  'input': {'frames': [{'id': 'a', 'project': 'é', 'tags': ['z', 'a'], 'start': 86400, 'stop': 86410},
                       {'id': 'b', 'project': 'A', 'tags': ['z', 'é'], 'start': 86400, 'stop': 86410}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 86400,
               'to_day': 172800,
               'total_seconds': 20,
               'projects': [{'project': 'A',
                             'seconds': 10,
                             'tags': [{'tag': 'z', 'seconds': 10}, {'tag': 'é', 'seconds': 10}]},
                            {'project': 'é',
                             'seconds': 10,
                             'tags': [{'tag': 'a', 'seconds': 10}, {'tag': 'z', 'seconds': 10}]}]}},
 {'id': 'day-zero',
  'case': 'invalid',
  'covers': ['day'],
  'oracle': 'sozlesme',
  'input': {'frames': [], 'from_day': 0, 'to_day': 172800, 'projects': None, 'tags': None}},
 {'id': 'day-fraction',
  'case': 'invalid',
  'covers': ['day'],
  'oracle': 'sozlesme',
  'input': {'frames': [], 'from_day': 86401, 'to_day': 172800, 'projects': None, 'tags': None}},
 {'id': 'day-too-high',
  'case': 'invalid',
  'covers': ['day'],
  'oracle': 'sozlesme',
  'input': {'frames': [], 'from_day': 86400, 'to_day': 4102531200, 'projects': None, 'tags': None}},
 {'id': 'day-reversed',
  'case': 'invalid',
  'covers': ['day'],
  'oracle': 'sozlesme',
  'input': {'frames': [], 'from_day': 172800, 'to_day': 86400, 'projects': None, 'tags': None}},
 {'id': 'day-boolean',
  'case': 'invalid',
  'covers': ['day'],
  'oracle': 'sozlesme',
  'input': {'frames': [], 'from_day': True, 'to_day': 172800, 'projects': None, 'tags': None}},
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'empty-id',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'empty-frame-project',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': '', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'empty-frame-tag',
  'case': 'invalid',
  'covers': ['text-length'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': [''], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'frame-min-out',
  'case': 'invalid',
  'covers': ['timestamp'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 0, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'frame-max-out',
  'case': 'invalid',
  'covers': ['timestamp'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 4102444801}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'frame-reversed',
  'case': 'invalid',
  'covers': ['reversed-frame'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86399}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'duplicate-id',
  'case': 'invalid',
  'covers': ['duplicate-id'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},
                       {'id': '1', 'project': 'Q', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'duplicate-tags',
  'case': 'invalid',
  'covers': ['tag-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t', 't'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'frame-extra',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401, 'extra': 1}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'frame-missing',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'frame-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [None], 'from_day': 86400, 'to_day': 172800, 'projects': None, 'tags': None}},
 {'id': 'start-bool',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': True, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'stop-string',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': '86401'}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'start-fraction',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400.5, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'tags-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': 't', 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'tags-item-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': 'P', 'tags': [1], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'project-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': '1', 'project': True, 'tags': ['t'], 'start': 86400, 'stop': 86401}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'missing-frames',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'from_day': 86400, 'to_day': 172800, 'projects': None, 'tags': None}},
 {'id': 'extra-top',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
            'tags': None,
            'extra': 1}},
 {'id': 'frames-type',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': 'bad', 'from_day': 86400, 'to_day': 172800, 'projects': None, 'tags': None}},
 {'id': 'projects-over-count',
  'case': 'invalid',
  'covers': ['filter-count'],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None,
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
            'from_day': 86400,
            'to_day': 172800,
            'projects': None}},
 {'id': 'partial-frame',
  'case': 'edge',
  'covers': ['partial', 'zero'],
  'oracle': 'upstream:partial-frame',
  'input': {'frames': [{'id': 'before', 'project': 'skip', 'tags': ['x'], 'start': 86399, 'stop': 86400},
                       {'id': 'first', 'project': 'P', 'tags': ['x'], 'start': 86400, 'stop': 86401},
                       {'id': 'last', 'project': 'P', 'tags': ['y'], 'start': 172798, 'stop': 172799},
                       {'id': 'next', 'project': 'skip', 'tags': ['x'], 'start': 172800, 'stop': 172800},
                       {'id': 'partial', 'project': 'skip', 'tags': ['x'], 'start': 172799, 'stop': 172800},
                       {'id': 'midnight-zero', 'project': 'P', 'tags': ['z'], 'start': 86400, 'stop': 86400}],
            'from_day': 86400,
            'to_day': 86400,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 86400,
               'to_day': 86400,
               'total_seconds': 2,
               'projects': [{'project': 'P',
                             'seconds': 2,
                             'tags': [{'tag': 'x', 'seconds': 1},
                                      {'tag': 'y', 'seconds': 1},
                                      {'tag': 'z', 'seconds': 0}]}]}},
 {'id': 'frame-min',
  'case': 'boundary',
  'covers': ['timestamp'],
  'oracle': 'upstream:frame-min',
  'input': {'frames': [{'id': 'x', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1}],
            'from_day': 86400,
            'to_day': 86400,
            'projects': None,
            'tags': None},
  'expected': {'from_day': 86400, 'to_day': 86400, 'total_seconds': 0, 'projects': []}},
 {'id': 'missing-from',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'to_day': 172800,
            'projects': None,
            'tags': None}},
 {'id': 'missing-to',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},
                       {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},
                       {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},
                       {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},
                       {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],
            'from_day': 86400,
            'projects': None,
            'tags': None}}]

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
 '    w = Watson(frames=rows(g), current={}, config_dir="/nonexistent-watson-oracle")\n'
 '    r = w.report(arrow.get(g["from_day"]), arrow.get(g["to_day"]), current=False,\n'
 '                 projects=g["projects"], tags=g["tags"], include_partial_frames=False)\n'
 '    return {"from_day": r["timespan"]["from"].int_timestamp,\n'
 '            "to_day": r["timespan"]["to"].floor("day").int_timestamp,\n'
 '            "total_seconds": int(r["time"]),\n'
 '            "projects": [{"project": p["name"], "seconds": int(p["time"]),\n'
 '                          "tags": [{"tag": t["name"], "seconds": int(t["time"])} for t in p["tags"]]}\n'
 '                         for p in r["projects"]]}\n'
 '\n'
 "VECTORS = {'all': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': "
 '86440},\n'
 "                     {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                     {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                     {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},\n"
 "                     {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "          'from_day': 86400,\n"
 "          'to_day': 172800,\n"
 "          'projects': None,\n"
 "          'tags': None},\n"
 "         {'from_day': 86400,\n"
 "          'to_day': 172800,\n"
 "          'total_seconds': 65,\n"
 "          'projects': [{'project': 'A',\n"
 "                        'seconds': 10,\n"
 "                        'tags': [{'tag': 'x', 'seconds': 10}, {'tag': 'zero', 'seconds': 0}]},\n"
 "                       {'project': 'Z',\n"
 "                        'seconds': 50,\n"
 "                        'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]},\n"
 "                       {'project': 'Á',\n"
 "                        'seconds': 5,\n"
 "                        'tags': [{'tag': 'y', 'seconds': 5}, {'tag': 'z', 'seconds': 5}]}]}),\n"
 " 'project': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                         {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                         {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                         {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': "
 '172815},\n'
 "                         {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "              'from_day': 86400,\n"
 "              'to_day': 172800,\n"
 "              'projects': ['Z'],\n"
 "              'tags': None},\n"
 "             {'from_day': 86400,\n"
 "              'to_day': 172800,\n"
 "              'total_seconds': 50,\n"
 "              'projects': [{'project': 'Z',\n"
 "                            'seconds': 50,\n"
 "                            'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]}]}),\n"
 " 'tag': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                     {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                     {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                     {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},\n"
 "                     {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "          'from_day': 86400,\n"
 "          'to_day': 172800,\n"
 "          'projects': None,\n"
 "          'tags': ['x']},\n"
 "         {'from_day': 86400,\n"
 "          'to_day': 172800,\n"
 "          'total_seconds': 40,\n"
 "          'projects': [{'project': 'A', 'seconds': 10, 'tags': [{'tag': 'x', 'seconds': 10}]},\n"
 "                       {'project': 'Z', 'seconds': 30, 'tags': [{'tag': 'x', 'seconds': 30}]}]}),\n"
 " 'both': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                      {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                      {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                      {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': 172815},\n"
 "                      {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': 172820}],\n"
 "           'from_day': 86400,\n"
 "           'to_day': 172800,\n"
 "           'projects': ['Z'],\n"
 "           'tags': ['y', 'x']},\n"
 "          {'from_day': 86400,\n"
 "           'to_day': 172800,\n"
 "           'total_seconds': 30,\n"
 "           'projects': [{'project': 'Z',\n"
 "                         'seconds': 30,\n"
 "                         'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]}]}),\n"
 " 'empty-filters': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': "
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
 "                    'from_day': 86400,\n"
 "                    'to_day': 172800,\n"
 "                    'projects': [],\n"
 "                    'tags': []},\n"
 "                   {'from_day': 86400,\n"
 "                    'to_day': 172800,\n"
 "                    'total_seconds': 65,\n"
 "                    'projects': [{'project': 'A',\n"
 "                                  'seconds': 10,\n"
 "                                  'tags': [{'tag': 'x', 'seconds': 10}, {'tag': 'zero', 'seconds': 0}]},\n"
 "                                 {'project': 'Z',\n"
 "                                  'seconds': 50,\n"
 "                                  'tags': [{'tag': 'x', 'seconds': 30}, {'tag': 'y', 'seconds': 30}]},\n"
 "                                 {'project': 'Á',\n"
 "                                  'seconds': 5,\n"
 "                                  'tags': [{'tag': 'y', 'seconds': 5}, {'tag': 'z', 'seconds': 5}]}]}),\n"
 " 'no-match': ({'frames': [{'id': 'b', 'project': 'Z', 'tags': ['x', 'y'], 'start': 86410, 'stop': 86440},\n"
 "                          {'id': 'a', 'project': 'A', 'tags': ['x'], 'start': 86415, 'stop': 86425},\n"
 "                          {'id': 'c', 'project': 'Z', 'tags': [], 'start': 86450, 'stop': 86470},\n"
 "                          {'id': 'd', 'project': 'Á', 'tags': ['z', 'y'], 'start': 172810, 'stop': "
 '172815},\n'
 "                          {'id': 'e', 'project': 'A', 'tags': ['zero'], 'start': 172820, 'stop': "
 '172820}],\n'
 "               'from_day': 86400,\n"
 "               'to_day': 172800,\n"
 "               'projects': ['missing'],\n"
 "               'tags': None},\n"
 "              {'from_day': 86400, 'to_day': 172800, 'total_seconds': 0, 'projects': []}),\n"
 " 'empty-frames': ({'frames': [], 'from_day': 86400, 'to_day': 172800, 'projects': None, 'tags': None},\n"
 "                  {'from_day': 86400, 'to_day': 172800, 'total_seconds': 0, 'projects': []}),\n"
 " 'single-day': ({'frames': [{'id': 'before', 'project': 'skip', 'tags': ['x'], 'start': 86399, 'stop': "
 '86400},\n'
 "                            {'id': 'first', 'project': 'P', 'tags': ['x'], 'start': 86400, 'stop': "
 '86401},\n'
 "                            {'id': 'last', 'project': 'P', 'tags': ['y'], 'start': 172798, 'stop': "
 '172799},\n'
 "                            {'id': 'next', 'project': 'skip', 'tags': ['x'], 'start': 172800, 'stop': "
 '172800},\n'
 "                            {'id': 'partial',\n"
 "                             'project': 'skip',\n"
 "                             'tags': ['x'],\n"
 "                             'start': 172799,\n"
 "                             'stop': 172800},\n"
 "                            {'id': 'midnight-zero',\n"
 "                             'project': 'P',\n"
 "                             'tags': ['z'],\n"
 "                             'start': 86400,\n"
 "                             'stop': 86400}],\n"
 "                 'from_day': 86400,\n"
 "                 'to_day': 86400,\n"
 "                 'projects': None,\n"
 "                 'tags': None},\n"
 "                {'from_day': 86400,\n"
 "                 'to_day': 86400,\n"
 "                 'total_seconds': 2,\n"
 "                 'projects': [{'project': 'P',\n"
 "                               'seconds': 2,\n"
 "                               'tags': [{'tag': 'x', 'seconds': 1},\n"
 "                                        {'tag': 'y', 'seconds': 1},\n"
 "                                        {'tag': 'z', 'seconds': 0}]}]}),\n"
 " 'max-day': ({'frames': [{'id': 'a', 'project': 'Z', 'tags': ['x'], 'start': 4102444800, 'stop': "
 '4102444800}],\n'
 "              'from_day': 4102444800,\n"
 "              'to_day': 4102444800,\n"
 "              'projects': None,\n"
 "              'tags': None},\n"
 "             {'from_day': 4102444800,\n"
 "              'to_day': 4102444800,\n"
 "              'total_seconds': 0,\n"
 "              'projects': [{'project': 'Z', 'seconds': 0, 'tags': [{'tag': 'x', 'seconds': 0}]}]}),\n"
 " 'max-frames': ({'frames': [{'id': '0', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '1', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '2', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '3', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '4', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '5', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '6', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '7', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '8', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '9', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '10', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '11', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '12', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '13', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '14', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '15', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '16', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '17', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '18', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '19', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '20', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '21', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '22', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '23', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '24', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '25', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '26', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '27', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '28', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '29', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '30', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '31', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '32', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '33', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '34', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '35', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '36', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '37', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '38', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '39', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '40', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '41', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '42', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '43', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '44', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '45', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '46', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '47', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '48', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '49', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '50', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '51', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '52', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '53', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '54', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '55', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '56', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '57', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '58', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '59', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '60', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '61', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '62', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '63', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '64', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '65', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '66', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '67', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '68', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '69', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '70', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '71', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '72', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '73', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '74', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '75', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '76', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '77', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '78', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '79', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '80', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '81', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '82', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '83', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '84', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '85', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '86', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '87', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '88', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '89', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '90', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '91', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '92', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '93', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '94', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '95', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '96', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '97', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '98', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401},\n"
 "                            {'id': '99', 'project': 'P', 'tags': ['t'], 'start': 86400, 'stop': 86401}],\n"
 "                 'from_day': 86400,\n"
 "                 'to_day': 172800,\n"
 "                 'projects': None,\n"
 "                 'tags': None},\n"
 "                {'from_day': 86400,\n"
 "                 'to_day': 172800,\n"
 "                 'total_seconds': 100,\n"
 "                 'projects': [{'project': 'P', 'seconds': 100, 'tags': [{'tag': 't', 'seconds': "
 '100}]}]}),\n'
 " 'max-tags': ({'frames': [{'id': 'a',\n"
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
 "                           'start': 86400,\n"
 "                           'stop': 86401}],\n"
 "               'from_day': 86400,\n"
 "               'to_day': 172800,\n"
 "               'projects': None,\n"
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
 "              {'from_day': 86400,\n"
 "               'to_day': 172800,\n"
 "               'total_seconds': 1,\n"
 "               'projects': [{'project': 'P',\n"
 "                             'seconds': 1,\n"
 "                             'tags': [{'tag': 't00', 'seconds': 1},\n"
 "                                      {'tag': 't01', 'seconds': 1},\n"
 "                                      {'tag': 't02', 'seconds': 1},\n"
 "                                      {'tag': 't03', 'seconds': 1},\n"
 "                                      {'tag': 't04', 'seconds': 1},\n"
 "                                      {'tag': 't05', 'seconds': 1},\n"
 "                                      {'tag': 't06', 'seconds': 1},\n"
 "                                      {'tag': 't07', 'seconds': 1},\n"
 "                                      {'tag': 't08', 'seconds': 1},\n"
 "                                      {'tag': 't09', 'seconds': 1},\n"
 "                                      {'tag': 't10', 'seconds': 1},\n"
 "                                      {'tag': 't11', 'seconds': 1},\n"
 "                                      {'tag': 't12', 'seconds': 1},\n"
 "                                      {'tag': 't13', 'seconds': 1},\n"
 "                                      {'tag': 't14', 'seconds': 1},\n"
 "                                      {'tag': 't15', 'seconds': 1},\n"
 "                                      {'tag': 't16', 'seconds': 1},\n"
 "                                      {'tag': 't17', 'seconds': 1},\n"
 "                                      {'tag': 't18', 'seconds': 1},\n"
 "                                      {'tag': 't19', 'seconds': 1},\n"
 "                                      {'tag': 't20', 'seconds': 1},\n"
 "                                      {'tag': 't21', 'seconds': 1},\n"
 "                                      {'tag': 't22', 'seconds': 1},\n"
 "                                      {'tag': 't23', 'seconds': 1},\n"
 "                                      {'tag': 't24', 'seconds': 1},\n"
 "                                      {'tag': 't25', 'seconds': 1},\n"
 "                                      {'tag': 't26', 'seconds': 1},\n"
 "                                      {'tag': 't27', 'seconds': 1},\n"
 "                                      {'tag': 't28', 'seconds': 1},\n"
 "                                      {'tag': 't29', 'seconds': 1},\n"
 "                                      {'tag': 't30', 'seconds': 1},\n"
 "                                      {'tag': 't31', 'seconds': 1},\n"
 "                                      {'tag': 't32', 'seconds': 1},\n"
 "                                      {'tag': 't33', 'seconds': 1},\n"
 "                                      {'tag': 't34', 'seconds': 1},\n"
 "                                      {'tag': 't35', 'seconds': 1},\n"
 "                                      {'tag': 't36', 'seconds': 1},\n"
 "                                      {'tag': 't37', 'seconds': 1},\n"
 "                                      {'tag': 't38', 'seconds': 1},\n"
 "                                      {'tag': 't39', 'seconds': 1},\n"
 "                                      {'tag': 't40', 'seconds': 1},\n"
 "                                      {'tag': 't41', 'seconds': 1},\n"
 "                                      {'tag': 't42', 'seconds': 1},\n"
 "                                      {'tag': 't43', 'seconds': 1},\n"
 "                                      {'tag': 't44', 'seconds': 1},\n"
 "                                      {'tag': 't45', 'seconds': 1},\n"
 "                                      {'tag': 't46', 'seconds': 1},\n"
 "                                      {'tag': 't47', 'seconds': 1},\n"
 "                                      {'tag': 't48', 'seconds': 1},\n"
 "                                      {'tag': 't49', 'seconds': 1},\n"
 "                                      {'tag': 't50', 'seconds': 1},\n"
 "                                      {'tag': 't51', 'seconds': 1},\n"
 "                                      {'tag': 't52', 'seconds': 1},\n"
 "                                      {'tag': 't53', 'seconds': 1},\n"
 "                                      {'tag': 't54', 'seconds': 1},\n"
 "                                      {'tag': 't55', 'seconds': 1},\n"
 "                                      {'tag': 't56', 'seconds': 1},\n"
 "                                      {'tag': 't57', 'seconds': 1},\n"
 "                                      {'tag': 't58', 'seconds': 1},\n"
 "                                      {'tag': 't59', 'seconds': 1},\n"
 "                                      {'tag': 't60', 'seconds': 1},\n"
 "                                      {'tag': 't61', 'seconds': 1},\n"
 "                                      {'tag': 't62', 'seconds': 1},\n"
 "                                      {'tag': 't63', 'seconds': 1},\n"
 "                                      {'tag': 't64', 'seconds': 1},\n"
 "                                      {'tag': 't65', 'seconds': 1},\n"
 "                                      {'tag': 't66', 'seconds': 1},\n"
 "                                      {'tag': 't67', 'seconds': 1},\n"
 "                                      {'tag': 't68', 'seconds': 1},\n"
 "                                      {'tag': 't69', 'seconds': 1},\n"
 "                                      {'tag': 't70', 'seconds': 1},\n"
 "                                      {'tag': 't71', 'seconds': 1},\n"
 "                                      {'tag': 't72', 'seconds': 1},\n"
 "                                      {'tag': 't73', 'seconds': 1},\n"
 "                                      {'tag': 't74', 'seconds': 1},\n"
 "                                      {'tag': 't75', 'seconds': 1},\n"
 "                                      {'tag': 't76', 'seconds': 1},\n"
 "                                      {'tag': 't77', 'seconds': 1},\n"
 "                                      {'tag': 't78', 'seconds': 1},\n"
 "                                      {'tag': 't79', 'seconds': 1},\n"
 "                                      {'tag': 't80', 'seconds': 1},\n"
 "                                      {'tag': 't81', 'seconds': 1},\n"
 "                                      {'tag': 't82', 'seconds': 1},\n"
 "                                      {'tag': 't83', 'seconds': 1},\n"
 "                                      {'tag': 't84', 'seconds': 1},\n"
 "                                      {'tag': 't85', 'seconds': 1},\n"
 "                                      {'tag': 't86', 'seconds': 1},\n"
 "                                      {'tag': 't87', 'seconds': 1},\n"
 "                                      {'tag': 't88', 'seconds': 1},\n"
 "                                      {'tag': 't89', 'seconds': 1},\n"
 "                                      {'tag': 't90', 'seconds': 1},\n"
 "                                      {'tag': 't91', 'seconds': 1},\n"
 "                                      {'tag': 't92', 'seconds': 1},\n"
 "                                      {'tag': 't93', 'seconds': 1},\n"
 "                                      {'tag': 't94', 'seconds': 1},\n"
 "                                      {'tag': 't95', 'seconds': 1},\n"
 "                                      {'tag': 't96', 'seconds': 1},\n"
 "                                      {'tag': 't97', 'seconds': 1},\n"
 "                                      {'tag': 't98', 'seconds': 1},\n"
 "                                      {'tag': 't99', 'seconds': 1}]}]}),\n"
 " 'max-project-filter': ({'frames': [{'id': 'a', 'project': 't99', 'tags': [], 'start': 86400, 'stop': "
 '86401}],\n'
 "                         'from_day': 86400,\n"
 "                         'to_day': 172800,\n"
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
 "                        {'from_day': 86400,\n"
 "                         'to_day': 172800,\n"
 "                         'total_seconds': 1,\n"
 "                         'projects': [{'project': 't99', 'seconds': 1, 'tags': []}]}),\n"
 " 'max-text': ({'frames': [{'id': "
 "'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',\n"
 "                           'project': "
 "'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',\n"
 "                           'tags': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],\n"
 "                           'start': 86400,\n"
 "                           'stop': 86401}],\n"
 "               'from_day': 86400,\n"
 "               'to_day': 172800,\n"
 "               'projects': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],\n"
 "               'tags': "
 "['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé']},\n"
 "              {'from_day': 86400,\n"
 "               'to_day': 172800,\n"
 "               'total_seconds': 1,\n"
 "               'projects': [{'project': "
 "'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',\n"
 "                             'seconds': 1,\n"
 "                             'tags': [{'tag': "
 "'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',\n"
 "                                       'seconds': 1}]}]}),\n"
 " 'overlap-unicode': ({'frames': [{'id': 'a',\n"
 "                                  'project': 'é',\n"
 "                                  'tags': ['z', 'a'],\n"
 "                                  'start': 86400,\n"
 "                                  'stop': 86410},\n"
 "                                 {'id': 'b',\n"
 "                                  'project': 'A',\n"
 "                                  'tags': ['z', 'é'],\n"
 "                                  'start': 86400,\n"
 "                                  'stop': 86410}],\n"
 "                      'from_day': 86400,\n"
 "                      'to_day': 172800,\n"
 "                      'projects': None,\n"
 "                      'tags': None},\n"
 "                     {'from_day': 86400,\n"
 "                      'to_day': 172800,\n"
 "                      'total_seconds': 20,\n"
 "                      'projects': [{'project': 'A',\n"
 "                                    'seconds': 10,\n"
 "                                    'tags': [{'tag': 'z', 'seconds': 10}, {'tag': 'é', 'seconds': 10}]},\n"
 "                                   {'project': 'é',\n"
 "                                    'seconds': 10,\n"
 "                                    'tags': [{'tag': 'a', 'seconds': 10}, {'tag': 'z', 'seconds': "
 '10}]}]}),\n'
 " 'partial-frame': ({'frames': [{'id': 'before',\n"
 "                                'project': 'skip',\n"
 "                                'tags': ['x'],\n"
 "                                'start': 86399,\n"
 "                                'stop': 86400},\n"
 "                               {'id': 'first', 'project': 'P', 'tags': ['x'], 'start': 86400, 'stop': "
 '86401},\n'
 "                               {'id': 'last', 'project': 'P', 'tags': ['y'], 'start': 172798, 'stop': "
 '172799},\n'
 "                               {'id': 'next',\n"
 "                                'project': 'skip',\n"
 "                                'tags': ['x'],\n"
 "                                'start': 172800,\n"
 "                                'stop': 172800},\n"
 "                               {'id': 'partial',\n"
 "                                'project': 'skip',\n"
 "                                'tags': ['x'],\n"
 "                                'start': 172799,\n"
 "                                'stop': 172800},\n"
 "                               {'id': 'midnight-zero',\n"
 "                                'project': 'P',\n"
 "                                'tags': ['z'],\n"
 "                                'start': 86400,\n"
 "                                'stop': 86400}],\n"
 "                    'from_day': 86400,\n"
 "                    'to_day': 86400,\n"
 "                    'projects': None,\n"
 "                    'tags': None},\n"
 "                   {'from_day': 86400,\n"
 "                    'to_day': 86400,\n"
 "                    'total_seconds': 2,\n"
 "                    'projects': [{'project': 'P',\n"
 "                                  'seconds': 2,\n"
 "                                  'tags': [{'tag': 'x', 'seconds': 1},\n"
 "                                           {'tag': 'y', 'seconds': 1},\n"
 "                                           {'tag': 'z', 'seconds': 0}]}]}),\n"
 " 'frame-min': ({'frames': [{'id': 'x', 'project': 'P', 'tags': [], 'start': 1, 'stop': 1}],\n"
 "                'from_day': 86400,\n"
 "                'to_day': 86400,\n"
 "                'projects': None,\n"
 "                'tags': None},\n"
 "               {'from_day': 86400, 'to_day': 86400, 'total_seconds': 0, 'projects': []})}\n"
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
