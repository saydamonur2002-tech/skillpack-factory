"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'citation-dedupe'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Deduplicate records by exact first occurrence.'

GOVDE = ('# citation-dedupe 0.1.0\n'
 'SP03 atomic function. {"citations":[{"id":string,"title":string},...]} 0..100 entries id nonempty <=64, '
 'title nonempty <=256. Deduplicate exact id first occurrence; output {"citations":[same '
 'records],"duplicates":[string,...]} duplicates IDs in input encounter order.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['citations'],
 'additionalProperties': False,
 'properties': {'citations': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['id', 'title'],
                                        'additionalProperties': False,
                                        'properties': {'id': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 64},
                                                       'title': {'type': 'string',
                                                                 'minLength': 1,
                                                                 'maxLength': 256}}},
                              'minItems': 0,
                              'maxItems': 100,
                              'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['citations', 'duplicates'],
 'additionalProperties': False,
 'properties': {'citations': {'type': 'array',
                              'items': {'type': 'object',
                                        'required': ['id', 'title'],
                                        'additionalProperties': False,
                                        'properties': {'id': {'type': 'string',
                                                              'minLength': 1,
                                                              'maxLength': 64},
                                                       'title': {'type': 'string',
                                                                 'minLength': 1,
                                                                 'maxLength': 256}}},
                              'minItems': 0,
                              'maxItems': 100,
                              'uniqueItems': False},
                'duplicates': {'type': 'array',
                               'items': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                               'minItems': 0,
                               'maxItems': 100,
                               'uniqueItems': False}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'duplicate'

ORNEK_GECERSIZ = 'over-count'

OGRETI = 'İlk karşılaşılan ID korunur, tekrarlanan kayıt ID sırası korunur.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. İlk karşılaşılan ID korunur, tekrarlanan kayıt ID sırası '
 'korunur. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. İlk karşılaşılan ID korunur, tekrarlanan kayıt ID sırası '
 'korunur. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## duplicate\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"citations":[{"id":"x","title":"A"},{"id":"y","title":"B"}],"duplicates":["x"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"citations":[],"duplicates":[]}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"citations":[{"id":"0","title":"0"},{"id":"1","title":"1"},{"id":"2","title":"2"},{"id":"3","title":"3"},{"id":"4","title":"4"},{"id":"5","title":"5"},{"id":"6","title":"6"},{"id":"7","title":"7"},{"id":"8","title":"8"},{"id":"9","title":"9"},{"id":"10","title":"10"},{"id":"11","title":"11"},{"id":"12","title":"12"},{"id":"13","title":"13"},{"id":"14","title":"14"},{"id":"15","title":"15"},{"id":"16","title":"16"},{"id":"17","title":"17"},{"id":"18","title":"18"},{"id":"19","title":"19"},{"id":"20","title":"20"},{"id":"21","title":"21"},{"id":"22","title":"22"},{"id":"23","title":"23"},{"id":"24","title":"24"},{"id":"25","title":"25"},{"id":"26","title":"26"},{"id":"27","title":"27"},{"id":"28","title":"28"},{"id":"29","title":"29"},{"id":"30","title":"30"},{"id":"31","title":"31"},{"id":"32","title":"32"},{"id":"33","title":"33"},{"id":"34","title":"34"},{"id":"35","title":"35"},{"id":"36","title":"36"},{"id":"37","title":"37"},{"id":"38","title":"38"},{"id":"39","title":"39"},{"id":"40","title":"40"},{"id":"41","title":"41"},{"id":"42","title":"42"},{"id":"43","title":"43"},{"id":"44","title":"44"},{"id":"45","title":"45"},{"id":"46","title":"46"},{"id":"47","title":"47"},{"id":"48","title":"48"},{"id":"49","title":"49"},{"id":"50","title":"50"},{"id":"51","title":"51"},{"id":"52","title":"52"},{"id":"53","title":"53"},{"id":"54","title":"54"},{"id":"55","title":"55"},{"id":"56","title":"56"},{"id":"57","title":"57"},{"id":"58","title":"58"},{"id":"59","title":"59"},{"id":"60","title":"60"},{"id":"61","title":"61"},{"id":"62","title":"62"},{"id":"63","title":"63"},{"id":"64","title":"64"},{"id":"65","title":"65"},{"id":"66","title":"66"},{"id":"67","title":"67"},{"id":"68","title":"68"},{"id":"69","title":"69"},{"id":"70","title":"70"},{"id":"71","title":"71"},{"id":"72","title":"72"},{"id":"73","title":"73"},{"id":"74","title":"74"},{"id":"75","title":"75"},{"id":"76","title":"76"},{"id":"77","title":"77"},{"id":"78","title":"78"},{"id":"79","title":"79"},{"id":"80","title":"80"},{"id":"81","title":"81"},{"id":"82","title":"82"},{"id":"83","title":"83"},{"id":"84","title":"84"},{"id":"85","title":"85"},{"id":"86","title":"86"},{"id":"87","title":"87"},{"id":"88","title":"88"},{"id":"89","title":"89"},{"id":"90","title":"90"},{"id":"91","title":"91"},{"id":"92","title":"92"},{"id":"93","title":"93"},{"id":"94","title":"94"},{"id":"95","title":"95"},{"id":"96","title":"96"},{"id":"97","title":"97"},{"id":"98","title":"98"},{"id":"99","title":"99"}],"duplicates":[]}\n'
 '\n'
 '## max-text\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"citations":[{"id":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé","title":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}],"duplicates":[]}\n'
 '\n'
 '## case-unicode\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"citations":[{"id":"a","title":"é"},{"id":"A","title":"é"}],"duplicates":[]}\n'
 '\n'
 '## over-count\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-id\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-id\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## long-content\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## wrong-id-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## wrong-content-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-missing\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-extra\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## record-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## list-type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## repeat-id\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"citations":[{"id":"z","title":"one"}],"duplicates":["z","z"]}\n'
 '\n'
 '## empty-title\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-citations\n'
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

VEKTORLER = [{'id': 'duplicate',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'citations': [{'id': 'x', 'title': 'A'}, {'id': 'y', 'title': 'B'}, {'id': 'x', 'title': 'C'}]},
  'expected': {'citations': [{'id': 'x', 'title': 'A'}, {'id': 'y', 'title': 'B'}], 'duplicates': ['x']},
  'oracle': 'duplicate'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'citations': []},
  'expected': {'citations': [], 'duplicates': []},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'citations': [{'id': '0', 'title': '0'},
                          {'id': '1', 'title': '1'},
                          {'id': '2', 'title': '2'},
                          {'id': '3', 'title': '3'},
                          {'id': '4', 'title': '4'},
                          {'id': '5', 'title': '5'},
                          {'id': '6', 'title': '6'},
                          {'id': '7', 'title': '7'},
                          {'id': '8', 'title': '8'},
                          {'id': '9', 'title': '9'},
                          {'id': '10', 'title': '10'},
                          {'id': '11', 'title': '11'},
                          {'id': '12', 'title': '12'},
                          {'id': '13', 'title': '13'},
                          {'id': '14', 'title': '14'},
                          {'id': '15', 'title': '15'},
                          {'id': '16', 'title': '16'},
                          {'id': '17', 'title': '17'},
                          {'id': '18', 'title': '18'},
                          {'id': '19', 'title': '19'},
                          {'id': '20', 'title': '20'},
                          {'id': '21', 'title': '21'},
                          {'id': '22', 'title': '22'},
                          {'id': '23', 'title': '23'},
                          {'id': '24', 'title': '24'},
                          {'id': '25', 'title': '25'},
                          {'id': '26', 'title': '26'},
                          {'id': '27', 'title': '27'},
                          {'id': '28', 'title': '28'},
                          {'id': '29', 'title': '29'},
                          {'id': '30', 'title': '30'},
                          {'id': '31', 'title': '31'},
                          {'id': '32', 'title': '32'},
                          {'id': '33', 'title': '33'},
                          {'id': '34', 'title': '34'},
                          {'id': '35', 'title': '35'},
                          {'id': '36', 'title': '36'},
                          {'id': '37', 'title': '37'},
                          {'id': '38', 'title': '38'},
                          {'id': '39', 'title': '39'},
                          {'id': '40', 'title': '40'},
                          {'id': '41', 'title': '41'},
                          {'id': '42', 'title': '42'},
                          {'id': '43', 'title': '43'},
                          {'id': '44', 'title': '44'},
                          {'id': '45', 'title': '45'},
                          {'id': '46', 'title': '46'},
                          {'id': '47', 'title': '47'},
                          {'id': '48', 'title': '48'},
                          {'id': '49', 'title': '49'},
                          {'id': '50', 'title': '50'},
                          {'id': '51', 'title': '51'},
                          {'id': '52', 'title': '52'},
                          {'id': '53', 'title': '53'},
                          {'id': '54', 'title': '54'},
                          {'id': '55', 'title': '55'},
                          {'id': '56', 'title': '56'},
                          {'id': '57', 'title': '57'},
                          {'id': '58', 'title': '58'},
                          {'id': '59', 'title': '59'},
                          {'id': '60', 'title': '60'},
                          {'id': '61', 'title': '61'},
                          {'id': '62', 'title': '62'},
                          {'id': '63', 'title': '63'},
                          {'id': '64', 'title': '64'},
                          {'id': '65', 'title': '65'},
                          {'id': '66', 'title': '66'},
                          {'id': '67', 'title': '67'},
                          {'id': '68', 'title': '68'},
                          {'id': '69', 'title': '69'},
                          {'id': '70', 'title': '70'},
                          {'id': '71', 'title': '71'},
                          {'id': '72', 'title': '72'},
                          {'id': '73', 'title': '73'},
                          {'id': '74', 'title': '74'},
                          {'id': '75', 'title': '75'},
                          {'id': '76', 'title': '76'},
                          {'id': '77', 'title': '77'},
                          {'id': '78', 'title': '78'},
                          {'id': '79', 'title': '79'},
                          {'id': '80', 'title': '80'},
                          {'id': '81', 'title': '81'},
                          {'id': '82', 'title': '82'},
                          {'id': '83', 'title': '83'},
                          {'id': '84', 'title': '84'},
                          {'id': '85', 'title': '85'},
                          {'id': '86', 'title': '86'},
                          {'id': '87', 'title': '87'},
                          {'id': '88', 'title': '88'},
                          {'id': '89', 'title': '89'},
                          {'id': '90', 'title': '90'},
                          {'id': '91', 'title': '91'},
                          {'id': '92', 'title': '92'},
                          {'id': '93', 'title': '93'},
                          {'id': '94', 'title': '94'},
                          {'id': '95', 'title': '95'},
                          {'id': '96', 'title': '96'},
                          {'id': '97', 'title': '97'},
                          {'id': '98', 'title': '98'},
                          {'id': '99', 'title': '99'}]},
  'expected': {'citations': [{'id': '0', 'title': '0'},
                             {'id': '1', 'title': '1'},
                             {'id': '2', 'title': '2'},
                             {'id': '3', 'title': '3'},
                             {'id': '4', 'title': '4'},
                             {'id': '5', 'title': '5'},
                             {'id': '6', 'title': '6'},
                             {'id': '7', 'title': '7'},
                             {'id': '8', 'title': '8'},
                             {'id': '9', 'title': '9'},
                             {'id': '10', 'title': '10'},
                             {'id': '11', 'title': '11'},
                             {'id': '12', 'title': '12'},
                             {'id': '13', 'title': '13'},
                             {'id': '14', 'title': '14'},
                             {'id': '15', 'title': '15'},
                             {'id': '16', 'title': '16'},
                             {'id': '17', 'title': '17'},
                             {'id': '18', 'title': '18'},
                             {'id': '19', 'title': '19'},
                             {'id': '20', 'title': '20'},
                             {'id': '21', 'title': '21'},
                             {'id': '22', 'title': '22'},
                             {'id': '23', 'title': '23'},
                             {'id': '24', 'title': '24'},
                             {'id': '25', 'title': '25'},
                             {'id': '26', 'title': '26'},
                             {'id': '27', 'title': '27'},
                             {'id': '28', 'title': '28'},
                             {'id': '29', 'title': '29'},
                             {'id': '30', 'title': '30'},
                             {'id': '31', 'title': '31'},
                             {'id': '32', 'title': '32'},
                             {'id': '33', 'title': '33'},
                             {'id': '34', 'title': '34'},
                             {'id': '35', 'title': '35'},
                             {'id': '36', 'title': '36'},
                             {'id': '37', 'title': '37'},
                             {'id': '38', 'title': '38'},
                             {'id': '39', 'title': '39'},
                             {'id': '40', 'title': '40'},
                             {'id': '41', 'title': '41'},
                             {'id': '42', 'title': '42'},
                             {'id': '43', 'title': '43'},
                             {'id': '44', 'title': '44'},
                             {'id': '45', 'title': '45'},
                             {'id': '46', 'title': '46'},
                             {'id': '47', 'title': '47'},
                             {'id': '48', 'title': '48'},
                             {'id': '49', 'title': '49'},
                             {'id': '50', 'title': '50'},
                             {'id': '51', 'title': '51'},
                             {'id': '52', 'title': '52'},
                             {'id': '53', 'title': '53'},
                             {'id': '54', 'title': '54'},
                             {'id': '55', 'title': '55'},
                             {'id': '56', 'title': '56'},
                             {'id': '57', 'title': '57'},
                             {'id': '58', 'title': '58'},
                             {'id': '59', 'title': '59'},
                             {'id': '60', 'title': '60'},
                             {'id': '61', 'title': '61'},
                             {'id': '62', 'title': '62'},
                             {'id': '63', 'title': '63'},
                             {'id': '64', 'title': '64'},
                             {'id': '65', 'title': '65'},
                             {'id': '66', 'title': '66'},
                             {'id': '67', 'title': '67'},
                             {'id': '68', 'title': '68'},
                             {'id': '69', 'title': '69'},
                             {'id': '70', 'title': '70'},
                             {'id': '71', 'title': '71'},
                             {'id': '72', 'title': '72'},
                             {'id': '73', 'title': '73'},
                             {'id': '74', 'title': '74'},
                             {'id': '75', 'title': '75'},
                             {'id': '76', 'title': '76'},
                             {'id': '77', 'title': '77'},
                             {'id': '78', 'title': '78'},
                             {'id': '79', 'title': '79'},
                             {'id': '80', 'title': '80'},
                             {'id': '81', 'title': '81'},
                             {'id': '82', 'title': '82'},
                             {'id': '83', 'title': '83'},
                             {'id': '84', 'title': '84'},
                             {'id': '85', 'title': '85'},
                             {'id': '86', 'title': '86'},
                             {'id': '87', 'title': '87'},
                             {'id': '88', 'title': '88'},
                             {'id': '89', 'title': '89'},
                             {'id': '90', 'title': '90'},
                             {'id': '91', 'title': '91'},
                             {'id': '92', 'title': '92'},
                             {'id': '93', 'title': '93'},
                             {'id': '94', 'title': '94'},
                             {'id': '95', 'title': '95'},
                             {'id': '96', 'title': '96'},
                             {'id': '97', 'title': '97'},
                             {'id': '98', 'title': '98'},
                             {'id': '99', 'title': '99'}],
               'duplicates': []},
  'oracle': 'max-count'},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                           'title': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}]},
  'expected': {'citations': [{'id': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                              'title': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}],
               'duplicates': []},
  'oracle': 'max-text'},
 {'id': 'case-unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'citations': [{'id': 'a', 'title': 'é'}, {'id': 'A', 'title': 'é'}]},
  'expected': {'citations': [{'id': 'a', 'title': 'é'}, {'id': 'A', 'title': 'é'}], 'duplicates': []},
  'oracle': 'case-unicode'},
 {'id': 'over-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': '0', 'title': '0'},
                          {'id': '1', 'title': '1'},
                          {'id': '2', 'title': '2'},
                          {'id': '3', 'title': '3'},
                          {'id': '4', 'title': '4'},
                          {'id': '5', 'title': '5'},
                          {'id': '6', 'title': '6'},
                          {'id': '7', 'title': '7'},
                          {'id': '8', 'title': '8'},
                          {'id': '9', 'title': '9'},
                          {'id': '10', 'title': '10'},
                          {'id': '11', 'title': '11'},
                          {'id': '12', 'title': '12'},
                          {'id': '13', 'title': '13'},
                          {'id': '14', 'title': '14'},
                          {'id': '15', 'title': '15'},
                          {'id': '16', 'title': '16'},
                          {'id': '17', 'title': '17'},
                          {'id': '18', 'title': '18'},
                          {'id': '19', 'title': '19'},
                          {'id': '20', 'title': '20'},
                          {'id': '21', 'title': '21'},
                          {'id': '22', 'title': '22'},
                          {'id': '23', 'title': '23'},
                          {'id': '24', 'title': '24'},
                          {'id': '25', 'title': '25'},
                          {'id': '26', 'title': '26'},
                          {'id': '27', 'title': '27'},
                          {'id': '28', 'title': '28'},
                          {'id': '29', 'title': '29'},
                          {'id': '30', 'title': '30'},
                          {'id': '31', 'title': '31'},
                          {'id': '32', 'title': '32'},
                          {'id': '33', 'title': '33'},
                          {'id': '34', 'title': '34'},
                          {'id': '35', 'title': '35'},
                          {'id': '36', 'title': '36'},
                          {'id': '37', 'title': '37'},
                          {'id': '38', 'title': '38'},
                          {'id': '39', 'title': '39'},
                          {'id': '40', 'title': '40'},
                          {'id': '41', 'title': '41'},
                          {'id': '42', 'title': '42'},
                          {'id': '43', 'title': '43'},
                          {'id': '44', 'title': '44'},
                          {'id': '45', 'title': '45'},
                          {'id': '46', 'title': '46'},
                          {'id': '47', 'title': '47'},
                          {'id': '48', 'title': '48'},
                          {'id': '49', 'title': '49'},
                          {'id': '50', 'title': '50'},
                          {'id': '51', 'title': '51'},
                          {'id': '52', 'title': '52'},
                          {'id': '53', 'title': '53'},
                          {'id': '54', 'title': '54'},
                          {'id': '55', 'title': '55'},
                          {'id': '56', 'title': '56'},
                          {'id': '57', 'title': '57'},
                          {'id': '58', 'title': '58'},
                          {'id': '59', 'title': '59'},
                          {'id': '60', 'title': '60'},
                          {'id': '61', 'title': '61'},
                          {'id': '62', 'title': '62'},
                          {'id': '63', 'title': '63'},
                          {'id': '64', 'title': '64'},
                          {'id': '65', 'title': '65'},
                          {'id': '66', 'title': '66'},
                          {'id': '67', 'title': '67'},
                          {'id': '68', 'title': '68'},
                          {'id': '69', 'title': '69'},
                          {'id': '70', 'title': '70'},
                          {'id': '71', 'title': '71'},
                          {'id': '72', 'title': '72'},
                          {'id': '73', 'title': '73'},
                          {'id': '74', 'title': '74'},
                          {'id': '75', 'title': '75'},
                          {'id': '76', 'title': '76'},
                          {'id': '77', 'title': '77'},
                          {'id': '78', 'title': '78'},
                          {'id': '79', 'title': '79'},
                          {'id': '80', 'title': '80'},
                          {'id': '81', 'title': '81'},
                          {'id': '82', 'title': '82'},
                          {'id': '83', 'title': '83'},
                          {'id': '84', 'title': '84'},
                          {'id': '85', 'title': '85'},
                          {'id': '86', 'title': '86'},
                          {'id': '87', 'title': '87'},
                          {'id': '88', 'title': '88'},
                          {'id': '89', 'title': '89'},
                          {'id': '90', 'title': '90'},
                          {'id': '91', 'title': '91'},
                          {'id': '92', 'title': '92'},
                          {'id': '93', 'title': '93'},
                          {'id': '94', 'title': '94'},
                          {'id': '95', 'title': '95'},
                          {'id': '96', 'title': '96'},
                          {'id': '97', 'title': '97'},
                          {'id': '98', 'title': '98'},
                          {'id': '99', 'title': '99'},
                          {'id': 'extra', 'title': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': '', 'title': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'long-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                           'title': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'long-content',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'x',
                           'title': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}]},
  'oracle': 'sozlesme'},
 {'id': 'wrong-id-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 1, 'title': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'wrong-content-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'x', 'title': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-missing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'record-extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'x', 'title': 'a', 'extra': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [None]},
  'oracle': 'sozlesme'},
 {'id': 'list-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'repeat-id',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'citations': [{'id': 'z', 'title': 'one'},
                          {'id': 'z', 'title': 'two'},
                          {'id': 'z', 'title': 'three'}]},
  'expected': {'citations': [{'id': 'z', 'title': 'one'}], 'duplicates': ['z', 'z']},
  'oracle': 'repeat-id'},
 {'id': 'empty-title',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'a', 'title': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-citations', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'citations': [{'id': 'x', 'title': 'A'}, {'id': 'y', 'title': 'B'}, {'id': 'x', 'title': 'C'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
