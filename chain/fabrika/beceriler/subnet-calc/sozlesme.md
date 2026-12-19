# subnet-calc 0.1.0 sözleşmesi

Görev: her satırda IPv4 CIDR yazımından (`a.b.c.d/n`) ağ adresini, yayın adresini, noktalı ağ maskesini, ilk ve son kullanılabilir adresi ve kullanılabilir konak sayısını hesaplar ve altı sabit adlı yeni sütun olarak en sona ekler. Kaynak: RFC 4632 (CIDR yazımı ve önek maskesi), RFC 3021 (/31 noktadan noktaya bağlantılar), RFC 950 (alt ağ maskesi; atıflar bellekten, doğrulanmadı). IETF RFC metinleri herkese açık yayımlanır; kod kopyalanmaz, yalnız aşağıdaki tanım ve formüller kullanılır.

Girdi: `{"table": ortak tablo, "cidr_column": ad}`; iki alan da zorunludur; başka alan yok.

- Zincir: BT hizmetleri sektöründeki IP adres planı (alt ağ) uygulaması; önceki adım `csv-table-read`, sonraki `table-xlsx-write`. Beceri yalnız alt ağ hesabını yapar; adres planının tamamını, çakışma denetimini ya da raporu yapmaz.
- Çıktı SLA sözleşmesi, fatura, garanti belgesi, güvenlik denetimi ya da ağ yapılandırma onayı değildir; yalnız aritmetik alt ağ hesabıdır.
- Kapsam: yalnız IPv4. IPv6 kapsam dışıdır (`:` içeren hücre geçersizdir). Özel/genel adres sınıflandırması ve sınıflı (A/B/C) ağ kapsam dışıdır. Çok noktaya yayın, geri döngü ve ayrılmış aralıklar dahil her IPv4 adresi aynı formülle hesaplanır, özel anlam verilmez. Joker (ters) maske, sonraki/önceki alt ağ, alt ağlara bölme yoktur; kip ya da seçenek alanı yoktur (standart §3).
- Girdi biçimi kararı: adres ve önek tek sütunda CIDR yazımıyla verilir (ayrı adres ve önek sütunu yoktur). Gerekçe: RFC 4632 yazımı ve adres planı tablolarındaki yaygın yazım budur; adres ile önek bir arada tek değerdir, iki sütunda satır kayması ya da eksik önek riski doğar.
- CIDR hücre dilbilgisi (tam eşleşme, hücrenin başında ve sonunda hiçbir ek karakter yok, satır sonu dahil): `sekizli "." sekizli "." sekizli "." sekizli "/" önek`.
  - `sekizli`: `0` ya da `1`–`9` ile başlayan en çok 3 rakam; değeri 0–255. Baştaki sıfırlı sekizli (`00`, `010`, `001`) geçersizdir: sekizlik (taban 8) yorum belirsizliği taşır. 256 ve üstü geçersizdir.
  - `önek`: `0` ya da `1`–`9` ile başlayan en çok 2 rakam; değeri 0–32. Baştaki sıfırlı önek (`/00`, `/08`, `/024`) geçersizdir; 33 ve üstü, işaretli (`/+24`, `/-1`) ve önek yok (`192.168.1.0` ya da `192.168.1.0/`) geçersizdir.
  - Rakam yalnız ASCII `0`–`9`'dur (tam genişlikli ya da başka yazı sistemi rakamı geçersiz). İzinli karakterler yalnız rakam, `.` ve `/`'dir. Boşluk (baş, son, ara), sekme, satır sonu, harf, `:` ve başka her karakter geçersizdir; kırpma ya da Unicode normalizasyonu yapılmaz. Eksik ya da fazla sekizli (`192.168.1/24`, `192.168.1.0.0/24`), boş sekizli (`192.168..1/24`) geçersizdir. Boş hücre (`""`) geçersizdir.
  - Dil kütüphanelerinin adres ayrıştırıcısının sürüme bağlı kabul davranışına dayanılmaz; geçerlilik yalnız bu dilbilgisiyle belirlenir.
- Konak bitleri dolu adres kararı: `192.168.1.77/24` gibi konak bitleri sıfır olmayan adres geçerlidir; ağ adresi maskelenerek hesaplanır. Gerekçe: adres planında arayüz adresi önekiyle birlikte yazılır (RFC 4632 yazımı); geçersiz sayılmaz ve ayrı bir uyarı sütunu yoktur. Girdi hücresi değişmeden kalır.
- Geçersiz hücre kararı: kurala uymayan tek bir CIDR hücresi bütün girdiyi INVALID_INPUT yapar; satır etiketi üretilmez. Gerekçe: beceri denetleyici değil hesaplayıcıdır; bir satırın sessizce boş ya da etiketli çıkması adres planında eksik satırı gözden kaçırır; fabrikanın öteki hesaplayıcılarıyla aynı kuraldır.
- Hesap (yalnız tamsayı; kayan nokta yok): sekizliler a, b, c, d ve önek n için
  - A = a·2^24 + b·2^16 + c·2^8 + d (0 ≤ A ≤ 2^32 − 1).
  - Maske M = 2^32 − 2^(32−n) (en üst n bit 1; n = 0 ise M = 0, n = 32 ise M = 2^32 − 1).
  - Ağ adresi N = A AND M (bit düzeyinde VE). Blok son adresi L = N + 2^(32−n) − 1.
  - 0 ≤ n ≤ 30: `broadcast` = L, `first_host` = N + 1, `last_host` = L − 1, `host_count` = 2^(32−n) − 2.
  - n = 31 (RFC 3021): yayın adresi kavramı yoktur, `broadcast` boş dizgidir (`""`); iki adres de kullanılabilir: `first_host` = N, `last_host` = L = N + 1, `host_count` = `2`.
  - n = 32: tek adres; `broadcast` boş dizgidir (`""`); `first_host` = `last_host` = N = A, `host_count` = `1`.
  - /0 geçerlidir ve aynı formüllerle hesaplanır (`host_count` = 4294967294).
- Boş yayın kararı: /31 ve /32'de `broadcast` hücresi `""` yazılır, son adres tekrarlanmaz; böylece sonraki adım bu adresi yayın adresi sanmaz.
- Adres yazımı (`network`, `broadcast`, `netmask`, `first_host`, `last_host`): 32 bitlik değer x için dört sekizli ⌊x / 2^24⌋ mod 256, ⌊x / 2^16⌋ mod 256, ⌊x / 2^8⌋ mod 256, x mod 256; her biri baştaki sıfırsız ondalık (`0` tek rakam), aralarında `.`; boşluk yok. `netmask` M'nin bu yazımıdır (ör. /20 → `255.255.240.0`).
- `host_count`: ondalıksız, baştaki sıfırsız tam sayı metni; işaret ve nokta yok. En büyük değer 4294967294'tür (10 basamak); 32 tam basamak sınırı aşılamaz. Kesir basamağı yoktur; yuvarlama (ör. `half_up`) hiçbir yerde gerekmez çünkü bütün değerler kesin tamsayıdır.
- Çıkış sütunları: girdi tablosunun bütün sütunları aynı sırayla, değişmeden; en sona sırasıyla sabit adlı `network`, `broadcast`, `netmask`, `first_host`, `last_host`, `host_count`. Satırlar girdi sırasıyla, her girdi satırına bir çıktı satırı.
- Sabit ad kararı: çıkış sütun adları istekte verilmez, sabittir. Gerekçe: istek kısa kalır, `table-xlsx-write` ve sonraki adımlar her zaman aynı başlığı görür. Bu altı addan biri girdi tablosunda varsa (birebir, harf duyarlı) girdi geçersizdir (ortak tabloda sütun adları benzersizdir).
- `cidr_column` JSON dizgisidir, boş değildir ve en az bir boşluk dışı karakter içerir (bütün karakterleri Python `str.isspace()` anlamında boşluk olan ad geçersizdir). Ad kırpılmaz; karşılaştırma birebir ve harf duyarlıdır (`CIDR` ile `cidr` farklıdır). `cidr_column` tabloda vardır.
- Yinelenen anahtar: aynı CIDR değeri ya da aynı ağa düşen farklı yazımlar birden çok satırda geçebilir; her satır ayrı hesaplanır, birleştirilmez, yinelenme ve alt ağ çakışması denetlenmez.
- Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır. Her hücre JSON dizgisidir (sayı, `null` ya da başka tür INVALID_INPUT).
- Satırsız tablo: yalnız altı sütun adı eklenir, `rows` boş kalır. Satır olmasa da `cidr_column` ve ad çakışması kuralları doğrulanır.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Yinelenen JSON anahtarı standart gereği `INVALID_JSON` olur.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0. Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam değişkeni kullanılmaz.
- Örnek adresler yalnız RFC 5737 belgeleme aralıklarından (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) ve RFC 1918 özel aralıklarından (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16) seçilmiştir; kimlikler uydurmadır.

Örnek 1 (tipik ve sınır önekleri):

Girdi:
`{"table":{"columns":["site","cidr"],"rows":[["SB-11","192.168.1.0/24"],["SB-12","192.168.1.77/24"],["SB-13","203.0.113.9/30"],["SB-14","198.51.100.7/31"],["SB-15","192.0.2.44/32"],["SB-16","10.20.30.40/8"],["SB-17","172.16.200.130/20"]]},"cidr_column":"cidr"}`

Elle hesap:
- SB-11 (/24): M = 255.255.255.0; son sekizli 0 AND 0 = 0 → N = 192.168.1.0; blok 2^8 = 256 adres → L = 192.168.1.255; ilk 192.168.1.1, son 192.168.1.254; konak 256 − 2 = 254.
- SB-12 (/24, konak bitleri dolu): 77 AND 0 = 0 → N = 192.168.1.0; sonuç SB-11 ile aynıdır, girdi hücresi `192.168.1.77/24` olarak kalır.
- SB-13 (/30): M son sekizlisi 256 − 4 = 252; 9 = 00001001, 252 = 11111100, VE = 00001000 = 8 → N = 203.0.113.8; L = 8 + 3 = 11 → 203.0.113.11; ilk .9, son .10; konak 4 − 2 = 2.
- SB-14 (/31): M son sekizlisi 254; 7 AND 254 = 6 → N = 198.51.100.6; yayın yok (`""`); ilk = N = .6, son = N + 1 = .7; konak 2.
- SB-15 (/32): M = 255.255.255.255; N = 192.0.2.44; yayın yok (`""`); ilk = son = 192.0.2.44; konak 1.
- SB-16 (/8): M = 255.0.0.0; N = 10.0.0.0; blok 2^24 = 16777216 → L = 10.255.255.255; ilk 10.0.0.1, son 10.255.255.254; konak 16777216 − 2 = 16777214.
- SB-17 (/20, sekizli sınırını kesen): M üçüncü sekizlisi 256 − 16 = 240; 200 = 11001000, 240 = 11110000, VE = 11000000 = 192 → N = 172.16.192.0; blok 2^12 = 4096 adres, üçüncü sekizlide 16 → L = 172.16.207.255 (192 + 15 = 207); ilk 172.16.192.1, son 172.16.207.254; konak 4096 − 2 = 4094.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["site","cidr","network","broadcast","netmask","first_host","last_host","host_count"],"rows":[["SB-11","192.168.1.0/24","192.168.1.0","192.168.1.255","255.255.255.0","192.168.1.1","192.168.1.254","254"],["SB-12","192.168.1.77/24","192.168.1.0","192.168.1.255","255.255.255.0","192.168.1.1","192.168.1.254","254"],["SB-13","203.0.113.9/30","203.0.113.8","203.0.113.11","255.255.255.252","203.0.113.9","203.0.113.10","2"],["SB-14","198.51.100.7/31","198.51.100.6","","255.255.255.254","198.51.100.6","198.51.100.7","2"],["SB-15","192.0.2.44/32","192.0.2.44","","255.255.255.255","192.0.2.44","192.0.2.44","1"],["SB-16","10.20.30.40/8","10.0.0.0","10.255.255.255","255.0.0.0","10.0.0.1","10.255.255.254","16777214"],["SB-17","172.16.200.130/20","172.16.192.0","172.16.207.255","255.255.240.0","172.16.192.1","172.16.207.254","4094"]]}}}`

Örnek 2 (satırsız tablo):

Girdi:
`{"table":{"columns":["site","cidr"],"rows":[]},"cidr_column":"cidr"}`

Çıktı:
`{"ok":true,"result":{"table":{"columns":["site","cidr","network","broadcast","netmask","first_host","last_host","host_count"],"rows":[]}}}`

Örnek 3 (baştaki sıfırlı sekizli, geçersiz):

Girdi:
`{"table":{"columns":["site","cidr"],"rows":[["SB-11","192.168.1.0/24"],["SB-18","192.168.010.0/24"]]},"cidr_column":"cidr"}`

Çıktı: SB-18'de üçüncü sekizli `010` baştaki sıfırlıdır; tek geçersiz hücre bütün girdiyi geçersiz yapar (SB-11 geçerli olsa da) → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 4 (256 sekizli, geçersiz):

Girdi:
`{"table":{"columns":["site","cidr"],"rows":[["SB-19","192.168.256.0/24"]]},"cidr_column":"cidr"}`

Çıktı: üçüncü sekizli 256 > 255 → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 5 (öteki geçersiz durumlar): Örnek 1'in tablosunda tek bir `cidr` hücresi `192.168.1.0/33`, `192.168.1.0/024`, `192.168.1.0`, ` 192.168.1.0/24` (baştaki boşluk) ya da `""` olursa; `cidr_column` `"CIDR"` olursa (harf duyarlı, tabloda yok); girdi tablosunda `network` adlı sütun varsa; ya da istekte fazladan bir alan varsa → `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
