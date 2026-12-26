"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'geojson-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Geojson parse.'

GOVDE = ('# geojson-parse 0.1.0\n'
 'SP03 atomic function. {"geojson":object} exact GeoJSON Point or LineString: Point '
 '{"type":"Point","coordinates":[number,number]}, LineString '
 '{"type":"LineString","coordinates":[[number,number],...]} 2..100; longitude [-180,180] latitude [-90,90], '
 'finite; no extras. Return {"geometry_type":string,"coordinates":[[number,number],...]} Point wrapped in '
 'array; preserve coordinates.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['geojson'],
 'additionalProperties': False,
 'properties': {'geojson': {'oneOf': [{'type': 'object',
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

SONUC_SEMASI = {'type': 'object',
 'required': ['geometry_type', 'coordinates'],
 'additionalProperties': False,
 'properties': {'geometry_type': {'enum': ['Point', 'LineString']},
                'coordinates': {'type': 'array',
                                'items': {'type': 'array',
                                          'prefixItems': [{'type': 'number', 'minimum': -180, 'maximum': 180},
                                                          {'type': 'number', 'minimum': -90, 'maximum': 90}],
                                          'items': False,
                                          'minItems': 2,
                                          'maxItems': 2},
                                'minItems': 1,
                                'maxItems': 100,
                                'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'point'

ORNEK_GECERSIZ = 'lon'

OGRETI = 'Point becomes a singleton coordinate list, line retains order; no coordinate conversion.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Point becomes a singleton coordinate list, line retains '
 'order; no coordinate conversion. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Point becomes a singleton coordinate list, line retains '
 'order; no coordinate conversion. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## point\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"geometry_type":"Point","coordinates":[[1.5,-2.5]]}\n'
 '\n'
 '## line\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"geometry_type":"LineString","coordinates":[[1,2],[3,4]]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"geometry_type":"LineString","coordinates":[[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90],[-180,90]]}\n'
 '\n'
 '## origin\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"geometry_type":"Point","coordinates":[[0,0]]}\n'
 '\n'
 '## lon\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## lat\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## point-short\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## line-short\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## line-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## type\n'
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
 '## missing-geojson\n'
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
  'input': {'geojson': {'type': 'Point', 'coordinates': [1.5, -2.5]}},
  'expected': {'geometry_type': 'Point', 'coordinates': [[1.5, -2.5]]},
  'oracle': 'point'},
 {'id': 'line',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'geojson': {'type': 'LineString', 'coordinates': [[1, 2], [3, 4]]}},
  'expected': {'geometry_type': 'LineString', 'coordinates': [[1, 2], [3, 4]]},
  'oracle': 'line'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'LineString',
                        'coordinates': [[-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90],
                                        [-180, 90]]}},
  'expected': {'geometry_type': 'LineString',
               'coordinates': [[-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90],
                               [-180, 90]]},
  'oracle': 'max'},
 {'id': 'origin',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'geojson': {'type': 'Point', 'coordinates': [0, -0.0]}},
  'expected': {'geometry_type': 'Point', 'coordinates': [[0, 0]]},
  'oracle': 'origin'},
 {'id': 'lon',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'Point', 'coordinates': [181, 0]}},
  'oracle': 'sozlesme'},
 {'id': 'lat',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'Point', 'coordinates': [0, -91]}},
  'oracle': 'sozlesme'},
 {'id': 'point-short',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'Point', 'coordinates': [0]}},
  'oracle': 'sozlesme'},
 {'id': 'line-short',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'LineString', 'coordinates': [[0, 0]]}},
  'oracle': 'sozlesme'},
 {'id': 'line-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'LineString',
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
                                        [0, 0],
                                        [0, 0]]}},
  'oracle': 'sozlesme'},
 {'id': 'type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'Polygon', 'coordinates': []}},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'Point', 'coordinates': [True, 0]}},
  'oracle': 'sozlesme'},
 {'id': 'missing-geojson', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'geojson': {'type': 'Point', 'coordinates': [1.5, -2.5]}, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
