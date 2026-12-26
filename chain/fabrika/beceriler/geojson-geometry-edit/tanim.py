"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'geojson-geometry-edit'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Geojson geometry edit.'

GOVDE = ('# geojson-geometry-edit 0.1.0\n'
 'SP03 atomic function. {"geometry":object,"dx":number,"dy":number} geometry exact Point or LineString same '
 'constraints above, dx -180..180 dy -90..90; add offsets with Decimal(str(input)), reject outputs outside '
 'lon/lat bounds; return {"geometry":object} original type, translated numeric coords, no extra fields. '
 'Finite numbers, mathematical equality.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['geometry', 'dx', 'dy'],
 'additionalProperties': False,
 'properties': {'geometry': {'oneOf': [{'type': 'object',
                                        'required': ['type', 'coordinates'],
                                        'additionalProperties': False,
                                        'properties': {'type': {'const': 'Point'},
                                                       'coordinates': {'type': 'array',
                                                                       'prefixItems': [{'type': 'number',
                                                                                        'minimum': -180,
                                                                                        'maximum': 180},
                                                                                       {'type': 'number',
                                                                                        'minimum': -90,
                                                                                        'maximum': 90}],
                                                                       'items': False,
                                                                       'minItems': 2,
                                                                       'maxItems': 2}}},
                                       {'type': 'object',
                                        'required': ['type', 'coordinates'],
                                        'additionalProperties': False,
                                        'properties': {'type': {'const': 'LineString'},
                                                       'coordinates': {'type': 'array',
                                                                       'items': {'type': 'array',
                                                                                 'prefixItems': [{'type': 'number',
                                                                                                  'minimum': -180,
                                                                                                  'maximum': 180},
                                                                                                 {'type': 'number',
                                                                                                  'minimum': -90,
                                                                                                  'maximum': 90}],
                                                                                 'items': False,
                                                                                 'minItems': 2,
                                                                                 'maxItems': 2},
                                                                       'minItems': 2,
                                                                       'maxItems': 100,
                                                                       'uniqueItems': False}}}]},
                'dx': {'type': 'number', 'minimum': -180, 'maximum': 180},
                'dy': {'type': 'number', 'minimum': -90, 'maximum': 90}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['geometry'],
 'additionalProperties': False,
 'properties': {'geometry': {'oneOf': [{'type': 'object',
                                        'required': ['type', 'coordinates'],
                                        'additionalProperties': False,
                                        'properties': {'type': {'const': 'Point'},
                                                       'coordinates': {'type': 'array',
                                                                       'prefixItems': [{'type': 'number',
                                                                                        'minimum': -180,
                                                                                        'maximum': 180},
                                                                                       {'type': 'number',
                                                                                        'minimum': -90,
                                                                                        'maximum': 90}],
                                                                       'items': False,
                                                                       'minItems': 2,
                                                                       'maxItems': 2}}},
                                       {'type': 'object',
                                        'required': ['type', 'coordinates'],
                                        'additionalProperties': False,
                                        'properties': {'type': {'const': 'LineString'},
                                                       'coordinates': {'type': 'array',
                                                                       'items': {'type': 'array',
                                                                                 'prefixItems': [{'type': 'number',
                                                                                                  'minimum': -180,
                                                                                                  'maximum': 180},
                                                                                                 {'type': 'number',
                                                                                                  'minimum': -90,
                                                                                                  'maximum': 90}],
                                                                                 'items': False,
                                                                                 'minItems': 2,
                                                                                 'maxItems': 2},
                                                                       'minItems': 2,
                                                                       'maxItems': 100,
                                                                       'uniqueItems': False}}}]}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'point'

ORNEK_GECERSIZ = 'lon-over'

OGRETI = 'Exact decimal addition per pair, valid zero and geographic boundaries.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact decimal addition per pair, valid zero and '
 'geographic boundaries. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact decimal addition per pair, valid zero and '
 'geographic boundaries. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## point\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"geometry":{"type":"Point","coordinates":[1.3,-1.9]}}\n'
 '\n'
 '## line\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"geometry":{"type":"LineString","coordinates":[[0,4],[2,6]]}}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"geometry":{"type":"LineString","coordinates":[[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90],[180,90]]}}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"geometry":{"type":"Point","coordinates":[-180,-90]}}\n'
 '\n'
 '## zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"geometry":{"type":"Point","coordinates":[-180,90]}}\n'
 '\n'
 '## lon-over\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## lat-under\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dx-limit\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dy-limit\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## input-lon\n'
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
 '## missing-geometry\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-dx\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-dy\n'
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

VEKTORLER = [{'id': 'point',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [1.1, -2.2]}, 'dx': 0.2, 'dy': 0.3},
  'expected': {'geometry': {'type': 'Point', 'coordinates': [1.3, -1.9]}},
  'oracle': 'point'},
 {'id': 'line',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'geometry': {'type': 'LineString', 'coordinates': [[1, 2], [3, 4]]}, 'dx': -1, 'dy': 2},
  'expected': {'geometry': {'type': 'LineString', 'coordinates': [[0, 4], [2, 6]]}},
  'oracle': 'line'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'LineString',
                         'coordinates': [[0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0],
                                         [0, 0]]},
            'dx': 180,
            'dy': 90},
  'expected': {'geometry': {'type': 'LineString',
                            'coordinates': [[180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90],
                                            [180, 90]]}},
  'oracle': 'max'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [0, 0]}, 'dx': -180, 'dy': -90},
  'expected': {'geometry': {'type': 'Point', 'coordinates': [-180, -90]}},
  'oracle': 'min'},
 {'id': 'zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [-180, 90]}, 'dx': 0, 'dy': 0},
  'expected': {'geometry': {'type': 'Point', 'coordinates': [-180, 90]}},
  'oracle': 'zero'},
 {'id': 'lon-over',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [180, 0]}, 'dx': 0.001, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'lat-under',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [0, -90]}, 'dx': 0, 'dy': -0.001},
  'oracle': 'sozlesme'},
 {'id': 'dx-limit',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [0, 0]}, 'dx': 181, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'dy-limit',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [0, 0]}, 'dx': 0, 'dy': -91},
  'oracle': 'sozlesme'},
 {'id': 'input-lon',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [181, 0]}, 'dx': -1, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [0, 0]}, 'dx': True, 'dy': 0},
  'oracle': 'sozlesme'},
 {'id': 'missing-geometry',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'dx': 0.2, 'dy': 0.3},
  'oracle': 'sozlesme'},
 {'id': 'missing-dx',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [1.1, -2.2]}, 'dy': 0.3},
  'oracle': 'sozlesme'},
 {'id': 'missing-dy',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [1.1, -2.2]}, 'dx': 0.2},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geometry': {'type': 'Point', 'coordinates': [1.1, -2.2]}, 'dx': 0.2, 'dy': 0.3, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
