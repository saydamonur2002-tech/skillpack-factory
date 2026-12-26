"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'sleep-interval-summary'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute union seconds of synthetic UTC intervals.'

GOVDE = ('# sleep-interval-summary 0.1.0\n'
 'SP03 atomic function. {"intervals":[{"start":integer,"end":integer},...]} 0..100 integer UTC seconds '
 '0..4102444800 start<=end; merge overlapping and touching half-open ranges, ignore zero length, return '
 '{"seconds":integer} union total.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['intervals'],
 'additionalProperties': False,
 'properties': {'intervals': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['start', 'end'],
                                        'additionalProperties': False,
                                        'properties': {'start': {'type': 'integer',
                                                                 'minimum': 0,
                                                                 'maximum': 4102444800},
                                                       'end': {'type': 'integer',
                                                               'minimum': 0,
                                                               'maximum': 4102444800}}},
                              'minItems': 0,
                              'maxItems': 100,
                              'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['seconds'],
 'additionalProperties': False,
 'properties': {'seconds': {'type': 'integer', 'minimum': 0, 'maximum': 4102444800}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count'

OGRETI = 'All timestamp fixtures invented; merge ranges then sum lengths; no double counting.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. All timestamp fixtures invented; merge ranges then sum '
 'lengths; no double counting. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. All timestamp fixtures invented; merge ranges then sum '
 'lengths; no double counting. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'Union 10..25 and 35..45 = 15+10.\n'
 '\n'
 'Beklenen: {"seconds":25}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"seconds":0}\n'
 '\n'
 '## maximum\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"seconds":4102444800}\n'
 '\n'
 '## touch\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"seconds":30}\n'
 '\n'
 '## zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"seconds":0}\n'
 '\n'
 '## nested\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"seconds":90}\n'
 '\n'
 '## unsorted\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"seconds":30}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## start-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## end-high\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## reverse\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bool\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## fraction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nested-extra\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-intervals\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'ordinary',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'intervals': [{'start': 10, 'end': 20}, {'start': 15, 'end': 25}, {'start': 35, 'end': 45}]},
  'expected': {'seconds': 25},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'intervals': []},
  'expected': {'seconds': 0},
  'oracle': 'empty'},
 {'id': 'maximum',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800},
                          {'start': 0, 'end': 4102444800}]},
  'expected': {'seconds': 4102444800},
  'oracle': 'maximum'},
 {'id': 'touch',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'intervals': [{'start': 10, 'end': 20}, {'start': 0, 'end': 10}, {'start': 20, 'end': 30}]},
  'expected': {'seconds': 30},
  'oracle': 'touch'},
 {'id': 'zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'intervals': [{'start': 3, 'end': 3}, {'start': 0, 'end': 0}]},
  'expected': {'seconds': 0},
  'oracle': 'zero'},
 {'id': 'nested',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'intervals': [{'start': 10, 'end': 100}, {'start': 20, 'end': 40}, {'start': 50, 'end': 90}]},
  'expected': {'seconds': 90},
  'oracle': 'nested'},
 {'id': 'unsorted',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'intervals': [{'start': 80, 'end': 100}, {'start': 0, 'end': 10}, {'start': 5, 'end': 9}]},
  'expected': {'seconds': 30},
  'oracle': 'unsorted'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0},
                          {'start': 0, 'end': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'start-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': -1, 'end': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'end-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 0, 'end': 4102444801}]},
  'oracle': 'sozlesme'},
 {'id': 'reverse',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 2, 'end': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': False, 'end': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 0, 'end': 1.5}]},
  'oracle': 'sozlesme'},
 {'id': 'nested-extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 0, 'end': 1, 'extra': 0}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-intervals', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'intervals': [{'start': 10, 'end': 20}, {'start': 15, 'end': 25}, {'start': 35, 'end': 45}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
