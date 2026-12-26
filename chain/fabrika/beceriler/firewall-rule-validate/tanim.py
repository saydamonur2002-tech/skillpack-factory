"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'firewall-rule-validate'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Validate and format an inert firewall rule.'

GOVDE = ('# firewall-rule-validate 0.1.0\n'
 'SP03 atomic function. {"direction":string,"protocol":string,"port":integer,"action":string} direction '
 'in/out, protocol tcp/udp, port 1..65535, action allow/deny. Return {"rule":string} "direction protocol '
 'port action". Pure validation, no firewall access.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integer accepted, boolean rejected in number/integer fields. Pure '
 'deterministic original Python standard library, no external dependency/clock/files/network.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['direction', 'protocol', 'port', 'action'],
 'additionalProperties': False,
 'properties': {'direction': {'enum': ['in', 'out']},
                'protocol': {'enum': ['tcp', 'udp']},
                'port': {'type': 'integer', 'minimum': 1, 'maximum': 65535},
                'action': {'enum': ['allow', 'deny']}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['rule'],
 'additionalProperties': False,
 'properties': {'rule': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'direction'

OGRETI = 'Canonical rule literal with four space-separated validated values.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Canonical rule literal with four space-separated '
 'validated values. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Canonical rule literal with four space-separated '
 'validated values. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"rule":"in tcp 443 allow"}\n'
 '\n'
 '## deny\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"rule":"out udp 53 deny"}\n'
 '\n'
 '## min\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"rule":"in udp 1 deny"}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"rule":"out tcp 65535 allow"}\n'
 '\n'
 '## integer-float\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"rule":"out tcp 80 allow"}\n'
 '\n'
 '## direction\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## protocol\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## action\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## low\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## high\n'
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
 '## missing-direction\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-protocol\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-port\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-action\n'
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
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 443, 'action': 'allow'},
  'expected': {'rule': 'in tcp 443 allow'},
  'oracle': 'ordinary'},
 {'id': 'deny',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'direction': 'out', 'protocol': 'udp', 'port': 53, 'action': 'deny'},
  'expected': {'rule': 'out udp 53 deny'},
  'oracle': 'deny'},
 {'id': 'min',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'udp', 'port': 1, 'action': 'deny'},
  'expected': {'rule': 'in udp 1 deny'},
  'oracle': 'min'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'direction': 'out', 'protocol': 'tcp', 'port': 65535, 'action': 'allow'},
  'expected': {'rule': 'out tcp 65535 allow'},
  'oracle': 'max'},
 {'id': 'integer-float',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'direction': 'out', 'protocol': 'tcp', 'port': 80.0, 'action': 'allow'},
  'expected': {'rule': 'out tcp 80 allow'},
  'oracle': 'integer-float'},
 {'id': 'direction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'IN', 'protocol': 'tcp', 'port': 1, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'protocol',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'icmp', 'port': 1, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'action',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 1, 'action': 'drop'},
  'oracle': 'sozlesme'},
 {'id': 'low',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 0, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'high',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 65536, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'bool',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': True, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'fraction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 1.5, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'missing-direction',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'protocol': 'tcp', 'port': 443, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'missing-protocol',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'port': 443, 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'missing-port',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'action': 'allow'},
  'oracle': 'sozlesme'},
 {'id': 'missing-action',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 443},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'direction': 'in', 'protocol': 'tcp', 'port': 443, 'action': 'allow', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
