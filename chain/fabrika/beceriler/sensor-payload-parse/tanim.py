"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'sensor-payload-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Parse and canonicalize an exact sensor payload.'

GOVDE = ('# sensor-payload-parse 0.1.0\n'
 'SP03 atomic function. {"text":string} <=2048 exact CSV-like "sensor_id,value,unit" with sensor_id ASCII '
 '[A-Za-z0-9_-]{1,64}; value signed decimal [+-]?[0-9]{1,9}(\\.[0-9]{1,6})? no exponent; unit ASCII '
 '[A-Za-z0-9/%_-]{1,16}; no whitespace/quotes. Return {"sensor_id":string,"value":string,"unit":string} '
 'value canonical decimal strip plus, leading zeros/trailing fractional zeros, negative zero=0.\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, booleans rejected for numeric fields. Pure deterministic '
 'original Python standard library implementation, no filesystem/network/clock or third-party dependencies.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['text'],
 'additionalProperties': False,
 'properties': {'text': {'type': 'string', 'minLength': 0, 'maxLength': 2048}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['sensor_id', 'value', 'unit'],
 'additionalProperties': False,
 'properties': {'sensor_id': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                'value': {'type': 'string', 'pattern': '^-?(?:0|[1-9][0-9]*)(?:\\.[0-9]+)?$'},
                'unit': {'type': 'string', 'minLength': 1, 'maxLength': 16}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'empty'

OGRETI = 'Üç alan tam ASCII desen, ondalık baştaki/sondaki sıfır ve artı işareti kaldırılır; negatif sıfır 0.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Üç alan tam ASCII desen, ondalık baştaki/sondaki sıfır '
 've artı işareti kaldırılır; negatif sıfır 0. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Üç alan tam ASCII desen, ondalık baştaki/sondaki sıfır '
 've artı işareti kaldırılır; negatif sıfır 0. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"sensor_id":"sensor-1","value":"12.34","unit":"mm/s"}\n'
 '\n'
 '## negative\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"sensor_id":"S_9","value":"-2.1","unit":"C"}\n'
 '\n'
 '## min-components\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"sensor_id":"a","value":"0","unit":"x"}\n'
 '\n'
 '## max-components\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: '
 '{"sensor_id":"ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss","value":"999999999.123456","unit":"uuuuuuuuuuuuuuuu"}\n'
 '\n'
 '## negative-zero\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"sensor_id":"x","value":"0","unit":"%"}\n'
 '\n'
 '## whole\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"sensor_id":"x","value":"1","unit":"m_2"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## length-over\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## id-unicode\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## integer-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## fraction-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## bare-dot\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## leading-dot\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## exponent\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## sign\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-empty\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-long\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## unit-invalid\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## space\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## quote\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## more-fields\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## newline\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## type\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## missing-text\n'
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
  'input': {'text': 'sensor-1,+0012.3400,mm/s'},
  'expected': {'sensor_id': 'sensor-1', 'value': '12.34', 'unit': 'mm/s'},
  'oracle': 'ordinary'},
 {'id': 'negative',
  'case': 'typical',
  'covers': ['operation'],
  'input': {'text': 'S_9,-0002.10,C'},
  'expected': {'sensor_id': 'S_9', 'value': '-2.1', 'unit': 'C'},
  'oracle': 'negative'},
 {'id': 'min-components',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'text': 'a,0,x'},
  'expected': {'sensor_id': 'a', 'value': '0', 'unit': 'x'},
  'oracle': 'min-components'},
 {'id': 'max-components',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'text': 'ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss,999999999.123456,uuuuuuuuuuuuuuuu'},
  'expected': {'sensor_id': 'ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss',
               'value': '999999999.123456',
               'unit': 'uuuuuuuuuuuuuuuu'},
  'oracle': 'max-components'},
 {'id': 'negative-zero',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'x,-000000000.000000,%'},
  'expected': {'sensor_id': 'x', 'value': '0', 'unit': '%'},
  'oracle': 'negative-zero'},
 {'id': 'whole',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'text': 'x,+000001.000000,m_2'},
  'expected': {'sensor_id': 'x', 'value': '1', 'unit': 'm_2'},
  'oracle': 'whole'},
 {'id': 'empty', 'case': 'invalid', 'covers': ['limits'], 'input': {'text': ''}, 'oracle': 'sozlesme'},
 {'id': 'length-over',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'},
  'oracle': 'sozlesme'},
 {'id': 'id-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx,1,u'},
  'oracle': 'sozlesme'},
 {'id': 'id-empty', 'case': 'invalid', 'covers': ['limits'], 'input': {'text': ',1,u'}, 'oracle': 'sozlesme'},
 {'id': 'id-unicode',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'é,1,u'},
  'oracle': 'sozlesme'},
 {'id': 'integer-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1234567890,u'},
  'oracle': 'sozlesme'},
 {'id': 'fraction-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1.1234567,u'},
  'oracle': 'sozlesme'},
 {'id': 'bare-dot',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1.,u'},
  'oracle': 'sozlesme'},
 {'id': 'leading-dot',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,.1,u'},
  'oracle': 'sozlesme'},
 {'id': 'exponent',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1e3,u'},
  'oracle': 'sozlesme'},
 {'id': 'sign', 'case': 'invalid', 'covers': ['limits'], 'input': {'text': 'x,--1,u'}, 'oracle': 'sozlesme'},
 {'id': 'unit-empty',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1,'},
  'oracle': 'sozlesme'},
 {'id': 'unit-long',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1,uuuuuuuuuuuuuuuuu'},
  'oracle': 'sozlesme'},
 {'id': 'unit-invalid',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1,°C'},
  'oracle': 'sozlesme'},
 {'id': 'space', 'case': 'invalid', 'covers': ['limits'], 'input': {'text': 'x, 1,u'}, 'oracle': 'sozlesme'},
 {'id': 'quote', 'case': 'invalid', 'covers': ['limits'], 'input': {'text': 'x,"1",u'}, 'oracle': 'sozlesme'},
 {'id': 'more-fields',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1,u,x'},
  'oracle': 'sozlesme'},
 {'id': 'newline',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'x,1,u\n'},
  'oracle': 'sozlesme'},
 {'id': 'type', 'case': 'invalid', 'covers': ['limits'], 'input': {'text': 1}, 'oracle': 'sozlesme'},
 {'id': 'missing-text', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'text': 'sensor-1,+0012.3400,mm/s', 'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
