"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'article-dedupe'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Deduplicate records by exact first occurrence.'

GOVDE = ('# article-dedupe 0.1.0\n'
 'SP03 atomic function. {"articles":[{"id":string,"text":string},...]} 0..100 unique nonempty id <=64, text '
 '<=2048. Return {"articles":[same records,...],"removed_ids":[string,...]} deduplicate exact text using '
 'first occurrence, maintain order. Empty text valid.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['articles'],
 'additionalProperties': False,
 'properties': {'articles': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['id', 'text'],
                                       'additionalProperties': False,
                                       'properties': {'id': {'type': 'string',
                                                             'minLength': 1,
                                                             'maxLength': 64},
                                                      'text': {'type': 'string',
                                                               'minLength': 0,
                                                               'maxLength': 2048}}},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['articles', 'removed_ids'],
 'additionalProperties': False,
 'properties': {'articles': {'type': 'array',
                             'items': {'type': 'object',
                                       'required': ['id', 'text'],
                                       'additionalProperties': False,
                                       'properties': {'id': {'type': 'string',
                                                             'minLength': 1,
                                                             'maxLength': 64},
                                                      'text': {'type': 'string',
                                                               'minLength': 0,
                                                               'maxLength': 2048}}},
                             'minItems': 0,
                             'maxItems': 100,
                             'uniqueItems': False},
                'removed_ids': {'type': 'array',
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

OGRETI = 'İlk karşılaşılan metin korunur, tekrarlanan kayıt ID sırası korunur.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. İlk karşılaşılan metin korunur, tekrarlanan kayıt ID '
 'sırası korunur. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. İlk karşılaşılan metin korunur, tekrarlanan kayıt ID '
 'sırası korunur. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## duplicate\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"articles":[{"id":"x","text":"A"},{"id":"y","text":"B"}],"removed_ids":["z"]}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"articles":[],"removed_ids":[]}\n'
 '\n'
 '## max-count\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"articles":[{"id":"0","text":"0"},{"id":"1","text":"1"},{"id":"2","text":"2"},{"id":"3","text":"3"},{"id":"4","text":"4"},{"id":"5","text":"5"},{"id":"6","text":"6"},{"id":"7","text":"7"},{"id":"8","text":"8"},{"id":"9","text":"9"},{"id":"10","text":"10"},{"id":"11","text":"11"},{"id":"12","text":"12"},{"id":"13","text":"13"},{"id":"14","text":"14"},{"id":"15","text":"15"},{"id":"16","text":"16"},{"id":"17","text":"17"},{"id":"18","text":"18"},{"id":"19","text":"19"},{"id":"20","text":"20"},{"id":"21","text":"21"},{"id":"22","text":"22"},{"id":"23","text":"23"},{"id":"24","text":"24"},{"id":"25","text":"25"},{"id":"26","text":"26"},{"id":"27","text":"27"},{"id":"28","text":"28"},{"id":"29","text":"29"},{"id":"30","text":"30"},{"id":"31","text":"31"},{"id":"32","text":"32"},{"id":"33","text":"33"},{"id":"34","text":"34"},{"id":"35","text":"35"},{"id":"36","text":"36"},{"id":"37","text":"37"},{"id":"38","text":"38"},{"id":"39","text":"39"},{"id":"40","text":"40"},{"id":"41","text":"41"},{"id":"42","text":"42"},{"id":"43","text":"43"},{"id":"44","text":"44"},{"id":"45","text":"45"},{"id":"46","text":"46"},{"id":"47","text":"47"},{"id":"48","text":"48"},{"id":"49","text":"49"},{"id":"50","text":"50"},{"id":"51","text":"51"},{"id":"52","text":"52"},{"id":"53","text":"53"},{"id":"54","text":"54"},{"id":"55","text":"55"},{"id":"56","text":"56"},{"id":"57","text":"57"},{"id":"58","text":"58"},{"id":"59","text":"59"},{"id":"60","text":"60"},{"id":"61","text":"61"},{"id":"62","text":"62"},{"id":"63","text":"63"},{"id":"64","text":"64"},{"id":"65","text":"65"},{"id":"66","text":"66"},{"id":"67","text":"67"},{"id":"68","text":"68"},{"id":"69","text":"69"},{"id":"70","text":"70"},{"id":"71","text":"71"},{"id":"72","text":"72"},{"id":"73","text":"73"},{"id":"74","text":"74"},{"id":"75","text":"75"},{"id":"76","text":"76"},{"id":"77","text":"77"},{"id":"78","text":"78"},{"id":"79","text":"79"},{"id":"80","text":"80"},{"id":"81","text":"81"},{"id":"82","text":"82"},{"id":"83","text":"83"},{"id":"84","text":"84"},{"id":"85","text":"85"},{"id":"86","text":"86"},{"id":"87","text":"87"},{"id":"88","text":"88"},{"id":"89","text":"89"},{"id":"90","text":"90"},{"id":"91","text":"91"},{"id":"92","text":"92"},{"id":"93","text":"93"},{"id":"94","text":"94"},{"id":"95","text":"95"},{"id":"96","text":"96"},{"id":"97","text":"97"},{"id":"98","text":"98"},{"id":"99","text":"99"}],"removed_ids":[]}\n'
 '\n'
 '## max-text\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"articles":[{"id":"éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé","text":"xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}],"removed_ids":[]}\n'
 '\n'
 '## case-unicode\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"articles":[{"id":"a","text":"é"},{"id":"A","text":"é"}],"removed_ids":[]}\n'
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
 '## empty-text\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"articles":[{"id":"a","text":""}],"removed_ids":["b"]}\n'
 '\n'
 '## duplicate-id\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-articles\n'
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
  'input': {'articles': [{'id': 'x', 'text': 'A'}, {'id': 'y', 'text': 'B'}, {'id': 'z', 'text': 'A'}]},
  'expected': {'articles': [{'id': 'x', 'text': 'A'}, {'id': 'y', 'text': 'B'}], 'removed_ids': ['z']},
  'oracle': 'duplicate'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'articles': []},
  'expected': {'articles': [], 'removed_ids': []},
  'oracle': 'empty'},
 {'id': 'max-count',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'articles': [{'id': '0', 'text': '0'},
                         {'id': '1', 'text': '1'},
                         {'id': '2', 'text': '2'},
                         {'id': '3', 'text': '3'},
                         {'id': '4', 'text': '4'},
                         {'id': '5', 'text': '5'},
                         {'id': '6', 'text': '6'},
                         {'id': '7', 'text': '7'},
                         {'id': '8', 'text': '8'},
                         {'id': '9', 'text': '9'},
                         {'id': '10', 'text': '10'},
                         {'id': '11', 'text': '11'},
                         {'id': '12', 'text': '12'},
                         {'id': '13', 'text': '13'},
                         {'id': '14', 'text': '14'},
                         {'id': '15', 'text': '15'},
                         {'id': '16', 'text': '16'},
                         {'id': '17', 'text': '17'},
                         {'id': '18', 'text': '18'},
                         {'id': '19', 'text': '19'},
                         {'id': '20', 'text': '20'},
                         {'id': '21', 'text': '21'},
                         {'id': '22', 'text': '22'},
                         {'id': '23', 'text': '23'},
                         {'id': '24', 'text': '24'},
                         {'id': '25', 'text': '25'},
                         {'id': '26', 'text': '26'},
                         {'id': '27', 'text': '27'},
                         {'id': '28', 'text': '28'},
                         {'id': '29', 'text': '29'},
                         {'id': '30', 'text': '30'},
                         {'id': '31', 'text': '31'},
                         {'id': '32', 'text': '32'},
                         {'id': '33', 'text': '33'},
                         {'id': '34', 'text': '34'},
                         {'id': '35', 'text': '35'},
                         {'id': '36', 'text': '36'},
                         {'id': '37', 'text': '37'},
                         {'id': '38', 'text': '38'},
                         {'id': '39', 'text': '39'},
                         {'id': '40', 'text': '40'},
                         {'id': '41', 'text': '41'},
                         {'id': '42', 'text': '42'},
                         {'id': '43', 'text': '43'},
                         {'id': '44', 'text': '44'},
                         {'id': '45', 'text': '45'},
                         {'id': '46', 'text': '46'},
                         {'id': '47', 'text': '47'},
                         {'id': '48', 'text': '48'},
                         {'id': '49', 'text': '49'},
                         {'id': '50', 'text': '50'},
                         {'id': '51', 'text': '51'},
                         {'id': '52', 'text': '52'},
                         {'id': '53', 'text': '53'},
                         {'id': '54', 'text': '54'},
                         {'id': '55', 'text': '55'},
                         {'id': '56', 'text': '56'},
                         {'id': '57', 'text': '57'},
                         {'id': '58', 'text': '58'},
                         {'id': '59', 'text': '59'},
                         {'id': '60', 'text': '60'},
                         {'id': '61', 'text': '61'},
                         {'id': '62', 'text': '62'},
                         {'id': '63', 'text': '63'},
                         {'id': '64', 'text': '64'},
                         {'id': '65', 'text': '65'},
                         {'id': '66', 'text': '66'},
                         {'id': '67', 'text': '67'},
                         {'id': '68', 'text': '68'},
                         {'id': '69', 'text': '69'},
                         {'id': '70', 'text': '70'},
                         {'id': '71', 'text': '71'},
                         {'id': '72', 'text': '72'},
                         {'id': '73', 'text': '73'},
                         {'id': '74', 'text': '74'},
                         {'id': '75', 'text': '75'},
                         {'id': '76', 'text': '76'},
                         {'id': '77', 'text': '77'},
                         {'id': '78', 'text': '78'},
                         {'id': '79', 'text': '79'},
                         {'id': '80', 'text': '80'},
                         {'id': '81', 'text': '81'},
                         {'id': '82', 'text': '82'},
                         {'id': '83', 'text': '83'},
                         {'id': '84', 'text': '84'},
                         {'id': '85', 'text': '85'},
                         {'id': '86', 'text': '86'},
                         {'id': '87', 'text': '87'},
                         {'id': '88', 'text': '88'},
                         {'id': '89', 'text': '89'},
                         {'id': '90', 'text': '90'},
                         {'id': '91', 'text': '91'},
                         {'id': '92', 'text': '92'},
                         {'id': '93', 'text': '93'},
                         {'id': '94', 'text': '94'},
                         {'id': '95', 'text': '95'},
                         {'id': '96', 'text': '96'},
                         {'id': '97', 'text': '97'},
                         {'id': '98', 'text': '98'},
                         {'id': '99', 'text': '99'}]},
  'expected': {'articles': [{'id': '0', 'text': '0'},
                            {'id': '1', 'text': '1'},
                            {'id': '2', 'text': '2'},
                            {'id': '3', 'text': '3'},
                            {'id': '4', 'text': '4'},
                            {'id': '5', 'text': '5'},
                            {'id': '6', 'text': '6'},
                            {'id': '7', 'text': '7'},
                            {'id': '8', 'text': '8'},
                            {'id': '9', 'text': '9'},
                            {'id': '10', 'text': '10'},
                            {'id': '11', 'text': '11'},
                            {'id': '12', 'text': '12'},
                            {'id': '13', 'text': '13'},
                            {'id': '14', 'text': '14'},
                            {'id': '15', 'text': '15'},
                            {'id': '16', 'text': '16'},
                            {'id': '17', 'text': '17'},
                            {'id': '18', 'text': '18'},
                            {'id': '19', 'text': '19'},
                            {'id': '20', 'text': '20'},
                            {'id': '21', 'text': '21'},
                            {'id': '22', 'text': '22'},
                            {'id': '23', 'text': '23'},
                            {'id': '24', 'text': '24'},
                            {'id': '25', 'text': '25'},
                            {'id': '26', 'text': '26'},
                            {'id': '27', 'text': '27'},
                            {'id': '28', 'text': '28'},
                            {'id': '29', 'text': '29'},
                            {'id': '30', 'text': '30'},
                            {'id': '31', 'text': '31'},
                            {'id': '32', 'text': '32'},
                            {'id': '33', 'text': '33'},
                            {'id': '34', 'text': '34'},
                            {'id': '35', 'text': '35'},
                            {'id': '36', 'text': '36'},
                            {'id': '37', 'text': '37'},
                            {'id': '38', 'text': '38'},
                            {'id': '39', 'text': '39'},
                            {'id': '40', 'text': '40'},
                            {'id': '41', 'text': '41'},
                            {'id': '42', 'text': '42'},
                            {'id': '43', 'text': '43'},
                            {'id': '44', 'text': '44'},
                            {'id': '45', 'text': '45'},
                            {'id': '46', 'text': '46'},
                            {'id': '47', 'text': '47'},
                            {'id': '48', 'text': '48'},
                            {'id': '49', 'text': '49'},
                            {'id': '50', 'text': '50'},
                            {'id': '51', 'text': '51'},
                            {'id': '52', 'text': '52'},
                            {'id': '53', 'text': '53'},
                            {'id': '54', 'text': '54'},
                            {'id': '55', 'text': '55'},
                            {'id': '56', 'text': '56'},
                            {'id': '57', 'text': '57'},
                            {'id': '58', 'text': '58'},
                            {'id': '59', 'text': '59'},
                            {'id': '60', 'text': '60'},
                            {'id': '61', 'text': '61'},
                            {'id': '62', 'text': '62'},
                            {'id': '63', 'text': '63'},
                            {'id': '64', 'text': '64'},
                            {'id': '65', 'text': '65'},
                            {'id': '66', 'text': '66'},
                            {'id': '67', 'text': '67'},
                            {'id': '68', 'text': '68'},
                            {'id': '69', 'text': '69'},
                            {'id': '70', 'text': '70'},
                            {'id': '71', 'text': '71'},
                            {'id': '72', 'text': '72'},
                            {'id': '73', 'text': '73'},
                            {'id': '74', 'text': '74'},
                            {'id': '75', 'text': '75'},
                            {'id': '76', 'text': '76'},
                            {'id': '77', 'text': '77'},
                            {'id': '78', 'text': '78'},
                            {'id': '79', 'text': '79'},
                            {'id': '80', 'text': '80'},
                            {'id': '81', 'text': '81'},
                            {'id': '82', 'text': '82'},
                            {'id': '83', 'text': '83'},
                            {'id': '84', 'text': '84'},
                            {'id': '85', 'text': '85'},
                            {'id': '86', 'text': '86'},
                            {'id': '87', 'text': '87'},
                            {'id': '88', 'text': '88'},
                            {'id': '89', 'text': '89'},
                            {'id': '90', 'text': '90'},
                            {'id': '91', 'text': '91'},
                            {'id': '92', 'text': '92'},
                            {'id': '93', 'text': '93'},
                            {'id': '94', 'text': '94'},
                            {'id': '95', 'text': '95'},
                            {'id': '96', 'text': '96'},
                            {'id': '97', 'text': '97'},
                            {'id': '98', 'text': '98'},
                            {'id': '99', 'text': '99'}],
               'removed_ids': []},
  'oracle': 'max-count'},
 {'id': 'max-text',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                          'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}]},
  'expected': {'articles': [{'id': 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé',
                             'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'}],
               'removed_ids': []},
  'oracle': 'max-text'},
 {'id': 'case-unicode',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'articles': [{'id': 'a', 'text': 'é'}, {'id': 'A', 'text': 'é'}]},
  'expected': {'articles': [{'id': 'a', 'text': 'é'}, {'id': 'A', 'text': 'é'}], 'removed_ids': []},
  'oracle': 'case-unicode'},
 {'id': 'over-count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': '0', 'text': '0'},
                         {'id': '1', 'text': '1'},
                         {'id': '2', 'text': '2'},
                         {'id': '3', 'text': '3'},
                         {'id': '4', 'text': '4'},
                         {'id': '5', 'text': '5'},
                         {'id': '6', 'text': '6'},
                         {'id': '7', 'text': '7'},
                         {'id': '8', 'text': '8'},
                         {'id': '9', 'text': '9'},
                         {'id': '10', 'text': '10'},
                         {'id': '11', 'text': '11'},
                         {'id': '12', 'text': '12'},
                         {'id': '13', 'text': '13'},
                         {'id': '14', 'text': '14'},
                         {'id': '15', 'text': '15'},
                         {'id': '16', 'text': '16'},
                         {'id': '17', 'text': '17'},
                         {'id': '18', 'text': '18'},
                         {'id': '19', 'text': '19'},
                         {'id': '20', 'text': '20'},
                         {'id': '21', 'text': '21'},
                         {'id': '22', 'text': '22'},
                         {'id': '23', 'text': '23'},
                         {'id': '24', 'text': '24'},
                         {'id': '25', 'text': '25'},
                         {'id': '26', 'text': '26'},
                         {'id': '27', 'text': '27'},
                         {'id': '28', 'text': '28'},
                         {'id': '29', 'text': '29'},
                         {'id': '30', 'text': '30'},
                         {'id': '31', 'text': '31'},
                         {'id': '32', 'text': '32'},
                         {'id': '33', 'text': '33'},
                         {'id': '34', 'text': '34'},
                         {'id': '35', 'text': '35'},
                         {'id': '36', 'text': '36'},
                         {'id': '37', 'text': '37'},
                         {'id': '38', 'text': '38'},
                         {'id': '39', 'text': '39'},
                         {'id': '40', 'text': '40'},
                         {'id': '41', 'text': '41'},
                         {'id': '42', 'text': '42'},
                         {'id': '43', 'text': '43'},
                         {'id': '44', 'text': '44'},
                         {'id': '45', 'text': '45'},
                         {'id': '46', 'text': '46'},
                         {'id': '47', 'text': '47'},
                         {'id': '48', 'text': '48'},
                         {'id': '49', 'text': '49'},
                         {'id': '50', 'text': '50'},
                         {'id': '51', 'text': '51'},
                         {'id': '52', 'text': '52'},
                         {'id': '53', 'text': '53'},
                         {'id': '54', 'text': '54'},
                         {'id': '55', 'text': '55'},
                         {'id': '56', 'text': '56'},
                         {'id': '57', 'text': '57'},
                         {'id': '58', 'text': '58'},
                         {'id': '59', 'text': '59'},
                         {'id': '60', 'text': '60'},
                         {'id': '61', 'text': '61'},
                         {'id': '62', 'text': '62'},
                         {'id': '63', 'text': '63'},
                         {'id': '64', 'text': '64'},
                         {'id': '65', 'text': '65'},
                         {'id': '66', 'text': '66'},
                         {'id': '67', 'text': '67'},
                         {'id': '68', 'text': '68'},
                         {'id': '69', 'text': '69'},
                         {'id': '70', 'text': '70'},
                         {'id': '71', 'text': '71'},
                         {'id': '72', 'text': '72'},
                         {'id': '73', 'text': '73'},
                         {'id': '74', 'text': '74'},
                         {'id': '75', 'text': '75'},
                         {'id': '76', 'text': '76'},
                         {'id': '77', 'text': '77'},
                         {'id': '78', 'text': '78'},
                         {'id': '79', 'text': '79'},
                         {'id': '80', 'text': '80'},
                         {'id': '81', 'text': '81'},
                         {'id': '82', 'text': '82'},
                         {'id': '83', 'text': '83'},
                         {'id': '84', 'text': '84'},
                         {'id': '85', 'text': '85'},
                         {'id': '86', 'text': '86'},
                         {'id': '87', 'text': '87'},
                         {'id': '88', 'text': '88'},
                         {'id': '89', 'text': '89'},
                         {'id': '90', 'text': '90'},
                         {'id': '91', 'text': '91'},
                         {'id': '92', 'text': '92'},
                         {'id': '93', 'text': '93'},
                         {'id': '94', 'text': '94'},
                         {'id': '95', 'text': '95'},
                         {'id': '96', 'text': '96'},
                         {'id': '97', 'text': '97'},
                         {'id': '98', 'text': '98'},
                         {'id': '99', 'text': '99'},
                         {'id': 'extra', 'text': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': '', 'text': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'long-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
                          'text': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'long-content',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'x',
                          'text': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}]},
  'oracle': 'sozlesme'},
 {'id': 'wrong-id-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 1, 'text': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'wrong-content-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'x', 'text': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-missing',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'x'}]},
  'oracle': 'sozlesme'},
 {'id': 'record-extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'x', 'text': 'a', 'extra': 1}]},
  'oracle': 'sozlesme'},
 {'id': 'record-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [None]},
  'oracle': 'sozlesme'},
 {'id': 'list-type',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': 'x'},
  'oracle': 'sozlesme'},
 {'id': 'empty-text',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'articles': [{'id': 'a', 'text': ''}, {'id': 'b', 'text': ''}]},
  'expected': {'articles': [{'id': 'a', 'text': ''}], 'removed_ids': ['b']},
  'oracle': 'empty-text'},
 {'id': 'duplicate-id',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'a', 'text': 'x'}, {'id': 'a', 'text': 'y'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-articles', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'articles': [{'id': 'x', 'text': 'A'}, {'id': 'y', 'text': 'B'}, {'id': 'z', 'text': 'A'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
