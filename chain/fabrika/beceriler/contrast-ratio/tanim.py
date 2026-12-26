"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'contrast-ratio'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Compute rounded WCAG 2.2 contrast ratio between two sRGB colors.'

GOVDE = ('# contrast-ratio 0.1.0\n'
 'SP03 14.11. Girdi {"foreground": string, "background": string}, ikisi tam #RRGGBB (büyük veya küçük ASCII '
 'hex), başka alan yok. WCAG 2.2 sRGB göreceli parlaklık formülü: normalize c/255; <=0.04045 ise /12.92, '
 'aksi halde ((c+0.055)/1.055)^2.4. L=0.2126R+0.7152G+0.0722B. Oran (max(L)+0.05)/(min(L)+0.05), sonucu 2 '
 'ondalık basamak sabit metin (en yakın, eşitlikte çift basamağa) {"ratio": string}. İzinli 1.00..21.00. '
 'Özgün, Python standart kitaplığı, ValueError.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['foreground', 'background'],
 'additionalProperties': False,
 'properties': {'foreground': {'type': 'string',
                               'minLength': 7,
                               'maxLength': 7,
                               'pattern': '^#[0-9a-fA-F]{6}$'},
                'background': {'type': 'string',
                               'minLength': 7,
                               'maxLength': 7,
                               'pattern': '^#[0-9a-fA-F]{6}$'}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['ratio'],
 'additionalProperties': False,
 'properties': {'ratio': {'type': 'string', 'pattern': '^(?:[1-9]|1[0-9]|20)\\.[0-9]{2}$|^21\\.00$'}}}

BOLUMLER = ['gray', 'color']

SINIRLAR = ['ratio', 'format']

UCLAR = ['channels', 'threshold', 'symmetry', 'rounding']

KAPSAM = {'gray': 'Gri renk.',
 'color': 'Renkli RGB.',
 'ratio': '1.00..21.00.',
 'format': 'Tam #RRGGBB ASCII.',
 'channels': 'Üç kanal katsayısı.',
 'threshold': '0.04045 iki dal.',
 'symmetry': 'Renk yönü.',
 'rounding': 'İki ondalık.'}

ORNEK_GECERLI = 'gray-white'

ORNEK_GECERSIZ = 'missing-foreground'

OGRETI = ('R, G, B değerlerini 255 ile böl; .04045 eşik dalı ile doğrusal bileşenleri hesapla, katsayılarla L bul ve '
 'büyük/küçük parlaklık oranını .05 ekleyerek iki basamağa yuvarla.')

KAYNAK = ('WCAG 2.2 sRGB göreceli parlaklık ve kontrast oranı tanımı sözleşmede sabit. Beklentiler el hesabı ve 60 '
 'basamaklı bağımsız Decimal aritmetiği; bilinen siyah-beyaz ve gri oranlarıyla karşılaştırıldı. Özgün '
 'standart kitaplık.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'WCAG 2.2 sRGB göreceli parlaklık ve kontrast oranı tanımı sözleşmede sabit. Beklentiler el hesabı ve 60 '
 'basamaklı bağımsız Decimal aritmetiği; bilinen siyah-beyaz ve gri oranlarıyla karşılaştırıldı. Özgün '
 'standart kitaplık.\n'
 '\n'
 '## gray-white\n'
 '\n'
 'Gri ve beyaz. Decimal 60 basamak hesabı: '
 'Lmin=0.184474994500440897484712787173996077414736582216460139851864, '
 'Lmax=1.00000000000000000000000000000000000000000000000000000000000, '
 'oran=4.47808945357721555090429459904460592965646657784884943302084; iki basamak 4.48.\n'
 '\n'
 'Beklenen: {"ratio":"4.48"}\n'
 '\n'
 '## color-color\n'
 '\n'
 'Karışık renk kanalları. Decimal 60 basamak hesabı: '
 'Lmin=0.0394666836981810271944830654821330784012233784200160115719641, '
 'Lmax=0.433579871074361117912765058592578602034088146910765274438451, '
 'oran=5.40513910972418125925672774583625430388161024505291045277772; iki basamak 5.41.\n'
 '\n'
 'Beklenen: {"ratio":"5.41"}\n'
 '\n'
 '## black-white\n'
 '\n'
 'L=0 ve L=1; 1.05/.05=21. Decimal 60 basamak hesabı: Lmin=0.00, '
 'Lmax=1.00000000000000000000000000000000000000000000000000000000000, '
 'oran=21.000000000000000000000000000000000000000000000000000000000; iki basamak 21.00.\n'
 '\n'
 'Beklenen: {"ratio":"21.00"}\n'
 '\n'
 '## equal\n'
 '\n'
 'Parlaklıklar eşit, oran 1. Decimal 60 basamak hesabı: '
 'Lmin=0.585525652103480147387230174402756964725940925770953244458050, '
 'Lmax=0.585525652103480147387230174402756964725940925770953244458050, oran=1; iki basamak 1.00.\n'
 '\n'
 'Beklenen: {"ratio":"1.00"}\n'
 '\n'
 '## red\n'
 '\n'
 'L=.2126; .2626/.05=5.252. Decimal 60 basamak hesabı: Lmin=0.00, '
 'Lmax=0.212600000000000000000000000000000000000000000000000000000000, '
 'oran=5.2520000000000000000000000000000000000000000000000000000000; iki basamak 5.25.\n'
 '\n'
 'Beklenen: {"ratio":"5.25"}\n'
 '\n'
 '## green\n'
 '\n'
 'L=.7152; .7652/.05=15.304. Decimal 60 basamak hesabı: Lmin=0.00, '
 'Lmax=0.715200000000000000000000000000000000000000000000000000000000, '
 'oran=15.3040000000000000000000000000000000000000000000000000000000; iki basamak 15.30.\n'
 '\n'
 'Beklenen: {"ratio":"15.30"}\n'
 '\n'
 '## blue\n'
 '\n'
 'L=.0722; .1222/.05=2.444. Decimal 60 basamak hesabı: Lmin=0.00, '
 'Lmax=0.0722000000000000000000000000000000000000000000000000000000000, '
 'oran=2.4440000000000000000000000000000000000000000000000000000000; iki basamak 2.44.\n'
 '\n'
 'Beklenen: {"ratio":"2.44"}\n'
 '\n'
 '## threshold-low\n'
 '\n'
 '10/255≤.04045, doğrusal dal. Decimal 60 basamak hesabı: Lmin=0.00, '
 'Lmax=0.00303526983548837491653007952406968979542281308808353062587264, '
 'oran=1.06070539670976749833060159048139379590845626176167061251745; iki basamak 1.06.\n'
 '\n'
 'Beklenen: {"ratio":"1.06"}\n'
 '\n'
 '## threshold-high\n'
 '\n'
 '11/255>.04045, kuvvet dalı. Decimal 60 basamak hesabı: Lmin=0.00, '
 'Lmax=0.00334653576389915849977313766774848496742021344754885718290022, '
 'oran=1.06693071527798316999546275335496969934840426895097714365800; iki basamak 1.07.\n'
 '\n'
 'Beklenen: {"ratio":"1.07"}\n'
 '\n'
 '## reverse\n'
 '\n'
 'Arka/ön yer değiştirince oran korunur. Decimal 60 basamak hesabı: '
 'Lmin=0.184474994500440897484712787173996077414736582216460139851864, '
 'Lmax=1.00000000000000000000000000000000000000000000000000000000000, '
 'oran=4.47808945357721555090429459904460592965646657784884943302084; iki basamak 4.48.\n'
 '\n'
 'Beklenen: {"ratio":"4.48"}\n'
 '\n'
 '## near-ratio\n'
 '\n'
 'Yakın gri; iki ondalık. Decimal 60 basamak hesabı: '
 'Lmin=0.181164244249860124076664154109810090612485647695660610869261, '
 'Lmax=1.00000000000000000000000000000000000000000000000000000000000, '
 'oran=4.54222495960525412402841323165076591449974683517904576592770; iki basamak 4.54.\n'
 '\n'
 'Beklenen: {"ratio":"4.54"}\n'
 '\n'
 '## missing-foreground\n'
 '\n'
 'foreground zorunlu.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-background\n'
 '\n'
 'background zorunlu.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## extra\n'
 '\n'
 'Fazla alan.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## short\n'
 '\n'
 'Üç hex kısaltma geçersiz.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long\n'
 '\n'
 'Sekiz hex geçersiz.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nohash\n'
 '\n'
 '# zorunlu.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nonhex\n'
 '\n'
 'Hex dışı ASCII.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unicodehex\n'
 '\n'
 'ASCII dışı rakam geçersiz.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## whitespace\n'
 '\n'
 'Sonda satır sonu geçersiz.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## wrong-type\n'
 '\n'
 'Dize olmalı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## null\n'
 '\n'
 'Dize olmalı.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n')

VEKTORLER = [{'id': 'gray-white',
  'case': 'typical',
  'covers': ['gray', 'format'],
  'input': {'foreground': '#777777', 'background': '#FFFFFF'},
  'expected': {'ratio': '4.48'},
  'oracle': 'gray-white'},
 {'id': 'color-color',
  'case': 'typical',
  'covers': ['color'],
  'input': {'foreground': '#a1b2C3', 'background': '#18395f'},
  'expected': {'ratio': '5.41'},
  'oracle': 'color-color'},
 {'id': 'black-white',
  'case': 'boundary',
  'covers': ['ratio'],
  'input': {'foreground': '#000000', 'background': '#ffffff'},
  'expected': {'ratio': '21.00'},
  'oracle': 'black-white'},
 {'id': 'equal',
  'case': 'boundary',
  'covers': ['ratio'],
  'input': {'foreground': '#abcdef', 'background': '#ABCDEF'},
  'expected': {'ratio': '1.00'},
  'oracle': 'equal'},
 {'id': 'red',
  'case': 'edge',
  'covers': ['channels'],
  'input': {'foreground': '#FF0000', 'background': '#000000'},
  'expected': {'ratio': '5.25'},
  'oracle': 'red'},
 {'id': 'green',
  'case': 'edge',
  'covers': ['channels'],
  'input': {'foreground': '#00ff00', 'background': '#000000'},
  'expected': {'ratio': '15.30'},
  'oracle': 'green'},
 {'id': 'blue',
  'case': 'edge',
  'covers': ['channels'],
  'input': {'foreground': '#0000FF', 'background': '#000000'},
  'expected': {'ratio': '2.44'},
  'oracle': 'blue'},
 {'id': 'threshold-low',
  'case': 'edge',
  'covers': ['threshold'],
  'input': {'foreground': '#0A0A0A', 'background': '#000000'},
  'expected': {'ratio': '1.06'},
  'oracle': 'threshold-low'},
 {'id': 'threshold-high',
  'case': 'edge',
  'covers': ['threshold'],
  'input': {'foreground': '#0B0B0B', 'background': '#000000'},
  'expected': {'ratio': '1.07'},
  'oracle': 'threshold-high'},
 {'id': 'reverse',
  'case': 'edge',
  'covers': ['symmetry'],
  'input': {'foreground': '#ffffff', 'background': '#777777'},
  'expected': {'ratio': '4.48'},
  'oracle': 'reverse'},
 {'id': 'near-ratio',
  'case': 'edge',
  'covers': ['rounding'],
  'input': {'foreground': '#767676', 'background': '#ffffff'},
  'expected': {'ratio': '4.54'},
  'oracle': 'near-ratio'},
 {'id': 'missing-foreground',
  'case': 'invalid',
  'covers': [],
  'input': {'background': '#000000'},
  'oracle': 'sozlesme'},
 {'id': 'missing-background',
  'case': 'invalid',
  'covers': [],
  'input': {'foreground': '#000000'},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': [],
  'input': {'foreground': '#000000', 'background': '#ffffff', 'extra': 1},
  'oracle': 'sozlesme'},
 {'id': 'short',
  'case': 'invalid',
  'covers': ['format'],
  'input': {'foreground': '#FFF', 'background': '#000000'},
  'oracle': 'sozlesme'},
 {'id': 'long',
  'case': 'invalid',
  'covers': ['format'],
  'input': {'foreground': '#FFFFFF', 'background': '#00000000'},
  'oracle': 'sozlesme'},
 {'id': 'nohash',
  'case': 'invalid',
  'covers': ['format'],
  'input': {'foreground': 'FFFFFF', 'background': '#000000'},
  'oracle': 'sozlesme'},
 {'id': 'nonhex',
  'case': 'invalid',
  'covers': ['format'],
  'input': {'foreground': '#GGGGGG', 'background': '#000000'},
  'oracle': 'sozlesme'},
 {'id': 'unicodehex',
  'case': 'invalid',
  'covers': ['format'],
  'input': {'foreground': '#１２３４５６', 'background': '#000000'},
  'oracle': 'sozlesme'},
 {'id': 'whitespace',
  'case': 'invalid',
  'covers': ['format'],
  'input': {'foreground': '#000000', 'background': '#ffffff\n'},
  'oracle': 'sozlesme'},
 {'id': 'wrong-type',
  'case': 'invalid',
  'covers': [],
  'input': {'foreground': 0, 'background': '#ffffff'},
  'oracle': 'sozlesme'},
 {'id': 'null',
  'case': 'invalid',
  'covers': [],
  'input': {'foreground': '#000000', 'background': None},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
