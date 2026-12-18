from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "subnet-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute network, broadcast, netmask, first and last usable host and usable host count from an IPv4 "
            "CIDR column of the shared table, with RFC 3021 handling of /31 and /32. Use it for IP address plans.")
GOVDE = (
    "Her satırda IPv4 CIDR yazımından (`a.b.c.d/n`) ağ adresini, yayın adresini, noktalı ağ maskesini, ilk ve son "
    "kullanılabilir adresi ve kullanılabilir konak sayısını hesaplar ve altı sabit adlı yeni sütun olarak en sona "
    "ekler: `network`, `broadcast`, `netmask`, `first_host`, `last_host`, `host_count`. Kaynak: RFC 4632 (CIDR "
    "yazımı ve önek maskesi), RFC 3021 (/31), RFC 950 (alt ağ maskesi). Yalnız IPv4; özel/genel sınıflandırma, "
    "sınıflı ağ, joker maske, alt ağlara bölme ve çakışma denetimi yoktur. Çıktı ağ yapılandırma onayı değildir; "
    "yalnız aritmetik alt ağ hesabıdır.\n\n"
    "Girdi: `table` ve `cidr_column`; ikisi zorunludur, başka alan yoktur.\n\n"
    "- Hücre dilbilgisi (tam eşleşme): `sekizli.sekizli.sekizli.sekizli/önek`. Sekizli `0` ya da `1`–`9` ile "
    "başlayan en çok 3 ASCII rakam, değeri 0–255; önek `0` ya da `1`–`9` ile başlayan en çok 2 ASCII rakam, değeri "
    "0–32. Baştaki sıfır (`010`, `/08`), işaret, boşluk, sekme, satır sonu, `:`, harf, ASCII dışı rakam, eksik ya da "
    "fazla sekizli, boş sekizli, önek yokluğu ve boş hücre geçersizdir; kırpma ve Unicode normalizasyonu yoktur.\n"
    "- Hesap yalnız tamsayıyla: A = a·2^24 + b·2^16 + c·2^8 + d; M = 2^32 − 2^(32−n); N = A AND M; "
    "L = N + 2^(32−n) − 1. n ≤ 30: yayın L, ilk N + 1, son L − 1, konak 2^(32−n) − 2. n = 31: yayın `\"\"`, ilk N, "
    "son N + 1, konak 2. n = 32: yayın `\"\"`, ilk = son = N, konak 1. /0 geçerlidir (konak 4294967294).\n"
    "- Konak bitleri dolu adres (`192.168.1.77/24`) geçerlidir; ağ adresi maskelenerek bulunur, girdi hücresi "
    "değişmez. Çok noktaya yayın, geri döngü ve ayrılmış aralıklar aynı formülle hesaplanır.\n"
    "- Adresler baştaki sıfırsız ondalık sekizlilerle noktalı yazılır; `host_count` baştaki sıfırsız tam sayı "
    "metnidir.\n"
    "- Girdi sütunları aynı sırayla ve değişmeden kalır, altı sütun en sona eklenir; satırlar girdi sırasıyla. "
    "Yinelenen ya da çakışan CIDR satırları ayrı ayrı hesaplanır.\n\n"
    "Önkoşullar: `cidr_column` boş değildir, en az bir boşluk dışı karakter taşır (`str.isspace()`), kırpılmaz, "
    "harf duyarlı olarak tabloda vardır. Altı sabit addan biri girdi tablosunda birebir varsa girdi geçersizdir. "
    "Her satır başlık genişliğindedir; her hücre metindir; adı geçmeyen sütunlar denetlenmez ve aynen kopyalanır. "
    "Kurala uymayan tek bir CIDR hücresi bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız altı sütun adı "
    "eklenir; `cidr_column` ve ad çakışması kuralları yine doğrulanır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "cidr_column"],
    "description": "Adres planı tablosu ve IPv4 CIDR değerlerini taşıyan sütunun adı.",
    "properties": {"table": TABLO, "cidr_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["aligned-address", "host-bits-set"]
SINIRLAR = ["address-range", "cidr-column-name", "no-rows", "octet-range", "prefix-31", "prefix-32",
            "prefix-range"]
UCLAR = ["ascii-digits", "duplicate-rows", "exact-names", "grammar-shape", "ipv4-only", "leading-zero", "no-trim",
         "octet-crossing", "other-columns-copied", "output-name-collision", "reserved-ranges"]
KAPSAM = {
    "aligned-address": "Konak bitleri sıfır ağ adresleri (/12, /16, /22, /24); adı geçmeyen sütun aynen taşınır.",
    "host-bits-set": "Konak bitleri dolu arayüz adresleri (/12, /23, /25, /27) maskelenir; hücre değişmez.",
    "prefix-range": "/0 ve /32 geçerli; /33 ve /-1 INVALID_INPUT.",
    "prefix-31": "/30 yayın adresli (konak 2) ile /31 yayınsız (ilk N, son N + 1, konak 2) ayrımı.",
    "prefix-32": "/32 tek adres (yayın boş, ilk = son = N, konak 1) ile hemen dışı /31.",
    "address-range": "En küçük 0.0.0.0 ve en büyük 255.255.255.255 adres /0, /1, /30, /31, /32 ile.",
    "octet-range": "Her konumda 0 ve 255 sekizli geçerli; 256 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız altı sütun adı eklenir; bilinmeyen `cidr_column` ve ad çakışması satırsız "
               "da INVALID_INPUT.",
    "cidr-column-name": "Yalnız boşluktan (ASCII boşluk ya da U+00A0) oluşan ad, sütun tabloda olsa da "
                        "INVALID_INPUT; baştaki boşluklu ` cidr` kırpılmaz ve geçerli.",
    "octet-crossing": "Sekizli sınırını kesen önekler (/3, /9, /17, /21, /26).",
    "reserved-ranges": "Geri döngü, bağlantı yerel, çok noktaya yayın ve ayrılmış aralık aynı formülle.",
    "duplicate-rows": "Aynı CIDR iki kez, aynı ağa düşen farklı yazım ve çakışan /23 ayrı ayrı hesaplanır.",
    "other-columns-copied": "CIDR sütunu ilk sütunken diğer sütunlardaki geçersiz görünen hücreler aynen kalır.",
    "exact-names": "`CIDR` ile `cidr` ayrı sütunlar, `Network` sabit adla çakışmaz; `CIDR` tabloda yoksa "
                   "INVALID_INPUT.",
    "output-name-collision": "Tabloda `network` ya da `host_count` sütunu varsa INVALID_INPUT.",
    "leading-zero": "Baştaki sıfırlı sekizli `010` ve önek `/08` INVALID_INPUT.",
    "no-trim": "Baştaki boşluk ve sondaki satır sonu kırpılmaz, INVALID_INPUT.",
    "ipv4-only": "`:` içeren IPv6 hücresi INVALID_INPUT.",
    "ascii-digits": "Tam genişlikli rakam (U+FF11) INVALID_INPUT.",
    "grammar-shape": "Eksik sekizli, önek yokluğu, işaretli önek ve boş hücre INVALID_INPUT.",
}
ORNEK_GECERLI = "typical-prefixes"
ORNEK_GECERSIZ = "octet-leading-zero"
OGRETI = ("Adres 32 bitlik tamsayıya çevrilir, önekten maske kurulur ve ağ adresi bit düzeyinde VE ile bulunur; "
          "blok 2^(32−n) adrestir. /30'a kadar ilk ve son adres ağ ve yayın için ayrılır; /31'de iki adres de "
          "kullanılır ve yayın yoktur; /32 tek adrestir. Hücre dilbilgisine uymayan tek bir CIDR bütün girdiyi "
          "geçersiz kılar.")
KAYNAK = ("CIDR yazımı ve önek maskesi: RFC 4632 §3.1; /31 noktadan noktaya bağlantı: RFC 3021; alt ağ maskesi: "
          "RFC 950 (atıflar sözleşmedeki gibi, bellekten). Beklenen sonuçlar beceri koşusundan önce sözleşmedeki "
          "formüllerle elle (ikili VE ve 2'nin kuvvetleri) hesaplandı; ayrıca yalnız aritmetik denetimi için "
          "sözleşme formüllerini tamsayıyla uygulayan küçük bir betikle ve Python `ipaddress.IPv4Network` ile "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır için A = a·2^24 + b·2^16 + c·2^8 + d, M = 2^32 − 2^(32−n), N = A AND M,
L = N + 2^(32−n) − 1. Önek sekizli sınırındaysa maske sekizlileri 255 ya da 0; değilse kesilen sekizlide
256 − 2^k (k = o sekizlide kalan konak biti) ve VE işlemi o sekizlide ikili yapılır. Çıkış sütunları sırasıyla
network, broadcast, netmask, first_host, last_host, host_count.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Yinelenen JSON anahtarı vektör nesnesiyle yazılamaz (sözleşmeye göre `INVALID_JSON`); vektör yok.
- Bu becerinin tam sayı alanı yoktur; JSON `2.0` gibi tam sayı biçimi tuzağı uygulanmaz.
- Sözleşme, adı geçmeyen sütun başlıklarının yalnız boşluk olup olamayacağını söylemiyor; bu nokta sınanmadı.

## typical-prefixes
Sözleşme Örnek 1, ayrıca hesaplandı.
- SB-11 192.168.1.0/24: M 255.255.255.0; 0 AND 0 = 0 → N 192.168.1.0; L = N + 255 → .255; ilk .1, son .254;
  2^8 − 2 = 254.
- SB-12 192.168.1.77/24: 77 AND 0 = 0 → SB-11 ile aynı; hücre değişmez.
- SB-13 203.0.113.9/30: maske son sekizli 256 − 4 = 252; 00001001 AND 11111100 = 00001000 = 8 → N .8; L .11;
  ilk .9, son .10; 4 − 2 = 2.
- SB-14 198.51.100.7/31: 254; 00000111 AND 11111110 = 6 → N .6; yayın ""; ilk .6, son .7; 2.
- SB-15 192.0.2.44/32: N = A; yayın ""; ilk = son = 192.0.2.44; 1.
- SB-16 10.20.30.40/8: N 10.0.0.0; L 10.255.255.255; ilk 10.0.0.1, son 10.255.255.254; 2^24 − 2 = 16777214.
- SB-17 172.16.200.130/20: üçüncü sekizli maske 240; 11001000 AND 11110000 = 11000000 = 192 → N 172.16.192.0;
  blok üçüncü sekizlide 16 → L 172.16.207.255; ilk .192.1, son .207.254; 2^12 − 2 = 4094.

## aligned-address
- 10.0.0.0/16: M 255.255.0.0; L 10.0.255.255; ilk 10.0.0.1, son 10.0.255.254; 2^16 − 2 = 65534.
- 172.16.0.0/12: ikinci sekizli maske 256 − 16 = 240 → M 255.240.0.0; 16 AND 240 = 16; blok ikinci sekizlide 16
  → L 172.31.255.255; ilk 172.16.0.1, son 172.31.255.254; 2^20 − 2 = 1048574.
- 192.168.100.0/22: üçüncü sekizli maske 256 − 4 = 252; 100 = 01100100, VE 11111100 = 01100100 = 100; L üçüncü
  sekizli 103 → 192.168.103.255; ilk 192.168.100.1, son 192.168.103.254; 2^10 − 2 = 1022.
- 198.51.100.0/24: L .255; ilk .1, son .254; 254.
`not` sütunundaki `abc`, boş, `x`, `-` denetlenmez, aynen kalır.

## host-bits-set
- 172.31.255.255/12: 31 = 00011111 AND 11110000 = 00010000 = 16 → N 172.16.0.0; L 172.31.255.255;
  ilk 172.16.0.1, son 172.31.255.254; 1048574.
- 10.1.2.3/27: son sekizli maske 256 − 32 = 224; 3 AND 224 = 0 → N 10.1.2.0; L .31; ilk .1, son .30; 32 − 2 = 30.
- 192.168.5.130/25: maske 128; 130 = 10000010 AND 10000000 = 128 → N .128; L .255; ilk .129, son .254;
  128 − 2 = 126.
- 203.0.113.9/23: üçüncü sekizli maske 254; 113 = 01110001 AND 11111110 = 01110000 = 112 → N 203.0.112.0;
  L 203.0.113.255; ilk 203.0.112.1, son 203.0.113.254; 2^9 − 2 = 510.

## prefix-range
/0: M = 2^32 − 2^32 = 0 → 0.0.0.0; N = 0 → 0.0.0.0; L = 2^32 − 1 → 255.255.255.255; ilk 0.0.0.1, son
255.255.255.254; 2^32 − 2 = 4294967294. 0.0.0.0/0 ve 192.168.1.1/0 aynı sonucu verir.
/33 ve /-1 dilbilgisi ya da 0–32 aralığı dışında → INVALID_INPUT.

## address-range
- 255.255.255.255/0 → /0 sonucu.
- 255.255.255.255/1: M 128.0.0.0; 255 AND 128 = 128 → N 128.0.0.0; L = 2^31 + 2^31 − 1 → 255.255.255.255;
  ilk 128.0.0.1, son 255.255.255.254; 2^31 − 2 = 2147483646.
- 0.0.0.0/1: N 0.0.0.0; L = 2^31 − 1 → 127.255.255.255; ilk 0.0.0.1, son 127.255.255.254; 2147483646.

## prefix-32
- 192.0.2.44/32, 0.0.0.0/32, 255.255.255.255/32: M 255.255.255.255; N = A; yayın ""; ilk = son = N; 1.

## prefix-31
/31 (maske 255.255.255.254, yayın "", ilk N, son N + 1, konak 2):
- 198.51.100.7/31 ve 198.51.100.6/31 → N .6, son .7.
- 0.0.0.0/31 → ilk 0.0.0.0, son 0.0.0.1.
- 255.255.255.255/31: 255 AND 254 = 254 → ilk 255.255.255.254, son 255.255.255.255.
/30 (maske 255.255.255.252, yayın L, ilk N + 1, son L − 1, konak 2):
- 203.0.113.9/30 → N .8, yayın .11, ilk .9, son .10.
- 0.0.0.0/30 → N 0.0.0.0, yayın 0.0.0.3, ilk 0.0.0.1, son 0.0.0.2.
- 255.255.255.255/30: 255 AND 252 = 252 → N 255.255.255.252, yayın 255.255.255.255, ilk .253, son .254.

## octet-range
- 255.0.255.0/16: M 255.255.0.0 → N 255.0.0.0; L 255.0.255.255; ilk 255.0.0.1, son 255.0.255.254; 65534.
- 10.255.0.255/24: 255 AND 0 = 0 → N 10.255.0.0; L 10.255.0.255; ilk .1, son .254; 254.
- 0.255.255.0/8: N 0.0.0.0; L 0.255.255.255; ilk 0.0.0.1, son 0.255.255.254; 16777214.
256 > 255 → INVALID_INPUT.

## no-rows
columns [site, cidr], rows [] → altı sütun eklenir, rows []. Satırsızken bilinmeyen `cidr_column` ve tabloda
`host_count` sütunu → INVALID_INPUT.

## cidr-column-name
columns [cidr, " cidr"], `cidr_column` " cidr" (baştaki boşluk, kırpılmaz): " cidr" hücresi 192.168.1.77/24 →
192.168.1.0, 192.168.1.255, 255.255.255.0, 192.168.1.1, 192.168.1.254, 254. `cidr` sütunundaki `bad`
denetlenmez. Yalnız boşluk "   " ve yalnız U+00A0 adlar (`str.isspace()` doğru) tabloda olsa da INVALID_INPUT.

## octet-crossing
- 172.200.1.1/9: ikinci sekizli maske 128; 200 = 11001000 AND 10000000 = 128 → N 172.128.0.0; blok 2^23 →
  L 172.255.255.255; ilk 172.128.0.1, son 172.255.255.254; 2^23 − 2 = 8388606.
- 10.1.200.5/17: üçüncü sekizli maske 128; 200 AND 128 = 128 → N 10.1.128.0; L 10.1.255.255; ilk 10.1.128.1,
  son 10.1.255.254; 2^15 − 2 = 32766.
- 10.10.10.200/26: son sekizli maske 192; 11001000 AND 11000000 = 11000000 = 192 → N .192; L .255; ilk .193,
  son .254; 64 − 2 = 62.
- 203.0.113.9/3: ilk sekizli maske 224; 203 = 11001011 AND 11100000 = 11000000 = 192 → N 192.0.0.0; blok ilk
  sekizlide 32 → L 223.255.255.255; ilk 192.0.0.1, son 223.255.255.254; 2^29 − 2 = 536870910.
- 192.168.13.77/21: üçüncü sekizli maske 248; 13 = 00001101 AND 11111000 = 00001000 = 8 → N 192.168.8.0;
  L üçüncü 8 + 7 = 15 → 192.168.15.255; ilk 192.168.8.1, son 192.168.15.254; 2^11 − 2 = 2046.

## reserved-ranges
- 127.0.0.1/8 → 127.0.0.0, 127.255.255.255, 255.0.0.0, 127.0.0.1, 127.255.255.254, 16777214.
- 224.0.0.251/4: maske 240; 224 = 11100000 AND 11110000 = 224 → N 224.0.0.0; blok ilk sekizlide 16 →
  L 239.255.255.255; ilk 224.0.0.1, son 239.255.255.254; 2^28 − 2 = 268435454.
- 169.254.10.20/16 → 169.254.0.0, 169.254.255.255, 255.255.0.0, 169.254.0.1, 169.254.255.254, 65534.
- 240.0.0.1/4: 240 AND 240 = 240 → N 240.0.0.0; L 255.255.255.255; ilk 240.0.0.1, son 255.255.255.254; 268435454.

## duplicate-rows
- 192.168.1.0/24 (iki kez) ve 192.168.1.200/24 → 192.168.1.0, 192.168.1.255, 255.255.255.0, .1, .254, 254.
- 192.168.0.0/23 (öncekilerle çakışır, denetlenmez): üçüncü sekizli maske 254; 0 AND 254 = 0 → N 192.168.0.0;
  L 192.168.1.255; ilk 192.168.0.1, son 192.168.1.254; 510.

## other-columns-copied
columns [cidr, not, n2]; CIDR sütunu ilk sütun, altı sütun yine en sona.
- 192.168.1.0/24 → /24 sonucu; `abc` ve ` 10.0.0.0/33 ` aynen kalır.
- 10.0.0.1/32 → 10.0.0.1, "", 255.255.255.255, 10.0.0.1, 10.0.0.1, 1; boş hücre ve `2001:db8::1` aynen kalır.

## exact-names
columns [CIDR, cidr, Network], `cidr_column` CIDR: 10.0.0.0/8 → 10.0.0.0, 10.255.255.255, 255.0.0.0, 10.0.0.1,
10.255.255.254, 16777214. `cidr` sütunundaki 192.168.1.0/33 denetlenmez; `Network` sabit `network` ile
birebir aynı değildir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, sutun="cidr": {"table": tablo, "cidr_column": sutun}  # noqa: E731
CIK = ["network", "broadcast", "netmask", "first_host", "last_host", "host_count"]
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar + CIK, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SC = ["site", "cidr"]
TEK = lambda hucre: B(T(SC, [["SB-11", "192.168.1.0/24"], ["SB-90", hucre]]))  # noqa: E731

R24_1 = ["192.168.1.0", "192.168.1.255", "255.255.255.0", "192.168.1.1", "192.168.1.254", "254"]
R0 = ["0.0.0.0", "255.255.255.255", "0.0.0.0", "0.0.0.1", "255.255.255.254", "4294967294"]
R31_P = ["198.51.100.6", "", "255.255.255.254", "198.51.100.6", "198.51.100.7", "2"]

ORNEK1 = [["SB-11", "192.168.1.0/24"], ["SB-12", "192.168.1.77/24"], ["SB-13", "203.0.113.9/30"],
          ["SB-14", "198.51.100.7/31"], ["SB-15", "192.0.2.44/32"], ["SB-16", "10.20.30.40/8"],
          ["SB-17", "172.16.200.130/20"]]
ORNEK1_S = [R24_1, R24_1,
            ["203.0.113.8", "203.0.113.11", "255.255.255.252", "203.0.113.9", "203.0.113.10", "2"],
            R31_P,
            ["192.0.2.44", "", "255.255.255.255", "192.0.2.44", "192.0.2.44", "1"],
            ["10.0.0.0", "10.255.255.255", "255.0.0.0", "10.0.0.1", "10.255.255.254", "16777214"],
            ["172.16.192.0", "172.16.207.255", "255.255.240.0", "172.16.192.1", "172.16.207.254", "4094"]]
HIZALI = [["AA-01", "10.0.0.0/16", "abc"], ["AA-02", "172.16.0.0/12", ""], ["AA-03", "192.168.100.0/22", "x"],
          ["AA-04", "198.51.100.0/24", "-"]]
HIZALI_S = [["10.0.0.0", "10.0.255.255", "255.255.0.0", "10.0.0.1", "10.0.255.254", "65534"],
            ["172.16.0.0", "172.31.255.255", "255.240.0.0", "172.16.0.1", "172.31.255.254", "1048574"],
            ["192.168.100.0", "192.168.103.255", "255.255.252.0", "192.168.100.1", "192.168.103.254", "1022"],
            ["198.51.100.0", "198.51.100.255", "255.255.255.0", "198.51.100.1", "198.51.100.254", "254"]]
KONAK = [["HB-01", "172.31.255.255/12"], ["HB-02", "10.1.2.3/27"], ["HB-03", "192.168.5.130/25"],
         ["HB-04", "203.0.113.9/23"]]
KONAK_S = [["172.16.0.0", "172.31.255.255", "255.240.0.0", "172.16.0.1", "172.31.255.254", "1048574"],
           ["10.1.2.0", "10.1.2.31", "255.255.255.224", "10.1.2.1", "10.1.2.30", "30"],
           ["192.168.5.128", "192.168.5.255", "255.255.255.128", "192.168.5.129", "192.168.5.254", "126"],
           ["203.0.112.0", "203.0.113.255", "255.255.254.0", "203.0.112.1", "203.0.113.254", "510"]]
SIFIR = [["PZ-01", "0.0.0.0/0"], ["PZ-02", "192.168.1.1/0"]]
UC = [["AR-01", "255.255.255.255/0"], ["AR-02", "255.255.255.255/1"], ["AR-03", "0.0.0.0/1"]]
UC_S = [R0, ["128.0.0.0", "255.255.255.255", "128.0.0.0", "128.0.0.1", "255.255.255.254", "2147483646"],
        ["0.0.0.0", "127.255.255.255", "128.0.0.0", "0.0.0.1", "127.255.255.254", "2147483646"]]
TEKIL = [["S-01", "192.0.2.44/32"], ["S-02", "0.0.0.0/32"], ["S-03", "255.255.255.255/32"]]
TEKIL_S = [["192.0.2.44", "", "255.255.255.255", "192.0.2.44", "192.0.2.44", "1"],
           ["0.0.0.0", "", "255.255.255.255", "0.0.0.0", "0.0.0.0", "1"],
           ["255.255.255.255", "", "255.255.255.255", "255.255.255.255", "255.255.255.255", "1"]]
NOKTA = [["P-01", "198.51.100.7/31"], ["P-02", "198.51.100.6/31"], ["P-03", "0.0.0.0/31"],
         ["P-04", "255.255.255.255/31"]]
NOKTA_S = [R31_P, R31_P, ["0.0.0.0", "", "255.255.255.254", "0.0.0.0", "0.0.0.1", "2"],
           ["255.255.255.254", "", "255.255.255.254", "255.255.255.254", "255.255.255.255", "2"]]
OTUZ = [["Q-01", "203.0.113.9/30"], ["Q-02", "0.0.0.0/30"], ["Q-03", "255.255.255.255/30"]]
OTUZ_S = [["203.0.113.8", "203.0.113.11", "255.255.255.252", "203.0.113.9", "203.0.113.10", "2"],
          ["0.0.0.0", "0.0.0.3", "255.255.255.252", "0.0.0.1", "0.0.0.2", "2"],
          ["255.255.255.252", "255.255.255.255", "255.255.255.252", "255.255.255.253", "255.255.255.254", "2"]]
SEKIZLI = [["O-01", "255.0.255.0/16"], ["O-02", "10.255.0.255/24"], ["O-03", "0.255.255.0/8"]]
SEKIZLI_S = [["255.0.0.0", "255.0.255.255", "255.255.0.0", "255.0.0.1", "255.0.255.254", "65534"],
             ["10.255.0.0", "10.255.0.255", "255.255.255.0", "10.255.0.1", "10.255.0.254", "254"],
             ["0.0.0.0", "0.255.255.255", "255.0.0.0", "0.0.0.1", "0.255.255.254", "16777214"]]
KESEN = [["X-01", "172.200.1.1/9"], ["X-02", "10.1.200.5/17"], ["X-03", "10.10.10.200/26"],
         ["X-04", "203.0.113.9/3"], ["X-05", "192.168.13.77/21"]]
KESEN_S = [["172.128.0.0", "172.255.255.255", "255.128.0.0", "172.128.0.1", "172.255.255.254", "8388606"],
           ["10.1.128.0", "10.1.255.255", "255.255.128.0", "10.1.128.1", "10.1.255.254", "32766"],
           ["10.10.10.192", "10.10.10.255", "255.255.255.192", "10.10.10.193", "10.10.10.254", "62"],
           ["192.0.0.0", "223.255.255.255", "224.0.0.0", "192.0.0.1", "223.255.255.254", "536870910"],
           ["192.168.8.0", "192.168.15.255", "255.255.248.0", "192.168.8.1", "192.168.15.254", "2046"]]
AYRILMIS = [["R-01", "127.0.0.1/8"], ["R-02", "224.0.0.251/4"], ["R-03", "169.254.10.20/16"],
            ["R-04", "240.0.0.1/4"]]
AYRILMIS_S = [["127.0.0.0", "127.255.255.255", "255.0.0.0", "127.0.0.1", "127.255.255.254", "16777214"],
              ["224.0.0.0", "239.255.255.255", "240.0.0.0", "224.0.0.1", "239.255.255.254", "268435454"],
              ["169.254.0.0", "169.254.255.255", "255.255.0.0", "169.254.0.1", "169.254.255.254", "65534"],
              ["240.0.0.0", "255.255.255.255", "240.0.0.0", "240.0.0.1", "255.255.255.254", "268435454"]]
YINELENEN = [["D-01", "192.168.1.0/24"], ["D-02", "192.168.1.0/24"], ["D-03", "192.168.1.200/24"],
             ["D-04", "192.168.0.0/23"]]
YINELENEN_S = [R24_1, R24_1, R24_1,
               ["192.168.0.0", "192.168.1.255", "255.255.254.0", "192.168.0.1", "192.168.1.254", "510"]]
DIGER = [["192.168.1.0/24", "abc", " 10.0.0.0/33 "], ["10.0.0.1/32", "", "2001:db8::1"]]
DIGER_S = [R24_1, ["10.0.0.1", "", "255.255.255.255", "10.0.0.1", "10.0.0.1", "1"]]
R8_10 = ["10.0.0.0", "10.255.255.255", "255.0.0.0", "10.0.0.1", "10.255.255.254", "16777214"]

VEKTORLER = [
    # girdi sınıfları
    {"id": "typical-prefixes", "case": "typical", "covers": ["aligned-address", "host-bits-set"],
     "oracle": "typical-prefixes", "input": B(T(SC, ORNEK1)), "expected": SONUC(SC, EK(ORNEK1, ORNEK1_S))},
    {"id": "aligned-address", "case": "typical", "covers": ["aligned-address"], "oracle": "aligned-address",
     "input": B(T(["site", "cidr", "not"], HIZALI)),
     "expected": SONUC(["site", "cidr", "not"], EK(HIZALI, HIZALI_S))},
    {"id": "host-bits-set", "case": "typical", "covers": ["host-bits-set"], "oracle": "host-bits-set",
     "input": B(T(SC, KONAK)), "expected": SONUC(SC, EK(KONAK, KONAK_S))},
    # sınırlar
    {"id": "prefix-zero", "case": "boundary", "covers": ["address-range", "prefix-range"], "oracle": "prefix-range",
     "input": B(T(SC, SIFIR)), "expected": SONUC(SC, EK(SIFIR, [R0, R0]))},
    {"id": "prefix-over", "case": "invalid", "covers": ["prefix-range"], "oracle": "sozlesme",
     "input": TEK("192.0.2.1/33")},
    {"id": "prefix-negative", "case": "invalid", "covers": ["grammar-shape", "prefix-range"], "oracle": "sozlesme",
     "input": TEK("192.0.2.1/-1")},
    {"id": "address-extremes", "case": "boundary", "covers": ["address-range", "prefix-range"],
     "oracle": "address-range", "input": B(T(SC, UC)), "expected": SONUC(SC, EK(UC, UC_S))},
    {"id": "prefix-32", "case": "boundary", "covers": ["address-range", "prefix-32", "prefix-range"],
     "oracle": "prefix-32", "input": B(T(SC, TEKIL)), "expected": SONUC(SC, EK(TEKIL, TEKIL_S))},
    {"id": "prefix-31", "case": "boundary", "covers": ["address-range", "prefix-31", "prefix-32"],
     "oracle": "prefix-31", "input": B(T(SC, NOKTA)), "expected": SONUC(SC, EK(NOKTA, NOKTA_S))},
    {"id": "prefix-30", "case": "boundary", "covers": ["address-range", "prefix-31"], "oracle": "prefix-31",
     "input": B(T(SC, OTUZ)), "expected": SONUC(SC, EK(OTUZ, OTUZ_S))},
    {"id": "octet-extremes", "case": "boundary", "covers": ["octet-range"], "oracle": "octet-range",
     "input": B(T(SC, SEKIZLI)), "expected": SONUC(SC, EK(SEKIZLI, SEKIZLI_S))},
    {"id": "octet-256", "case": "invalid", "covers": ["octet-range"], "oracle": "sozlesme",
     "input": B(T(SC, [["SB-19", "192.168.256.0/24"]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(SC, [])), "expected": SONUC(SC, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(SC, []), "adres")},
    {"id": "no-rows-name-collision", "case": "invalid", "covers": ["no-rows", "output-name-collision"],
     "oracle": "sozlesme", "input": B(T(["site", "cidr", "host_count"], []))},
    {"id": "cidr-column-not-trimmed", "case": "boundary", "covers": ["cidr-column-name"],
     "oracle": "cidr-column-name", "input": B(T(["cidr", " cidr"], [["bad", "192.168.1.77/24"]]), " cidr"),
     "expected": SONUC(["cidr", " cidr"], [["bad", "192.168.1.77/24"] + R24_1])},
    {"id": "cidr-column-blank", "case": "invalid", "covers": ["cidr-column-name"], "oracle": "sozlesme",
     "input": B(T(["site", "   "], [["SB-11", "192.168.1.0/24"]]), "   ")},
    {"id": "cidr-column-nbsp", "case": "invalid", "covers": ["cidr-column-name"], "oracle": "sozlesme",
     "input": B(T(["site", "\u00a0"], [["SB-11", "192.168.1.0/24"]]), "\u00a0")},
    # uçlar
    {"id": "octet-crossing", "case": "edge", "covers": ["host-bits-set", "octet-crossing"],
     "oracle": "octet-crossing", "input": B(T(SC, KESEN)), "expected": SONUC(SC, EK(KESEN, KESEN_S))},
    {"id": "reserved-ranges", "case": "edge", "covers": ["reserved-ranges"], "oracle": "reserved-ranges",
     "input": B(T(SC, AYRILMIS)), "expected": SONUC(SC, EK(AYRILMIS, AYRILMIS_S))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(SC, YINELENEN)), "expected": SONUC(SC, EK(YINELENEN, YINELENEN_S))},
    {"id": "other-columns-copied", "case": "edge", "covers": ["other-columns-copied"],
     "oracle": "other-columns-copied", "input": B(T(["cidr", "not", "n2"], DIGER)),
     "expected": SONUC(["cidr", "not", "n2"], EK(DIGER, DIGER_S))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "other-columns-copied"],
     "oracle": "exact-names",
     "input": B(T(["CIDR", "cidr", "Network"], [["10.0.0.0/8", "192.168.1.0/33", "x"]]), "CIDR"),
     "expected": SONUC(["CIDR", "cidr", "Network"], [["10.0.0.0/8", "192.168.1.0/33", "x"] + R8_10])},
    {"id": "column-case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(SC, ORNEK1), "CIDR")},
    {"id": "output-name-collision", "case": "invalid", "covers": ["output-name-collision"], "oracle": "sozlesme",
     "input": B(T(["site", "cidr", "network"], [["SB-11", "192.168.1.0/24", "x"]]))},
    {"id": "octet-leading-zero", "case": "invalid", "covers": ["leading-zero"], "oracle": "sozlesme",
     "input": B(T(SC, [["SB-11", "192.168.1.0/24"], ["SB-18", "192.168.010.0/24"]]))},
    {"id": "prefix-leading-zero", "case": "invalid", "covers": ["leading-zero", "prefix-range"],
     "oracle": "sozlesme", "input": TEK("10.0.0.0/08")},
    {"id": "leading-space", "case": "invalid", "covers": ["no-trim"], "oracle": "sozlesme",
     "input": TEK(" 192.168.1.0/24")},
    {"id": "trailing-newline", "case": "invalid", "covers": ["no-trim"], "oracle": "sozlesme",
     "input": TEK("192.168.1.0/24\n")},
    {"id": "ipv6-cell", "case": "invalid", "covers": ["ipv4-only"], "oracle": "sozlesme",
     "input": TEK("2001:db8::/32")},
    {"id": "fullwidth-digit", "case": "invalid", "covers": ["ascii-digits"], "oracle": "sozlesme",
     "input": TEK("\uff1192.168.1.0/24")},
    {"id": "missing-octet", "case": "invalid", "covers": ["grammar-shape"], "oracle": "sozlesme",
     "input": TEK("192.168.1/24")},
    {"id": "missing-prefix", "case": "invalid", "covers": ["grammar-shape"], "oracle": "sozlesme",
     "input": TEK("192.168.1.0")},
    {"id": "signed-prefix", "case": "invalid", "covers": ["grammar-shape"], "oracle": "sozlesme",
     "input": TEK("192.168.1.0/+24")},
    {"id": "empty-cell", "case": "invalid", "covers": ["grammar-shape"], "oracle": "sozlesme", "input": TEK("")},
    # şema ve önkoşullar
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(SC, [["SB-11", "192.168.1.0/24"], ["SB-91", None]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(SC, [["SB-11", "192.168.1.0/24"], ["SB-92"]]))},
    {"id": "missing-cidr-column", "case": "invalid", "oracle": "sozlesme", "input": {"table": T(SC, ORNEK1)}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(SC, ORNEK1)), "mode": "wildcard"}},
]
