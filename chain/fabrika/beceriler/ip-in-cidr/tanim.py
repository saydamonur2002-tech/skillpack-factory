from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ip-in-cidr"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Match each IPv4 address in the shared table to the labeled CIDR blocks of the request by longest "
            "prefix, appending the label and the normalized block as two new columns. Use it for IP range mapping.")
GOVDE = (
    "Her satırda bir IPv4 adresinin istekteki etiketli CIDR bloklarından hangisine düştüğünü en uzun önek "
    "eşleşmesiyle bulur; eşleşen etiketi ve normalize bloğu `label_column` ve `match_column` adlı iki yeni sütun "
    "olarak tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `address_column`, `blocks` (en az bir öğe; her öğe tam olarak `cidr` ve `label`), "
    "`no_match_label`, `label_column`, `match_column`; altısı da zorunludur, başka alan yoktur.\n\n"
    "- Dilbilgisi (tam eşleşme): sekizli `0` ya da `1`–`9` ile başlayan en çok 3 ASCII rakam, değeri 0–255; "
    "adres `a.b.c.d`; blok `a.b.c.d/n`, önek `0` ya da `1`–`9` ile başlayan en çok 2 rakam, değeri 0–32. Baştaki "
    "sıfır, boşluk, satır sonu, `:`, ASCII dışı rakam, eksik ya da fazla sekizli, boş dizgi geçersizdir; kırpma "
    "yapılmaz. Yalnız IPv4.\n"
    "- A = a·2^24 + b·2^16 + c·2^8 + d; M = 2^32 − 2^(32−n); N = B AND M. Adres bloğa düşer ⇔ A AND M = N; blok "
    "sınırları dahildir. Konak bitleri dolu blok geçerlidir ve N/n biçimine normalize edilir.\n"
    "- Adresi içeren bloklar arasında öneki en büyük olan seçilir; liste sırası sonucu etkilemez. Eşleşen satıra "
    "etiket birebir ve `N/n` (baştaki sıfırsız ondalık sekizliler) yazılır; eşleşmeyen satıra `no_match_label` ve "
    "`\"\"` yazılır.\n\n"
    "Önkoşullar: normalize (N, n) değerleri benzersizdir (yinelenen blok, etiketler farklı olsa da geçersiz); "
    "farklı bloklar aynı etiketi taşıyabilir. `address_column`, `label_column`, `match_column`, `no_match_label` ve "
    "her etiket boş değildir ve en az bir boşluk dışı karakter taşır (`str.isspace()`); kırpılmaz, harf duyarlıdır. "
    "`no_match_label` hiçbir etikete eşit değildir. `address_column` tabloda vardır; iki yeni ad tabloda yoktur ve "
    "farklıdır. Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır. Geçersiz tek bir adres hücresi ya da blok "
    "bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: iki sütun adı eklenir, `rows` boş; istek yine doğrulanır.\n\n"
    "Kapsam dışı: IPv6, alt ağ hesabı, sınıflandırma, sayım, filtreleme; çıktı güvenlik denetimi ya da güvenlik "
    "duvarı kuralı onayı değildir, yalnız aritmetik adres eşleştirmesidir.")
_SEKIZLI = "(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
_CIDR = "^(" + _SEKIZLI + "\\.){3}" + _SEKIZLI + "/(3[0-2]|[12]?[0-9])$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "address_column", "blocks", "no_match_label", "label_column", "match_column"],
    "description": "Adres tablosu, adres sütununun adı, etiketli IPv4 CIDR blokları, eşleşme yok etiketi ve iki "
                   "yeni sütun adı.",
    "properties": {
        "table": TABLO, "address_column": SUTUN_ADI,
        "blocks": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["cidr", "label"],
            "properties": {"cidr": {"type": "string", "pattern": _CIDR}, "label": {"type": "string", "minLength": 1}}}},
        "no_match_label": {"type": "string", "minLength": 1},
        "label_column": SUTUN_ADI, "match_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["longest-prefix", "no-match", "single-block-match"]
SINIRLAR = ["address-range", "block-edges", "blocks-nonempty", "name-whitespace", "no-rows", "octet-range",
            "prefix-range"]
UCLAR = ["ascii-digits", "duplicate-addresses", "duplicate-blocks", "exact-names", "grammar-shape",
         "host-bits-set", "leading-zero", "list-order", "name-collision", "no-trim", "non-octet-prefix",
         "other-columns-copied", "same-label-blocks"]
KAPSAM = {
    "single-block-match": "Adres tek bir bloğa düşer (sözleşme Örnek 1, AS-11): etiket ve normalize blok yazılır.",
    "longest-prefix": "İç içe /8, /16, /24, /32 bloklarından en uzun önekli olan seçilir; /0 her adresi kapsar.",
    "no-match": "Hiçbir bloğa düşmeyen adres: `no_match_label` ve boş blok hücresi.",
    "block-edges": "Ağ adresi ve son adres (/22, /24, /26, /30) bloğa düşer; hemen altı ve hemen üstü düşmez.",
    "address-range": "0.0.0.0 ve 255.255.255.255 geçerli adreslerdir; /32 ile tam, /0 ile yanı eşleşir.",
    "octet-range": "Sekizli 0 ve 255 geçerli; adreste ve blokta 256 INVALID_INPUT.",
    "prefix-range": "/0 ve /32 geçerli; /33 ve baştaki sıfırlı /00 INVALID_INPUT.",
    "blocks-nonempty": "Tek bloklu liste geçerli; `blocks` `[]` INVALID_INPUT.",
    "name-whitespace": "Baş ve sonda boşluklu etiket (` ofis `) geçerli ve aynen yazılır; yalnız boşluktan "
                       "oluşan etiket ve U+00A0'dan oluşan sütun adı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir, `rows` boş; yinelenen blok satırsız tabloda da "
               "INVALID_INPUT.",
    "host-bits-set": "Konak bitleri dolu /23, /25, /31 blokları ağ adresine normalize edilip yazılır.",
    "non-octet-prefix": "Sekizli sınırına denk gelmeyen /1, /9, /17, /31 maskeleri bit düzeyinde uygulanır.",
    "list-order": "Bloklar ters sırayla verildiğinde sonuç aynıdır.",
    "duplicate-blocks": "Aynı ağ farklı önekle (10.0.0.0/8 ile 10.0.0.0/16) geçerli; aynı (N, n) normalize "
                        "blok (aynı metin, konak bitli yazım, iki /0) INVALID_INPUT.",
    "same-label-blocks": "İki ayrı blok aynı `ofis` etiketini taşıyabilir.",
    "duplicate-addresses": "Aynı adres birden çok satırda ayrı ayrı eşleştirilir; satırlar birleştirilmez.",
    "other-columns-copied": "Adı geçmeyen sütunlardaki boş, boşluk ve `/` içeren hücreler denetlenmez, aynen "
                            "taşınır; adres sütunu ortada olsa da yeni sütunlar en sona eklenir.",
    "exact-names": "Sütun adları ve etiketler harf duyarlı: `Varlik` varken `varlik` yeni sütun olabilir; "
                   "`no_match_label` `ofis` ile etiket `Ofis` farklıdır; `address_column` `Adres` tabloda yok.",
    "name-collision": "`no_match_label` bir etikete eşit, `label_column` tabloda var ya da `match_column` ile "
                      "aynı: INVALID_INPUT.",
    "leading-zero": "Adreste baştaki sıfırlı sekizli (`10.020.1.9`) INVALID_INPUT.",
    "no-trim": "Adreste satır sonu (`10.20.1.9\\n`) ve blokta sondaki boşluk kırpılmaz: INVALID_INPUT.",
    "ascii-digits": "Tam genişlikli rakam taşıyan adres INVALID_INPUT.",
    "grammar-shape": "Önekli adres, eksik sekizli, boş hücre, `::1` ve öneksiz blok INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "duplicate-blocks-normalized"
OGRETI = ("Adres ve blok 32 bitlik tamsayıya çevrilir. Önek n, soldan n biti 1 olan maskeyi verir; bloğun ağ "
          "adresi blok AND maske'dir. Adres AND maske ağ adresine eşitse adres bloğa düşer; bloğun ilk ve son adresi "
          "dahildir. Birden çok blok tutarsa öneki en uzun olan kazanır; aynı ağ ve önekli iki blok yasak olduğu "
          "için kazanan her zaman tektir. Dilbilgisine uymayan tek bir adres ya da blok bütün girdiyi reddeder.")
KAYNAK = ("CIDR yazımı, önek maskesi ve en uzun önek eşleşmesi: RFC 4632 (IETF, herkese açık; atıf sözleşmeden, "
          "bellekten, doğrulanmadı). Kod kopyalanmadı; tanım kendi sözlerimizle yazıldı. Örnek adresler RFC 5737 "
          "belgeleme ve RFC 1918 özel aralıklarından ve 0.0.0.0, 255.255.255.255, 128.0.0.0 sınır değerlerinden "
          "seçildi. Beklenen sonuçlar beceri koşusundan önce sekizli sekizli ikili VE ile elle bulundu; yalnız "
          "aritmetik denetimi için ayrı bir tamsayı maske hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Sözleşmenin üç elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu. Her blok için sekizli maskeleri yazıldı (n'nin düştüğü sekizlide 256 − 2^(8 − n mod 8), öncesi 255,
sonrası 0); ağ adresi N sekizli sekizli blok AND maske. Adres AND maske = N olan bloklar arasında n'si en büyük
olan seçildi. Eşleşen satır: etiket, `N/n`; eşleşmeyen: `no_match_label`, `""`. Yeni sütunlar en sona, önce
`label_column` sonra `match_column`. Sonuç `{"table": {...}}`.

Notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- `blocks` için üst sayı sınırı yok; yalnız 65536 baytlık girdi sınırı geçerli. Bu yüzden blok sayısı üst sınırı
  vektörü yazılmadı.
- Aynı JSON nesnesinde yinelenen anahtar `INVALID_JSON` olmalı; vectors.json JCS ile yazıldığından yinelenen
  anahtar taşıyan girdi vektörle ifade edilemez. Vektör yazılmadı.
- Tablonun adı geçmeyen sütun adının yalnız boşluk olması sözleşmede yasak değil (yalnız boş olmama ve benzersizlik
  istenir); bu nokta sınanmadı.
- U+200B gibi `str.isspace()` sonucu False olan görünmez karakterden oluşan etiket kurala göre geçerli olur; vektör
  yazılmadı.

## contract-example-1
Sözleşme Örnek 1 aynen. Bloklar: 10.20.0.0/16 (maske 255.255.0.0), 10.20.30.0/24 (255.255.255.0),
192.168.8.0/22 (255.255.252.0), 198.51.100.7/32, 203.0.113.64/26 (255.255.255.192).
AS-11 10.20.1.9: /16 → 10.20.0.0 = N, /24 → 10.20.1.0 ≠ 10.20.30.0 → `ofis`. AS-12 10.20.30.40: /16 ve /24 tutar,
24 > 16 → `sunucu`. AS-13 10.21.0.1 → 10.21.0.0 ≠ 10.20.0.0 → yok. AS-14 192.168.8.0: 8 AND 252 = 8 → `lab`.
AS-16 192.168.11.255: 11 (00001011) AND 252 (11111100) = 8 → `lab`. AS-17 192.168.12.0: 12 AND 252 = 12 → yok.
AS-18 198.51.100.7 = N → `tekil`. AS-19 .8 ≠ .7 → yok. AS-20 .64 AND 192 = 64 → `dmz`. AS-21 .127 AND 192 = 64 →
`dmz`. AS-22 .128 AND 192 = 128 → yok.

## contract-example-2
Sözleşme Örnek 2 aynen. 0.0.0.0/0 (M = 0) her adrese düşer. AS-31 10.1.2.3: /8 de tutar, 8 > 0 → `iç`,
`10.0.0.0/8`. AS-32 203.0.113.9 → yalnız /0 → `varsayılan`, `0.0.0.0/0`. 172.16.200.130/20: 200 AND 240 = 192,
son sekizli 0 → N 172.16.192.0. AS-33 172.16.207.1: 207 AND 240 = 192 → `yönetim`, `172.16.192.0/20`.
AS-34 172.16.208.1: 208 AND 240 = 208 ≠ 192 → `varsayılan`.

## contract-example-3
Sözleşme Örnek 3 aynen: satırsız tablo → sütunlar varlik, adres, blok_etiketi, blok; rows [].

## no-rows-duplicate-blocks
Satırsız tablo, bloklar 10.20.0.0/16 ve 10.20.9.9/16: ikincisi 9 AND 0 = 0 → 10.20.0.0/16; yinelenen (N, n) →
INVALID_INPUT (sözleşme: satırsız tabloda da).

## no-match
Tek blok 10.0.0.0/8. 192.0.2.10, 198.51.100.10, 203.0.113.10: ilk sekizli 192, 198, 203 ≠ 10 → üçü de
`dış-ağ`, `""`. `not` sütunundaki `""`, `x/y`, `" "` ve `sira` hücreleri aynen; yeni sütunlar `sira`dan sonra.

## nested-blocks
Bloklar (veriliş sırası): 10.20.30.0/24 kat, 10.0.0.0/8 kampus, 10.20.30.40/32 yazici, 10.20.0.0/16 bina.
10.20.30.40: /8 (10.0.0.0), /16 (10.20.0.0), /24 (10.20.30.0), /32 hepsi tutar → 32 → `yazici`, `10.20.30.40/32`.
10.20.30.41: /32 tutmaz (41 ≠ 40); /24 en uzun → `kat`, `10.20.30.0/24`. 10.20.31.1: 31 ≠ 30 → /24 tutmaz; /16 →
`bina`, `10.20.0.0/16`. 10.99.0.1: 99 ≠ 20 → /16 tutmaz; /8 → `kampus`, `10.0.0.0/8`. 11.0.0.0: 11 ≠ 10 → `yok`.

## list-order
nested-blocks ile aynı tablo, bloklar ters sırada (bina, yazici, kampus, kat): sonuç birebir aynı.

## block-edges
192.0.2.0/24 belge; 198.51.100.0/30 nokta (son sekizli maskesi 252, blok .0–.3).
192.0.1.255: üçüncü sekizli 1 ≠ 2 → `dış`. 192.0.2.0 = N → `belge`. 192.0.2.255: AND 255.255.255.0 → 192.0.2.0 →
`belge`. 192.0.3.0: 3 ≠ 2 → `dış`. 198.51.100.3: 3 AND 252 = 0 → `nokta`, `198.51.100.0/30`. 198.51.100.4: 4 AND 252
= 4 ≠ 0 → `dış`.

## address-range
Bloklar 0.0.0.0/32 ilk, 255.255.255.255/32 son, 0.0.0.0/0 hepsi (N'ler 0, 4294967295, 0; n'ler 32, 32, 0 →
(N, n) çiftleri farklı, yinelenme yok). 0.0.0.0: /32 ilk ve /0 tutar → 32 → `ilk`, `0.0.0.0/32`.
255.255.255.255: /32 son ve /0 → `son`, `255.255.255.255/32`. 0.0.0.1: 1 ≠ 0 → yalnız /0 → `hepsi`, `0.0.0.0/0`.
255.255.255.254: 254 ≠ 255 → `hepsi`.

## names-valid
Tablo sütunları `Varlik`, `adres`; `label_column` `varlik` (harf duyarlı; tabloda yok), `match_column` `blok`.
Bloklar 192.168.1.0/24 ` ofis ` (baş ve sonda boşluk), 192.168.2.0/24 `Ofis`; `no_match_label` `ofis` (iki etikete
de birebir eşit değil). 192.168.1.5 → ` ofis ` aynen, `192.168.1.0/24`. 192.168.2.5 → `Ofis`, `192.168.2.0/24`.
192.168.3.5: 3 ne 1 ne 2 → `ofis`, `""`.

## host-bits-set
192.168.5.77/23: üçüncü sekizli maskesi 254, 5 AND 254 = 4, son sekizli 0 → 192.168.4.0/23 (192.168.4.0–5.255).
198.51.100.200/25: 200 AND 128 = 128 → 198.51.100.128/25. 203.0.113.5/31: 5 AND 254 = 4 → 203.0.113.4/31.
192.168.4.0 → `kat-4`, `192.168.4.0/23`. 192.168.5.77 → 5 AND 254 = 4 → `kat-4`. 192.168.3.255: 3 AND 254 = 2 ≠ 4 →
`yok`. 192.168.6.0: 6 AND 254 = 6 → `yok`. 198.51.100.127: 127 AND 128 = 0 → `yok`. 198.51.100.128 → `ust`,
`198.51.100.128/25`. 203.0.113.4 → `cift`, `203.0.113.4/31`. 203.0.113.6: 6 AND 254 = 6 → `yok`.

## non-octet-prefix
128.0.0.0/1 (ilk sekizli maskesi 128), 10.128.0.0/9 (255.128.0.0), 172.16.128.0/17 (255.255.128.0),
192.0.2.4/31 (255.255.255.254).
10.127.255.255: /9 → 127 AND 128 = 0 → 10.0.0.0 ≠ 10.128.0.0; /1 → 10 AND 128 = 0 ≠ 128 → `yok`.
10.128.0.0 → /9 tutar → `on-ust`, `10.128.0.0/9`. 10.255.255.255: 255 AND 128 = 128 → `on-ust`.
127.255.255.255: 127 AND 128 = 0 → `yok`. 128.0.0.0: 128 AND 128 = 128 → `ust-yari`, `128.0.0.0/1`.
172.16.127.255: 172 AND 128 = 128 → /1 tutar; /17 → 127 AND 128 = 0 ≠ 128 → `ust-yari`. 172.16.128.0: /1 ve /17
tutar, 17 > 1 → `b17`, `172.16.128.0/17`. 192.0.2.3: /1 tutar (192 AND 128 = 128); /31 → 3 AND 254 = 2 ≠ 4 →
`ust-yari`. 192.0.2.4 ve 192.0.2.5: 4 AND 254 = 4, 5 AND 254 = 4 → 31 > 1 → `cift`, `192.0.2.4/31`.
192.0.2.6: 6 AND 254 = 6 → `ust-yari`.

## same-label-blocks
10.0.0.0/16 ofis, 10.0.0.0/8 genel, 192.168.0.0/16 ofis. İlk ikisinin N'si aynı ama n farklı: yinelenen değil.
10.0.5.5: /16 (10.0.0.0) ve /8 tutar → `ofis`, `10.0.0.0/16`. 10.1.0.0: /16 → 10.1.0.0 ≠ 10.0.0.0; /8 → `genel`,
`10.0.0.0/8`. 192.168.200.1 → `ofis`, `192.168.0.0/16`. 172.16.0.1 → `yok`.

## duplicate-addresses
Tek blok 10.20.0.0/16 ofis. Satırlar (A, 10.20.1.9), (B, 10.20.1.9), (A, 10.21.0.1): ilk ikisi ayrı ayrı `ofis`,
`10.20.0.0/16`; üçüncüsü 21 ≠ 20 → `yok`, `""`. Üç satır da kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
BL = lambda cidr, label: {"cidr": cidr, "label": label}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + list(e) for s, e in zip(satirlar, ekler)]  # noqa: E731


def IS(tablo, bloklar, yok="yok", adres="adres", etiket="blok_etiketi", eslesen="blok"):
    return {"table": tablo, "address_column": adres, "blocks": bloklar, "no_match_label": yok,
            "label_column": etiket, "match_column": eslesen}


VA = ["varlik", "adres"]
VAEB = ["varlik", "adres", "blok_etiketi", "blok"]

# Sözleşme Örnek 1
O1_SATIR = [["AS-11", "10.20.1.9"], ["AS-12", "10.20.30.40"], ["AS-13", "10.21.0.1"], ["AS-14", "192.168.8.0"],
            ["AS-16", "192.168.11.255"], ["AS-17", "192.168.12.0"], ["AS-18", "198.51.100.7"],
            ["AS-19", "198.51.100.8"], ["AS-20", "203.0.113.64"], ["AS-21", "203.0.113.127"],
            ["AS-22", "203.0.113.128"]]
O1_BLOK = [BL("10.20.0.0/16", "ofis"), BL("10.20.30.0/24", "sunucu"), BL("192.168.8.0/22", "lab"),
           BL("198.51.100.7/32", "tekil"), BL("203.0.113.64/26", "dmz")]
EY = "eşleşme yok"
O1_EK = [("ofis", "10.20.0.0/16"), ("sunucu", "10.20.30.0/24"), (EY, ""), ("lab", "192.168.8.0/22"),
         ("lab", "192.168.8.0/22"), (EY, ""), ("tekil", "198.51.100.7/32"), (EY, ""), ("dmz", "203.0.113.64/26"),
         ("dmz", "203.0.113.64/26"), (EY, "")]
# Sözleşme Örnek 2
O2_SATIR = [["AS-31", "10.1.2.3"], ["AS-32", "203.0.113.9"], ["AS-33", "172.16.207.1"], ["AS-34", "172.16.208.1"]]
O2_BLOK = [BL("0.0.0.0/0", "varsayılan"), BL("10.0.0.0/8", "iç"), BL("172.16.200.130/20", "yönetim")]
O2_EK = [("iç", "10.0.0.0/8"), ("varsayılan", "0.0.0.0/0"), ("yönetim", "172.16.192.0/20"),
         ("varsayılan", "0.0.0.0/0")]

# İç içe bloklar
IC_SATIR = [["C-1", "10.20.30.40"], ["C-2", "10.20.30.41"], ["C-3", "10.20.31.1"], ["C-4", "10.99.0.1"],
            ["C-5", "11.0.0.0"]]
IC_BLOK = [BL("10.20.30.0/24", "kat"), BL("10.0.0.0/8", "kampus"), BL("10.20.30.40/32", "yazici"),
           BL("10.20.0.0/16", "bina")]
IC_EK = [("yazici", "10.20.30.40/32"), ("kat", "10.20.30.0/24"), ("bina", "10.20.0.0/16"),
         ("kampus", "10.0.0.0/8"), ("yok", "")]
IC_ISTEK = lambda bloklar: IS(T(["cihaz", "ip"], IC_SATIR), bloklar, adres="ip", etiket="bolge", eslesen="ag")  # noqa: E731
IC_SONUC = SONUC(["cihaz", "ip", "bolge", "ag"], EK(IC_SATIR, IC_EK))

# Eşleşme yok, adı geçmeyen sütunlar
NM_SATIR = [["", "192.0.2.10", "1"], ["x/y", "198.51.100.10", "2"], [" ", "203.0.113.10", "3"]]

# Blok sınırları
KN_SATIR = [["K-1", "192.0.1.255"], ["K-2", "192.0.2.0"], ["K-3", "192.0.2.255"], ["K-4", "192.0.3.0"],
            ["K-5", "198.51.100.3"], ["K-6", "198.51.100.4"]]
KN_EK = [("dış", ""), ("belge", "192.0.2.0/24"), ("belge", "192.0.2.0/24"), ("dış", ""),
         ("nokta", "198.51.100.0/30"), ("dış", "")]

# Adres aralığının uçları
UC_SATIR = [["U-1", "0.0.0.0"], ["U-2", "255.255.255.255"], ["U-3", "0.0.0.1"], ["U-4", "255.255.255.254"]]
UC_EK = [("ilk", "0.0.0.0/32"), ("son", "255.255.255.255/32"), ("hepsi", "0.0.0.0/0"), ("hepsi", "0.0.0.0/0")]

# Ad kuralları
AD_SATIR = [["V1", "192.168.1.5"], ["V2", "192.168.2.5"], ["V3", "192.168.3.5"]]
AD_EK = [(" ofis ", "192.168.1.0/24"), ("Ofis", "192.168.2.0/24"), ("ofis", "")]

# Konak bitleri dolu
KB_SATIR = [["H-1", "192.168.4.0"], ["H-2", "192.168.5.77"], ["H-3", "192.168.3.255"], ["H-4", "192.168.6.0"],
            ["H-5", "198.51.100.127"], ["H-6", "198.51.100.128"], ["H-7", "203.0.113.4"], ["H-8", "203.0.113.6"]]
KB_BLOK = [BL("192.168.5.77/23", "kat-4"), BL("198.51.100.200/25", "ust"), BL("203.0.113.5/31", "cift")]
KB_EK = [("kat-4", "192.168.4.0/23"), ("kat-4", "192.168.4.0/23"), ("yok", ""), ("yok", ""), ("yok", ""),
         ("ust", "198.51.100.128/25"), ("cift", "203.0.113.4/31"), ("yok", "")]

# Sekizli sınırına denk gelmeyen önekler
SO_SATIR = [["P-01", "10.127.255.255"], ["P-02", "10.128.0.0"], ["P-03", "10.255.255.255"],
            ["P-04", "127.255.255.255"], ["P-05", "128.0.0.0"], ["P-06", "172.16.127.255"],
            ["P-07", "172.16.128.0"], ["P-08", "192.0.2.3"], ["P-09", "192.0.2.4"], ["P-10", "192.0.2.5"],
            ["P-11", "192.0.2.6"]]
SO_BLOK = [BL("128.0.0.0/1", "ust-yari"), BL("10.128.0.0/9", "on-ust"), BL("172.16.128.0/17", "b17"),
           BL("192.0.2.4/31", "cift")]
SO_EK = [("yok", ""), ("on-ust", "10.128.0.0/9"), ("on-ust", "10.128.0.0/9"), ("yok", ""),
         ("ust-yari", "128.0.0.0/1"), ("ust-yari", "128.0.0.0/1"), ("b17", "172.16.128.0/17"),
         ("ust-yari", "128.0.0.0/1"), ("cift", "192.0.2.4/31"), ("cift", "192.0.2.4/31"), ("ust-yari", "128.0.0.0/1")]

# Aynı etiket, aynı ağ farklı önek
AE_SATIR = [["E-1", "10.0.5.5"], ["E-2", "10.1.0.0"], ["E-3", "192.168.200.1"], ["E-4", "172.16.0.1"]]
AE_BLOK = [BL("10.0.0.0/16", "ofis"), BL("10.0.0.0/8", "genel"), BL("192.168.0.0/16", "ofis")]
AE_EK = [("ofis", "10.0.0.0/16"), ("genel", "10.0.0.0/8"), ("ofis", "192.168.0.0/16"), ("yok", "")]

# Yinelenen adres
YA_SATIR = [["A", "10.20.1.9"], ["B", "10.20.1.9"], ["A", "10.21.0.1"]]
YA_EK = [("ofis", "10.20.0.0/16"), ("ofis", "10.20.0.0/16"), ("yok", "")]

OFIS = [BL("10.20.0.0/16", "ofis")]


def ADRES(adres):
    """Geçersiz adres hücresi: öteki satır geçerli."""
    return IS(T(VA, [["AS-1", "10.20.1.9"], ["AS-2", adres]]), OFIS)


def BLOK(*bloklar, satirlar=None):
    return IS(T(VA, [["AS-1", "10.20.1.9"]] if satirlar is None else satirlar), list(bloklar))


VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["block-edges", "longest-prefix", "no-match", "prefix-range", "single-block-match"],
     "input": IS(T(VA, O1_SATIR), O1_BLOK, yok=EY), "expected": SONUC(VAEB, EK(O1_SATIR, O1_EK))},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["host-bits-set", "list-order", "longest-prefix", "prefix-range"],
     "input": IS(T(VA, O2_SATIR), O2_BLOK), "expected": SONUC(VAEB, EK(O2_SATIR, O2_EK))},
    {"id": "nested-blocks", "case": "typical", "oracle": "nested-blocks",
     "covers": ["longest-prefix", "no-match"],
     "input": IC_ISTEK(IC_BLOK), "expected": IC_SONUC},
    {"id": "no-match", "case": "typical", "oracle": "no-match", "covers": ["no-match", "other-columns-copied"],
     "input": IS(T(["not", "adres", "sira"], NM_SATIR), [BL("10.0.0.0/8", "ic")], yok="dış-ağ", etiket="etiket",
                 eslesen="eslesen"),
     "expected": SONUC(["not", "adres", "sira", "etiket", "eslesen"], EK(NM_SATIR, [("dış-ağ", "")] * 3))},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "oracle": "contract-example-3",
     "covers": ["blocks-nonempty", "no-rows"],
     "input": IS(T(VA, []), OFIS, yok=EY), "expected": SONUC(VAEB, [])},
    {"id": "no-rows-duplicate-blocks", "case": "invalid", "oracle": "sozlesme", "covers": ["duplicate-blocks", "no-rows"],
     "input": BLOK(BL("10.20.0.0/16", "ofis"), BL("10.20.9.9/16", "misafir"), satirlar=[])},
    {"id": "block-edges", "case": "boundary", "oracle": "block-edges", "covers": ["block-edges"],
     "input": IS(T(VA, KN_SATIR), [BL("192.0.2.0/24", "belge"), BL("198.51.100.0/30", "nokta")], yok="dış"),
     "expected": SONUC(VAEB, EK(KN_SATIR, KN_EK))},
    {"id": "address-range", "case": "boundary", "oracle": "address-range",
     "covers": ["address-range", "longest-prefix", "octet-range", "prefix-range"],
     "input": IS(T(VA, UC_SATIR), [BL("0.0.0.0/32", "ilk"), BL("255.255.255.255/32", "son"),
                                   BL("0.0.0.0/0", "hepsi")]),
     "expected": SONUC(VAEB, EK(UC_SATIR, UC_EK))},
    {"id": "names-valid", "case": "boundary", "oracle": "names-valid",
     "covers": ["exact-names", "name-whitespace", "no-trim"],
     "input": IS(T(["Varlik", "adres"], AD_SATIR), [BL("192.168.1.0/24", " ofis "), BL("192.168.2.0/24", "Ofis")],
                 yok="ofis", etiket="varlik"),
     "expected": SONUC(["Varlik", "adres", "varlik", "blok"], EK(AD_SATIR, AD_EK))},
    {"id": "prefix-33", "case": "invalid", "oracle": "sozlesme", "covers": ["prefix-range"],
     "input": BLOK(BL("10.20.0.0/33", "ofis"))},
    {"id": "prefix-leading-zero", "case": "invalid", "oracle": "sozlesme", "covers": ["leading-zero", "prefix-range"],
     "input": BLOK(BL("0.0.0.0/00", "hepsi"))},
    {"id": "address-octet-256", "case": "invalid", "oracle": "sozlesme", "covers": ["octet-range"],
     "input": ADRES("10.20.1.256")},
    {"id": "block-octet-256", "case": "invalid", "oracle": "sozlesme", "covers": ["octet-range"],
     "input": BLOK(BL("10.20.0.0/16", "ofis"), BL("10.256.0.0/16", "dis"))},
    {"id": "blocks-empty", "case": "invalid", "oracle": "sozlesme", "covers": ["blocks-nonempty"],
     "input": BLOK()},
    {"id": "label-whitespace", "case": "invalid", "oracle": "sozlesme", "covers": ["name-whitespace"],
     "input": BLOK(BL("10.20.0.0/16", "ofis"), BL("10.30.0.0/16", " "))},
    {"id": "label-column-nbsp", "case": "invalid", "oracle": "sozlesme", "covers": ["name-whitespace"],
     "input": IS(T(VA, [["AS-1", "10.20.1.9"]]), OFIS, etiket="\u00a0")},
    # uçlar
    {"id": "list-order", "case": "edge", "oracle": "list-order", "covers": ["list-order", "longest-prefix"],
     "input": IC_ISTEK(list(reversed(IC_BLOK))), "expected": IC_SONUC},
    {"id": "host-bits-set", "case": "edge", "oracle": "host-bits-set", "covers": ["host-bits-set"],
     "input": IS(T(VA, KB_SATIR), KB_BLOK), "expected": SONUC(VAEB, EK(KB_SATIR, KB_EK))},
    {"id": "non-octet-prefix", "case": "edge", "oracle": "non-octet-prefix",
     "covers": ["longest-prefix", "non-octet-prefix"],
     "input": IS(T(VA, SO_SATIR), SO_BLOK), "expected": SONUC(VAEB, EK(SO_SATIR, SO_EK))},
    {"id": "same-label-blocks", "case": "edge", "oracle": "same-label-blocks",
     "covers": ["duplicate-blocks", "same-label-blocks"],
     "input": IS(T(VA, AE_SATIR), AE_BLOK), "expected": SONUC(VAEB, EK(AE_SATIR, AE_EK))},
    {"id": "duplicate-addresses", "case": "edge", "oracle": "duplicate-addresses", "covers": ["duplicate-addresses"],
     "input": IS(T(VA, YA_SATIR), OFIS), "expected": SONUC(VAEB, EK(YA_SATIR, YA_EK))},
    {"id": "duplicate-blocks-normalized", "case": "invalid", "oracle": "sozlesme", "covers": ["duplicate-blocks"],
     "input": BLOK(BL("10.20.0.0/16", "ofis"), BL("10.20.9.9/16", "misafir"))},
    {"id": "duplicate-blocks-zero", "case": "invalid", "oracle": "sozlesme", "covers": ["duplicate-blocks"],
     "input": BLOK(BL("0.0.0.0/0", "hepsi"), BL("203.0.113.5/0", "diger"))},
    {"id": "duplicate-blocks-same-text", "case": "invalid", "oracle": "sozlesme", "covers": ["duplicate-blocks"],
     "input": BLOK(BL("198.51.100.7/32", "tekil"), BL("198.51.100.7/32", "tekil"))},
    {"id": "address-column-case", "case": "invalid", "oracle": "sozlesme", "covers": ["exact-names"],
     "input": IS(T(VA, [["AS-1", "10.20.1.9"]]), OFIS, adres="Adres")},
    {"id": "no-match-equals-label", "case": "invalid", "oracle": "sozlesme", "covers": ["name-collision"],
     "input": IS(T(VA, [["AS-1", "10.20.1.9"]]), OFIS, yok="ofis")},
    {"id": "label-column-exists", "case": "invalid", "oracle": "sozlesme", "covers": ["name-collision"],
     "input": IS(T(VA, [["AS-1", "10.20.1.9"]]), OFIS, etiket="varlik")},
    {"id": "label-match-same", "case": "invalid", "oracle": "sozlesme", "covers": ["name-collision"],
     "input": IS(T(VA, [["AS-1", "10.20.1.9"]]), OFIS, etiket="blok", eslesen="blok")},
    {"id": "address-leading-zero", "case": "invalid", "oracle": "sozlesme", "covers": ["leading-zero"],
     "input": ADRES("10.020.1.9")},
    {"id": "address-trailing-newline", "case": "invalid", "oracle": "sozlesme", "covers": ["no-trim"],
     "input": ADRES("10.20.1.9\n")},
    {"id": "block-trailing-space", "case": "invalid", "oracle": "sozlesme", "covers": ["no-trim"],
     "input": BLOK(BL("10.20.0.0/16 ", "ofis"))},
    {"id": "address-fullwidth-digit", "case": "invalid", "oracle": "sozlesme", "covers": ["ascii-digits"],
     "input": ADRES("\uff11\uff10.20.1.9")},
    {"id": "address-with-prefix", "case": "invalid", "oracle": "sozlesme", "covers": ["grammar-shape"],
     "input": ADRES("10.20.1.9/32")},
    {"id": "address-three-octets", "case": "invalid", "oracle": "sozlesme", "covers": ["grammar-shape"],
     "input": ADRES("10.20.1")},
    {"id": "address-empty", "case": "invalid", "oracle": "sozlesme", "covers": ["grammar-shape"],
     "input": ADRES("")},
    {"id": "address-ipv6", "case": "invalid", "oracle": "sozlesme", "covers": ["grammar-shape"],
     "input": ADRES("::1")},
    {"id": "block-without-prefix", "case": "invalid", "oracle": "sozlesme", "covers": ["grammar-shape"],
     "input": BLOK(BL("10.20.0.0", "ofis"))},
    # geçersiz istek biçimi
    {"id": "block-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": BLOK({"cidr": "10.20.0.0/16", "label": "ofis", "not": "x"})},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**IS(T(VA, [["AS-1", "10.20.1.9"]]), OFIS), "mode": "longest"}},
]
