"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'x509-expiry-check'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'X509 expiry check.'

GOVDE = ('# x509-expiry-check 0.1.0\n'
 'SP03 atomic function. {"not_before":string,"not_after":string,"as_of":string} exact UTC '
 'YYYY-MM-DDTHH:MM:SSZ valid Gregorian year 0001..9999 no leap seconds, not_before<=not_after. Return '
 '{"status":string} "not-yet-valid" if as_of<not_before, "expired" if as_of>not_after, otherwise "valid". No '
 'certificate trust claim.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['not_before', 'not_after', 'as_of'],
 'additionalProperties': False,
 'properties': {'not_before': {'type': 'string',
                               'pattern': '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'},
                'not_after': {'type': 'string',
                              'pattern': '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'},
                'as_of': {'type': 'string',
                          'pattern': '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['status'],
 'additionalProperties': False,
 'properties': {'status': {'enum': ['not-yet-valid', 'valid', 'expired']}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'valid'

ORNEK_GECERSIZ = 'reverse'

OGRETI = 'Inclusive interval with exact Gregorian UTC dates and no leap seconds.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Inclusive interval with exact Gregorian UTC dates and no '
 'leap seconds. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Inclusive interval with exact Gregorian UTC dates and no '
 'leap seconds. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## valid\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"status":"valid"}\n'
 '\n'
 '## early\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"status":"not-yet-valid"}\n'
 '\n'
 '## late\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"status":"expired"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"status":"valid"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"status":"valid"}\n'
 '\n'
 '## instant\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"status":"valid"}\n'
 '\n'
 '## reverse\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-leap\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## year-zero\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## leap-second\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## zone\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-format\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-not_before\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-not_after\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-as_of\n'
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
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-02-29T12:00:00Z'},
  'expected': {'status': 'valid'},
  'oracle': 'valid'},
 {'id': 'early',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-02-28T23:59:59Z'},
  'expected': {'status': 'not-yet-valid'},
  'oracle': 'early'},
 {'id': 'late',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-03-01T00:00:01Z'},
  'expected': {'status': 'expired'},
  'oracle': 'late'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'not_before': '0001-01-01T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '0001-01-01T00:00:00Z'},
  'expected': {'status': 'valid'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '9999-12-31T23:59:59Z',
            'as_of': '9999-12-31T23:59:59Z'},
  'expected': {'status': 'valid'},
  'oracle': 'max'},
 {'id': 'instant',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-02-29T00:00:00Z',
            'as_of': '2024-02-29T00:00:00Z'},
  'expected': {'status': 'valid'},
  'oracle': 'instant'},
 {'id': 'reverse',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-03-01T00:00:00Z',
            'not_after': '2024-02-29T00:00:00Z',
            'as_of': '2024-02-29T00:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'bad-leap',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2023-02-29T00:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'year-zero',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '0000-01-01T00:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'leap-second',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-02-29T00:00:60Z'},
  'oracle': 'sozlesme'},
 {'id': 'zone',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-02-29T00:00:00+00:00'},
  'oracle': 'sozlesme'},
 {'id': 'bad-format',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-2-29T00:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'missing-not_before',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_after': '2024-03-01T00:00:00Z', 'as_of': '2024-02-29T12:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'missing-not_after',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z', 'as_of': '2024-02-29T12:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'missing-as_of',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z', 'not_after': '2024-03-01T00:00:00Z'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'not_before': '2024-02-29T00:00:00Z',
            'not_after': '2024-03-01T00:00:00Z',
            'as_of': '2024-02-29T12:00:00Z',
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
