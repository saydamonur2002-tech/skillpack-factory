"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'json-schema-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Json schema validate.'

GOVDE = ('# json-schema-validate 0.1.0\n'
 'SP03 JSON Schema Draft 2020-12 validation using existing pinned common-runtime jsonschema 4.26.0. Input '
 '{"schema":object,"instance":any JSON value}, no extra fields. Schema recursively reject any $ref, '
 '$dynamicRef or $recursiveRef that is not a string beginning "#"; reject any $schema not equal '
 'https://json-schema.org/draft/2020-12/schema or omitted. Use Draft202012Validator.check_schema(schema), '
 'invalid schema raises ValueError. Evaluate Draft202012Validator(schema, '
 'registry=referencing.Registry()).is_valid(instance), no external resolution or format validation. '
 'Unresolvable local refs invalid input. Return {"valid":boolean}. No network files or clock. Source direct '
 'pinned runtime, independent standard examples.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['schema', 'instance'],
 'additionalProperties': False,
 'properties': {'schema': {'type': 'object'}, 'instance': {}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['valid'],
 'additionalProperties': False,
 'properties': {'valid': {'type': 'boolean'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'valid'

ORNEK_GECERSIZ = 'bad-schema-type'

OGRETI = ('Independent Draft 2020-12 examples; invalid instance returns false, invalid schema or unsafe reference '
 'raises.')

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent Draft 2020-12 examples; invalid instance '
 'returns false, invalid schema or unsafe reference raises. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent Draft 2020-12 examples; invalid instance '
 'returns false, invalid schema or unsafe reference raises. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## valid\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## invalid-instance\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## empty-schema\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## empty-object\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## local-ref\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":false}\n'
 '\n'
 '## format-ignored\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## 2020-schema\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"valid":true}\n'
 '\n'
 '## bad-schema-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## remote-ref\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nested-ref\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-dialect\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unresolved-local\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nonobject\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-schema\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-instance\n'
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

VEKTORLER = [{'id': 'valid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'schema': {'type': 'integer', 'minimum': 0}, 'instance': 3},
  'expected': {'valid': True},
  'oracle': 'valid'},
 {'id': 'invalid-instance',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'schema': {'type': 'integer'}, 'instance': True},
  'expected': {'valid': False},
  'oracle': 'invalid-instance'},
 {'id': 'empty-schema',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'schema': {}, 'instance': [1, 'x']},
  'expected': {'valid': True},
  'oracle': 'empty-schema'},
 {'id': 'empty-object',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'schema': {'type': 'object', 'maxProperties': 0}, 'instance': {}},
  'expected': {'valid': True},
  'oracle': 'empty-object'},
 {'id': 'local-ref',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'schema': {'$defs': {'n': {'type': 'number'}}, '$ref': '#/$defs/n'}, 'instance': 'x'},
  'expected': {'valid': False},
  'oracle': 'local-ref'},
 {'id': 'format-ignored',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'schema': {'type': 'string', 'format': 'email'}, 'instance': 'not-an-email'},
  'expected': {'valid': True},
  'oracle': 'format-ignored'},
 {'id': '2020-schema',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'schema': {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'type': 'null'},
            'instance': None},
  'expected': {'valid': True},
  'oracle': '2020-schema'},
 {'id': 'bad-schema-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'type': 'nonsense'}, 'instance': 0},
  'oracle': 'sozlesme'},
 {'id': 'remote-ref',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'$ref': 'https://example.invalid/a'}, 'instance': 0},
  'oracle': 'sozlesme'},
 {'id': 'nested-ref',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'properties': {'a': {'$dynamicRef': 'a'}}}, 'instance': {}},
  'oracle': 'sozlesme'},
 {'id': 'bad-dialect',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'$schema': 'https://example.invalid'}, 'instance': 0},
  'oracle': 'sozlesme'},
 {'id': 'unresolved-local',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'$ref': '#/$defs/missing'}, 'instance': 0},
  'oracle': 'sozlesme'},
 {'id': 'nonobject',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': True, 'instance': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-schema',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'instance': 3},
  'oracle': 'sozlesme'},
 {'id': 'missing-instance',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'type': 'integer', 'minimum': 0}},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'schema': {'type': 'integer', 'minimum': 0}, 'instance': 3, 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
