"""KUDÜS test tanımı. Beklentiler üretim kodundan bağımsız belirlenmiştir."""

AD = 'srt-write'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'bagimsiz'

ACIKLAMA = 'Srt write.'

GOVDE = ('# srt-write 0.1.0\n'
 'SP03 atomic function. {"cues":[{"index":integer,"start_ms":integer,"end_ms":integer,"text":string},...]} '
 '0..100 unique positive index <=1000000, times 0..359999999 end>=start, text nonempty <=2048 with '
 'LF-separated nonempty lines no CR. Return {"text":string} each cue index LF formatted HH:MM:SS,mmm " --> " '
 'end LF text LF LF; preserve order; empty "".\n'
 'All stated fields required, no additional fields including nested records. Invalid input raises '
 'ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure '
 'deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.')

GIRDI_SEMASI = {'type': 'object',
 'required': ['cues'],
 'additionalProperties': False,
 'properties': {'cues': {'type': 'array',
                         'items': {'type': 'object',
                                   'required': ['index', 'start_ms', 'end_ms', 'text'],
                                   'additionalProperties': False,
                                   'properties': {'index': {'type': 'integer',
                                                            'minimum': 1,
                                                            'maximum': 1000000},
                                                  'start_ms': {'type': 'integer',
                                                               'minimum': 0,
                                                               'maximum': 359999999},
                                                  'end_ms': {'type': 'integer',
                                                             'minimum': 0,
                                                             'maximum': 359999999},
                                                  'text': {'type': 'string',
                                                           'minLength': 1,
                                                           'maxLength': 2048}}},
                         'minItems': 0,
                         'maxItems': 100,
                         'uniqueItems': False}}}

SONUC_SEMASI = {'type': 'object',
 'required': ['text'],
 'additionalProperties': False,
 'properties': {'text': {'type': 'string'}}}

BOLUMLER = ['operation']

SINIRLAR = ['limits']

UCLAR = ['edges']

KAPSAM = {'operation': 'Temel işlev sınıfı ve başarı sonucu.',
 'limits': 'Sözleşmedeki sayı, uzunluk, tip, dizilim ve alan sınırları.',
 'edges': 'Özel durumlar ve bağımsız beklenen sonuç.'}

ORNEK_GECERLI = 'ordinary'

ORNEK_GECERSIZ = 'duplicate'

OGRETI = 'Time divmod and explicit zero-padded formatting; double LF after each cue.'

KAYNAK = ('Özgün Python standart kitaplığı, SP03 sözleşmesi. Time divmod and explicit zero-padded formatting; double '
 'LF after each cue. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.')

BEKLENEN_MD = ('# Önceden belirlenmiş beklenen sonuçlar\n'
 '\n'
 'Özgün Python standart kitaplığı, SP03 sözleşmesi. Time divmod and explicit zero-padded formatting; double '
 'LF after each cue. Beklenen vektörler üretim koduna başvurulmadan sabitlendi.\n'
 '\n'
 '## ordinary\n'
 '\n'
 'El hesabı; denklem/sözleşme sonucu.\n'
 '\n'
 'Beklenen: {"text":"2\\n00:00:01,234 --> 00:01:02,001\\nA\\nB\\n\\n1\\n00:00:00,000 --> '
 '00:00:00,000\\nX\\n\\n"}\n'
 '\n'
 '## empty\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":""}\n'
 '\n'
 '## max\n'
 '\n'
 'Sözleşme sınırındaki bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"1\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n2\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n3\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n4\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n5\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n6\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n7\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n8\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n9\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n10\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n11\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n12\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n13\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n14\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n15\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n16\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n17\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n18\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n19\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n20\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n21\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n22\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n23\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n24\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n25\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n26\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n27\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n28\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n29\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n30\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n31\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n32\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n33\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n34\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n35\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n36\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n37\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n38\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n39\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n40\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n41\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n42\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n43\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n44\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n45\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n46\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n47\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n48\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n49\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n50\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n51\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n52\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n53\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n54\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n55\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n56\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n57\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n58\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n59\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n60\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n61\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n62\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n63\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n64\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n65\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n66\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n67\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n68\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n69\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n70\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n71\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n72\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n73\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n74\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n75\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n76\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n77\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n78\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n79\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n80\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n81\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n82\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n83\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n84\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n85\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n86\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n87\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n88\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n89\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n90\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n91\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n92\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n93\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n94\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n95\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n96\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n97\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n98\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n99\\n99:59:59,999 --> 99:59:59,999\\nX\\n\\n100\\n99:59:59,999 --> '
 '99:59:59,999\\nX\\n\\n"}\n'
 '\n'
 '## text\n'
 '\n'
 'Özel durum için sözleşmeden bağımsız beklenen.\n'
 '\n'
 'Beklenen: {"text":"1000000\\n01:00:00,000 --> 01:00:00,000\\n  \\n\\n"}\n'
 '\n'
 '## duplicate\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## reverse\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## empty-text\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## blank-line\n'
 '\n'
 'Belirtilen girdi koşulu ihlal edilmiş.\n'
 '\n'
 'Beklenen: {"error":"INVALID_INPUT"}\n'
 '\n'
 '## cr\n'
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
 '## missing-cues\n'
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
  'input': {'cues': [{'index': 2, 'start_ms': 1234, 'end_ms': 62001, 'text': 'A\nB'},
                     {'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'X'}]},
  'expected': {'text': '2\n00:00:01,234 --> 00:01:02,001\nA\nB\n\n1\n00:00:00,000 --> 00:00:00,000\nX\n\n'},
  'oracle': 'ordinary'},
 {'id': 'empty',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cues': []},
  'expected': {'text': ''},
  'oracle': 'empty'},
 {'id': 'max',
  'case': 'boundary',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 2, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 3, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 4, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 5, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 6, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 7, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 8, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 9, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 10, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 11, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 12, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 13, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 14, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 15, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 16, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 17, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 18, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 19, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 20, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 21, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 22, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 23, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 24, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 25, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 26, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 27, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 28, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 29, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 30, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 31, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 32, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 33, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 34, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 35, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 36, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 37, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 38, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 39, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 40, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 41, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 42, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 43, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 44, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 45, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 46, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 47, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 48, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 49, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 50, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 51, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 52, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 53, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 54, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 55, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 56, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 57, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 58, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 59, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 60, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 61, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 62, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 63, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 64, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 65, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 66, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 67, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 68, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 69, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 70, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 71, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 72, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 73, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 74, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 75, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 76, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 77, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 78, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 79, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 80, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 81, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 82, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 83, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 84, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 85, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 86, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 87, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 88, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 89, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 90, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 91, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 92, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 93, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 94, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 95, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 96, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 97, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 98, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 99, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'},
                     {'index': 100, 'start_ms': 359999999, 'end_ms': 359999999, 'text': 'X'}]},
  'expected': {'text': '1\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '2\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '3\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '4\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '5\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '6\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '7\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '8\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '9\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '10\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '11\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '12\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '13\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '14\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '15\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '16\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '17\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '18\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '19\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '20\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '21\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '22\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '23\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '24\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '25\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '26\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '27\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '28\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '29\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '30\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '31\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '32\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '33\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '34\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '35\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '36\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '37\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '38\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '39\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '40\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '41\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '42\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '43\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '44\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '45\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '46\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '47\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '48\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '49\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '50\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '51\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '52\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '53\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '54\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '55\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '56\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '57\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '58\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '59\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '60\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '61\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '62\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '63\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '64\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '65\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '66\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '67\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '68\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '69\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '70\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '71\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '72\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '73\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '74\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '75\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '76\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '77\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '78\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '79\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '80\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '81\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '82\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '83\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '84\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '85\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '86\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '87\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '88\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '89\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '90\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '91\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '92\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '93\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '94\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '95\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '96\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '97\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '98\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '99\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'
                       '100\n'
                       '99:59:59,999 --> 99:59:59,999\n'
                       'X\n'
                       '\n'},
  'oracle': 'max'},
 {'id': 'text',
  'case': 'edge',
  'covers': ['edges'],
  'input': {'cues': [{'index': 1000000, 'start_ms': 3600000, 'end_ms': 3600000, 'text': '  '}]},
  'expected': {'text': '1000000\n01:00:00,000 --> 01:00:00,000\n  \n\n'},
  'oracle': 'text'},
 {'id': 'duplicate',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'Y'}]},
  'oracle': 'sozlesme'},
 {'id': 'reverse',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 2, 'end_ms': 1, 'text': 'X'}]},
  'oracle': 'sozlesme'},
 {'id': 'empty-text',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': ''}]},
  'oracle': 'sozlesme'},
 {'id': 'blank-line',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'A\n\nB'}]},
  'oracle': 'sozlesme'},
 {'id': 'cr',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'A\rB'}]},
  'oracle': 'sozlesme'},
 {'id': 'count',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 2, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 3, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 4, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 5, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 6, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 7, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 8, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 9, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 10, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 11, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 12, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 13, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 14, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 15, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 16, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 17, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 18, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 19, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 20, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 21, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 22, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 23, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 24, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 25, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 26, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 27, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 28, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 29, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 30, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 31, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 32, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 33, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 34, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 35, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 36, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 37, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 38, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 39, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 40, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 41, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 42, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 43, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 44, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 45, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 46, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 47, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 48, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 49, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 50, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 51, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 52, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 53, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 54, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 55, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 56, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 57, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 58, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 59, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 60, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 61, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 62, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 63, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 64, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 65, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 66, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 67, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 68, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 69, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 70, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 71, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 72, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 73, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 74, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 75, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 76, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 77, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 78, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 79, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 80, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 81, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 82, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 83, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 84, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 85, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 86, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 87, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 88, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 89, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 90, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 91, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 92, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 93, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 94, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 95, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 96, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 97, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 98, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 99, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 100, 'start_ms': 0, 'end_ms': 0, 'text': 'X'},
                     {'index': 101, 'start_ms': 0, 'end_ms': 0, 'text': 'X'}]},
  'oracle': 'sozlesme'},
 {'id': 'missing-cues', 'case': 'invalid', 'covers': ['limits'], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra',
  'case': 'invalid',
  'covers': ['limits'],
  'input': {'cues': [{'index': 2, 'start_ms': 1234, 'end_ms': 62001, 'text': 'A\nB'},
                     {'index': 1, 'start_ms': 0, 'end_ms': 0, 'text': 'X'}],
            'extra': 1},
  'oracle': 'sozlesme'}]

KAPSANMAYAN = 'İlan edilen kapsam dışında ek işlev yok.'
