# nmea-position-parse 0.1.0

GPS/GNSS alıcısının verdiği tek bir NMEA 0183 cümlesinden konumu okur. Ayrıştırma pynmea2 1.19.0 (MIT) ile yapılır. Alıcıya bağlanmaz; cümle girdi olarak verilir.

Girdi: `sentence`; `$` ile başlayan, `*HH` sağlama toplamı taşıyan GGA, GLL ya da RMC cümlesi (en çok 120 karakter, sonda satır sonu olabilir). Sağlama toplamı zorunludur ve denetlenir.

Çıktı: `talker` (ör. GP, GN), `sentence_type`, `fix_valid`, `latitude` ve `longitude` (ondalık derece; güney ve batı eksi; 7 basamağa yuvarlanır), `utc_time` (`SS:DD:ss.mmm`; binde birden sonrası atılır), `utc_date` (yalnız RMC), `altitude_m` ve `satellites` (yalnız GGA). Cümlede olmayan değer `null` olur.

- `fix_valid`: GGA'da kalite 1..5; GLL ve RMC'de durum `A` ve varsa kip `N` değil. RMC'nin seyir durumu alanı (NMEA 4.1) sonucu etkilemez, çünkü birçok alıcı bu alanı hep `V` yazar.
- `fix_valid` false ise enlem, boylam ve yükseklik `null` olur; geçersiz konum 0,0 gibi gösterilmez.
- Geçerli cümlede enlem `ddmm.m…` 90°, boylam `dddmm.m…` 180° sınırındadır, dakika 60'tan küçüktür, yön harfi zorunludur; aksi INVALID_INPUT.
- İki basamaklı yıl 69..99 için 1969..1999, 00..68 için 2000..2068 sayılır.
