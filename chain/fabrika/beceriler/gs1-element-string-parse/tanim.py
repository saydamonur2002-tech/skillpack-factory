from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gs1-element-string-parse"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split the raw GS1 DataMatrix element string of each row into GTIN (01), expiry date (17), batch (10) "
            "and serial (21), and append them as four new columns. Use it for pharma pack serialisation data.")
GOVDE = (
    "Her satırda GS1 DataMatrix'ten okunmuş ham içeriği (eleman dizgisi) (01) GTIN, (17) son kullanma tarihi, "
    "(10) parti ve (21) seri alanlarına ayırır ve bunları dört yeni sütun olarak tablonun sonuna ekler. Kaynak: "
    "GS1 Genel Spesifikasyonları'ndaki AI 01, 17, 10, 21 uzunluk ve biçim gerçekleri ve GS1 mod-10 kontrol hanesi; "
    "ilaç ambalajındaki karşılıkları FDA DSCSA ürün tanımlayıcı yönergelerinde.\n\n"
    "Girdi: `table`, `code_column`, `separator`, `century`, `gtin_column`, `expiry_column`, `batch_column`, "
    "`serial_column`; sekizi de zorunludur, varsayılan yoktur, başka alan yoktur.\n\n"
    "- `separator`: 1–4 karakter (Unicode kod noktası) metin; ASCII rakam (`0`–`9`) içeremez. Gerçek GS "
    "(U+001D) ya da `|`, `<GS>` gibi yer tutucu olabilir. `century`: tam iki ASCII rakam (`^[0-9]{2}$`); yıl = "
    "`century` ile içerikteki YY'nin yan yana yazılması; saate bağlı kayan pencere yoktur. İkisi de satır olmasa "
    "da doğrulanır.\n"
    "- `code_column` tabloda vardır; dört yeni sütun adı tabloda yoktur ve birbirinden farklıdır. Ad eşleşmesi "
    "birebir dizgi eşitliğidir (kırpma, normalleştirme yok, harf duyarlı).\n"
    "- Ayrıştırma: içerik `]d2` ile başlıyorsa (birebir) bu önek bir kez atılır; başka simge önekleri atılmaz. "
    "Kalan boşsa girdi geçersizdir; kırpma yapılmaz. Her konumdaki iki karakter `01`, `17`, `10` ya da `21` "
    "olmalıdır; aynı tanımlayıcı bir içerikte ikinci kez gelemez. `01`: tam 14 ASCII rakam ve geçerli GS1 mod-10 "
    "kontrol hanesi (ilk 13 hanede sağdan sola ağırlıklar 3, 1, 3, …; hane = (10 − toplam mod 10) mod 10). `17`: "
    "tam 6 rakam YYAAGG; ay 01–12; GG `00` ayın son günüdür, değilse 1 ≤ GG ≤ ayın gün sayısı (proleptik "
    "Gregoryen, aritmetikle; 0000 yılı artık yıldır). Sabit alandan sonra hemen gelen ayırıcı bir kez atlanır. "
    "`10` ve `21`: değer, ayırıcının ilk geçtiği yere ya da içeriğin sonuna kadardır; 1–20 karakter, her karakter "
    "82 karakterlik kümeden (`0`–`9`, `A`–`Z`, `a`–`z` ve `!\"%&'()*+,-./:;<=>?_`); uzunluk sınırı alanı "
    "kendiliğinden bitirmez. Ayırıcıyla başlayan, ayırıcıyla biten ya da art arda iki ayırıcı taşıyan içerik "
    "geçersizdir. Ayırıcısız değişken alan içeriğin sonuna kadar uzar (`10ABC21XYZ` → parti `ABC21XYZ`).\n"
    "- Tanımlayıcı sırası serbesttir; bulunmayan alanın hücresi `\"\"`'dir.\n"
    "- Çıkış: girdi sütunları aynen (ham içerik `]d2` dahil), ardından `gtin_column` (14 rakam, baştaki sıfırlar "
    "korunur), `expiry_column` (`YYYY-AA-GG`, GG `00` ise çözülmüş son gün), `batch_column`, `serial_column` "
    "(birebir). Satır sayısı ve sırası değişmez; satırlar bağımsızdır, teklik denetimi yoktur. Satırsız tablo: "
    "yalnız dört sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; `code_column` hücreleri boş olamaz; adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. "
    "Yalnız tam sayı aritmetiği; saat, saat dilimi ve yerel ayar kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "code_column", "separator", "century", "gtin_column", "expiry_column", "batch_column",
                 "serial_column"],
    "description": "Ham GS1 eleman dizgisi sütunlu tablo, ayırıcı, yüzyıl öneki ve dört yeni sütunun adları.",
    "properties": {
        "table": TABLO, "code_column": SUTUN_ADI,
        "separator": {"type": "string", "minLength": 1, "maxLength": 4, "pattern": "^[^0-9]*$",
                      "description": "Alan ayırıcı: 1–4 Unicode kod noktası, ASCII rakam yok (GS U+001D ya da yer "
                                     "tutucu)."},
        "century": {"type": "string", "pattern": "^[0-9]{2}$",
                    "description": "Yüzyıl öneki: tam iki ASCII rakam; yıl = century × 100 + YY."},
        "gtin_column": SUTUN_ADI, "expiry_column": SUTUN_ADI, "batch_column": SUTUN_ADI, "serial_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["gs-control-separator", "multi-char-placeholder", "single-char-placeholder"]
SINIRLAR = ["century-format", "check-digit", "expiry-day", "expiry-month", "fixed-length", "leap-year", "no-rows",
            "optional-separator", "separator-digit", "separator-length", "variable-length"]
UCLAR = ["absent-identifiers", "character-set", "duplicate-identifier", "exact-names", "identifier-order",
         "no-trim", "run-on-variable", "separator-in-value", "symbology-prefix"]
KAPSAM = {
    "single-char-placeholder": "Görünür tek karakterli ayırıcı `|`, `century` `20`: sözleşmenin 1. örneği (dört "
                               "satır, `]d2` önekli satır, sırası karışık satır, ayırıcısız parti).",
    "gs-control-separator": "Gerçek GS karakteri (U+001D) ayırıcı, `]d2` önekli içerikler; kontrol hanesi 0 olan GTIN.",
    "multi-char-placeholder": "Dört karakterli yer tutucu `<GS>`, `century` `21`: sözleşmenin 2. örneği.",
    "separator-length": "1 ve 4 kod noktası geçerli (4 kod noktası BMP dışı karakterlerle de); boş metin ve 5 "
                        "karakter INVALID_INPUT.",
    "separator-digit": "ASCII olmayan rakam (U+0663) ayırıcı geçerli; ASCII rakam içeren `|0` satırsız tabloda da "
                       "INVALID_INPUT.",
    "century-format": "`00` (yıl 0000–0099) ve `99` (yıl 9900–9999) geçerli; tek haneli `2` satırsız tabloda da ve "
                      "sayı tipi `20` INVALID_INPUT.",
    "fixed-length": "GTIN tam 14, tarih tam 6 rakam ve hemen ardından ayırıcısız yeni tanımlayıcı; 13 haneli GTIN "
                    "INVALID_INPUT.",
    "check-digit": "Kontrol hanesi 0 (toplam 120) geçerli; doğru hane 5 iken 6 INVALID_INPUT.",
    "expiry-month": "Ay 01 ve 12 geçerli; 00 ve 13 INVALID_INPUT.",
    "expiry-day": "GG 01 ve ayın son günü (31, 30) geçerli; GG 00 30 ve 31 günlük aylarda son gün; 31 Nisan "
                  "INVALID_INPUT.",
    "leap-year": "2024, 2000, 2028, 0000, 0004, 9996 artık; 2025, 2026, 2100, 0001, 9900 artık değil; GG 00 Şubat'ta "
                 "28 ya da 29; 29 Şubat 2025 ve 2100 INVALID_INPUT.",
    "variable-length": "Parti 20 karakter ve seri 1 karakter geçerli; 21 karakter ve boş değer INVALID_INPUT.",
    "optional-separator": "Sabit alandan sonra tek ayırıcı atlanır; art arda iki ayırıcı ve sondaki ayırıcı "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört yeni sütun adı eklenir; yeni ad çakışması satırsız da INVALID_INPUT.",
    "symbology-prefix": "`]d2` yalnız başta ve bir kez atılır, hücrede aynen kalır; `]d2]d2…` ve `]D2…` INVALID_INPUT.",
    "identifier-order": "Tanımlayıcılar her sırada gelebilir (21-01-17, 17-01).",
    "absent-identifiers": "Bulunmayan tanımlayıcının hücresi boş metin; tek tanımlayıcılı içerikler geçerli.",
    "run-on-variable": "Ayırıcısız `10ABC21XYZ` → parti `ABC21XYZ`, seri boş.",
    "separator-in-value": "Ayırıcı `<GS>` iken değerdeki `<`, `G`, `-` alanı bitirmez; yalnız `<GS>` bitirir.",
    "character-set": "82 karakterlik kümenin 20 işaretinin tamamı ve büyük/küçük harf olduğu gibi korunur; boşluk ve "
                     "`Ç` INVALID_INPUT.",
    "duplicate-identifier": "Aynı tanımlayıcı bir içerikte iki kez (17…17…) INVALID_INPUT; değer içindeki `21` metni "
                            "ve başka satırdaki aynı içerik tekrar sayılmaz.",
    "exact-names": "Yalnız boşluktan oluşan ad `\" \"` geçerli; `GTIN` varken `gtin` yeni ad; `Karekod` ile "
                   "`karekod` farklı sütun.",
    "no-trim": "Ad kırpılmaz (`\" \"`); içerikteki baştaki boşluk INVALID_INPUT.",
}
ORNEK_GECERLI = "single-char-placeholder"
ORNEK_GECERSIZ = "check-digit-wrong"
OGRETI = ("Ham içerik soldan sağa okunur: önce varsa `]d2` simge öneki bir kez atılır, sonra her adımda iki haneli "
          "tanımlayıcı okunur. GTIN (01) ve tarih (17) sabit uzunluklu olduğu için ayırıcı istemez; parti (10) ve "
          "seri (21) ayırıcıya ya da içeriğin sonuna kadar sürer, bu yüzden ayırıcısız değişken alan geri kalan her "
          "şeyi yutar. GTIN'in son hanesi mod-10 kontrol hanesidir; GG 00 ayın son günüdür ve yüzyıl her zaman "
          "istekten gelir.")
KAYNAK = ("Uzunluk ve biçim gerçekleri: GS1 Genel Spesifikasyonları, AI 01 (n2+n14), 17 (n2+n6, YYAAGG, GG 00 ayın "
          "son günü), 10 ve 21 (n2+X..20, 82 karakterlik küme) ve GS1 mod-10 kontrol hanesi; ilaç karşılıkları FDA "
          "DSCSA ürün tanımlayıcı yönergeleri. Bağlayıcı kural paketin sözleşmesidir. Beklenen sonuçlar beceri "
          "koşusundan önce elle ayrıştırıldı; kontrol haneleri ve artık yıllar yalnız aritmetik denetimi için ayrı "
          "küçük bir tam sayı hesabıyla karşılaştırıldı (beceri kodu değil). GTIN'ler ve değerler uydurmadır. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. İçerik soldan sağa okundu: `]d2` öneki (varsa) bir kez atıldı, her konumda iki haneli
tanımlayıcı okundu, sabit alanlar (01: 14 rakam, 17: 6 rakam) sayılarak, değişken alanlar (10, 21) ayırıcının ilk
geçtiği yere ya da sona kadar alındı. Kontrol hanesi: ilk 13 hanede sağdan sola ağırlık 3, 1, 3, …; hane =
(10 − toplam mod 10) mod 10. Yıl = century × 100 + YY; artık yıl: 400'e bölünür ya da 4'e bölünüp 100'e bölünmez.
Aksi belirtilmedikçe sütunlar `satir`, `karekod`; yeni adlar `gtin`, `skt`, `parti`, `seri`; `separator` `|`,
`century` `20`. Aşağıda GS karakteri (U+001D) `<U+001D>` diye yazıldı; vektörlerde gerçek karakterdir.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Bu becerinin tam sayı alanı yoktur. Not: tam sayı alanı için JSON `2.0` ile geçersiz vektör yazılmaz, çünkü
  vectors.json JCS ile yazılır ve `2.0` `2` olur. `century` metin alanıdır; sayı tipi `20` JCS'den sonra da sayıdır
  ve geçersiz kalır.

## Kontrol haneleri
- `0869999000012`: sağdan 2×3 + 1 + 0 + 0 + 0 + 0 + 9×3 + 9 + 9×3 + 9 + 6×3 + 8 + 0×3 = 105 → (10 − 5) mod 10 = 5
  → `08699990000125`. Aynı önekte 6 yazılırsa geçersiz.
- `0869999000025`: 5×3 + 2 + 27 + 9 + 27 + 9 + 18 + 8 = 115 → 5 → `08699990000255`.
- `1869999000013`: 3×3 + 1 + 27 + 9 + 27 + 9 + 18 + 8 + 1×3 = 111 → 9 → `18699990000139`.
- `0869999000123`: 3×3 + 2 + 1×3 + 27 + 9 + 27 + 9 + 18 + 8 = 112 → 8 → `08699990001238`.
- `0869999000017`: 7×3 + 1 + 27 + 9 + 27 + 9 + 18 + 8 = 120 → (10 − 0) mod 10 = 0 → `08699990000170`.

## single-char-placeholder
Sözleşmenin 1. örneği. Satır 1: `]d2` atılır; 01 → `08699990000125`; 17 `271130` → 2027-11-30; 10 → `|`'a kadar
`LOT-A12`; 21 → sona kadar `SN0001x`. Satır 2: 21 → `ABC%25`; `|` atlanır; 01 → `08699990000255`; 17 `260200`, GG 00,
2026 artık değil → 2026-02-28; parti `""`. Satır 3: 01 → `18699990000139`; isteğe bağlı `|` atlanır; 17 `280200` →
2028 artık → 2028-02-29; 10 → `37B`; seri `""`. Satır 4: `10ABC21XYZ` → ayırıcı yok, parti `ABC21XYZ`; öteki üçü `""`.
Ham hücreler `]d2` dahil aynen kalır.

## gs-control-separator
Ayırıcı U+001D. Satır 1: `]d2` + `01` `08699990000170` + `17` `290531` + `10` `B-07/x` + `<U+001D>` + `21` `0000Q1`.
01 → `08699990000170` (hane 0, yukarıda); 17 → 2029-05-31 (Mayıs 31 gün); 10 → GS'ye kadar `B-07/x`; 21 → `0000Q1`.
Satır 2: `10L9<U+001D>21S/N:42` → parti `L9`, seri `S/N:42`; GTIN ve tarih `""`.
Satır 3: `]d2` + `17301000` + `<U+001D>` + `0108699990001238` → 17 `301000`, GG 00, Ekim → 2030-10-31; isteğe bağlı GS
atlanır; 01 → `08699990001238`; parti ve seri `""`.

## multi-char-placeholder
Sözleşmenin 2. örneği; `separator` `<GS>`, `century` `21`; sütunlar `not`, `kod`; yeni adlar `G`, `E`, `B`, `S`.
Satır 1: 01 → `08699990001238`; 17 `300400` → 2130 Nisan, GG 00 → 2130-04-30. Satır 2: 10 → ilk `<GS>`'a kadar
`X<G-7` (`<`, `G`, `-` kümede; `<G-` ayırıcı değil); 21 → `q/9`. Satır 3: 17 `000200` → 2100, 100'e bölünür 400'e
bölünmez → 2100-02-28; `<GS>` atlanır; 01 → `08699990001238`. `not` sütunundaki boş hücreler denetlenmez.

## separator-length
`separator` = U+10348 dört kez (4 kod noktası; UTF-16'da 8 birim, UTF-8'de 16 bayt). Satır 1: `10A`+ayırıcı+`21B` →
parti `A`, seri `B`. Satır 2: `0108699990000125`+ayırıcı+`17271130` → GTIN `08699990000125`, isteğe bağlı ayırıcı
atlanır, 2027-11-30. Tek karakter `|` 1. örnekte, 4 karakter `<GS>` 2. örnekte. Geçersiz: `""` ve `<GS>|` (5).

## separator-digit
`separator` U+0663 (ARAPÇA-HİNT RAKAMI ÜÇ; ASCII rakam değil). Satır 1: `10A`+U+0663+`21B` → `A`, `B`. Satır 2:
`17270100`+U+0663+`10LOT` → 2027 Ocak GG 00 → 2027-01-31; ayırıcı atlanır; parti `LOT`. Geçersiz: `|0` (satırsız).

## century-format
`century` `00`: `17000200` → yıl 0, 400'e bölünür → 0000-02-29; `17010200` → 0001 artık değil → 0001-02-28;
`17040229` → 0004 artık → 0004-02-29; `17991231` → 0099-12-31. Yıl her zaman 4 rakam.
`century` `99`: `17991231` → 9999-12-31; `17000200` → 9900 (100'e bölünür, 9900/400 = 24.75) artık değil →
9900-02-28; `17960229` → 9996 (4'e bölünür, 100'e bölünmez) → 9996-02-29.
Geçersiz: `2` (satırsız), sayı `20`.

## expiry-edges
`17270101` → 2027-01-01; `17271231` → 2027-12-31; `17270131` → 2027-01-31; `17270430` → 2027-04-30; `17270400` →
2027-04-30; `17270900` → 2027-09-30; `17270800` → 2027-08-31; `17271200` → 2027-12-31.
Geçersiz: `17270010` (ay 00), `17271301` (ay 13), `17270431` (Nisan 30 gün).

## leap-year
`17240229` → 2024-02-29; `17240200` → 2024-02-29; `17000229` → 2000 (400'e bölünür) → 2000-02-29; `17000200` →
2000-02-29; `17250200` → 2025-02-28; `17250228` → 2025-02-28.
Geçersiz: `17250229` (2025 artık değil); `century` `21` ile `17000229` (2100 artık değil).

## character-set
Satır 1: `10` + `!"%&'()*+,-./:;<=>?_` (20 işaretin hepsi, 20 karakter) + `|21AZaz09` → parti 20 işaret, seri
`AZaz09` (harfler olduğu gibi). Satır 2: `21x` → seri `x` (1 karakter). Satır 3: `10lot-a12` → parti `lot-a12`
(küçük harf korunur). Geçersiz: `10ABCDEFGHIJKLMNOPQRSTU` (21 karakter), `10|21X` (boş parti), `10AB C` (boşluk),
`10ÇA` (ASCII dışı), ` 10ABC` (baştaki boşluk tanımlayıcı yerinde).

## exact-names
Sütunlar `GTIN`, ` ` (tek boşluk); `code_column` ` `; yeni adlar `gtin`, `skt`, `parti`, `seri` (`gtin` ≠ `GTIN`).
İki satırda aynı içerik `2100A`: 21 → `00A`; her satır ayrı ayrışır → `""`, `""`, `""`, `00A`. `GTIN` sütunundaki
`x` ve `""` denetlenmez, aynen taşınır. Geçersiz: tablo `karekod` iken `code_column` `Karekod`.

## no-rows
Sözleşmenin 3. örneği: 1. örneğin `rows` `[]` → sütunlar `satir`, `karekod`, `gtin`, `skt`, `parti`, `seri`; rows
`[]`. Satırsız geçersiz: `separator` `|0`, `century` `2`, `gtin_column` `satir`.

## Geçersiz içerikler (sözleşme)
`010869999000012` (13 hane); `0108699990000126` (hane 5 olmalı); `0108699990000125||1037B` (iki ayırıcı art arda);
`10ABC|` (sonda ayırıcı); `]d2]d20108699990000125` (ikinci `]d2` tanımlayıcı yerinde); `]D20108699990000125`
(büyük D atılmaz); `1727113017271130` (17 iki kez); iki satırdan ikincisi `1112345` (bilinmeyen 11, bütün girdi).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
K = ["satir", "karekod"]
YENI = ["gtin", "skt", "parti", "seri"]
GS = "\u001d"
P20 = "!\"%&'()*+,-./:;<=>?_"
HWAIR4 = "\U00010348" * 4


def GS1(satirlar, sep="|", yuzyil="20", sutunlar=K, kod="karekod", gtin="gtin", skt="skt", parti="parti",
        seri="seri"):
    return {"table": T(sutunlar, satirlar), "code_column": kod, "separator": sep, "century": yuzyil,
            "gtin_column": gtin, "expiry_column": skt, "batch_column": parti, "serial_column": seri}


def NUM(kodlar):
    return [[str(i + 1), k] for i, k in enumerate(kodlar)]


def EK(kodlar, alanlar):
    return [s + list(a) for s, a in zip(NUM(kodlar), alanlar)]


def SONUC(satirlar, sutunlar=K + YENI):
    return {"table": T(sutunlar, satirlar)}


def SKT(kodlar, tarihler, yuzyil="20", covers=("expiry-day",), oracle="expiry-edges", kimlik=None):
    return {"id": kimlik, "case": "boundary", "covers": list(covers), "oracle": oracle,
            "input": GS1(NUM(kodlar), yuzyil=yuzyil),
            "expected": SONUC(EK(kodlar, [("", t, "", "") for t in tarihler]))}


def GECERSIZ(kimlik, kod, covers=(), **kw):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": GS1(NUM([kod]), **kw)}


ORNEK1 = ["]d201086999900001251727113010LOT-A12|21SN0001x", "21ABC%25|010869999000025517260200",
          "0118699990000139|172802001037B", "10ABC21XYZ"]
ORNEK2 = [["", "010869999000123817300400"], ["", "10X<G-7<GS>21q/9"], ["kutu", "17000200<GS>0108699990001238"]]
KONTROL = ["]d2" + "0108699990000170" + "17290531" + "10B-07/x" + GS + "210000Q1", "10L9" + GS + "21S/N:42",
           "]d2" + "17301000" + GS + "0108699990001238"]
ASTRAL = ["10A" + HWAIR4 + "21B", "0108699990000125" + HWAIR4 + "17271130"]
ARAP = ["10A\u066321B", "17270100\u066310LOT"]
YUZ00 = ["17000200", "17010200", "17040229", "17991231"]
YUZ99 = ["17991231", "17000200", "17960229"]
KENAR = ["17270101", "17271231", "17270131", "17270430", "17270400", "17270900", "17270800", "17271200"]
ARTIK = ["17240229", "17240200", "17000229", "17000200", "17250200", "17250228"]
KUME = ["10" + P20 + "|21AZaz09", "21x", "10lot-a12"]
VEKTORLER = [
    # girdi sınıfları
    {"id": "single-char-placeholder", "case": "typical",
     "covers": ["absent-identifiers", "duplicate-identifier", "fixed-length", "identifier-order", "leap-year",
                "optional-separator", "run-on-variable", "separator-length", "single-char-placeholder",
                "symbology-prefix"],
     "oracle": "single-char-placeholder",
     "input": GS1(NUM(ORNEK1)),
     "expected": SONUC(EK(ORNEK1, [("08699990000125", "2027-11-30", "LOT-A12", "SN0001x"),
                                   ("08699990000255", "2026-02-28", "", "ABC%25"),
                                   ("18699990000139", "2028-02-29", "37B", ""),
                                   ("", "", "ABC21XYZ", "")]))},
    {"id": "gs-control-separator", "case": "typical",
     "covers": ["check-digit", "expiry-day", "fixed-length", "gs-control-separator", "identifier-order",
                "optional-separator", "symbology-prefix"],
     "oracle": "gs-control-separator",
     "input": GS1(NUM(KONTROL), sep=GS),
     "expected": SONUC(EK(KONTROL, [("08699990000170", "2029-05-31", "B-07/x", "0000Q1"), ("", "", "L9", "S/N:42"),
                                    ("08699990001238", "2030-10-31", "", "")]))},
    {"id": "multi-char-placeholder", "case": "typical",
     "covers": ["leap-year", "multi-char-placeholder", "optional-separator", "separator-in-value",
                "separator-length"],
     "oracle": "multi-char-placeholder",
     "input": GS1(ORNEK2, sep="<GS>", yuzyil="21", sutunlar=["not", "kod"], kod="kod", gtin="G", skt="E", parti="B",
                  seri="S"),
     "expected": SONUC([o + list(a) for o, a in zip(ORNEK2, [("08699990001238", "2130-04-30", "", ""),
                                                       ("", "", "X<G-7", "q/9"),
                                                       ("08699990001238", "2100-02-28", "", "")])],
                       ["not", "kod", "G", "E", "B", "S"])},
    # sınırlar
    {"id": "separator-four-code-points", "case": "boundary", "covers": ["optional-separator", "separator-length"],
     "oracle": "separator-length", "input": GS1(NUM(ASTRAL), sep=HWAIR4),
     "expected": SONUC(EK(ASTRAL, [("", "", "A", "B"), ("08699990000125", "2027-11-30", "", "")]))},
    {"id": "separator-empty", "case": "invalid", "covers": ["separator-length"], "oracle": "sozlesme",
     "input": GS1(NUM(["10A"]), sep="")},
    {"id": "separator-five", "case": "invalid", "covers": ["separator-length"], "oracle": "sozlesme",
     "input": GS1(NUM(["10A"]), sep="<GS>|")},
    {"id": "separator-non-ascii-digit", "case": "boundary", "covers": ["optional-separator", "separator-digit"],
     "oracle": "separator-digit", "input": GS1(NUM(ARAP), sep="\u0663"),
     "expected": SONUC(EK(ARAP, [("", "", "A", "B"), ("", "2027-01-31", "LOT", "")]))},
    {"id": "separator-digit-no-rows", "case": "invalid", "covers": ["no-rows", "separator-digit"],
     "oracle": "sozlesme", "input": GS1([], sep="|0")},
    {"id": "century-zero", "case": "boundary", "covers": ["century-format", "leap-year"], "oracle": "century-format",
     "input": GS1(NUM(YUZ00), yuzyil="00"),
     "expected": SONUC(EK(YUZ00, [("", t, "", "") for t in ["0000-02-29", "0001-02-28", "0004-02-29",
                                                             "0099-12-31"]]))},
    {"id": "century-ninety-nine", "case": "boundary", "covers": ["century-format", "leap-year"],
     "oracle": "century-format", "input": GS1(NUM(YUZ99), yuzyil="99"),
     "expected": SONUC(EK(YUZ99, [("", t, "", "") for t in ["9999-12-31", "9900-02-28", "9996-02-29"]]))},
    {"id": "century-one-digit-no-rows", "case": "invalid", "covers": ["century-format", "no-rows"],
     "oracle": "sozlesme", "input": GS1([], yuzyil="2")},
    {"id": "century-number", "case": "invalid", "covers": ["century-format"], "oracle": "sozlesme",
     "input": GS1(NUM(["17271130"]), yuzyil=20)},
    GECERSIZ("gtin-thirteen-digits", "010869999000012", ["fixed-length"]),
    GECERSIZ("check-digit-wrong", "0108699990000126", ["check-digit"]),
    SKT(KENAR, ["2027-01-01", "2027-12-31", "2027-01-31", "2027-04-30", "2027-04-30", "2027-09-30", "2027-08-31",
                "2027-12-31"], covers=["expiry-day", "expiry-month"], kimlik="expiry-edges"),
    GECERSIZ("month-zero", "17270010", ["expiry-month"]),
    GECERSIZ("month-thirteen", "17271301", ["expiry-month"]),
    GECERSIZ("april-thirty-one", "17270431", ["expiry-day"]),
    SKT(ARTIK, ["2024-02-29", "2024-02-29", "2000-02-29", "2000-02-29", "2025-02-28", "2025-02-28"],
        covers=["expiry-day", "leap-year"], oracle="leap-year", kimlik="leap-year"),
    GECERSIZ("feb-29-2025", "17250229", ["leap-year"]),
    GECERSIZ("feb-29-2100", "17000229", ["leap-year"], yuzyil="21"),
    GECERSIZ("variable-twenty-one", "10ABCDEFGHIJKLMNOPQRSTU", ["variable-length"]),
    GECERSIZ("variable-empty", "10|21X", ["variable-length"]),
    GECERSIZ("double-separator-after-fixed", "0108699990000125||1037B", ["optional-separator"]),
    GECERSIZ("trailing-separator", "10ABC|", ["optional-separator"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": GS1([]),
     "expected": SONUC([])},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": GS1([], gtin="satir")},
    # uçlar
    {"id": "character-set", "case": "edge", "covers": ["character-set", "variable-length"],
     "oracle": "character-set", "input": GS1(NUM(KUME)),
     "expected": SONUC(EK(KUME, [("", "", P20, "AZaz09"), ("", "", "", "x"), ("", "", "lot-a12", "")]))},
    GECERSIZ("value-with-space", "10AB C", ["character-set"]),
    GECERSIZ("value-non-ascii", "10\u00c7A", ["character-set"]),
    GECERSIZ("leading-space", " 10ABC", ["no-trim"]),
    {"id": "exact-names", "case": "edge", "covers": ["duplicate-identifier", "exact-names", "no-trim"],
     "oracle": "exact-names", "input": GS1([["x", "2100A"], ["", "2100A"]], sutunlar=["GTIN", " "], kod=" "),
     "expected": SONUC([["x", "2100A", "", "", "", "00A"], ["", "2100A", "", "", "", "00A"]],
                       ["GTIN", " "] + YENI)},
    {"id": "code-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": GS1(NUM(["10A"]), kod="Karekod")},
    GECERSIZ("prefix-twice", "]d2]d20108699990000125", ["symbology-prefix"]),
    GECERSIZ("prefix-uppercase", "]D20108699990000125", ["symbology-prefix"]),
    GECERSIZ("duplicate-expiry", "1727113017271130", ["duplicate-identifier"]),
    # önkoşullar ve şema
    {"id": "unsupported-identifier-one-row", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": GS1(NUM(["0108699990000125", "1112345"]))},
    {"id": "same-new-names", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": GS1(NUM(["10A"]), seri="parti")},
    {"id": "missing-century", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": {k: v for k, v in GS1(NUM(["10A"])).items() if k != "century"}},
    {"id": "extra-field", "case": "invalid", "covers": [], "oracle": "sozlesme",
     "input": {**GS1(NUM(["10A"])), "strict": True}},
]
