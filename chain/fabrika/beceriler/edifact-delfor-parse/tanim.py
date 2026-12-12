from fabrika.sema import TABLO_SONUC

AD = "edifact-delfor-parse"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Parse one UN/EDIFACT DELFOR delivery schedule message (UNA separators, release character) into a "
            "ship-to, part, delivery date and quantity table of the shared format. Use it for supplier call-off "
            "planning.")
GOVDE = (
    "Tek bir UN/EDIFACT DELFOR (teslimat çağrısı) mesajını sevk yeri–parça–tarih–miktar tablosuna çevirir. Kaynak: "
    "ISO 9735 (UN/EDIFACT sözdizimi) ve UN/EDIFACT DELFOR mesaj yapısı; yalnız aşağıdaki alt küme desteklenir.\n\n"
    "Girdi: `message` (ham mesaj metni); başka alan yoktur. Çıkış: ortak tablo.\n\n"
    "- Ayraçlar: metin `UNA` ile başlıyorsa sonraki 6 karakter sırasıyla bileşen ayracı, öğe ayracı, ondalık "
    "işareti, serbest bırakma karakteri, ayrılmış (yok sayılır), segment sonlandırıcıdır; bileşen, öğe, serbest "
    "bırakma ve sonlandırıcı birbirinden farklı, ondalık işareti `.` ya da `,` olmalı ve bu dördünden farklı "
    "olmalıdır. UNA yoksa varsayılanlar `:` `+` `.` `?` boşluk ve kesme işareti. Başka yerde geçen UNA geçersizdir.\n"
    "- Serbest bırakma karakteri ardından gelen bileşen ayracı, öğe ayracı, serbest bırakma ya da sonlandırıcıyı "
    "düz veri yapar; başka karakterden önce ya da metin sonunda gelirse girdi geçersizdir.\n"
    "- Her segment sonlandırıcıyla biter; UNA'dan ve her sonlandırıcıdan hemen sonraki `\\r` ve `\\n` atlanır. "
    "Metin bir sonlandırıcıyla (ardından yalnız `\\r`/`\\n`) bitmelidir; boş segment geçersizdir. Segment etiketi "
    "`^[A-Z]{3}$` olmalıdır.\n"
    "- Öğeler etiketten sonra 1'den, bileşenler 1'den numaralanır. Tam olarak bir `UNH` bulunmalı, öğe 2 bileşen 1 "
    "`DELFOR` olmalıdır. Yalnız UNH'den sonraki, ilk UNT'ye kadarki segmentler okunur (UNT zorunlu değil). Aşağıda "
    "sayılmayan segmentler ve niteleyiciler sözdizimi denetiminden sonra yok sayılır.\n"
    "- `NAD`, öğe 1 `ST` ise: öğe 2 bileşen 1 bir sonraki NAD+ST'ye kadar geçerli sevk yeridir; yoksa sevk yeri "
    "boş metin. Diğer NAD niteleyicileri yok sayılır.\n"
    "- `LIN`: öğe 3 bileşen 1 geçerli parça numarasıdır; boş ya da eksikse girdi geçersizdir.\n"
    "- `QTY`, öğe 1 bileşen 1 `113` ise: bileşen 2 miktardır, desen `^[0-9]{1,32}(D[0-9]{1,8})?$` (D = geçerli "
    "ondalık işareti; işaret yok). Diğer QTY niteleyicileri yok sayılır.\n"
    "- `DTM`, öğe 1 bileşen 1 `2` ise: bileşen 2 tarih, bileşen 3 biçim kodu; yalnız `102` (CCYYMMDD) kabul "
    "edilir, tarih takvimde var olan gün olmalıdır (proleptik Gregoryen, `00010101`–`99991231`). Diğer DTM "
    "niteleyicileri yok sayılır.\n"
    "- Eşleme: her QTY+113 bir LIN'den sonra gelmeli ve bir sonraki QTY, LIN, NAD ya da okumanın sonundan önce tam "
    "olarak bir DTM+2 ile izlenmelidir; aksi halde girdi geçersizdir. Açık QTY+113 yokken gelen DTM+2 yok sayılır.\n"
    "- Çıkış sütunları: `ship_to`, `part`, `delivery_date` (`YYYY-MM-DD`), `quantity`. Her QTY+113–DTM+2 çifti bir "
    "satır, mesajdaki sırayla; aynı parça–tarih birleştirilmez. Miktar yazıldığı basamaklarla, ondalık işareti `.` "
    "yapılarak yazılır (`100,50` → `100.50`). Eşleşen çift yoksa dört sütunlu satırsız tablo.\n\n"
    "Kurala uymayan tek bir segment, öğe ya da değer bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["message"],
    "description": "Ham UN/EDIFACT DELFOR mesaj metni.",
    "properties": {"message": {"type": "string"}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["default-separators", "una-separators"]
SINIRLAR = ["date-range", "no-pairs", "pairing-window", "quantity-digits", "reading-window", "segment-syntax",
            "una-rules", "unh-count"]
UCLAR = ["ignored-qualifiers", "line-breaks", "no-merge", "quantity-as-written", "release-character",
         "ship-to-scope"]
KAPSAM = {
    "default-separators": "UNA'sız, varsayılan ayraçlı gerçekçi mesaj: iki sevk yeri, iki parça, dört teslim satırı.",
    "una-separators": "UNA ile değiştirilmiş ayraçlar (`|` `*` `,` `#` ve `~`); varsayılan ayraçlarla aynı UNA da.",
    "date-range": "`00010101`, `99991231`, `15821010`, `20240229`, `20000229` geçerli; `00000101`, `20260229` ve "
                  "biçim kodu `203` INVALID_INPUT.",
    "no-pairs": "QTY+113 yok (yalnız QTY+3 ve açıkta DTM+2): dört sütunlu satırsız tablo.",
    "pairing-window": "QTY+113 ile bir sonraki QTY, LIN, NAD ya da okuma sonu arasında DTM+2 yoksa ya da iki tane "
                      "ise ve LIN'den önce gelen QTY+113 INVALID_INPUT.",
    "quantity-digits": "32 tam ve 8 kesir basamaklı miktar geçerli; 33 tam ya da 9 kesir basamağı, eksi işareti "
                       "INVALID_INPUT.",
    "reading-window": "UNH'den önceki ve ilk UNT'den sonraki segmentler okunmaz; UNT yoksa metin sonuna kadar okunur.",
    "segment-syntax": "Sonlandırıcısız bitiş, boş segment, küçük harfli etiket, sonlandırıcıdan sonra boşluk "
                      "INVALID_INPUT.",
    "una-rules": "Aynı ayraç iki kez, `;` ondalık işareti, ondalık işaretinin bileşen ayracıyla aynı olması ve "
                 "metnin başı dışındaki UNA INVALID_INPUT.",
    "unh-count": "UNH yok, iki UNH ya da öğe 2 bileşen 1 `DELJIT` INVALID_INPUT.",
    "release-character": "`?+`, `?:`, `??`, `?'` düz veri; harften, ondalık işaretinden ya da boşluktan önceki ve "
                         "metin sonundaki serbest bırakma INVALID_INPUT.",
    "line-breaks": "Sonlandırıcıdan sonra `\\n` ya da `\\r\\n` atlanır, satır sonu hiç olmayabilir; boşluk atlanmaz.",
    "ship-to-scope": "NAD+ST bir sonrakine kadar geçerli; araya giren NAD+BY/SU değiştirmez; NAD+ST yoksa boş metin.",
    "ignored-qualifiers": "QTY+1/+3/+48, DTM+137 ve açık QTY+113 yokken gelen DTM+2 yok sayılır; pencere içindeki "
                          "SCC, PIA ve DTM+137 eşlemeyi bozmaz.",
    "no-merge": "Aynı sevk yeri, parça ve tarih üç kez: üç ayrı satır.",
    "quantity-as-written": "`007`, `5.000`, `0` olduğu gibi; virgüllü `100,50` → `100.50`.",
}
ORNEK_GECERLI = "una-custom-separators"
ORNEK_GECERSIZ = "missing-terminator"
OGRETI = ("Önce ayraçlar belirlenir (UNA ya da varsayılan), sonra metin serbest bırakma karakterine dikkat edilerek "
          "segmentlere, öğelere ve bileşenlere bölünür. UNH ile ilk UNT arasındaki segmentler sırayla yürünür: NAD+ST "
          "sevk yerini, LIN parçayı belirler; her QTY+113 kendi penceresindeki tek DTM+2 ile bir satır olur. Miktar "
          "yazıldığı gibi kalır, yalnız ondalık işareti noktaya çevrilir; tarih takvimde var olmalıdır.")
KAYNAK = ("Sözdizimi: ISO 9735-1 (UN/EDIFACT), UNA hizmet dizisi, serbest bırakma karakteri ve varsayılan ayraçlar "
          "(UNOA/UNOC). Mesaj: UN/EDIFACT DELFOR (D.96A) segment yapısı; QTY 6063 niteleyici 113 (teslim edilecek "
          "miktar), DTM 2005 niteleyici 2 (istenen teslim tarihi), 2379 biçim kodu 102 (CCYYMMDD), NAD 3035 ST "
          "(sevk yeri). Beklenen satırlar beceri koşusundan önce elle, mesaj segment segment okunarak yazıldı; "
          "tarihlerin takvim geçerliliği yalnız aritmetik denetimi için `datetime.date` ile ayrıca karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: mesaj ayraçlara göre segmentlere bölündü, UNH ile ilk UNT arası sırayla yüründü. Çıkış sütunları
ship_to, part, delivery_date, quantity. Mesajlarda UNT sayacı ve UNB/UNZ başvurusu doğru yazıldı (sözleşme
denetlemiyor; sınanmadı).

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Segment etiketi, ilk (kaçışsız) öğe ayracına kadarki metindir; vektörlerde etiketin bileşeni yoktur.
- `\\r\\n` ikilisi "hemen sonraki `\\r` ve `\\n`" kapsamındadır; boş satır (`\\n\\n`) ve `\\n\\r` sınanmadı.
- Pencere içinde yalnız QTY+113 dışı QTY ve ST dışı NAD bulunan durumlar sınanmadı ("bir sonraki QTY/NAD" her
  QTY/NAD mı, yalnız QTY+113 / NAD+ST mi açık değil).

## default-separators (satır sonu `\\n`)
UNB, UNH+1+DELFOR, BGM, DTM+137 (yok sayılır), NAD+ST+FABRIKA-A, NAD+BY, NAD+SU (ikisi sevk yerini değiştirmez),
LIN PN-100, PIA, SCC, QTY+113:500:PCE, DTM+2 20261215, QTY+113:250:PCE, DTM+2 20261222, LIN PN-200, QTY+3:1200 (yok
sayılır), SCC, QTY+113:40, DTM+2 20261215, NAD+ST+FABRIKA-B, LIN PN-100, QTY+113:100, DTM+2 20261218, UNT+23, UNZ.
Satırlar: FABRIKA-A/PN-100/2026-12-15/500; FABRIKA-A/PN-100/2026-12-22/250; FABRIKA-A/PN-200/2026-12-15/40;
FABRIKA-B/PN-100/2026-12-18/100.

## una-separators
`UNA|*,# ~` → bileşen `|`, öğe `*`, ondalık `,`, serbest bırakma `#`, ayrılmış boşluk, sonlandırıcı `~`; satır
sonu `\\r\\n`. `NAD*ST*DEPO#*1` → `DEPO*1`; `LIN***PN+300:A` → parça `PN+300:A` (varsayılan ayraçlar düz veri);
`QTY*113|12,5` → `12.5`; `QTY*113|0,125` → `0.125`. Satırlar DEPO*1/PN+300:A/2026-12-16/12.5 ve 2026-12-23/0.125.
`UNA:+.? '` (varsayılanların aynısı, satır sonu yok) → A/PN-1/2026-12-10/10.
`UNA:+,? '` (virgül ondalık) → `100,50` → `100.50`, `7` → `7`. Bu mesajda `1.5` → INVALID_INPUT.

## no-pairs
LIN, QTY+3:20, DTM+2 (açık QTY+113 yok, yok sayılır) → rows [].

## quantity-digits
`99999999999999999999999999999999` (32 dokuz), `1.12345678`, `0` → olduğu gibi. 33 dokuz → INVALID_INPUT;
`1.123456789` → INVALID_INPUT; `-5` → INVALID_INPUT.

## quantity-as-written
`007` → `007`; `5.000` → `5.000`; `0` → `0` (baştaki/sondaki sıfırlar korunur).

## date-range
`00010101` → 0001-01-01; `99991231` → 9999-12-31; `15821010` → 1582-10-10 (proleptik, Jülyen boşluğu yok);
`20240229` → 2024-02-29 (4'e bölünür); `20000229` → 2000-02-29 (400'e bölünür).
`00000101` (yıl 0) → INVALID_INPUT; `20260229` (2026 artık değil) → INVALID_INPUT; `DTM+2:202612151200:203` →
INVALID_INPUT.

## reading-window
UNH'den önce LIN PN-X, QTY+113:1, DTM+2; UNT'den sonra LIN PN-Y, QTY+113:2, DTM+2 → okunmaz.
İçeride NAD+ST+A, LIN PN-1, QTY+113:10, DTM+2 20261210 → tek satır A/PN-1/2026-12-10/10.
UNT'siz mesaj: UNB, UNH, BGM, LIN PN-9, QTY+113:5, DTM+2 20261209 (metin sonu) → ``/PN-9/2026-12-09/5 (NAD+ST yok →
sevk yeri boş metin).

## pairing-window ve ignored-qualifiers
NAD+ST+DEPO-3, LIN PN-5, DTM+2 20261201 (açık QTY+113 yok → yok sayılır), QTY+1:999, QTY+48:20 (yok sayılır),
QTY+113:60, SCC+1, PIA, DTM+137 20261205 (pencere içinde ama DTM+2 değil), DTM+2 20261207, QTY+3:75 →
DEPO-3/PN-5/2026-12-07/60.
Geçersiz: QTY+113 sonra LIN (DTM+2 yok); QTY+113 sonra UNT (DTM+2 yok); QTY+113, DTM+2, DTM+2; LIN'siz QTY+113.

## no-merge
NAD+ST+A, LIN PN-1, QTY+113:10/DTM 20261210, QTY+113:15/DTM 20261210, LIN PN-1, QTY+113:20/DTM 20261210 → üç satır
A/PN-1/2026-12-10 ile 10, 15, 20.

## ship-to-scope
Bkz. default-separators (NAD+BY ve NAD+SU sevk yerini değiştirmez, ikinci NAD+ST değiştirir) ve UNT'siz mesaj (NAD+ST
yok → boş metin).

## release-character
`NAD+ST+DEPO?+1::92` → `DEPO+1`. `LIN+++PN?:7???'X:IN` → `PN`, `?:` → `:`, `7`, `??` → `?`, `?'` → `'`, `X`,
bileşen ayracı → parça `PN:7?'X`. Satır DEPO+1/PN:7?'X/2026-12-11/3.
Geçersiz: `PN?A` (harften önce), `PN?.1` (ondalık işaretinden önce), `PN? 1` (ayrılmış boşluktan önce), metnin
son karakteri `?`.

## line-breaks
`\\n` (default-separators), `\\r\\n` (una-separators), satır sonu yok (UNA:+.? ' mesajı) → aynı okuma.
Sonlandırıcıdan sonra boşluk (`' LIN`) → etiket ` LIN` → INVALID_INPUT.

## segment-syntax
Sonlandırıcısız bitiş (`UNH+1+DELFOR:D:96A:UN`), boş segment (`''`), küçük harfli `lin` → INVALID_INPUT.

## una-rules
`UNA::.? '` (bileşen = öğe), `UNA:+;? '` (ondalık `;`), `UNA,+,? '` (ondalık = bileşen), UNB'den sonra gelen
`UNA+X` segmenti (etiketi tam `UNA`, başka kuralı bozmaz) → INVALID_INPUT.

## unh-count
UNH yok; iki UNH (ikincisi UNT'den sonra); `UNH+1+DELJIT:D:96A:UN` → INVALID_INPUT.
"""

SUTUNLAR = ["ship_to", "part", "delivery_date", "quantity"]
UNB = "UNB+UNOC:3+TEDARIKCI:ZZ+MUSTERI:ZZ+261201:0800+R1"
UNH = "UNH+1+DELFOR:D:96A:UN"
BGM = "BGM+241+DF-1+9"
UNZ = "UNZ+1+R1"


def BIRLESTIR(segmentler, son="'", satir="\n", una=""):
    return una + "".join(s + son + satir for s in segmentler)


def MESAJ(govde, satir="\n", once=(), sonra=()):
    """UNB, [once], UNH, BGM, govde, UNT (sayaç UNH..UNT), [sonra], UNZ; varsayılan ayraçlar."""
    unt = f"UNT+{len(govde) + 3}+1"
    return BIRLESTIR([UNB, *once, UNH, BGM, *govde, unt, *sonra, UNZ], satir=satir)


def E(mesaj):
    return {"message": mesaj}


def SONUC(satirlar):
    return {"table": {"columns": SUTUNLAR, "rows": [list(s) for s in satirlar]}}


def LIN(parca):
    return f"LIN+++{parca}:IN"


def Q(miktar):
    return f"QTY+113:{miktar}"


def D(tarih, bicim="102"):
    return f"DTM+2:{tarih}:{bicim}"


def GECERSIZ(kimlik, mesaj, covers):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": E(mesaj)}


TIPIK = ["DTM+137:20261201:102", "NAD+ST+FABRIKA-A::92", "NAD+BY+ALICI-01::92", "NAD+SU+TED-77::92",
         LIN("PN-100"), "PIA+1+REV-C:EC", "SCC+1", Q("500:PCE"), D("20261215"), Q("250:PCE"), D("20261222"),
         LIN("PN-200"), "QTY+3:1200", "SCC+4", Q("40"), D("20261215"), "NAD+ST+FABRIKA-B::92", LIN("PN-100"), Q("100"),
         D("20261218")]
OZEL = ("UNA|*,# ~\r\n"
        + BIRLESTIR(["UNB*UNOC|3*TEDARIKCI*MUSTERI*261201|0800*R2", "UNH*7*DELFOR|D|96A|UN", "BGM*241*DF-2*9",
                     "NAD*ST*DEPO#*1", "LIN***PN+300:A", "QTY*113|12,5", "DTM*2|20261216|102", "QTY*113|0,125",
                     "DTM*2|20261223|102", "UNT*9*7", "UNZ*1*R2"], son="~", satir="\r\n"))
KISA = ["NAD+ST+A::92", LIN("PN-1"), Q("10"), D("20261210")]
VIRGUL = ["NAD+ST+A::92", LIN("PN-1"), Q("100,50"), D("20261210"), Q("7"), D("20261211")]
N32 = "9" * 32
P = ["pairing-window"]
R = ["release-character"]
SS = ["segment-syntax"]
UR = ["una-rules"]
UH = ["unh-count"]
TR = ["date-range"]
QD = ["quantity-digits"]
VEKTORLER = [
    {"id": "default-separators", "case": "typical", "covers": ["default-separators", "ignored-qualifiers",
                                                               "line-breaks", "ship-to-scope"],
     "oracle": "default-separators", "input": E(MESAJ(TIPIK)),
     "expected": SONUC([("FABRIKA-A", "PN-100", "2026-12-15", "500"), ("FABRIKA-A", "PN-100", "2026-12-22", "250"),
                        ("FABRIKA-A", "PN-200", "2026-12-15", "40"), ("FABRIKA-B", "PN-100", "2026-12-18", "100")])},
    {"id": "una-custom-separators", "case": "typical", "covers": ["line-breaks", "quantity-as-written",
                                                                  "release-character", "una-separators"],
     "oracle": "una-separators", "input": E(OZEL),
     "expected": SONUC([("DEPO*1", "PN+300:A", "2026-12-16", "12.5"), ("DEPO*1", "PN+300:A", "2026-12-23", "0.125")])},
    {"id": "una-default-values", "case": "typical", "covers": ["line-breaks", "una-separators"],
     "oracle": "una-separators", "input": E("UNA:+.? '" + MESAJ(KISA, satir="")),
     "expected": SONUC([("A", "PN-1", "2026-12-10", "10")])},
    {"id": "una-comma-decimal", "case": "typical", "covers": ["quantity-as-written", "una-separators"],
     "oracle": "una-separators", "input": E("UNA:+,? '\n" + MESAJ(VIRGUL)),
     "expected": SONUC([("A", "PN-1", "2026-12-10", "100.50"), ("A", "PN-1", "2026-12-11", "7")])},
    GECERSIZ("dot-under-comma-decimal", "UNA:+,? '\n" + MESAJ(["NAD+ST+A::92", LIN("PN-1"), Q("1.5"),
                                                              D("20261210")]), ["una-separators"]),
    # sınırlar
    {"id": "no-pairs", "case": "boundary", "covers": ["ignored-qualifiers", "no-pairs"], "oracle": "no-pairs",
     "input": E(MESAJ(["NAD+ST+A::92", LIN("PN-1"), "QTY+3:20", D("20261210")])), "expected": SONUC([])},
    {"id": "quantity-digits", "case": "boundary", "covers": ["quantity-digits"], "oracle": "quantity-digits",
     "input": E(MESAJ(["NAD+ST+A::92", LIN("PN-1"), Q(N32), D("20261210"), Q("1.12345678"), D("20261211"), Q("0"),
                       D("20261212")])),
     "expected": SONUC([("A", "PN-1", "2026-12-10", N32), ("A", "PN-1", "2026-12-11", "1.12345678"),
                        ("A", "PN-1", "2026-12-12", "0")])},
    GECERSIZ("quantity-33-digits", MESAJ([LIN("PN-1"), Q("9" * 33), D("20261210")]), QD),
    GECERSIZ("quantity-9-decimals", MESAJ([LIN("PN-1"), Q("1.123456789"), D("20261210")]), QD),
    GECERSIZ("quantity-negative", MESAJ([LIN("PN-1"), Q("-5"), D("20261210")]), QD),
    {"id": "date-range", "case": "boundary", "covers": ["date-range"], "oracle": "date-range",
     "input": E(MESAJ(["NAD+ST+A::92", LIN("PN-1"), Q("1"), D("00010101"), Q("2"), D("99991231"), Q("3"),
                       D("15821010"), Q("4"), D("20240229"), Q("5"), D("20000229")])),
     "expected": SONUC([("A", "PN-1", "0001-01-01", "1"), ("A", "PN-1", "9999-12-31", "2"),
                        ("A", "PN-1", "1582-10-10", "3"), ("A", "PN-1", "2024-02-29", "4"),
                        ("A", "PN-1", "2000-02-29", "5")])},
    GECERSIZ("date-year-zero", MESAJ([LIN("PN-1"), Q("1"), D("00000101")]), TR),
    GECERSIZ("date-not-leap", MESAJ([LIN("PN-1"), Q("1"), D("20260229")]), TR),
    GECERSIZ("date-format-203", MESAJ([LIN("PN-1"), Q("1"), D("202612151200", "203")]), TR),
    {"id": "reading-window", "case": "boundary", "covers": ["reading-window"], "oracle": "reading-window",
     "input": E(MESAJ(KISA, once=(LIN("PN-X"), Q("1"), D("20261201")),
                      sonra=(LIN("PN-Y"), Q("2"), D("20261202")))),
     "expected": SONUC([("A", "PN-1", "2026-12-10", "10")])},
    {"id": "no-unt", "case": "boundary", "covers": ["reading-window", "ship-to-scope"], "oracle": "reading-window",
     "input": E(BIRLESTIR([UNB, UNH, BGM, LIN("PN-9"), Q("5"), D("20261209")])),
     "expected": SONUC([("", "PN-9", "2026-12-09", "5")])},
    {"id": "pairing-window", "case": "boundary", "covers": ["ignored-qualifiers", "pairing-window"],
     "oracle": "pairing-window",
     "input": E(MESAJ(["NAD+ST+DEPO-3::92", LIN("PN-5"), D("20261201"), "QTY+1:999", "QTY+48:20", Q("60"), "SCC+1",
                       "PIA+1+REV-D:EC", "DTM+137:20261205:102", D("20261207"), "QTY+3:75"])),
     "expected": SONUC([("DEPO-3", "PN-5", "2026-12-07", "60")])},
    GECERSIZ("pair-missing-before-lin", MESAJ([LIN("PN-1"), Q("5"), LIN("PN-2"), Q("6"), D("20261210")]), P),
    GECERSIZ("pair-missing-at-unt", MESAJ([LIN("PN-1"), Q("5"), D("20261210"), Q("6")]), P),
    GECERSIZ("pair-two-dates", MESAJ([LIN("PN-1"), Q("5"), D("20261210"), D("20261211")]), P),
    GECERSIZ("qty-before-lin", MESAJ(["NAD+ST+A::92", Q("5"), D("20261210")]), P),
    GECERSIZ("missing-terminator", "UNH+1+DELFOR:D:96A:UN", SS),
    GECERSIZ("empty-segment", MESAJ(KISA).replace("BGM+241+DF-1+9'", "BGM+241+DF-1+9''"), SS),
    GECERSIZ("lowercase-tag", MESAJ(["NAD+ST+A::92", "lin+++PN-1:IN", Q("5"), D("20261210")]), SS),
    GECERSIZ("space-after-terminator", MESAJ(KISA, satir="").replace("'LIN", "' LIN"), ["line-breaks"]),
    GECERSIZ("una-duplicate-separator", "UNA::.? '\n" + MESAJ(KISA), UR),
    GECERSIZ("una-bad-decimal", "UNA:+;? '\n" + MESAJ(KISA), UR),
    GECERSIZ("una-decimal-equals-component", "UNA,+,? '\n" + MESAJ(KISA), UR),
    GECERSIZ("una-not-at-start", MESAJ(KISA).replace(UNB + "'\n", UNB + "'\nUNA+X'\n"), UR),
    GECERSIZ("unh-missing", BIRLESTIR([UNB, BGM, *KISA, "UNT+6+1", UNZ]), UH),
    GECERSIZ("unh-twice", MESAJ(KISA, sonra=("UNH+2+DELFOR:D:96A:UN", "UNT+2+2"))
             .replace("UNZ+1+R1", "UNZ+2+R1"), UH),
    GECERSIZ("unh-not-delfor", MESAJ(KISA).replace("DELFOR", "DELJIT"), UH),
    # uçlar
    {"id": "no-merge", "case": "edge", "covers": ["no-merge"], "oracle": "no-merge",
     "input": E(MESAJ(["NAD+ST+A::92", LIN("PN-1"), Q("10"), D("20261210"), Q("15"), D("20261210"), LIN("PN-1"),
                       Q("20"), D("20261210")])),
     "expected": SONUC([("A", "PN-1", "2026-12-10", "10"), ("A", "PN-1", "2026-12-10", "15"),
                        ("A", "PN-1", "2026-12-10", "20")])},
    {"id": "quantity-as-written", "case": "edge", "covers": ["quantity-as-written"], "oracle": "quantity-as-written",
     "input": E(MESAJ(["NAD+ST+A::92", LIN("PN-1"), Q("007"), D("20261210"), Q("5.000"), D("20261211"), Q("0"),
                       D("20261212")])),
     "expected": SONUC([("A", "PN-1", "2026-12-10", "007"), ("A", "PN-1", "2026-12-11", "5.000"),
                        ("A", "PN-1", "2026-12-12", "0")])},
    {"id": "release-character", "case": "edge", "covers": ["release-character"], "oracle": "release-character",
     "input": E(MESAJ(["NAD+ST+DEPO?+1::92", "LIN+++PN?:7???'X:IN", Q("3"), D("20261211")])),
     "expected": SONUC([("DEPO+1", "PN:7?'X", "2026-12-11", "3")])},
    GECERSIZ("release-before-letter", MESAJ(["NAD+ST+A::92", LIN("PN?A"), Q("3"), D("20261211")]), R),
    GECERSIZ("release-before-decimal-mark", MESAJ(["NAD+ST+A::92", LIN("PN?.1"), Q("3"), D("20261211")]), R),
    GECERSIZ("release-before-space", MESAJ(["NAD+ST+A::92", LIN("PN? 1"), Q("3"), D("20261211")]), R),
    GECERSIZ("release-at-end", MESAJ(KISA, satir="") + "?", R),
    # şema
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E(MESAJ(KISA)), "charset": "UNOC"}},
]
