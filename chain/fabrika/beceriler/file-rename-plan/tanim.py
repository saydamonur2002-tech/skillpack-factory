"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'file-rename-plan'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Plan prefixed filenames without original-name collisions.'

GOVDE = ('# file-rename-plan 0.1.0\n'
 'SP03 atomic function. {"names":[string,...],"prefix":string} 0..100 names; each nonempty filename <=100 '
 'chars excluding /, backslash, NUL, "." and ".."; unique; prefix <=20 chars excludes / backslash NUL. '
 'Return {"renames":[{"from":string,"to":string},...]} input order, to prefix+name; if any resulting name '
 'collides with a different original name reject. Empty prefix allowed, preserve identity.\n'
 'All fields required, no additional fields (including nested records). Inputs must follow stated '
 'constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for '
 'integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, '
 'external dependency.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['names', 'prefix'],
 'additionalProperties': False,
 'properties': {'names': {'type': 'array',
                          'items': {'type': 'string', 'minLength': 1, 'maxLength': 100},
                          'minItems': 0,
                          'maxItems': 100,
                          'uniqueItems': True},
                'prefix': {'type': 'string', 'minLength': 0, 'maxLength': 20}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['renames'],
 'additionalProperties': False,
 'properties': {'renames': {'type': 'array',
                            'items': {'type': 'object',
                                      'required': ['from', 'to'],
                                      'additionalProperties': False,
                                      'properties': {'from': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 100},
                                                     'to': {'type': 'string',
                                                            'minLength': 1,
                                                            'maxLength': 120}}},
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

ORNEK_GECERSIZ = 'collision'

OGRETI = 'İsimler girdi sırasıyla önek alır. Yeni adın farklı orijinalle çakışması geçersiz.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. İsimler girdi sırasıyla önek alır. Yeni adın farklı '
 'orijinalle çakışması geçersiz. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. İsimler girdi sırasıyla önek alır. Yeni adın farklı '
 'orijinalle çakışması geçersiz. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"renames":[{"from":"b.txt","to":"new_b.txt"},{"from":"a.txt","to":"new_a.txt"}]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"renames":[]}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"renames":[{"from":"n00","to":"pn00"},{"from":"n01","to":"pn01"},{"from":"n02","to":"pn02"},{"from":"n03","to":"pn03"},{"from":"n04","to":"pn04"},{"from":"n05","to":"pn05"},{"from":"n06","to":"pn06"},{"from":"n07","to":"pn07"},{"from":"n08","to":"pn08"},{"from":"n09","to":"pn09"},{"from":"n10","to":"pn10"},{"from":"n11","to":"pn11"},{"from":"n12","to":"pn12"},{"from":"n13","to":"pn13"},{"from":"n14","to":"pn14"},{"from":"n15","to":"pn15"},{"from":"n16","to":"pn16"},{"from":"n17","to":"pn17"},{"from":"n18","to":"pn18"},{"from":"n19","to":"pn19"},{"from":"n20","to":"pn20"},{"from":"n21","to":"pn21"},{"from":"n22","to":"pn22"},{"from":"n23","to":"pn23"},{"from":"n24","to":"pn24"},{"from":"n25","to":"pn25"},{"from":"n26","to":"pn26"},{"from":"n27","to":"pn27"},{"from":"n28","to":"pn28"},{"from":"n29","to":"pn29"},{"from":"n30","to":"pn30"},{"from":"n31","to":"pn31"},{"from":"n32","to":"pn32"},{"from":"n33","to":"pn33"},{"from":"n34","to":"pn34"},{"from":"n35","to":"pn35"},{"from":"n36","to":"pn36"},{"from":"n37","to":"pn37"},{"from":"n38","to":"pn38"},{"from":"n39","to":"pn39"},{"from":"n40","to":"pn40"},{"from":"n41","to":"pn41"},{"from":"n42","to":"pn42"},{"from":"n43","to":"pn43"},{"from":"n44","to":"pn44"},{"from":"n45","to":"pn45"},{"from":"n46","to":"pn46"},{"from":"n47","to":"pn47"},{"from":"n48","to":"pn48"},{"from":"n49","to":"pn49"},{"from":"n50","to":"pn50"},{"from":"n51","to":"pn51"},{"from":"n52","to":"pn52"},{"from":"n53","to":"pn53"},{"from":"n54","to":"pn54"},{"from":"n55","to":"pn55"},{"from":"n56","to":"pn56"},{"from":"n57","to":"pn57"},{"from":"n58","to":"pn58"},{"from":"n59","to":"pn59"},{"from":"n60","to":"pn60"},{"from":"n61","to":"pn61"},{"from":"n62","to":"pn62"},{"from":"n63","to":"pn63"},{"from":"n64","to":"pn64"},{"from":"n65","to":"pn65"},{"from":"n66","to":"pn66"},{"from":"n67","to":"pn67"},{"from":"n68","to":"pn68"},{"from":"n69","to":"pn69"},{"from":"n70","to":"pn70"},{"from":"n71","to":"pn71"},{"from":"n72","to":"pn72"},{"from":"n73","to":"pn73"},{"from":"n74","to":"pn74"},{"from":"n75","to":"pn75"},{"from":"n76","to":"pn76"},{"from":"n77","to":"pn77"},{"from":"n78","to":"pn78"},{"from":"n79","to":"pn79"},{"from":"n80","to":"pn80"},{"from":"n81","to":"pn81"},{"from":"n82","to":"pn82"},{"from":"n83","to":"pn83"},{"from":"n84","to":"pn84"},{"from":"n85","to":"pn85"},{"from":"n86","to":"pn86"},{"from":"n87","to":"pn87"},{"from":"n88","to":"pn88"},{"from":"n89","to":"pn89"},{"from":"n90","to":"pn90"},{"from":"n91","to":"pn91"},{"from":"n92","to":"pn92"},{"from":"n93","to":"pn93"},{"from":"n94","to":"pn94"},{"from":"n95","to":"pn95"},{"from":"n96","to":"pn96"},{"from":"n97","to":"pn97"},{"from":"n98","to":"pn98"},{"from":"n99","to":"pn99"}]}\n'
 '\n'
 '## max-names-prefix\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"renames":[{"from":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé","to":"xxxxxxxxxxxxxxxxxxxxéééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé"}]}\n'
 '\n'
 '## identity\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"renames":[{"from":"a","to":"a"},{"from":".a","to":".a"},{"from":"b","to":"b"}]}\n'
 '\n'
 '## unicode\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"renames":[{"from":"a b","to":"✓a b"},{"from":"é","to":"✓é"}]}\n'
 '\n'
 '## collision\n'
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
 '## count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## name-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## prefix-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## slash-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## backslash-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nul-name\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dot\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## dotdot\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## slash-prefix\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## backslash-prefix\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## nul-prefix\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-name-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bad-prefix-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-names\n'
 '\n'
 'Zorunlu alan eksik.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-prefix\n'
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
  'input': {'names': ['b.txt', 'a.txt'], 'prefix': 'new_'},
  'expected': {'renames': [{'from': 'b.txt', 'to': 'new_b.txt'}, {'from': 'a.txt', 'to': 'new_a.txt'}]},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'names': [], 'prefix': 'xxxxxxxxxxxxxxxxxxxx'},
  'expected': {'renames': []},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'names': ['n00',
                      'n01',
                      'n02',
                      'n03',
                      'n04',
                      'n05',
                      'n06',
                      'n07',
                      'n08',
                      'n09',
                      'n10',
                      'n11',
                      'n12',
                      'n13',
                      'n14',
                      'n15',
                      'n16',
                      'n17',
                      'n18',
                      'n19',
                      'n20',
                      'n21',
                      'n22',
                      'n23',
                      'n24',
                      'n25',
                      'n26',
                      'n27',
                      'n28',
                      'n29',
                      'n30',
                      'n31',
                      'n32',
                      'n33',
                      'n34',
                      'n35',
                      'n36',
                      'n37',
                      'n38',
                      'n39',
                      'n40',
                      'n41',
                      'n42',
                      'n43',
                      'n44',
                      'n45',
                      'n46',
                      'n47',
                      'n48',
                      'n49',
                      'n50',
                      'n51',
                      'n52',
                      'n53',
                      'n54',
                      'n55',
                      'n56',
                      'n57',
                      'n58',
                      'n59',
                      'n60',
                      'n61',
                      'n62',
                      'n63',
                      'n64',
                      'n65',
                      'n66',
                      'n67',
                      'n68',
                      'n69',
                      'n70',
                      'n71',
                      'n72',
                      'n73',
                      'n74',
                      'n75',
                      'n76',
                      'n77',
                      'n78',
                      'n79',
                      'n80',
                      'n81',
                      'n82',
                      'n83',
                      'n84',
                      'n85',
                      'n86',
                      'n87',
                      'n88',
                      'n89',
                      'n90',
                      'n91',
                      'n92',
                      'n93',
                      'n94',
                      'n95',
                      'n96',
                      'n97',
                      'n98',
                      'n99'],
            'prefix': 'p'},
  'expected': {'renames': [{'from': 'n00', 'to': 'pn00'},
                           {'from': 'n01', 'to': 'pn01'},
                           {'from': 'n02', 'to': 'pn02'},
                           {'from': 'n03', 'to': 'pn03'},
                           {'from': 'n04', 'to': 'pn04'},
                           {'from': 'n05', 'to': 'pn05'},
                           {'from': 'n06', 'to': 'pn06'},
                           {'from': 'n07', 'to': 'pn07'},
                           {'from': 'n08', 'to': 'pn08'},
                           {'from': 'n09', 'to': 'pn09'},
                           {'from': 'n10', 'to': 'pn10'},
                           {'from': 'n11', 'to': 'pn11'},
                           {'from': 'n12', 'to': 'pn12'},
                           {'from': 'n13', 'to': 'pn13'},
                           {'from': 'n14', 'to': 'pn14'},
                           {'from': 'n15', 'to': 'pn15'},
                           {'from': 'n16', 'to': 'pn16'},
                           {'from': 'n17', 'to': 'pn17'},
                           {'from': 'n18', 'to': 'pn18'},
                           {'from': 'n19', 'to': 'pn19'},
                           {'from': 'n20', 'to': 'pn20'},
                           {'from': 'n21', 'to': 'pn21'},
                           {'from': 'n22', 'to': 'pn22'},
                           {'from': 'n23', 'to': 'pn23'},
                           {'from': 'n24', 'to': 'pn24'},
                           {'from': 'n25', 'to': 'pn25'},
                           {'from': 'n26', 'to': 'pn26'},
                           {'from': 'n27', 'to': 'pn27'},
                           {'from': 'n28', 'to': 'pn28'},
                           {'from': 'n29', 'to': 'pn29'},
                           {'from': 'n30', 'to': 'pn30'},
                           {'from': 'n31', 'to': 'pn31'},
                           {'from': 'n32', 'to': 'pn32'},
                           {'from': 'n33', 'to': 'pn33'},
                           {'from': 'n34', 'to': 'pn34'},
                           {'from': 'n35', 'to': 'pn35'},
                           {'from': 'n36', 'to': 'pn36'},
                           {'from': 'n37', 'to': 'pn37'},
                           {'from': 'n38', 'to': 'pn38'},
                           {'from': 'n39', 'to': 'pn39'},
                           {'from': 'n40', 'to': 'pn40'},
                           {'from': 'n41', 'to': 'pn41'},
                           {'from': 'n42', 'to': 'pn42'},
                           {'from': 'n43', 'to': 'pn43'},
                           {'from': 'n44', 'to': 'pn44'},
                           {'from': 'n45', 'to': 'pn45'},
                           {'from': 'n46', 'to': 'pn46'},
                           {'from': 'n47', 'to': 'pn47'},
                           {'from': 'n48', 'to': 'pn48'},
                           {'from': 'n49', 'to': 'pn49'},
                           {'from': 'n50', 'to': 'pn50'},
                           {'from': 'n51', 'to': 'pn51'},
                           {'from': 'n52', 'to': 'pn52'},
                           {'from': 'n53', 'to': 'pn53'},
                           {'from': 'n54', 'to': 'pn54'},
                           {'from': 'n55', 'to': 'pn55'},
                           {'from': 'n56', 'to': 'pn56'},
                           {'from': 'n57', 'to': 'pn57'},
                           {'from': 'n58', 'to': 'pn58'},
                           {'from': 'n59', 'to': 'pn59'},
                           {'from': 'n60', 'to': 'pn60'},
                           {'from': 'n61', 'to': 'pn61'},
                           {'from': 'n62', 'to': 'pn62'},
                           {'from': 'n63', 'to': 'pn63'},
                           {'from': 'n64', 'to': 'pn64'},
                           {'from': 'n65', 'to': 'pn65'},
                           {'from': 'n66', 'to': 'pn66'},
                           {'from': 'n67', 'to': 'pn67'},
                           {'from': 'n68', 'to': 'pn68'},
                           {'from': 'n69', 'to': 'pn69'},
                           {'from': 'n70', 'to': 'pn70'},
                           {'from': 'n71', 'to': 'pn71'},
                           {'from': 'n72', 'to': 'pn72'},
                           {'from': 'n73', 'to': 'pn73'},
                           {'from': 'n74', 'to': 'pn74'},
                           {'from': 'n75', 'to': 'pn75'},
                           {'from': 'n76', 'to': 'pn76'},
                           {'from': 'n77', 'to': 'pn77'},
                           {'from': 'n78', 'to': 'pn78'},
                           {'from': 'n79', 'to': 'pn79'},
                           {'from': 'n80', 'to': 'pn80'},
                           {'from': 'n81', 'to': 'pn81'},
                           {'from': 'n82', 'to': 'pn82'},
                           {'from': 'n83', 'to': 'pn83'},
                           {'from': 'n84', 'to': 'pn84'},
                           {'from': 'n85', 'to': 'pn85'},
                           {'from': 'n86', 'to': 'pn86'},
                           {'from': 'n87', 'to': 'pn87'},
                           {'from': 'n88', 'to': 'pn88'},
                           {'from': 'n89', 'to': 'pn89'},
                           {'from': 'n90', 'to': 'pn90'},
                           {'from': 'n91', 'to': 'pn91'},
                           {'from': 'n92', 'to': 'pn92'},
                           {'from': 'n93', 'to': 'pn93'},
                           {'from': 'n94', 'to': 'pn94'},
                           {'from': 'n95', 'to': 'pn95'},
                           {'from': 'n96', 'to': 'pn96'},
                           {'from': 'n97', 'to': 'pn97'},
                           {'from': 'n98', 'to': 'pn98'},
                           {'from': 'n99', 'to': 'pn99'}]},
  'oracle': 'max-count'},
 {'id': 'max-names-prefix',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'names': ['éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'],
            'prefix': 'xxxxxxxxxxxxxxxxxxxx'},
  'expected': {'renames': [{'from': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                            'to': 'xxxxxxxxxxxxxxxxxxxxéééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'}]},
  'oracle': 'max-names-prefix'},
 {'id': 'identity',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'names': ['a', '.a', 'b'], 'prefix': ''},
  'expected': {'renames': [{'from': 'a', 'to': 'a'}, {'from': '.a', 'to': '.a'}, {'from': 'b', 'to': 'b'}]},
  'oracle': 'identity'},
 {'id': 'unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'names': ['a b', 'é'], 'prefix': '✓'},
  'expected': {'renames': [{'from': 'a b', 'to': '✓a b'}, {'from': 'é', 'to': '✓é'}]},
  'oracle': 'unicode'},
 {'id': 'collision',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a', 'pa'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a', 'a'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['n00',
                      'n01',
                      'n02',
                      'n03',
                      'n04',
                      'n05',
                      'n06',
                      'n07',
                      'n08',
                      'n09',
                      'n10',
                      'n11',
                      'n12',
                      'n13',
                      'n14',
                      'n15',
                      'n16',
                      'n17',
                      'n18',
                      'n19',
                      'n20',
                      'n21',
                      'n22',
                      'n23',
                      'n24',
                      'n25',
                      'n26',
                      'n27',
                      'n28',
                      'n29',
                      'n30',
                      'n31',
                      'n32',
                      'n33',
                      'n34',
                      'n35',
                      'n36',
                      'n37',
                      'n38',
                      'n39',
                      'n40',
                      'n41',
                      'n42',
                      'n43',
                      'n44',
                      'n45',
                      'n46',
                      'n47',
                      'n48',
                      'n49',
                      'n50',
                      'n51',
                      'n52',
                      'n53',
                      'n54',
                      'n55',
                      'n56',
                      'n57',
                      'n58',
                      'n59',
                      'n60',
                      'n61',
                      'n62',
                      'n63',
                      'n64',
                      'n65',
                      'n66',
                      'n67',
                      'n68',
                      'n69',
                      'n70',
                      'n71',
                      'n72',
                      'n73',
                      'n74',
                      'n75',
                      'n76',
                      'n77',
                      'n78',
                      'n79',
                      'n80',
                      'n81',
                      'n82',
                      'n83',
                      'n84',
                      'n85',
                      'n86',
                      'n87',
                      'n88',
                      'n89',
                      'n90',
                      'n91',
                      'n92',
                      'n93',
                      'n94',
                      'n95',
                      'n96',
                      'n97',
                      'n98',
                      'n99',
                      'extra'],
            'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'name-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': [''], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'name-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'],
            'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'prefix-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['x'], 'prefix': 'ppppppppppppppppppppp'},
  'oracle': 'sozlesme'},
 {'id': 'slash-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a/b'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'backslash-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a\\b'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'nul-name',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a\x00b'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'dot',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['.'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'dotdot',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['..'], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'slash-prefix',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a'], 'prefix': 'p/'},
  'oracle': 'sozlesme'},
 {'id': 'backslash-prefix',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a'], 'prefix': 'p\\'},
  'oracle': 'sozlesme'},
 {'id': 'nul-prefix',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a'], 'prefix': 'p\x00'},
  'oracle': 'sozlesme'},
 {'id': 'bad-name-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': [1], 'prefix': 'p'},
  'oracle': 'sozlesme'},
 {'id': 'bad-prefix-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['a'], 'prefix': 1},
  'oracle': 'sozlesme'},
 {'id': 'missing-names',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'prefix': 'new_'},
  'oracle': 'sozlesme'},
 {'id': 'missing-prefix',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['b.txt', 'a.txt']},
  'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'names': ['b.txt', 'a.txt'], 'prefix': 'new_', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
