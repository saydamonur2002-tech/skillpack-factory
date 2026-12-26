"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'order-status-transition'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Check exact order state transition permissions.'

GOVDE = ('# order-status-transition 0.1.0\n'
 'SP03 atomic function. {"current":string,"next":string} statuses new,paid,shipped,delivered,cancelled. '
 'Allowed new->paid/cancelled, paid->shipped/cancelled, shipped->delivered; same state valid; all other '
 'transitions false. Return {"allowed":boolean}.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['current', 'next'],
 'additionalProperties': False,
 'properties': {'current': {'enum': ['new', 'paid', 'shipped', 'delivered', 'cancelled']},
                'next': {'enum': ['new', 'paid', 'shipped', 'delivered', 'cancelled']}}}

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

ORNEK_GECERLI = 'state-new-new'

ORNEK_GECERSIZ = 'current-invalid'

OGRETI = 'Beş durumun bütün 25 yönlü ikilisi, self geçerli, ilan edilen beş ileri/iptal geçişi, diğerleri false.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Beş durumun bütün 25 yönlü ikilisi, self geçerli, ilan '
 'edilen beş ileri/iptal geçişi, diğerleri false. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Beş durumun bütün 25 yönlü ikilisi, self geçerli, ilan '
 'edilen beş ileri/iptal geçişi, diğerleri false. Beklenen vektörler üretim koduna başvurulmadan '
 'sabitlendi.\n'
 '\n'
 '## state-new-new\n'
 '\n'
 'new → new; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-new-paid\n'
 '\n'
 'new → paid; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-new-shipped\n'
 '\n'
 'new → shipped; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-new-delivered\n'
 '\n'
 'new → delivered; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-new-cancelled\n'
 '\n'
 'new → cancelled; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-paid-new\n'
 '\n'
 'paid → new; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-paid-paid\n'
 '\n'
 'paid → paid; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-paid-shipped\n'
 '\n'
 'paid → shipped; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-paid-delivered\n'
 '\n'
 'paid → delivered; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-paid-cancelled\n'
 '\n'
 'paid → cancelled; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-shipped-new\n'
 '\n'
 'shipped → new; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-shipped-paid\n'
 '\n'
 'shipped → paid; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-shipped-shipped\n'
 '\n'
 'shipped → shipped; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-shipped-delivered\n'
 '\n'
 'shipped → delivered; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-shipped-cancelled\n'
 '\n'
 'shipped → cancelled; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-delivered-new\n'
 '\n'
 'delivered → new; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-delivered-paid\n'
 '\n'
 'delivered → paid; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-delivered-shipped\n'
 '\n'
 'delivered → shipped; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-delivered-delivered\n'
 '\n'
 'delivered → delivered; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## state-delivered-cancelled\n'
 '\n'
 'delivered → cancelled; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-cancelled-new\n'
 '\n'
 'cancelled → new; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-cancelled-paid\n'
 '\n'
 'cancelled → paid; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-cancelled-shipped\n'
 '\n'
 'cancelled → shipped; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-cancelled-delivered\n'
 '\n'
 'cancelled → delivered; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":false}\n'
 '\n'
 '## state-cancelled-cancelled\n'
 '\n'
 'cancelled → cancelled; yazılı geçiş tablosu.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## first-enum\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## last-enum\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"allowed":true}\n'
 '\n'
 '## current-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## next-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## current-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## next-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-current\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-next\n'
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

VEKTORLER = [{'id': 'state-new-new',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'current': 'new', 'next': 'new'},
  'expected': {'allowed': True},
  'oracle': 'state-new-new'},
 {'id': 'state-new-paid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'new', 'next': 'paid'},
  'expected': {'allowed': True},
  'oracle': 'state-new-paid'},
 {'id': 'state-new-shipped',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'new', 'next': 'shipped'},
  'expected': {'allowed': False},
  'oracle': 'state-new-shipped'},
 {'id': 'state-new-delivered',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'new', 'next': 'delivered'},
  'expected': {'allowed': False},
  'oracle': 'state-new-delivered'},
 {'id': 'state-new-cancelled',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'new', 'next': 'cancelled'},
  'expected': {'allowed': True},
  'oracle': 'state-new-cancelled'},
 {'id': 'state-paid-new',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'paid', 'next': 'new'},
  'expected': {'allowed': False},
  'oracle': 'state-paid-new'},
 {'id': 'state-paid-paid',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'current': 'paid', 'next': 'paid'},
  'expected': {'allowed': True},
  'oracle': 'state-paid-paid'},
 {'id': 'state-paid-shipped',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'paid', 'next': 'shipped'},
  'expected': {'allowed': True},
  'oracle': 'state-paid-shipped'},
 {'id': 'state-paid-delivered',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'paid', 'next': 'delivered'},
  'expected': {'allowed': False},
  'oracle': 'state-paid-delivered'},
 {'id': 'state-paid-cancelled',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'paid', 'next': 'cancelled'},
  'expected': {'allowed': True},
  'oracle': 'state-paid-cancelled'},
 {'id': 'state-shipped-new',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'shipped', 'next': 'new'},
  'expected': {'allowed': False},
  'oracle': 'state-shipped-new'},
 {'id': 'state-shipped-paid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'shipped', 'next': 'paid'},
  'expected': {'allowed': False},
  'oracle': 'state-shipped-paid'},
 {'id': 'state-shipped-shipped',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'current': 'shipped', 'next': 'shipped'},
  'expected': {'allowed': True},
  'oracle': 'state-shipped-shipped'},
 {'id': 'state-shipped-delivered',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'shipped', 'next': 'delivered'},
  'expected': {'allowed': True},
  'oracle': 'state-shipped-delivered'},
 {'id': 'state-shipped-cancelled',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'shipped', 'next': 'cancelled'},
  'expected': {'allowed': False},
  'oracle': 'state-shipped-cancelled'},
 {'id': 'state-delivered-new',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'delivered', 'next': 'new'},
  'expected': {'allowed': False},
  'oracle': 'state-delivered-new'},
 {'id': 'state-delivered-paid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'delivered', 'next': 'paid'},
  'expected': {'allowed': False},
  'oracle': 'state-delivered-paid'},
 {'id': 'state-delivered-shipped',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'delivered', 'next': 'shipped'},
  'expected': {'allowed': False},
  'oracle': 'state-delivered-shipped'},
 {'id': 'state-delivered-delivered',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'current': 'delivered', 'next': 'delivered'},
  'expected': {'allowed': True},
  'oracle': 'state-delivered-delivered'},
 {'id': 'state-delivered-cancelled',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'delivered', 'next': 'cancelled'},
  'expected': {'allowed': False},
  'oracle': 'state-delivered-cancelled'},
 {'id': 'state-cancelled-new',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'cancelled', 'next': 'new'},
  'expected': {'allowed': False},
  'oracle': 'state-cancelled-new'},
 {'id': 'state-cancelled-paid',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'cancelled', 'next': 'paid'},
  'expected': {'allowed': False},
  'oracle': 'state-cancelled-paid'},
 {'id': 'state-cancelled-shipped',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'cancelled', 'next': 'shipped'},
  'expected': {'allowed': False},
  'oracle': 'state-cancelled-shipped'},
 {'id': 'state-cancelled-delivered',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'current': 'cancelled', 'next': 'delivered'},
  'expected': {'allowed': False},
  'oracle': 'state-cancelled-delivered'},
 {'id': 'state-cancelled-cancelled',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'current': 'cancelled', 'next': 'cancelled'},
  'expected': {'allowed': True},
  'oracle': 'state-cancelled-cancelled'},
 {'id': 'first-enum',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'current': 'new', 'next': 'new'},
  'expected': {'allowed': True},
  'oracle': 'first-enum'},
 {'id': 'last-enum',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'current': 'cancelled', 'next': 'cancelled'},
  'expected': {'allowed': True},
  'oracle': 'last-enum'},
 {'id': 'current-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'current': 'NEW', 'next': 'paid'},
  'oracle': 'sozlesme'},
 {'id': 'next-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'current': 'new', 'next': 'unknown'},
  'oracle': 'sozlesme'},
 {'id': 'current-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'current': 1, 'next': 'paid'},
  'oracle': 'sozlesme'},
 {'id': 'next-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'current': 'new', 'next': None},
  'oracle': 'sozlesme'},
 {'id': 'missing-current',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'next': 'new'},
  'oracle': 'sozlesme'},
 {'id': 'missing-next',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'current': 'new'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'current': 'new', 'next': 'new', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
