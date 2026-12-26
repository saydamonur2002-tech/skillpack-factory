"""KUDÜS bağımsız test tanımı; beklentiler upstream çağrısından önce sabitlendi."""

AD = 'watson-frame-duration'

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
 'entry_path': 'watson/frames.py',
 'symbol': 'Frame',
 'yerel_kok': 'kaynaklar/watson-ab71f36439fb13df0c8168e7f68dfead9057893e',
 'esleme': 'Girdi: tam olarak `{"start": epoch, "stop": epoch}`. Ortak timestamp sınırları; stop >= start. '
           'Çıktı: `{"seconds": integer}`. Frame(start, stop, explicit project/id, empty tags, '
           'updated_at=stop) üzerinden UTC epoch farkı; sıfır süre geçerli. Geçersiz girdi INVALID_INPUT. '
           'Kaynak: `watson/frames.py`, `Frame`; oracle doğrudan Frame ve UTC zaman farkı. Bitiş, başlangıç, '
           'eşit tarih, ters tarih, tarih sınırları, eksik/ek alan, string/boole türü kapsamı.',
 'files': [{'upstream_path': 'LICENSE', 'role': 'license'},
           {'upstream_path': 'watson/frames.py', 'role': 'code'}],
 'component': {'id': 'watson-source',
               'spdx': 'MIT',
               'hak_sahibi': 'Tailordev (2015), Julien Maupetit (2026)'},
 'oracle_environment': 'Watson 3.0.2 sabit wheel; TZ=UTC; PYTHONPATH Watson oracle-site dizini'}

ACIKLAMA = 'Compute elapsed UTC seconds of a completed Watson frame.'

GOVDE = ('Girdi: tam olarak `{"start": epoch, "stop": epoch}`. Ortak timestamp sınırları; stop >= start. Çıktı: '
 '`{"seconds": integer}`. Frame(start, stop, explicit project/id, empty tags, updated_at=stop) üzerinden UTC '
 'epoch farkı; sıfır süre geçerli. Geçersiz girdi INVALID_INPUT. Kaynak: `watson/frames.py`, `Frame`; oracle '
 'doğrudan Frame ve UTC zaman farkı. Bitiş, başlangıç, eşit tarih, ters tarih, tarih sınırları, eksik/ek '
 'alan, string/boole türü kapsamı.\n'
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
 'required': ['start', 'stop'],
 'properties': {'start': {'type': 'integer', 'minimum': 1, 'maximum': 4102444800},
                'stop': {'type': 'integer', 'minimum': 1, 'maximum': 4102444800}}}

SONUC_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['seconds'],
 'properties': {'seconds': {'type': 'integer', 'minimum': 0}}}

BOLUMLER = ['duration']

SINIRLAR = ['timestamp']

UCLAR = ['zero', 'order']

KAPSAM = {'duration': 'Tamamlanmış frame süresi.',
 'timestamp': 'Epoch saniye alt ve üst sınırı.',
 'zero': 'Eşit tarihte sıfır saniye.',
 'order': 'Ters zaman reddedilir.'}

ORNEK_GECERLI = 'typical'

ORNEK_GECERSIZ = 'too-low'

OGRETI = ('Girdi: tam olarak `{"start": epoch, "stop": epoch}`. Ortak timestamp sınırları; stop >= start. Çıktı: '
 '`{"seconds": integer}`. Frame(start, stop, explicit project/id, empty tags, updated_at=stop) üzerinden UTC '
 'epoch farkı; sıfır süre geçerli. Geçersiz girdi INVALID_INPUT. Kaynak: `watson/frames.py`, `Frame`; oracle '
 'doğrudan Frame ve UTC zaman farkı. Bitiş, başlangıç, eşit tarih, ters tarih, tarih sınırları, eksik/ek '
 'alan, string/boole türü kapsamı.')

KAYNAK = ('Sabit Watson 3.0.2 kaynağı: Frame. Oracle tarafından gerçek upstream sembolü çağrılır. Tüm başarı '
 'sonuçları beklenen JSON nesnesiyle karşılaştırılır. UTC zaman dilimi kullanılır.')

KAPSANMAYAN = 'Watson uygulaması, CLI, zaman konfigürasyonu ve devam eden kayıtlar bu sözleşme dışında.'

BEKLENEN_MD = ('# Önceden belirlenmiş sonuçlar\n'
 '\n'
 'Girdiler ve sonuçlar el hesabıyla belirlendi. Süre farkı stop-start, toplamlar ilgili frame sürelerinin '
 'toplamıdır. Geçersizler sözleşmeye göre INVALID_INPUT, çıkış 2. Gerçek Frame çağrısı ile bütün başarı '
 'beklentileri ayrı süreçte doğrulanır.\n'
 '\n'
 '- typical: {"seconds":3600}\n'
 '- same-second: {"seconds":0}\n'
 '- timestamp-min-max: {"seconds":4102444799}\n'
 '- max-point: {"seconds":0}\n'
 '- too-low: {"error":"INVALID_INPUT"}\n'
 '- too-high: {"error":"INVALID_INPUT"}\n'
 '- reversed: {"error":"INVALID_INPUT"}\n'
 '- missing: {"error":"INVALID_INPUT"}\n'
 '- extra: {"error":"INVALID_INPUT"}\n'
 '- string: {"error":"INVALID_INPUT"}\n'
 '- boolean: {"error":"INVALID_INPUT"}\n'
 '- fraction: {"error":"INVALID_INPUT"}')

VEKTORLER = [{'id': 'typical',
  'case': 'typical',
  'covers': ['duration'],
  'oracle': 'upstream:typical',
  'input': {'start': 86400, 'stop': 90000},
  'expected': {'seconds': 3600}},
 {'id': 'same-second',
  'case': 'edge',
  'covers': ['zero'],
  'oracle': 'upstream:same-second',
  'input': {'start': 100, 'stop': 100},
  'expected': {'seconds': 0}},
 {'id': 'timestamp-min-max',
  'case': 'boundary',
  'covers': ['timestamp'],
  'oracle': 'upstream:timestamp-min-max',
  'input': {'start': 1, 'stop': 4102444800},
  'expected': {'seconds': 4102444799}},
 {'id': 'max-point',
  'case': 'boundary',
  'covers': ['timestamp'],
  'oracle': 'upstream:max-point',
  'input': {'start': 4102444800, 'stop': 4102444800},
  'expected': {'seconds': 0}},
 {'id': 'too-low',
  'case': 'invalid',
  'covers': ['timestamp'],
  'oracle': 'sozlesme',
  'input': {'start': 0, 'stop': 1}},
 {'id': 'too-high',
  'case': 'invalid',
  'covers': ['timestamp'],
  'oracle': 'sozlesme',
  'input': {'start': 1, 'stop': 4102444801}},
 {'id': 'reversed',
  'case': 'invalid',
  'covers': ['order'],
  'oracle': 'sozlesme',
  'input': {'start': 2, 'stop': 1}},
 {'id': 'missing', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'start': 1}},
 {'id': 'extra',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'start': 1, 'stop': 2, 'extra': 0}},
 {'id': 'string', 'case': 'invalid', 'covers': [], 'oracle': 'sozlesme', 'input': {'start': '1', 'stop': 2}},
 {'id': 'boolean',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'start': 1, 'stop': True}},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': [],
  'oracle': 'sozlesme',
  'input': {'start': 1.5, 'stop': 2}}]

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
 '    f = Frame(g["start"], g["stop"], "oracle", "oracle-id", [], g["stop"])\n'
 '    return {"seconds": int((f.stop-f.start).total_seconds())}\n'
 '\n'
 "VECTORS = {'typical': ({'start': 86400, 'stop': 90000}, {'seconds': 3600}),\n"
 " 'same-second': ({'start': 100, 'stop': 100}, {'seconds': 0}),\n"
 " 'timestamp-min-max': ({'start': 1, 'stop': 4102444800}, {'seconds': 4102444799}),\n"
 " 'max-point': ({'start': 4102444800, 'stop': 4102444800}, {'seconds': 0})}\n"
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
