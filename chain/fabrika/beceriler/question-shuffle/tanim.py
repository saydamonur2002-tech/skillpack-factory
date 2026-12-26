"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'question-shuffle'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Shuffle unique questions with fixed seeded Fisher-Yates order.'

GOVDE = ('# question-shuffle 0.1.0\n'
 'SP03 atomic function. {"items":[string,...],"seed":integer} 0..100 unique strings <=128, seed '
 '0..4294967295, fixed Fisher-Yates descending i with state=(1664525*state+1013904223)%2^32 then '
 'j=state%(i+1), swap. Return {"items":[string,...]} no bool.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['items', 'seed'],
 'additionalProperties': False,
 'properties': {'items': {'type': 'array',
                          'items': {'type': 'string', 'minLength': 0, 'maxLength': 128},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': True},
                'seed': {'type': 'integer', 'minimum': 0, 'maximum': 4294967295}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['items'],
 'additionalProperties': False,
 'properties': {'items': {'type': 'array',
                          'items': {'type': 'string', 'minLength': 0, 'maxLength': 128},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': True}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'count'

OGRETI = ('Fisher-Yates yer değiştirmeleri için LCG affine dizisi; öğe konumları ters izlenerek beklenen permütasyon '
 'sabitlendi.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Fisher-Yates yer değiştirmeleri için LCG affine dizisi; '
 'öğe konumları ters izlenerek beklenen permütasyon sabitlendi. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Fisher-Yates yer değiştirmeleri için LCG affine dizisi; '
 'öğe konumları ters izlenerek beklenen permütasyon sabitlendi. Beklenen vektörler üretim koduna '
 'başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'LCG states 1015568748,1586005467,2165703038; j=0,0,0 respectively.\n'
 '\n'
 'Beklenen: {"items":["b","c","d","a"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"items":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'LCG affine composition and original-item index tracking.\n'
 '\n'
 'Beklenen: '
 '{"items":["q68","q94","q84","q91","q00","q29","q03","q97","q99","q17","q77","q13","q80","q15","q37","q60","q25","q92","q44","q42","q07","q31","q93","q69","q11","q41","q24","q51","q33","q89","q59","q55","q56","q12","q05","q53","q90","q26","q72","q45","q21","q02","q65","q49","q88","q47","q58","q73","q48","q38","q23","q57","q43","q82","q71","q63","q61","q67","q85","q75","q46","q08","q10","q66","q96","q79","q87","q30","q74","q52","q35","q95","q14","q22","q01","q62","q40","q20","q04","q81","q28","q83","q18","q86","q64","q76","q54","q06","q09","q16","q39","q34","q78","q50","q32","q70","q27","q36","q19","q98"]}\n'
 '\n'
 '## max-text\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"items":["éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé",""]}\n'
 '\n'
 '## single\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"items":["x"]}\n'
 '\n'
 '## zero-seed\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"items":["c","a","b"]}\n'
 '\n'
 '## count\n'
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
 '## long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## item-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## seed-low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## seed-high\n'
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
 '## missing-items\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-seed\n'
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
  'input': {'items': ['a', 'b', 'c', 'd'], 'seed': 1},
  'expected': {'items': ['b', 'c', 'd', 'a']},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'items': [], 'seed': 0},
  'expected': {'items': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'items': ['q00',
                      'q01',
                      'q02',
                      'q03',
                      'q04',
                      'q05',
                      'q06',
                      'q07',
                      'q08',
                      'q09',
                      'q10',
                      'q11',
                      'q12',
                      'q13',
                      'q14',
                      'q15',
                      'q16',
                      'q17',
                      'q18',
                      'q19',
                      'q20',
                      'q21',
                      'q22',
                      'q23',
                      'q24',
                      'q25',
                      'q26',
                      'q27',
                      'q28',
                      'q29',
                      'q30',
                      'q31',
                      'q32',
                      'q33',
                      'q34',
                      'q35',
                      'q36',
                      'q37',
                      'q38',
                      'q39',
                      'q40',
                      'q41',
                      'q42',
                      'q43',
                      'q44',
                      'q45',
                      'q46',
                      'q47',
                      'q48',
                      'q49',
                      'q50',
                      'q51',
                      'q52',
                      'q53',
                      'q54',
                      'q55',
                      'q56',
                      'q57',
                      'q58',
                      'q59',
                      'q60',
                      'q61',
                      'q62',
                      'q63',
                      'q64',
                      'q65',
                      'q66',
                      'q67',
                      'q68',
                      'q69',
                      'q70',
                      'q71',
                      'q72',
                      'q73',
                      'q74',
                      'q75',
                      'q76',
                      'q77',
                      'q78',
                      'q79',
                      'q80',
                      'q81',
                      'q82',
                      'q83',
                      'q84',
                      'q85',
                      'q86',
                      'q87',
                      'q88',
                      'q89',
                      'q90',
                      'q91',
                      'q92',
                      'q93',
                      'q94',
                      'q95',
                      'q96',
                      'q97',
                      'q98',
                      'q99'],
            'seed': 4294967295},
  'expected': {'items': ['q68',
                         'q94',
                         'q84',
                         'q91',
                         'q00',
                         'q29',
                         'q03',
                         'q97',
                         'q99',
                         'q17',
                         'q77',
                         'q13',
                         'q80',
                         'q15',
                         'q37',
                         'q60',
                         'q25',
                         'q92',
                         'q44',
                         'q42',
                         'q07',
                         'q31',
                         'q93',
                         'q69',
                         'q11',
                         'q41',
                         'q24',
                         'q51',
                         'q33',
                         'q89',
                         'q59',
                         'q55',
                         'q56',
                         'q12',
                         'q05',
                         'q53',
                         'q90',
                         'q26',
                         'q72',
                         'q45',
                         'q21',
                         'q02',
                         'q65',
                         'q49',
                         'q88',
                         'q47',
                         'q58',
                         'q73',
                         'q48',
                         'q38',
                         'q23',
                         'q57',
                         'q43',
                         'q82',
                         'q71',
                         'q63',
                         'q61',
                         'q67',
                         'q85',
                         'q75',
                         'q46',
                         'q08',
                         'q10',
                         'q66',
                         'q96',
                         'q79',
                         'q87',
                         'q30',
                         'q74',
                         'q52',
                         'q35',
                         'q95',
                         'q14',
                         'q22',
                         'q01',
                         'q62',
                         'q40',
                         'q20',
                         'q04',
                         'q81',
                         'q28',
                         'q83',
                         'q18',
                         'q86',
                         'q64',
                         'q76',
                         'q54',
                         'q06',
                         'q09',
                         'q16',
                         'q39',
                         'q34',
                         'q78',
                         'q50',
                         'q32',
                         'q70',
                         'q27',
                         'q36',
                         'q19',
                         'q98']},
  'oracle': 'max'},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'items': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                      ''],
            'seed': 0},
  'expected': {'items': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                         '']},
  'oracle': 'max-text'},
 {'id': 'single',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'items': ['x'], 'seed': 4294967295},
  'expected': {'items': ['x']},
  'oracle': 'single'},
 {'id': 'zero-seed',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'items': ['a', 'b', 'c'], 'seed': 0},
  'expected': {'items': ['c', 'a', 'b']},
  'oracle': 'zero-seed'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': ['q00',
                      'q01',
                      'q02',
                      'q03',
                      'q04',
                      'q05',
                      'q06',
                      'q07',
                      'q08',
                      'q09',
                      'q10',
                      'q11',
                      'q12',
                      'q13',
                      'q14',
                      'q15',
                      'q16',
                      'q17',
                      'q18',
                      'q19',
                      'q20',
                      'q21',
                      'q22',
                      'q23',
                      'q24',
                      'q25',
                      'q26',
                      'q27',
                      'q28',
                      'q29',
                      'q30',
                      'q31',
                      'q32',
                      'q33',
                      'q34',
                      'q35',
                      'q36',
                      'q37',
                      'q38',
                      'q39',
                      'q40',
                      'q41',
                      'q42',
                      'q43',
                      'q44',
                      'q45',
                      'q46',
                      'q47',
                      'q48',
                      'q49',
                      'q50',
                      'q51',
                      'q52',
                      'q53',
                      'q54',
                      'q55',
                      'q56',
                      'q57',
                      'q58',
                      'q59',
                      'q60',
                      'q61',
                      'q62',
                      'q63',
                      'q64',
                      'q65',
                      'q66',
                      'q67',
                      'q68',
                      'q69',
                      'q70',
                      'q71',
                      'q72',
                      'q73',
                      'q74',
                      'q75',
                      'q76',
                      'q77',
                      'q78',
                      'q79',
                      'q80',
                      'q81',
                      'q82',
                      'q83',
                      'q84',
                      'q85',
                      'q86',
                      'q87',
                      'q88',
                      'q89',
                      'q90',
                      'q91',
                      'q92',
                      'q93',
                      'q94',
                      'q95',
                      'q96',
                      'q97',
                      'q98',
                      'q99',
                      'extra'],
            'seed': 0},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': ['a', 'a'], 'seed': 0},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'],
            'seed': 0},
  'oracle': 'sozlesme'},
 {'id': 'item-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': [1], 'seed': 0},
  'oracle': 'sozlesme'},
 {'id': 'seed-low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': [], 'seed': -1},
  'oracle': 'sozlesme'},
 {'id': 'seed-high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': [], 'seed': 4294967296},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': [], 'seed': True},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': [], 'seed': 1.5},
  'oracle': 'sozlesme'},
 {'id': 'missing-items', 'case': 'invalid', 'covers': ['limits'], 'input': {'seed': 1}, 'oracle': 'sozlesme'},
 {'id': 'missing-seed',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': ['a', 'b', 'c', 'd']},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'items': ['a', 'b', 'c', 'd'], 'seed': 1, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
