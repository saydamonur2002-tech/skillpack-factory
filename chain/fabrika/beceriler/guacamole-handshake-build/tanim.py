"""Test tanımı; beceri kodu yazılmadan önce kilitlendi."""

AD = 'guacamole-handshake-build'

SURUM = '0.1.0'

GOMULU = []

DOGRULUK = 'sozlesme'

UPSTREAM = {'repository': 'https://github.com/apache/guacamole-client',
 'commit': 'ec7a4b46903a1c0867c3ab9d7eccd6c8d58955a1',
 'entry_path': 'guacamole-common/src/main/java/org/apache/guacamole/protocol/ConfiguredGuacamoleSocket.java',
 'symbol': 'ConfiguredGuacamoleSocket',
 'yerel_kok': 'kaynaklar/guacamole-client-ec7a4b46903a1c0867c3ab9d7eccd6c8d58955a1',
 'esleme': 'Java `ConfiguredGuacamoleSocket` kurucusunun el sıkışma sırası, `GuacamoleInstruction.toString` '
           "kodlaması, `GuacamoleProtocolVersion` ve `GuacamoleProtocolCapability` kuralları Python'a uyarlandı. "
           'Soket yerine metin üretilir; sunucu yanıtı girdiden alınır. `unused_parameters` Skillpack eklemesidir.',
 'files': [{'upstream_path': 'LICENSE', 'role': 'notice'},
           {'upstream_path': 'NOTICE', 'role': 'notice'},
           {'upstream_path': 'doc/guacamole-branding-example/licenses/LICENSE', 'role': 'license'},
           {'upstream_path': 'guacamole-common/src/main/java/org/apache/guacamole/protocol/ConfiguredGuacamoleSocket.java',
            'role': 'code'},
           {'upstream_path': 'guacamole-common/src/main/java/org/apache/guacamole/protocol/GuacamoleInstruction.java',
            'role': 'code'},
           {'upstream_path': 'guacamole-common/src/main/java/org/apache/guacamole/protocol/GuacamoleProtocolVersion.java',
            'role': 'code'},
           {'upstream_path': 'guacamole-common/src/main/java/org/apache/guacamole/protocol/GuacamoleProtocolCapability.java',
            'role': 'code'}],
 'component': {'id': 'guacamole-client-source',
               'spdx': 'Apache-2.0',
               'hak_sahibi': 'The Apache Software Foundation'},
 'oracle_environment': 'JDK olan ortamda; GUACAMOLE_COMMON_SRC ve SLF4J_JAR betiğin başında açıklanır'}

ACIKLAMA = ('Build the Apache Guacamole client handshake (select, size, audio, video, image, timezone, name, connect) that '
 'opens an RDP, VNC or SSH remote desktop session through guacd.')

GOVDE = ('guacd üzerinden RDP, VNC ya da SSH uzak masaüstü oturumu açmak için gönderilecek Apache Guacamole el sıkışma '
 'iletilerini hazırlar. Sunucuya bağlanmaz, ileti göndermez.\n'
 '\n'
 'Girdi: `protocol` (küçük harfle ör. `rdp`, `vnc`, `ssh`), sunucunun yanıtından okunan `server_opcode` ve '
 '`arg_names`, bağlantı ayarları `parameters` (ad → metin), ekran `width`, `height` (1..16384) ve `dpi` (1..1000), '
 '`audio_mimetypes`, `video_mimetypes`, `image_mimetypes` ve isteğe bağlı `timezone`, `name`.\n'
 '\n'
 '- `server_opcode` `args` olmalıdır; `error`, `disconnect` ya da başka yanıt INVALID_INPUT verir.\n'
 '- `connect` değerleri `arg_names` sırasındadır; verilmeyen parametre boş gönderilir.\n'
 '- İlk ad `VERSION_a_b_c` ise iki tarafın desteklediği küçük sürüm seçilir (en yeni `VERSION_1_5_0`); yoksa '
 '`VERSION_1_0_0` sayılır.\n'
 '- `timezone` 1.1.0 ve sonrası, `name` 1.5.0 ve sonrası sürümde gönderilir; eski sürümde atlanır.\n'
 '\n'
 'Çıktı: `select` (bağlanınca ilk gönderilecek ileti), `reply` (sunucunun `args` yanıtına karşılık gönderilecek '
 'iletiler, sırayla bitişik), `protocol_version` ve `unused_parameters` (sunucunun istemediği, bu yüzden '
 'gönderilmeyen adlar; yazım hatasını gösterir).\n'
 '\n'
 '`reply` parolayı açık metin olarak içerir; gizli tutulmalı ve yalnız korunan bağlantıdan gönderilmelidir.')

GIRDI_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['protocol',
              'server_opcode',
              'arg_names',
              'parameters',
              'width',
              'height',
              'dpi',
              'audio_mimetypes',
              'video_mimetypes',
              'image_mimetypes'],
 'properties': {'protocol': {'type': 'string', 'pattern': '^[a-z][a-z0-9-]{0,31}$'},
                'server_opcode': {'type': 'string', 'minLength': 0, 'maxLength': 8192},
                'arg_names': {'type': 'array',
                              'maxItems': 127,
                              'items': {'type': 'string', 'minLength': 0, 'maxLength': 8192}},
                'parameters': {'type': 'object',
                               'maxProperties': 127,
                               'additionalProperties': {'type': 'string', 'minLength': 0, 'maxLength': 4096}},
                'width': {'type': 'integer', 'minimum': 1, 'maximum': 16384},
                'height': {'type': 'integer', 'minimum': 1, 'maximum': 16384},
                'dpi': {'type': 'integer', 'minimum': 1, 'maximum': 1000},
                'audio_mimetypes': {'type': 'array',
                                    'maxItems': 16,
                                    'items': {'type': 'string', 'minLength': 1, 'maxLength': 128}},
                'video_mimetypes': {'type': 'array',
                                    'maxItems': 16,
                                    'items': {'type': 'string', 'minLength': 1, 'maxLength': 128}},
                'image_mimetypes': {'type': 'array',
                                    'maxItems': 16,
                                    'items': {'type': 'string', 'minLength': 1, 'maxLength': 128}},
                'timezone': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                'name': {'type': 'string', 'minLength': 1, 'maxLength': 256}}}

SONUC_SEMASI = {'type': 'object',
 'additionalProperties': False,
 'required': ['select', 'reply', 'protocol_version', 'unused_parameters'],
 'properties': {'select': {'type': 'string', 'minLength': 1, 'maxLength': 64},
                'reply': {'type': 'string', 'minLength': 1, 'maxLength': 65536},
                'protocol_version': {'type': 'string', 'pattern': '^VERSION_[0-9]+_[0-9]+_[0-9]+$'},
                'unused_parameters': {'type': 'array', 'maxItems': 127, 'items': {'type': 'string'}}}}

BOLUMLER = ['rdp-full', 'versioned']

SINIRLAR = ['screen-size', 'version-number']

UCLAR = ['duplicate-name',
 'no-args',
 'no-version',
 'non-bmp',
 'old-version',
 'optional-fields',
 'server-error',
 'unused-parameter',
 'version-not-first']

KAPSAM = {'rdp-full': "guacd 1.6.0'ın bütün RDP parametreleri.",
 'versioned': 'Sürüm bildiren sunucuya beş alanlı yanıt.',
 'screen-size': '1 ve 16384 geçerli; 0 ve 16385 geçersiz.',
 'version-number': "2147483647'ye kadar sürüm sayısı geçerli; üstü INVALID_INPUT.",
 'duplicate-name': 'Aynı ad iki kez istenirse değer iki kez gönderilir.',
 'no-args': 'Parametre istemeyen sunucu.',
 'no-version': 'Sürüm bildirmeyen eski sunucu 1.0.0 sayılır.',
 'non-bmp': 'Uzunluk Unicode karakter sayısıdır.',
 'old-version': "1.1.0 ad göndermez; 1.0.0 saat dilimi de göndermez; daha yeni sürüm 1.5.0'a iner.",
 'optional-fields': 'Saat dilimi ve ad verilmeyebilir.',
 'server-error': '`args` dışındaki yanıt INVALID_INPUT.',
 'unused-parameter': 'İstenmeyen parametre gönderilmez, adı bildirilir.',
 'version-not-first': 'İlk sırada olmayan sürüm adı sıradan parametre sayılır.'}

ORNEK_GECERLI = 'rdp-basic'

ORNEK_GECERSIZ = 'server-error'

OGRETI = ('El sıkışma bir form doldurmaya benzer: istemci "RDP istiyorum" der (`select`), sunucu boş formu yollar (`args`), '
 'istemci alanları aynı sırayla doldurur (`connect`). Sıra kayarsa parola kullanıcı adı yerine gider; bu yüzden '
 'sıra her zaman sunucunun listesinden alınır.')

KAYNAK = ('Apache Guacamole client, commit ec7a4b46903a1c0867c3ab9d7eccd6c8d58955a1. Kurucu, sahte bir sokete karşı gerçek '
 'Java koduyla çalıştırıldı.')

KAPSANMAYAN = ('Ağ bağlantısı, `ready` yanıtı, mevcut oturuma katılma (connection ID), ekran akışı ve klavye/fare olayları '
 'kapsam dışıdır. guacd tek komutta en çok 8192 bayt kabul eder; daha uzun `connect` iletisi üretilebilir ama '
 'sunucu reddeder.')

BEKLENEN_MD = ('# Önceden belirlenmiş sonuçlar\n'
 '\n'
 "Beklenenler, beceri kodu yazılmadan önce sabit commit'teki özgün sembolün ayrı süreçte çağrılmasıyla alındı "
 '(references/upstream-oracle.py). Aynı betik kayıtlı sonuçları yeniden denetler.\n'
 'Geçersizler sözleşmeye göre INVALID_INPUT, çıkış 2.\n'
 '\n'
 '## upstream\n'
 '\n'
 '- rdp-basic: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- rdp-all-args: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,0.,0.,3.ali,10.p,a;r.o '
 'la,0.,0.,0.,0.,2.24,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,3.nla,5.false,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- screen-min: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,1.1,1.1,1.1;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- screen-max: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,5.16384,5.16384,4.1000;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- version-max: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- version-1-1-0: '
 '{"protocol_version":"VERSION_1_1_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;7.connect,13.VERSION_1_1_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- version-1-0-0: '
 '{"protocol_version":"VERSION_1_0_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,13.VERSION_1_0_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- version-newer: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- version-1-3-0: '
 '{"protocol_version":"VERSION_1_3_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;7.connect,13.VERSION_1_3_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- no-version: '
 '{"protocol_version":"VERSION_1_0_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,1.h,0.;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- version-second: '
 '{"protocol_version":"VERSION_1_0_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,8.10.0.0.5,0.;","select":"6.select,3.rdp;","unused_parameters":["password","port","username"]}\n'
 '- no-args: '
 '{"protocol_version":"VERSION_1_0_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect;","select":"6.select,3.rdp;","unused_parameters":["hostname","password","port","username"]}\n'
 '- duplicate-name: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,4.3389,4.3389;","select":"6.select,3.rdp;","unused_parameters":["hostname","password","username"]}\n'
 '- optional-missing: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
 'la;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- unused: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
 'Şen;7.connect,13.VERSION_1_5_0,1.h,0.,0.,0.;","select":"6.select,3.rdp;","unused_parameters":["Port","pasword"]}\n'
 '- emoji: '
 '{"protocol_version":"VERSION_1_5_0","reply":"4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,5.😀 '
 'Ali;7.connect,13.VERSION_1_5_0,0.,0.,0.,2.ğ😀;","select":"6.select,3.rdp;","unused_parameters":[]}\n'
 '- server-error: {"error":"INVALID_INPUT"}\n'
 '- server-disconnect: {"error":"INVALID_INPUT"}\n'
 '- version-overflow: {"error":"INVALID_INPUT"}\n'
 '- width-zero: {"error":"INVALID_INPUT"}\n'
 '- height-above: {"error":"INVALID_INPUT"}\n'
 '- protocol-upper: {"error":"INVALID_INPUT"}\n'
 '- parameter-number: {"error":"INVALID_INPUT"}\n'
 '- parameters-missing: {"error":"INVALID_INPUT"}\n'
 '- extra-field: {"error":"INVALID_INPUT"}\n')

VEKTORLER = [{'id': 'rdp-basic',
  'case': 'typical',
  'covers': ['versioned'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:rdp-basic'},
 {'id': 'rdp-all-args',
  'case': 'typical',
  'covers': ['rdp-full'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0',
                          'hostname',
                          'port',
                          'timeout',
                          'domain',
                          'username',
                          'password',
                          'width',
                          'height',
                          'dpi',
                          'initial-program',
                          'color-depth',
                          'disable-audio',
                          'enable-printing',
                          'printer-name',
                          'enable-drive',
                          'drive-name',
                          'drive-path',
                          'create-drive-path',
                          'disable-download',
                          'disable-upload',
                          'console',
                          'console-audio',
                          'server-layout',
                          'security',
                          'ignore-cert',
                          'cert-tofu',
                          'cert-fingerprints',
                          'disable-auth',
                          'remote-app',
                          'remote-app-dir',
                          'remote-app-args',
                          'static-channels',
                          'client-name',
                          'enable-wallpaper',
                          'enable-theming',
                          'enable-font-smoothing',
                          'enable-full-window-drag',
                          'enable-desktop-composition',
                          'enable-menu-animations',
                          'disable-bitmap-caching',
                          'disable-offscreen-caching',
                          'disable-glyph-caching',
                          'disable-gfx',
                          'preconnection-id',
                          'preconnection-blob',
                          'timezone',
                          'enable-sftp',
                          'sftp-hostname',
                          'sftp-host-key',
                          'sftp-port',
                          'sftp-timeout',
                          'sftp-username',
                          'sftp-password',
                          'sftp-private-key',
                          'sftp-passphrase',
                          'sftp-public-key',
                          'sftp-directory',
                          'sftp-root-directory',
                          'sftp-server-alive-interval',
                          'sftp-disable-download',
                          'sftp-disable-upload',
                          'recording-path',
                          'recording-name',
                          'recording-exclude-output',
                          'recording-exclude-mouse',
                          'recording-exclude-touch',
                          'recording-include-keys',
                          'create-recording-path',
                          'recording-write-existing',
                          'resize-method',
                          'enable-audio-input',
                          'enable-touch',
                          'read-only',
                          'gateway-hostname',
                          'gateway-port',
                          'gateway-domain',
                          'gateway-username',
                          'gateway-password',
                          'load-balance-info',
                          'disable-copy',
                          'disable-paste',
                          'wol-send-packet',
                          'wol-mac-addr',
                          'wol-broadcast-addr',
                          'wol-udp-port',
                          'wol-wait-time',
                          'force-lossless',
                          'normalize-clipboard'],
            'parameters': {'hostname': '10.0.0.5',
                           'port': '3389',
                           'username': 'ali',
                           'password': 'p,a;r.o la',
                           'security': 'nla',
                           'ignore-cert': 'false',
                           'color-depth': '24'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,0.,0.,3.ali,10.p,a;r.o '
                        'la,0.,0.,0.,0.,2.24,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,3.nla,5.false,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.,0.;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:rdp-all-args'},
 {'id': 'screen-min',
  'case': 'boundary',
  'covers': ['screen-size'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1,
            'height': 1,
            'dpi': 1,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,1.1,1.1,1.1;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:screen-min'},
 {'id': 'screen-max',
  'case': 'boundary',
  'covers': ['screen-size'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 16384,
            'height': 16384,
            'dpi': 1000,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,5.16384,5.16384,4.1000;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:screen-max'},
 {'id': 'version-max',
  'case': 'boundary',
  'covers': ['version-number'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_2147483647_0_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:version-max'},
 {'id': 'version-1-1-0',
  'case': 'edge',
  'covers': ['old-version'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_1_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_1_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;7.connect,13.VERSION_1_1_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
                        'la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:version-1-1-0'},
 {'id': 'version-1-0-0',
  'case': 'edge',
  'covers': ['old-version'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_0_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_0_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,13.VERSION_1_0_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
                        'la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:version-1-0-0'},
 {'id': 'version-newer',
  'case': 'edge',
  'covers': ['old-version'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_6_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:version-newer'},
 {'id': 'version-1-3-0',
  'case': 'edge',
  'covers': ['old-version'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_3_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_3_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;7.connect,13.VERSION_1_3_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
                        'la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:version-1-3-0'},
 {'id': 'no-version',
  'case': 'edge',
  'covers': ['no-version'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['hostname', 'port'],
            'parameters': {'hostname': 'h'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_0_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,1.h,0.;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:no-version'},
 {'id': 'version-second',
  'case': 'edge',
  'covers': ['version-not-first'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['hostname', 'VERSION_1_5_0'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_0_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,8.10.0.0.5,0.;',
               'select': '6.select,3.rdp;',
               'unused_parameters': ['password', 'port', 'username']},
  'oracle': 'upstream:version-second'},
 {'id': 'no-args',
  'case': 'edge',
  'covers': ['no-args', 'unused-parameter'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': [],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_0_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect;',
               'select': '6.select,3.rdp;',
               'unused_parameters': ['hostname', 'password', 'port', 'username']},
  'oracle': 'upstream:no-args'},
 {'id': 'duplicate-name',
  'case': 'edge',
  'covers': ['duplicate-name'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'port', 'port'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,4.3389,4.3389;',
               'select': '6.select,3.rdp;',
               'unused_parameters': ['hostname', 'password', 'username']},
  'oracle': 'upstream:duplicate-name'},
 {'id': 'optional-missing',
  'case': 'edge',
  'covers': ['optional-fields'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg']},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;7.connect,13.VERSION_1_5_0,8.10.0.0.5,4.3389,3.ali,10.p,a;r.o '
                        'la;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:optional-missing'},
 {'id': 'unused',
  'case': 'edge',
  'covers': ['unused-parameter'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': 'h', 'pasword': 'x', 'Port': '1'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,7.Ali '
                        'Şen;7.connect,13.VERSION_1_5_0,1.h,0.,0.,0.;',
               'select': '6.select,3.rdp;',
               'unused_parameters': ['Port', 'pasword']},
  'oracle': 'upstream:unused'},
 {'id': 'emoji',
  'case': 'edge',
  'covers': ['non-bmp'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'password': 'ğ😀'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': '😀 Ali'},
  'expected': {'protocol_version': 'VERSION_1_5_0',
               'reply': '4.size,4.1920,4.1080,2.96;5.audio,9.audio/L16;5.video;5.image,9.image/png,10.image/jpeg;8.timezone,15.Europe/Istanbul;4.name,5.😀 '
                        'Ali;7.connect,13.VERSION_1_5_0,0.,0.,0.,2.ğ😀;',
               'select': '6.select,3.rdp;',
               'unused_parameters': []},
  'oracle': 'upstream:emoji'},
 {'id': 'server-error',
  'case': 'invalid',
  'covers': ['server-error'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'error',
            'arg_names': ['Aborted', '519'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'server-disconnect',
  'case': 'invalid',
  'covers': ['server-error'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'disconnect',
            'arg_names': [],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'version-overflow',
  'case': 'invalid',
  'covers': ['version-number'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_2147483648_0_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'width-zero',
  'case': 'invalid',
  'covers': ['screen-size'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 0,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'height-above',
  'case': 'invalid',
  'covers': ['screen-size'],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 16385,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'protocol-upper',
  'case': 'invalid',
  'covers': [],
  'input': {'protocol': 'RDP',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'parameter-number',
  'case': 'invalid',
  'covers': [],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'port': 3389},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'parameters-missing',
  'case': 'invalid',
  'covers': [],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen'},
  'oracle': 'sozlesme'},
 {'id': 'extra-field',
  'case': 'invalid',
  'covers': [],
  'input': {'protocol': 'rdp',
            'server_opcode': 'args',
            'arg_names': ['VERSION_1_5_0', 'hostname', 'port', 'username', 'password'],
            'parameters': {'hostname': '10.0.0.5', 'port': '3389', 'username': 'ali', 'password': 'p,a;r.o la'},
            'width': 1920,
            'height': 1080,
            'dpi': 96,
            'audio_mimetypes': ['audio/L16'],
            'video_mimetypes': [],
            'image_mimetypes': ['image/png', 'image/jpeg'],
            'timezone': 'Europe/Istanbul',
            'name': 'Ali Şen',
            'host': 'x'},
  'oracle': 'sozlesme'}]

ORACLE_BETIK = ('"""Kaynak kıyası: Apache Guacamole (commit ec7a4b4) GuacamoleParser ve ConfiguredGuacamoleSocket (Java) doğrudan '
 'çağrılır.\n'
 '\n'
 'Çalıştırma (paket kökünden, JDK olan ortamda):\n'
 '    GUACAMOLE_COMMON_SRC=<guacamole-client '
 'ec7a4b46903a1c0867c3ab9d7eccd6c8d58955a1>/guacamole-common/src/main/java \\\\\n'
 '    SLF4J_JAR=slf4j-api-2.0.13.jar python references/upstream-oracle.py\n'
 '"""\n'
 'import base64\n'
 'import json\n'
 'import os\n'
 'import subprocess\n'
 'import sys\n'
 'import tempfile\n'
 'from pathlib import Path\n'
 '\n'
 'HERE = Path(__file__).resolve().parent\n'
 'JAVA = r"""\n'
 'import java.io.*; import java.util.*; import java.nio.charset.StandardCharsets;\n'
 'import org.apache.guacamole.*; import org.apache.guacamole.io.*; import org.apache.guacamole.net.*;\n'
 'import org.apache.guacamole.protocol.*;\n'
 'public class Oracle {\n'
 '    static String d(String s) { return new String(Base64.getDecoder().decode(s), StandardCharsets.UTF_8); }\n'
 '    static String e(String s) { return Base64.getEncoder().encodeToString(s.getBytes(StandardCharsets.UTF_8)); '
 '}\n'
 '    static void out(String k, String v) { System.out.println(k + " " + e(v)); }\n'
 '    static void parse(String message) throws Exception {\n'
 '        GuacamoleParser parser = new GuacamoleParser();\n'
 '        char[] chunk = message.toCharArray();\n'
 '        int offset = 0;  // ReaderGuacamoleReader gibi: komut tamamlanana ya da ilerleme durana dek\n'
 '        while (offset < chunk.length && !parser.hasNext()) {\n'
 '            int n = parser.append(chunk, offset, chunk.length - offset);\n'
 '            if (n == 0) break;\n'
 '            offset += n;\n'
 '        }\n'
 '        if (offset != chunk.length || !parser.hasNext()) throw new Exception("incomplete or trailing");\n'
 '        GuacamoleInstruction i = parser.next();\n'
 '        out("opcode", i.getOpcode());\n'
 '        for (String a : i.getArgs()) out("arg", a);\n'
 '    }\n'
 '    static class Fake implements GuacamoleSocket, GuacamoleReader, GuacamoleWriter {\n'
 '        Deque<GuacamoleInstruction> in = new ArrayDeque<>();\n'
 '        public GuacamoleReader getReader() { return this; }\n'
 '        public GuacamoleWriter getWriter() { return this; }\n'
 '        public void close() { }\n'
 '        public boolean isOpen() { return true; }\n'
 '        public boolean available() { return !in.isEmpty(); }\n'
 '        public char[] read() { return null; }\n'
 '        public GuacamoleInstruction readInstruction() { return in.poll(); }\n'
 '        public void write(char[] c, int o, int l) { throw new UnsupportedOperationException(); }\n'
 '        public void write(char[] c) { throw new UnsupportedOperationException(); }\n'
 '        public void writeInstruction(GuacamoleInstruction i) { out("sent", i.toString()); }\n'
 '    }\n'
 '    public static void main(String[] argv) throws Exception {\n'
 '        GuacamoleConfiguration config = new GuacamoleConfiguration();\n'
 '        GuacamoleClientInformation info = new GuacamoleClientInformation();\n'
 '        List<String> names = new ArrayList<>(); String opcode = null, pending = null;\n'
 '        BufferedReader r = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.US_ASCII));\n'
 '        for (String line; (line = r.readLine()) != null;) {\n'
 '            String[] kv = line.split(" ", 2); String v = d(kv[1]);\n'
 '            switch (kv[0]) {\n'
 '                case "message": parse(v); return;\n'
 '                case "protocol": config.setProtocol(v); break;\n'
 '                case "opcode": opcode = v; break;\n'
 '                case "arg": names.add(v); break;\n'
 '                case "pname": pending = v; break;\n'
 '                case "pvalue": config.setParameter(pending, v); break;\n'
 '                case "width": info.setOptimalScreenWidth(Integer.parseInt(v)); break;\n'
 '                case "height": info.setOptimalScreenHeight(Integer.parseInt(v)); break;\n'
 '                case "dpi": info.setOptimalResolution(Integer.parseInt(v)); break;\n'
 '                case "audio": info.getAudioMimetypes().add(v); break;\n'
 '                case "video": info.getVideoMimetypes().add(v); break;\n'
 '                case "image": info.getImageMimetypes().add(v); break;\n'
 '                case "timezone": info.setTimezone(v); break;\n'
 '                case "name": info.setName(v); break;\n'
 '                default: throw new Exception(kv[0]);\n'
 '            }\n'
 '        }\n'
 '        Fake fake = new Fake();\n'
 '        fake.in.add(new GuacamoleInstruction(opcode, names));\n'
 '        fake.in.add(new GuacamoleInstruction("ready", "$oracle"));\n'
 '        out("version", new ConfiguredGuacamoleSocket(fake, config, info).getProtocolVersion().toString());\n'
 '    }\n'
 '}\n'
 '"""\n'
 '\n'
 '\n'
 'def build(source, jar, target):\n'
 '    (Path(target) / "Oracle.java").write_text(JAVA, encoding="utf-8")\n'
 '    subprocess.run(["javac", "-nowarn", "-encoding", "UTF-8", "-cp", str(jar), "-sourcepath", str(source), '
 '"-d",\n'
 '                    str(target), str(Path(target) / "Oracle.java")], check=True, stderr=subprocess.DEVNULL)\n'
 '    return ["java", "-cp", f"{target}{os.pathsep}{jar}", "Oracle"]\n'
 '\n'
 '\n'
 'def ask(command, fields):\n'
 '    text = "".join(f"{k} {base64.b64encode(v.encode()).decode()}\\n" for k, v in fields)\n'
 '    r = subprocess.run(command, input=text, capture_output=True, text=True)\n'
 '    if r.returncode:\n'
 '        raise ValueError(r.stderr[-400:])\n'
 '    rows = [line.split(" ", 1) for line in r.stdout.splitlines()]\n'
 '    return [(k, base64.b64decode(v).decode()) for k, v in rows]\n'
 '\n'
 '\n'
 'def calc(command, given):\n'
 '    if "message" in given:\n'
 '        rows = ask(command, [("message", given["message"])])\n'
 '        return {"args": [v for k, v in rows if k == "arg"], "opcode": rows[0][1]}\n'
 '    fields = [("protocol", given["protocol"]), ("opcode", given["server_opcode"])]\n'
 '    fields += [("arg", v) for v in given["arg_names"]]\n'
 '    for k, v in given["parameters"].items():\n'
 '        fields += [("pname", k), ("pvalue", v)]\n'
 '    fields += [(k, str(int(given[k]))) for k in ("width", "height", "dpi")]\n'
 '    for key, short in (("audio_mimetypes", "audio"), ("video_mimetypes", "video"), ("image_mimetypes", '
 '"image")):\n'
 '        fields += [(short, v) for v in given[key]]\n'
 '    fields += [(k, given[k]) for k in ("timezone", "name") if k in given]\n'
 '    rows = ask(command, fields)\n'
 '    sent = [v for k, v in rows if k == "sent"]\n'
 "    # Kullanılmayan parametre listesi upstream'de yoktur: sunucunun istemediği adlar, küme farkıyla.\n"
 '    return {"protocol_version": rows[-1][1], "reply": "".join(sent[1:]), "select": sent[0],\n'
 '            "unused_parameters": sorted(set(given["parameters"]) - set(given["arg_names"]))}\n'
 '\n'
 '\n'
 'def main():\n'
 '    source, jar = Path(os.environ["GUACAMOLE_COMMON_SRC"]), Path(os.environ["SLF4J_JAR"])\n'
 '    prefix = HERE / "upstream/guacamole-common/src/main/java"\n'
 '    for path in prefix.rglob("*.java"):\n'
 '        assert path.read_bytes() == (source / path.relative_to(prefix)).read_bytes(), path.name\n'
 '    with tempfile.TemporaryDirectory() as tmp:\n'
 '        command = build(source, jar, tmp)\n'
 '        for v in json.loads((HERE.parent / "tests" / "vectors.json").read_text(encoding="utf-8")):\n'
 '            if v["oracle"]["kind"] == "upstream":\n'
 '                assert calc(command, v["input"]) == v["expected"]["result"], v["id"]\n'
 '                print(v["id"], "ayni")\n'
 '\n'
 '\n'
 'if __name__ == "__main__":\n'
 '    sys.exit(main())\n')
