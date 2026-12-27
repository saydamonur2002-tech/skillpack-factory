# guacamole-instruction-parse 0.1.0

Apache Guacamole uzak masaüstü protokolünün tek bir komutunu ayrıştırır. guacd sunucusunun RDP, VNC ya da SSH bağlantısı için hangi parametreleri istediğini bildiren `args` yanıtı böyle okunur. Sunucuya bağlanmaz.

Girdi: `message`, tek ve tam bir komut (1..8192 karakter). Biçim: `UZUNLUK.DEĞER` öğeleri virgülle ayrılır, `;` ile biter; ör. `4.args,8.hostname,4.port;`. UZUNLUK değerin Unicode karakter (kod noktası) sayısıdır, 1..5 basamaktır.

Çıktı: `opcode` (ilk öğe) ve `args` (kalanlar, en çok 127).

Eksik komut, `;` sonrasında fazladan karakter, yanlış uzunluk, sayı olmayan önek ve 128'den çok öğe geçersizdir. Boş değer (`0.`) geçerlidir. Uzunluk UTF-16 birimiyle ölçülünce 8192'yi aşan ileti de geçersizdir.
