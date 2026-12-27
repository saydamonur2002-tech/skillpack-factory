"""Test tanımı; beceri kodu yazılmadan önce kilitlendi."""

AD = 'nmea-position-parse'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'kismi'

EK_BAGIMLILIK = [{'ad': 'pynmea2',
  'surum': '1.19.0',
  'dagitim': 'pynmea2-1.19.0-py3-none-any.whl',
  'sha256': '5138558b4fb5daa587b2c17de99eb43df0297039de1c98010c996624abfb00eb',
  'spdx': 'MIT',
  'hak_sahibi': 'Tom Flanagan ve katkıcılar',
  'lisans_dosyasi': 'pynmea2-1.19.0-0-LICENSE'}]

ACIKLAMA = ('Read latitude, longitude, UTC time, altitude and fix validity from one checksummed NMEA 0183 GGA, GLL or RMC '
 'sentence of a GPS/GNSS receiver, using pynmea2 1.19.0.')

GOVDE = ('GPS/GNSS alıcısının verdiği tek bir NMEA 0183 cümlesinden konumu okur. Ayrıştırma pynmea2 1.19.0 (MIT) ile '
 'yapılır. Alıcıya bağlanmaz; cümle girdi olarak verilir.\n'
 '\n'
 'Girdi: `sentence`; `$` ile başlayan, `*HH` sağlama toplamı taşıyan GGA, GLL ya da RMC cümlesi (en çok 120 '
 'karakter, sonda satır sonu olabilir). Sağlama toplamı zorunludur ve denetlenir.\n'
 '\n'
 'Çıktı: `talker` (ör. GP, GN), `sentence_type`, `fix_valid`, `latitude` ve `longitude` (ondalık derece; güney ve '
 'batı eksi; 7 basamağa yuvarlanır), `utc_time` (`SS:DD:ss.mmm`; binde birden sonrası atılır), `utc_date` (yalnız '
 'RMC), `altitude_m` ve `satellites` (yalnız GGA). Cümlede olmayan değer `null` olur.\n'
 '\n'
 "- `fix_valid`: GGA'da kalite 1..5; GLL ve RMC'de durum `A` ve varsa kip `N` değil. RMC'nin seyir durumu alanı "
 '(NMEA 4.1) sonucu etkilemez, çünkü birçok alıcı bu alanı hep `V` yazar.\n'
 '- `fix_valid` false ise enlem, boylam ve yükseklik `null` olur; geçersiz konum 0,0 gibi gösterilmez.\n'
 "- Geçerli cümlede enlem `ddmm.m…` 90°, boylam `dddmm.m…` 180° sınırındadır, dakika 60'tan küçüktür, yön harfi "
 'zorunludur; aksi INVALID_INPUT.\n'
 '- İki basamaklı yıl 69..99 için 1969..1999, 00..68 için 2000..2068 sayılır.')

GIRDI_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['sentence'],
 'properties': {'sentence': {'type': 'string',
                             'maxLength': 120,
                             'pattern': '^\\$[A-Z]{2}(?:GGA|GLL|RMC),[ -)+-~]*\\*[0-9A-Fa-f]{2}(?:\\r?\\n)?$'}}}

SONUC_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['talker',
              'sentence_type',
              'fix_valid',
              'latitude',
              'longitude',
              'utc_time',
              'utc_date',
              'altitude_m',
              'satellites'],
 'properties': {'talker': {'type': 'string', 'pattern': '^[A-Z]{2}$'},
                'sentence_type': {'type': 'string', 'enum': ['GGA', 'GLL', 'RMC']},
                'fix_valid': {'type': 'boolean'},
                'latitude': {'type': ['number', 'null'], 'minimum': -90, 'maximum': 90},
                'longitude': {'type': ['number', 'null'], 'minimum': -180, 'maximum': 180},
                'utc_time': {'type': ['string', 'null'], 'pattern': '^[0-9]{2}:[0-9]{2}:[0-9]{2}\\.[0-9]{3}$'},
                'utc_date': {'type': ['string', 'null'], 'pattern': '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'},
                'altitude_m': {'type': ['number', 'null']},
                'satellites': {'type': ['integer', 'null'], 'minimum': 0, 'maximum': 99}}}

BOLUMLER = ['gga', 'gll', 'rmc']

SINIRLAR = ['latitude-range', 'longitude-range', 'minute-range', 'sentence-length']

UCLAR = ['checksum',
 'empty-fields',
 'invalid-date',
 'invalid-time',
 'line-ending',
 'mode-not-valid',
 'nav-status',
 'negative-altitude',
 'no-fix',
 'two-digit-year',
 'unsupported-quality']

KAPSAM = {'gga': 'Konum, yükseklik ve uydu sayısı.',
 'gll': 'Konum ve saat.',
 'rmc': 'Konum, saat ve tarih.',
 'latitude-range': '90° geçerli; üstü geçersiz.',
 'longitude-range': '180° geçerli; üstü geçersiz.',
 'minute-range': '59.999 dakika geçerli; 60 geçersiz.',
 'sentence-length': '120 karakter geçerli; 121 geçersiz.',
 'checksum': 'Küçük harfli toplam geçerli; yanlış ya da eksik toplam INVALID_INPUT.',
 'empty-fields': 'Boş saat, yükseklik ve uydu alanı `null`.',
 'invalid-date': '31 Şubat INVALID_INPUT.',
 'invalid-time': '25. saat INVALID_INPUT.',
 'line-ending': 'Sondaki CRLF kabul edilir.',
 'mode-not-valid': 'Kip `N` ise konum geçersiz.',
 'nav-status': 'Seyir durumu `V` iken konum geçerli kalır.',
 'negative-altitude': 'Deniz seviyesi altı yükseklik.',
 'no-fix': 'Konum bulunamadıysa enlem ve boylam `null`.',
 'two-digit-year': '69 → 1969, 68 → 2068.',
 'unsupported-quality': 'Kalite 6 (tahmin) geçerli konum sayılmaz.'}

ORNEK_GECERLI = 'gga-south-east'

ORNEK_GECERSIZ = 'checksum-wrong'

OGRETI = ("NMEA'da `1929.045` 1929 derece değildir: 19 derece 29.045 dakikadır ve 19 + 29.045/60 = 19.4840833° eder. En sık "
 'yapılan hata bu sayıyı doğrudan dereceye çevirmektir. Alıcı henüz uydu bulamadıysa cümle yine gelir ama konum '
 "boştur; bunu 0,0 okumak insanı Gine Körfezi'ne götürür.")

KAYNAK = ('pynmea2 1.19.0 (`pynmea2-1.19.0-py3-none-any.whl`, SHA-256 '
 "`5138558b4fb5daa587b2c17de99eb43df0297039de1c98010c996624abfb00eb`, MIT). Sarmalama kodu özgündür. pynmea2'nin "
 'RMC `is_valid` değeri kullanılmaz: seyir durumu `V` olan geçerli konumu reddeder.')

KAPSANMAYAN = ('Alıcı ya da telefon konum servisine bağlanma, GSV, VTG ve üreticiye özel cümleler, adres bulma (geocoding) ve '
 'datum dönüşümü kapsam dışıdır.')

BEKLENEN_MD = ('# Önceden belirlenmiş sonuçlar\n'
 '\n'
 'Beklenenler elle hesaplandı: derece + dakika / 60, 7 basamağa yuvarlama. 29.045/60 = 0.48408333…; 10.506/60 = '
 '0.1751; 16.45/60 = 0.27416666…; 11.12/60 = 0.18533333…; 59.999/60 = 0.99998333…. Sağlama toplamı `$` ile `*` '
 "arasındaki baytların XOR'udur. pynmea2 ve beceri çıktısı kullanılmadı.\n"
 'Geçersizler sözleşmeye göre INVALID_INPUT, çıkış 2.\n'
 '\n'
 '## elle-hesap\n'
 '\n'
 '- gga-south-east: '
 '{"altitude_m":100,"fix_valid":true,"latitude":-19.4840833,"longitude":24.1751,"satellites":4,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"18:43:53.070"}\n'
 '- rmc-north-west: '
 '{"altitude_m":null,"fix_valid":true,"latitude":49.2741667,"longitude":-123.1853333,"satellites":null,"sentence_type":"RMC","talker":"GP","utc_date":"1994-11-19","utc_time":"22:54:46.000"}\n'
 '- gll-north-west: '
 '{"altitude_m":null,"fix_valid":true,"latitude":49.2741667,"longitude":-123.1853333,"satellites":null,"sentence_type":"GLL","talker":"GP","utc_date":null,"utc_time":"22:54:44.000"}\n'
 '- north-pole: '
 '{"altitude_m":12.5,"fix_valid":true,"latitude":90,"longitude":29,"satellites":8,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- date-line: '
 '{"altitude_m":12.5,"fix_valid":true,"latitude":41,"longitude":-180,"satellites":8,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- minute-59-999: '
 '{"altitude_m":12.5,"fix_valid":true,"latitude":40.9999833,"longitude":29,"satellites":8,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- length-120: '
 '{"altitude_m":null,"fix_valid":true,"latitude":41,"longitude":29,"satellites":null,"sentence_type":"GLL","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- checksum-lowercase: '
 '{"altitude_m":100,"fix_valid":true,"latitude":-19.4840833,"longitude":24.1751,"satellites":4,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"18:43:53.070"}\n'
 '- empty-fields: '
 '{"altitude_m":null,"fix_valid":true,"latitude":41,"longitude":29,"satellites":null,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":null}\n'
 '- crlf: '
 '{"altitude_m":12.5,"fix_valid":true,"latitude":41,"longitude":29,"satellites":8,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- mode-n: '
 '{"altitude_m":null,"fix_valid":false,"latitude":null,"longitude":null,"satellites":null,"sentence_type":"RMC","talker":"GN","utc_date":"2026-12-27","utc_time":"12:00:00.000"}\n'
 '- nav-status-v: '
 '{"altitude_m":null,"fix_valid":true,"latitude":41,"longitude":29,"satellites":null,"sentence_type":"RMC","talker":"GN","utc_date":"2026-12-27","utc_time":"12:00:00.000"}\n'
 '- below-sea: '
 '{"altitude_m":-430.5,"fix_valid":true,"latitude":41,"longitude":29,"satellites":8,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- rmc-void: '
 '{"altitude_m":null,"fix_valid":false,"latitude":null,"longitude":null,"satellites":null,"sentence_type":"RMC","talker":"GP","utc_date":"2026-12-27","utc_time":"12:00:00.000"}\n'
 '- gga-no-fix: '
 '{"altitude_m":null,"fix_valid":false,"latitude":null,"longitude":null,"satellites":0,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- year-69: '
 '{"altitude_m":null,"fix_valid":true,"latitude":0,"longitude":0,"satellites":null,"sentence_type":"RMC","talker":"GP","utc_date":"1969-01-01","utc_time":"00:00:00.000"}\n'
 '- year-68: '
 '{"altitude_m":null,"fix_valid":true,"latitude":0,"longitude":0,"satellites":null,"sentence_type":"RMC","talker":"GP","utc_date":"2068-12-31","utc_time":"23:59:59.999"}\n'
 '- quality-6: '
 '{"altitude_m":null,"fix_valid":false,"latitude":null,"longitude":null,"satellites":8,"sentence_type":"GGA","talker":"GP","utc_date":null,"utc_time":"12:00:00.000"}\n'
 '- checksum-wrong: {"error":"INVALID_INPUT"}\n'
 '- checksum-missing: {"error":"INVALID_INPUT"}\n'
 '- latitude-above: {"error":"INVALID_INPUT"}\n'
 '- longitude-above: {"error":"INVALID_INPUT"}\n'
 '- minute-60: {"error":"INVALID_INPUT"}\n'
 '- direction-missing: {"error":"INVALID_INPUT"}\n'
 '- position-missing: {"error":"INVALID_INPUT"}\n'
 '- degrees-short: {"error":"INVALID_INPUT"}\n'
 '- date-invalid: {"error":"INVALID_INPUT"}\n'
 '- time-invalid: {"error":"INVALID_INPUT"}\n'
 '- quality-text: {"error":"INVALID_INPUT"}\n'
 '- altitude-nan: {"error":"INVALID_INPUT"}\n'
 '- altitude-feet: {"error":"INVALID_INPUT"}\n'
 '- sentence-gsv: {"error":"INVALID_INPUT"}\n'
 '- length-121: {"error":"INVALID_INPUT"}\n'
 '- fields-missing: {"error":"INVALID_INPUT"}\n'
 '- sentence-missing: {"error":"INVALID_INPUT"}\n'
 '- extra-field: {"error":"INVALID_INPUT"}\n')

VEKTORLER = [{'id': 'gga-south-east',
  'case': 'typical',
  'covers': ['gga'],
  'input': {'sentence': '$GPGGA,184353.07,1929.045,S,02410.506,E,1,04,2.6,100.00,M,-33.9,M,,0000*6D'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': -19.4840833,
               'longitude': 24.1751,
               'utc_time': '18:43:53.070',
               'utc_date': None,
               'altitude_m': 100,
               'satellites': 4},
  'oracle': 'elle-hesap'},
 {'id': 'rmc-north-west',
  'case': 'typical',
  'covers': ['rmc'],
  'input': {'sentence': '$GPRMC,225446,A,4916.45,N,12311.12,W,000.5,054.7,191194,020.3,E*68'},
  'expected': {'talker': 'GP',
               'sentence_type': 'RMC',
               'fix_valid': True,
               'latitude': 49.2741667,
               'longitude': -123.1853333,
               'utc_time': '22:54:46.000',
               'utc_date': '1994-11-19',
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'gll-north-west',
  'case': 'typical',
  'covers': ['gll'],
  'input': {'sentence': '$GPGLL,4916.45,N,12311.12,W,225444,A,*1D'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GLL',
               'fix_valid': True,
               'latitude': 49.2741667,
               'longitude': -123.1853333,
               'utc_time': '22:54:44.000',
               'utc_date': None,
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'north-pole',
  'case': 'boundary',
  'covers': ['latitude-range'],
  'input': {'sentence': '$GPGGA,120000.00,9000.000,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*5E'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': 90,
               'longitude': 29,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': 12.5,
               'satellites': 8},
  'oracle': 'elle-hesap'},
 {'id': 'date-line',
  'case': 'boundary',
  'covers': ['longitude-range'],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,18000.000,W,1,08,0.9,12.5,M,37.0,M,,*42'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': 41,
               'longitude': -180,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': 12.5,
               'satellites': 8},
  'oracle': 'elle-hesap'},
 {'id': 'minute-59-999',
  'case': 'boundary',
  'covers': ['minute-range'],
  'input': {'sentence': '$GPGGA,120000.00,4059.999,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*56'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': 40.9999833,
               'longitude': 29,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': 12.5,
               'satellites': 8},
  'oracle': 'elle-hesap'},
 {'id': 'length-120',
  'case': 'boundary',
  'covers': ['sentence-length'],
  'input': {'sentence': '$GPGLL,4100.000000000000000000000000000000000000000000000000000000000000000000000000000000000000,N,02900.0,E,120000,A*17'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GLL',
               'fix_valid': True,
               'latitude': 41,
               'longitude': 29,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'checksum-lowercase',
  'case': 'edge',
  'covers': ['checksum'],
  'input': {'sentence': '$GPGGA,184353.07,1929.045,S,02410.506,E,1,04,2.6,100.00,M,-33.9,M,,0000*6d'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': -19.4840833,
               'longitude': 24.1751,
               'utc_time': '18:43:53.070',
               'utc_date': None,
               'altitude_m': 100,
               'satellites': 4},
  'oracle': 'elle-hesap'},
 {'id': 'empty-fields',
  'case': 'edge',
  'covers': ['empty-fields'],
  'input': {'sentence': '$GPGGA,,4100.000,N,02900.000,E,1,,0.9,,,37.0,M,,*22'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': 41,
               'longitude': 29,
               'utc_time': None,
               'utc_date': None,
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'crlf',
  'case': 'edge',
  'covers': ['line-ending'],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*52\r\n'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': 41,
               'longitude': 29,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': 12.5,
               'satellites': 8},
  'oracle': 'elle-hesap'},
 {'id': 'mode-n',
  'case': 'edge',
  'covers': ['mode-not-valid'],
  'input': {'sentence': '$GNRMC,120000.00,A,4100.000,N,02900.000,E,0.0,,271226,,,N*6E'},
  'expected': {'talker': 'GN',
               'sentence_type': 'RMC',
               'fix_valid': False,
               'latitude': None,
               'longitude': None,
               'utc_time': '12:00:00.000',
               'utc_date': '2026-12-27',
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'nav-status-v',
  'case': 'edge',
  'covers': ['nav-status'],
  'input': {'sentence': '$GNRMC,120000.00,A,4100.000,N,02900.000,E,0.0,,271226,,,A,V*1B'},
  'expected': {'talker': 'GN',
               'sentence_type': 'RMC',
               'fix_valid': True,
               'latitude': 41,
               'longitude': 29,
               'utc_time': '12:00:00.000',
               'utc_date': '2026-12-27',
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'below-sea',
  'case': 'edge',
  'covers': ['negative-altitude'],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,1,08,0.9,-430.5,M,37.0,M,,*4B'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': True,
               'latitude': 41,
               'longitude': 29,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': -430.5,
               'satellites': 8},
  'oracle': 'elle-hesap'},
 {'id': 'rmc-void',
  'case': 'edge',
  'covers': ['no-fix'],
  'input': {'sentence': '$GPRMC,120000.00,V,,,,,,,271226,,,N*7C'},
  'expected': {'talker': 'GP',
               'sentence_type': 'RMC',
               'fix_valid': False,
               'latitude': None,
               'longitude': None,
               'utc_time': '12:00:00.000',
               'utc_date': '2026-12-27',
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'gga-no-fix',
  'case': 'edge',
  'covers': ['no-fix'],
  'input': {'sentence': '$GPGGA,120000.00,,,,,0,00,99.99,,,,,,*65'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': False,
               'latitude': None,
               'longitude': None,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': None,
               'satellites': 0},
  'oracle': 'elle-hesap'},
 {'id': 'year-69',
  'case': 'edge',
  'covers': ['two-digit-year'],
  'input': {'sentence': '$GPRMC,000000,A,0000.000,N,00000.000,E,,,010169,,*12'},
  'expected': {'talker': 'GP',
               'sentence_type': 'RMC',
               'fix_valid': True,
               'latitude': 0,
               'longitude': 0,
               'utc_time': '00:00:00.000',
               'utc_date': '1969-01-01',
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'year-68',
  'case': 'edge',
  'covers': ['two-digit-year'],
  'input': {'sentence': '$GPRMC,235959.999,A,0000.000,N,00000.000,E,,,311268,,*04'},
  'expected': {'talker': 'GP',
               'sentence_type': 'RMC',
               'fix_valid': True,
               'latitude': 0,
               'longitude': 0,
               'utc_time': '23:59:59.999',
               'utc_date': '2068-12-31',
               'altitude_m': None,
               'satellites': None},
  'oracle': 'elle-hesap'},
 {'id': 'quality-6',
  'case': 'edge',
  'covers': ['unsupported-quality'],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,6,08,0.9,12.5,M,37.0,M,,*55'},
  'expected': {'talker': 'GP',
               'sentence_type': 'GGA',
               'fix_valid': False,
               'latitude': None,
               'longitude': None,
               'utc_time': '12:00:00.000',
               'utc_date': None,
               'altitude_m': None,
               'satellites': 8},
  'oracle': 'elle-hesap'},
 {'id': 'checksum-wrong',
  'case': 'invalid',
  'covers': ['checksum'],
  'input': {'sentence': '$GPGGA,184353.07,1929.045,S,02410.506,E,1,04,2.6,100.00,M,-33.9,M,,0000*6E'},
  'oracle': 'sozlesme'},
 {'id': 'checksum-missing',
  'case': 'invalid',
  'covers': ['checksum'],
  'input': {'sentence': '$GPGGA,184353.07,1929.045,S,02410.506,E,1,04,2.6,100.00,M,-33.9,M,,0000'},
  'oracle': 'sozlesme'},
 {'id': 'latitude-above',
  'case': 'invalid',
  'covers': ['latitude-range'],
  'input': {'sentence': '$GPGGA,120000.00,9000.001,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*5F'},
  'oracle': 'sozlesme'},
 {'id': 'longitude-above',
  'case': 'invalid',
  'covers': ['longitude-range'],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,18000.001,E,1,08,0.9,12.5,M,37.0,M,,*51'},
  'oracle': 'sozlesme'},
 {'id': 'minute-60',
  'case': 'invalid',
  'covers': ['minute-range'],
  'input': {'sentence': '$GPGGA,120000.00,4060.000,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*55'},
  'oracle': 'sozlesme'},
 {'id': 'direction-missing',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*1C'},
  'oracle': 'sozlesme'},
 {'id': 'position-missing',
  'case': 'invalid',
  'covers': ['empty-fields'],
  'input': {'sentence': '$GPGGA,120000.00,,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*49'},
  'oracle': 'sozlesme'},
 {'id': 'degrees-short',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,2900.000,E,1,08,0.9,12.5,M,37.0,M,,*62'},
  'oracle': 'sozlesme'},
 {'id': 'date-invalid',
  'case': 'invalid',
  'covers': ['invalid-date'],
  'input': {'sentence': '$GPRMC,225446,A,4916.45,N,12311.12,W,000.5,054.7,310226,020.3,E*69'},
  'oracle': 'sozlesme'},
 {'id': 'time-invalid',
  'case': 'invalid',
  'covers': ['invalid-time'],
  'input': {'sentence': '$GPGGA,250000.00,4100.000,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*56'},
  'oracle': 'sozlesme'},
 {'id': 'quality-text',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,x,08,0.9,12.5,M,37.0,M,,*1B'},
  'oracle': 'sozlesme'},
 {'id': 'altitude-nan',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,1,08,0.9,nan,M,37.0,M,,*2B'},
  'oracle': 'sozlesme'},
 {'id': 'altitude-feet',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,1,08,0.9,40.0,F,37.0,M,,*5B'},
  'oracle': 'sozlesme'},
 {'id': 'sentence-gsv',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGSV,1,1,00*79'},
  'oracle': 'sozlesme'},
 {'id': 'length-121',
  'case': 'invalid',
  'covers': ['sentence-length'],
  'input': {'sentence': '$GPGLL,4100.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000,N,02900.0,E,120000,A*27'},
  'oracle': 'sozlesme'},
 {'id': 'fields-missing',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N*02'},
  'oracle': 'sozlesme'},
 {'id': 'sentence-missing', 'case': 'invalid', 'covers': [], 'input': {}, 'oracle': 'sozlesme'},
 {'id': 'extra-field',
  'case': 'invalid',
  'covers': [],
  'input': {'sentence': '$GPGGA,120000.00,4100.000,N,02900.000,E,1,08,0.9,12.5,M,37.0,M,,*52', 'x': 1},
  'oracle': 'sozlesme'}]
