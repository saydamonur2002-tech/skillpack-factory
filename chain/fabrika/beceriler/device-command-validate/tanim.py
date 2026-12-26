"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'device-command-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Check command exact membership.'

GOVDE = ('# device-command-validate 0.1.0\n'
 'SP03 atomic function. {"command":string,"allowed":[string,...]} command nonempty <=64, allowed 0..100 '
 'unique nonempty <=64. Exact membership, return {"allowed":boolean}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['command', 'allowed'],
 'additionalProperties': False,
 'properties': {'command': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                'allowed': {'type': 'array',
                            'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                            'minItems': 0,
                            'maxItems': 100,
                            'uniqueItems': True}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['allowed'],
 'additionalProperties': False,
 'properties': {'allowed': {'type': 'boolean'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'present'

ORNEK_GECERSIZ = 'empty-command'

OGRETI = 'Exact equality, case and spacing sensitive.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact equality, case and spacing sensitive. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Exact equality, case and spacing sensitive. Beklenen '
 'vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## present\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## absent\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## len64\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## whitespace\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## unicode\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## empty-command\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## command-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## list-long\n'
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
 '## allowed-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## allowed-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## allowed-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-command\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-allowed\n'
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

VEKTORLER = [{'id': 'present',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'command': 'ON', 'allowed': ['OFF', 'ON']},
  'expected': {'allowed': True},
  'oracle': 'present'},
 {'id': 'absent',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'command': 'on', 'allowed': ['ON']},
  'expected': {'allowed': False},
  'oracle': 'absent'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'command': 'x', 'allowed': []},
  'expected': {'allowed': False},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'command': 'v99',
            'allowed': ['v0',
                        'v1',
                        'v2',
                        'v3',
                        'v4',
                        'v5',
                        'v6',
                        'v7',
                        'v8',
                        'v9',
                        'v10',
                        'v11',
                        'v12',
                        'v13',
                        'v14',
                        'v15',
                        'v16',
                        'v17',
                        'v18',
                        'v19',
                        'v20',
                        'v21',
                        'v22',
                        'v23',
                        'v24',
                        'v25',
                        'v26',
                        'v27',
                        'v28',
                        'v29',
                        'v30',
                        'v31',
                        'v32',
                        'v33',
                        'v34',
                        'v35',
                        'v36',
                        'v37',
                        'v38',
                        'v39',
                        'v40',
                        'v41',
                        'v42',
                        'v43',
                        'v44',
                        'v45',
                        'v46',
                        'v47',
                        'v48',
                        'v49',
                        'v50',
                        'v51',
                        'v52',
                        'v53',
                        'v54',
                        'v55',
                        'v56',
                        'v57',
                        'v58',
                        'v59',
                        'v60',
                        'v61',
                        'v62',
                        'v63',
                        'v64',
                        'v65',
                        'v66',
                        'v67',
                        'v68',
                        'v69',
                        'v70',
                        'v71',
                        'v72',
                        'v73',
                        'v74',
                        'v75',
                        'v76',
                        'v77',
                        'v78',
                        'v79',
                        'v80',
                        'v81',
                        'v82',
                        'v83',
                        'v84',
                        'v85',
                        'v86',
                        'v87',
                        'v88',
                        'v89',
                        'v90',
                        'v91',
                        'v92',
                        'v93',
                        'v94',
                        'v95',
                        'v96',
                        'v97',
                        'v98',
                        'v99']},
  'expected': {'allowed': True},
  'oracle': 'max'},
 {'id': 'len64',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'command': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
            'allowed': ['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa']},
  'expected': {'allowed': True},
  'oracle': 'len64'},
 {'id': 'whitespace',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'command': ' x', 'allowed': ['x', ' x']},
  'expected': {'allowed': True},
  'oracle': 'whitespace'},
 {'id': 'unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'command': 'Ä', 'allowed': ['ä']},
  'expected': {'allowed': False},
  'oracle': 'unicode'},
 {'id': 'empty-command',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': '', 'allowed': []},
  'oracle': 'sozlesme'},
 {'id': 'command-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'allowed': []},
  'oracle': 'sozlesme'},
 {'id': 'list-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'v99',
            'allowed': ['v0',
                        'v1',
                        'v2',
                        'v3',
                        'v4',
                        'v5',
                        'v6',
                        'v7',
                        'v8',
                        'v9',
                        'v10',
                        'v11',
                        'v12',
                        'v13',
                        'v14',
                        'v15',
                        'v16',
                        'v17',
                        'v18',
                        'v19',
                        'v20',
                        'v21',
                        'v22',
                        'v23',
                        'v24',
                        'v25',
                        'v26',
                        'v27',
                        'v28',
                        'v29',
                        'v30',
                        'v31',
                        'v32',
                        'v33',
                        'v34',
                        'v35',
                        'v36',
                        'v37',
                        'v38',
                        'v39',
                        'v40',
                        'v41',
                        'v42',
                        'v43',
                        'v44',
                        'v45',
                        'v46',
                        'v47',
                        'v48',
                        'v49',
                        'v50',
                        'v51',
                        'v52',
                        'v53',
                        'v54',
                        'v55',
                        'v56',
                        'v57',
                        'v58',
                        'v59',
                        'v60',
                        'v61',
                        'v62',
                        'v63',
                        'v64',
                        'v65',
                        'v66',
                        'v67',
                        'v68',
                        'v69',
                        'v70',
                        'v71',
                        'v72',
                        'v73',
                        'v74',
                        'v75',
                        'v76',
                        'v77',
                        'v78',
                        'v79',
                        'v80',
                        'v81',
                        'v82',
                        'v83',
                        'v84',
                        'v85',
                        'v86',
                        'v87',
                        'v88',
                        'v89',
                        'v90',
                        'v91',
                        'v92',
                        'v93',
                        'v94',
                        'v95',
                        'v96',
                        'v97',
                        'v98',
                        'v99',
                        'v100']},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'x', 'allowed': ['x', 'x']},
  'oracle': 'sozlesme'},
 {'id': 'allowed-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'x', 'allowed': ['']},
  'oracle': 'sozlesme'},
 {'id': 'allowed-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'x', 'allowed': ['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa']},
  'oracle': 'sozlesme'},
 {'id': 'allowed-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'x', 'allowed': [1]},
  'oracle': 'sozlesme'},
 {'id': 'missing-command',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'allowed': ['OFF', 'ON']},
  'oracle': 'sozlesme'},
 {'id': 'missing-allowed',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'ON'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'command': 'ON', 'allowed': ['OFF', 'ON'], 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
