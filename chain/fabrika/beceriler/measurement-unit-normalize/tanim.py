"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'measurement-unit-normalize'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Normalize length to fixed six-place meters.'

GOVDE = ('# measurement-unit-normalize 0.1.0\n'
 'SP03 atomic function. {"value":number,"unit":string} finite value [-1000000,1000000], unit mm,cm,m,km '
 'only. Multiply by 0.001,0.01,1,1000 respectively exactly decimal; return {"meters":string} fixed 6 '
 'decimals half-even; normalize negative zero.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['value', 'unit'],
 'additionalProperties': False,
 'properties': {'value': {'type': 'number', 'minimum': -1000000, 'maximum': 1000000},
                'unit': {'enum': ['mm', 'cm', 'm', 'km']}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['meters'],
 'additionalProperties': False,
 'properties': {'meters': {'type': 'string', 'pattern': '^-?[0-9]+\\.[0-9]{6}$'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'mm'

ORNEK_GECERSIZ = 'low-invalid'

OGRETI = 'mm/cm/m/km dönüşüm katsayısı .001/.01/1/1000; exact decimal half-even.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. mm/cm/m/km dönüşüm katsayısı .001/.01/1/1000; exact '
 'decimal half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. mm/cm/m/km dönüşüm katsayısı .001/.01/1/1000; exact '
 'decimal half-even. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## mm\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"meters":"0.123000"}\n'
 '\n'
 '## cm\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"meters":"1.230000"}\n'
 '\n'
 '## m\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"meters":"-1.250000"}\n'
 '\n'
 '## km\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"meters":"2000.000000"}\n'
 '\n'
 '## low\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"meters":"-1000000000.000000"}\n'
 '\n'
 '## high\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"meters":"1000000000.000000"}\n'
 '\n'
 '## half-even-down\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"meters":"0.000000"}\n'
 '\n'
 '## half-even-up\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"meters":"0.000002"}\n'
 '\n'
 '## negative-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"meters":"0.000000"}\n'
 '\n'
 '## low-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## high-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-case\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-other\n'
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
 '## string\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-value\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-unit\n'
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

VEKTORLER = [{'id': 'mm',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'value': 123, 'unit': 'mm'},
  'expected': {'meters': '0.123000'},
  'oracle': 'mm'},
 {'id': 'cm',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'value': 123, 'unit': 'cm'},
  'expected': {'meters': '1.230000'},
  'oracle': 'cm'},
 {'id': 'm',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'value': -1.25, 'unit': 'm'},
  'expected': {'meters': '-1.250000'},
  'oracle': 'm'},
 {'id': 'km',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'value': 2, 'unit': 'km'},
  'expected': {'meters': '2000.000000'},
  'oracle': 'km'},
 {'id': 'low',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'value': -1000000, 'unit': 'km'},
  'expected': {'meters': '-1000000000.000000'},
  'oracle': 'low'},
 {'id': 'high',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'value': 1000000, 'unit': 'km'},
  'expected': {'meters': '1000000000.000000'},
  'oracle': 'high'},
 {'id': 'half-even-down',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'value': 0.0005, 'unit': 'mm'},
  'expected': {'meters': '0.000000'},
  'oracle': 'half-even-down'},
 {'id': 'half-even-up',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'value': 0.0015, 'unit': 'mm'},
  'expected': {'meters': '0.000002'},
  'oracle': 'half-even-up'},
 {'id': 'negative-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'value': -0.0005, 'unit': 'mm'},
  'expected': {'meters': '0.000000'},
  'oracle': 'negative-zero'},
 {'id': 'low-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': -1000001, 'unit': 'm'},
  'oracle': 'sozlesme'},
 {'id': 'high-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1000001, 'unit': 'm'},
  'oracle': 'sozlesme'},
 {'id': 'unit-case',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1, 'unit': 'MM'},
  'oracle': 'sozlesme'},
 {'id': 'unit-other',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 1, 'unit': 'in'},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': True, 'unit': 'm'},
  'oracle': 'sozlesme'},
 {'id': 'string',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': '1', 'unit': 'm'},
  'oracle': 'sozlesme'},
 {'id': 'missing-value',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'unit': 'mm'},
  'oracle': 'sozlesme'},
 {'id': 'missing-unit',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 123},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'value': 123, 'unit': 'mm', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
