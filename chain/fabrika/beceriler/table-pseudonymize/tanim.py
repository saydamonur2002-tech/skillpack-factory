"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'table-pseudonymize'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Table pseudonymize.'

GOVDE = ('# table-pseudonymize 0.1.0\n'
 'SP03 atomic function. {"values":[string,...],"salt":string} 0..100 values <=256, salt nonempty <=64. '
 'Return {"pseudonyms":[string,...]} SHA256 of UTF-8 salt + NUL separator + UTF-8 value, lower 64 hex; salt '
 'or value NUL invalid, no normalization. Deterministic pseudonym mapping only.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['values', 'salt'],
 'additionalProperties': False,
 'properties': {'values': {'type': 'array',
                           'items': {'type': 'string', 'minLength': 0, 'maxLength': 256},
                           'minItems': 0,
                           'maxItems': 100,
                           'uniqueItems': False},
                'salt': {'type': 'string', 'minLength': 1, 'maxLength': 64}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['pseudonyms'],
 'additionalProperties': False,
 'properties': {'pseudonyms': {'type': 'array',
                               'items': {'type': 'string', 'pattern': '^[0-9a-f]{64}$'},
                               'minItems': 0,
                               'maxItems': 100,
                               'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'salt-empty'

OGRETI = 'Independent hashlib digest of explicitly joined UTF-8 salt, zero byte, value; no real identity fixtures.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent hashlib digest of explicitly joined UTF-8 '
 'salt, zero byte, value; no real identity fixtures. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Independent hashlib digest of explicitly joined UTF-8 '
 'salt, zero byte, value; no real identity fixtures. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: '
 '{"pseudonyms":["a64f7a7618b9149fe2eb25e536d9a499ba7cf44abc1ecb11d18775f5a0b6cb78","7dba55e6cc836eacf0f6e31c90e06c7586bf7147537cfcc93859f0fa1688de91","a64f7a7618b9149fe2eb25e536d9a499ba7cf44abc1ecb11d18775f5a0b6cb78"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"pseudonyms":[]}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"pseudonyms":["4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df","4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df"]}\n'
 '\n'
 '## unicode\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"pseudonyms":["0996bd57395b5bdb774965d3e9d3e6ff0b0b31baf3cfd712f9478cf6752bf88e","3ecd33ebde9a36627980f922e8bf5d59b968db86280c45a44d52bc40ab0e345b","28a3d6d537e5d5090d33c042ad97db2081e47f9cc713e983ebb94121172153c8"]}\n'
 '\n'
 '## salt-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## salt-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## salt-nul\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-nul\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## value-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-values\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-salt\n'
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
  'input': {'values': ['a', 'b', 'a'], 'salt': 'SYN'},
  'expected': {'pseudonyms': ['a64f7a7618b9149fe2eb25e536d9a499ba7cf44abc1ecb11d18775f5a0b6cb78',
                              '7dba55e6cc836eacf0f6e31c90e06c7586bf7147537cfcc93859f0fa1688de91',
                              'a64f7a7618b9149fe2eb25e536d9a499ba7cf44abc1ecb11d18775f5a0b6cb78']},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'values': [], 'salt': 'x'},
  'expected': {'pseudonyms': []},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'values': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                       'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'],
            'salt': 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy'},
  'expected': {'pseudonyms': ['4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df',
                              '4192bd42dc0d79f01fccf6528b9d10e6ba962a33c9f7e1d88ddf1c90887eb4df']},
  'oracle': 'max'},
 {'id': 'unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'values': ['é', 'é', ''], 'salt': 's'},
  'expected': {'pseudonyms': ['0996bd57395b5bdb774965d3e9d3e6ff0b0b31baf3cfd712f9478cf6752bf88e',
                              '3ecd33ebde9a36627980f922e8bf5d59b968db86280c45a44d52bc40ab0e345b',
                              '28a3d6d537e5d5090d33c042ad97db2081e47f9cc713e983ebb94121172153c8']},
  'oracle': 'unicode'},
 {'id': 'salt-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': [], 'salt': ''},
  'oracle': 'sozlesme'},
 {'id': 'salt-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': [], 'salt': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'salt-nul',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': [], 'salt': 'a\x00'},
  'oracle': 'sozlesme'},
 {'id': 'value-nul',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': ['a\x00'], 'salt': 's'},
  'oracle': 'sozlesme'},
 {'id': 'value-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'],
            'salt': 's'},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': ['x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x',
                       'x'],
            'salt': 's'},
  'oracle': 'sozlesme'},
 {'id': 'missing-values',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'salt': 'SYN'},
  'oracle': 'sozlesme'},
 {'id': 'missing-salt',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': ['a', 'b', 'a']},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'values': ['a', 'b', 'a'], 'salt': 'SYN', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
