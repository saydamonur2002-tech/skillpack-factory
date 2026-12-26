"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'circuit-nodal-solve'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Circuit nodal solve.'

GOVDE = ('# circuit-nodal-solve 0.1.0\n'
 'SP03 atomic function. '
 '{"nodes":[string,...],"resistors":[{"from":string,"to":string,"ohms":integer},...],"currents":[{"node":string,"amps":integer},...]} '
 '1..6 unique node labels nonempty<=16 excluding "0" ground; endpoints valid distinct, ground allowed, 0..20 '
 'resistors ohms1..1000, currents<=20 non-ground valid node amps -100..100, duplicates summed. Build '
 'standard nodal conductance matrix exactly rational (diag +1/R, mutual -1/R), RHS positive injection. Solve '
 'unique by Gaussian elimination (singular invalid). Return {"voltages":[{"node":string,"volts":canonical '
 'rational string n or n/d},...]} node order.\n'
 'All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool '
 'rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only '
 'user-supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['nodes', 'resistors', 'currents'],
 'additionalProperties': False,
 'properties': {'nodes': {'type': 'array',
                          'items': {'type': 'string', 'minLength': 1, 'maxLength': 16},
                          'minItems': 1,
                          'maxItems': 6,
                          'uniqueItems': True},
                'resistors': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['from', 'to', 'ohms'],
                                        'additionalProperties': False,
                                        'properties': {'from': {'type': 'string',
                                                                'minLength': 1,
                                                                'maxLength': 16},
                                                       'to': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 16},
                                                       'ohms': {'type': 'integer',
                                                                'minimum': 1,
                                                                'maximum': 1000}}},
                              'minItems': 0,
                              'maxItems': 20,
                              'uniqueItems': False},
                'currents': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['node', 'amps'],
                                       'additionalProperties': False,
                                       'properties': {'node': {'type': 'string',
                                                               'minLength': 1,
                                                               'maxLength': 16},
                                                      'amps': {'type': 'integer',
                                                               'minimum': -100,
                                                               'maximum': 100}}},
                             'minItems': 0,
                             'maxItems': 20,
                             'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['voltages'],
 'additionalProperties': False,
 'properties': {'voltages': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['node', 'volts'],
                                       'additionalProperties': False,
                                       'properties': {'node': {'type': 'string',
                                                               'minLength': 1,
                                                               'maxLength': 16},
                                                      'volts': {'type': 'string',
                                                                'pattern': '^-?[0-9]+(?:/[1-9][0-9]*)?$'}}},
                             'minItems': 1,
                             'maxItems': 6,
                             'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'singular'

OGRETI = 'Manual nodal equations, series conductance and parallel inverses with rational values.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual nodal equations, series conductance and parallel '
 'inverses with rational values. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Manual nodal equations, series conductance and parallel '
 'inverses with rational values. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 '3/2 Va - Vb = 3; 3/2 Vb - Va = 0.\n'
 '\n'
 'Beklenen: {"voltages":[{"node":"a","volts":"18/5"},{"node":"b","volts":"12/5"}]}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"voltages":[{"node":"a","volts":"0"}]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"voltages":[{"node":"1","volts":"100000"},{"node":"2","volts":"100000"},{"node":"3","volts":"100000"},{"node":"4","volts":"100000"},{"node":"5","volts":"100000"},{"node":"6","volts":"100000"}]}\n'
 '\n'
 '## parallel\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"voltages":[{"node":"a","volts":"-2/3"}]}\n'
 '\n'
 '## count-max\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"voltages":[{"node":"a","volts":"100"}]}\n'
 '\n'
 '## singular\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-nodes\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ground-node\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unknown-res\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## self\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ohms-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## ground-current\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## amps-high\n'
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
 '## missing-nodes\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-resistors\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-currents\n'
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
  'input': {'nodes': ['a', 'b'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 2},
                          {'from': 'a', 'to': 'b', 'ohms': 1},
                          {'from': 'b', 'to': '0', 'ohms': 2}],
            'currents': [{'node': 'a', 'amps': 3}]},
  'expected': {'voltages': [{'node': 'a', 'volts': '18/5'}, {'node': 'b', 'volts': '12/5'}]},
  'oracle': 'ordinary'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'nodes': ['a'], 'resistors': [{'from': 'a', 'to': '0', 'ohms': 1}], 'currents': []},
  'expected': {'voltages': [{'node': 'a', 'volts': '0'}]},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'nodes': ['1', '2', '3', '4', '5', '6'],
            'resistors': [{'from': '1', 'to': '0', 'ohms': 1000},
                          {'from': '2', 'to': '0', 'ohms': 1000},
                          {'from': '3', 'to': '0', 'ohms': 1000},
                          {'from': '4', 'to': '0', 'ohms': 1000},
                          {'from': '5', 'to': '0', 'ohms': 1000},
                          {'from': '6', 'to': '0', 'ohms': 1000}],
            'currents': [{'node': '1', 'amps': 100},
                         {'node': '2', 'amps': 100},
                         {'node': '3', 'amps': 100},
                         {'node': '4', 'amps': 100},
                         {'node': '5', 'amps': 100},
                         {'node': '6', 'amps': 100}]},
  'expected': {'voltages': [{'node': '1', 'volts': '100000'},
                            {'node': '2', 'volts': '100000'},
                            {'node': '3', 'volts': '100000'},
                            {'node': '4', 'volts': '100000'},
                            {'node': '5', 'volts': '100000'},
                            {'node': '6', 'volts': '100000'}]},
  'oracle': 'max'},
 {'id': 'parallel',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'nodes': ['a'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 1}, {'from': '0', 'to': 'a', 'ohms': 2}],
            'currents': [{'node': 'a', 'amps': 1}, {'node': 'a', 'amps': -2}]},
  'expected': {'voltages': [{'node': 'a', 'volts': '-2/3'}]},
  'oracle': 'parallel'},
 {'id': 'count-max',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'nodes': ['a'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1},
                          {'from': 'a', 'to': '0', 'ohms': 1}],
            'currents': [{'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100},
                         {'node': 'a', 'amps': 100}]},
  'expected': {'voltages': [{'node': 'a', 'volts': '100'}]},
  'oracle': 'count-max'},
 {'id': 'singular',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a', 'b'], 'resistors': [{'from': 'a', 'to': 'b', 'ohms': 1}], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'empty-nodes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': [], 'resistors': [], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'ground-node',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['0'], 'resistors': [], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a', 'a'], 'resistors': [], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'unknown-res',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a'], 'resistors': [{'from': 'a', 'to': 'b', 'ohms': 1}], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'self',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a'], 'resistors': [{'from': 'a', 'to': 'a', 'ohms': 1}], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'ohms-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a'], 'resistors': [{'from': 'a', 'to': '0', 'ohms': 0}], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'ground-current',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 1}],
            'currents': [{'node': '0', 'amps': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'amps-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 1}],
            'currents': [{'node': 'a', 'amps': 101}]},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a'], 'resistors': [{'from': 'a', 'to': '0', 'ohms': True}], 'currents': []},
  'oracle': 'sozlesme'},
 {'id': 'missing-nodes',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'resistors': [{'from': 'a', 'to': '0', 'ohms': 2},
                          {'from': 'a', 'to': 'b', 'ohms': 1},
                          {'from': 'b', 'to': '0', 'ohms': 2}],
            'currents': [{'node': 'a', 'amps': 3}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-resistors',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a', 'b'], 'currents': [{'node': 'a', 'amps': 3}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-currents',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a', 'b'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 2},
                          {'from': 'a', 'to': 'b', 'ohms': 1},
                          {'from': 'b', 'to': '0', 'ohms': 2}]},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'nodes': ['a', 'b'],
            'resistors': [{'from': 'a', 'to': '0', 'ohms': 2},
                          {'from': 'a', 'to': 'b', 'ohms': 1},
                          {'from': 'b', 'to': '0', 'ohms': 2}],
            'currents': [{'node': 'a', 'amps': 3}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
