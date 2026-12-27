# guacamole-handshake-build 0.1.0

guacd üzerinden RDP, VNC ya da SSH uzak masaüstü oturumu açmak için gönderilecek Apache Guacamole el sıkışma iletilerini hazırlar. Sunucuya bağlanmaz, ileti göndermez.

Girdi: `protocol` (küçük harfle ör. `rdp`, `vnc`, `ssh`), sunucunun yanıtından okunan `server_opcode` ve `arg_names`, bağlantı ayarları `parameters` (ad → metin), ekran `width`, `height` (1..16384) ve `dpi` (1..1000), `audio_mimetypes`, `video_mimetypes`, `image_mimetypes` ve isteğe bağlı `timezone`, `name`.

- `server_opcode` `args` olmalıdır; `error`, `disconnect` ya da başka yanıt INVALID_INPUT verir.
- `connect` değerleri `arg_names` sırasındadır; verilmeyen parametre boş gönderilir.
- İlk ad `VERSION_a_b_c` ise iki tarafın desteklediği küçük sürüm seçilir (en yeni `VERSION_1_5_0`); yoksa `VERSION_1_0_0` sayılır.
- `timezone` 1.1.0 ve sonrası, `name` 1.5.0 ve sonrası sürümde gönderilir; eski sürümde atlanır.

Çıktı: `select` (bağlanınca ilk gönderilecek ileti), `reply` (sunucunun `args` yanıtına karşılık gönderilecek iletiler, sırayla bitişik), `protocol_version` ve `unused_parameters` (sunucunun istemediği, bu yüzden gönderilmeyen adlar; yazım hatasını gösterir).

`reply` parolayı açık metin olarak içerir; gizli tutulmalı ve yalnız korunan bağlantıdan gönderilmelidir.
