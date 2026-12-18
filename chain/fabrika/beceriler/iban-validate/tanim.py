from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "iban-validate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Validate account numbers in a table column by IBAN format, the country length given in the request "
            "and the mod 97 check, appending electronic form, country, validity and reason columns.")
GOVDE = (
    "Her satırdaki hesap numarasını IBAN biçimi, istekte verilen ülke uzunluğu ve mod 97 kontrol hanesiyle "
    "doğrular; boşluksuz (elektronik) biçimi, ülke kodunu, geçerlik sonucunu ve red gerekçesini dört yeni sütun "
    "olarak en sona ekler (`electronic_column`, `country_column`, `valid_column`, `reason_column`). Kaynak: "
    "IBAN'ın kamuya açık genel yapı ve doğrulama tanımı. Ülke uzunlukları kodda yoktur, istekte verilir.\n\n"
    "Girdi: `table`, `number_column`, `country_lengths` (1–100 öğe; her öğe tam olarak `country` ve `length`), "
    "`electronic_column`, `country_column`, `valid_column`, `reason_column`; bütün alanlar zorunludur, başka alan "
    "yoktur.\n\n"
    "- `country` `^[A-Z]{2}$` metni (büyük ASCII harf); `length` 15–34 JSON tam sayısı; ülkeler birbirinden "
    "farklı. Satır olmasa da doğrulanır.\n"
    "- Satır başına sırayla, ilk tutmayan sınamada durulur: 1. Biçim: hücre boşluksuz `^[A-Z0-9]+$` ya da gruplu "
    "`^[A-Z0-9]{4}( [A-Z0-9]{4})* [A-Z0-9]{1,4}$` desenine tam uyar; boşluksuz biçimin 1–2. karakteri büyük ASCII "
    "harf, 3–4. karakteri rakamdır (aksi `format`). 2. Ülke: ilk iki harf `country_lengths` içinde (aksi "
    "`country`). 3. Uzunluk: boşluksuz biçimin karakter sayısı o ülkenin `length` değerine eşit (aksi `length`). "
    "4. Mod 97: ilk dört karakter sona alınır, harfler A = 10 … Z = 35 ile değiştirilir, kesin tam sayının 97'ye "
    "bölümünden kalan 1 (aksi `checksum`).\n"
    "- Yazılan: elektronik biçim (biçim bozuksa `\"\"`), ilk iki harf (biçim bozuksa `\"\"`), `\"true\"`/`\"false\"`, "
    "geçerliyse `\"\"` ya da gerekçe. Boş hücre dahil her numara metni satır sonucudur, girdi hatası değildir; "
    "yinelenen numaralar ayrı ayrı denetlenir.\n\n"
    "Önkoşullar: bütün hücreler metindir; her satır başlık genişliğindedir; `number_column` tabloda vardır; dört "
    "yeni sütun tabloda yoktur ve birbirinden farklıdır. Adlar birebir dizgidir. Satırsız tablo: yalnız dört sütun "
    "adı eklenir.\n\n"
    "Kapsam dışı: ülke içi hesap kısmının (BBAN) yapısı, bankanın ya da hesabın varlığı, BIC/SWIFT, kontrol "
    "hanelerinin 02–98 aralığı, küçük harfi büyüğe çevirme ya da başka biçim onarımı. Beceri kredi, yatırım, faiz "
    "mevzuatı ya da hukuki görüş vermez; ödeme yapılabilirliği hakkında görüş bildirmez.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "number_column", "country_lengths", "electronic_column", "country_column",
                 "valid_column", "reason_column"],
    "description": "Tablo, numara sütunu, ülke uzunlukları tablosu ve dört yeni sütun adı.",
    "properties": {
        "table": TABLO, "number_column": SUTUN_ADI,
        "country_lengths": {"type": "array", "minItems": 1, "maxItems": 100, "items": {
            "type": "object", "additionalProperties": False, "required": ["country", "length"],
            "properties": {"country": {"type": "string", "pattern": "^[A-Z]{2}$"},
                           "length": {"type": "integer", "minimum": 15, "maximum": 34}}}},
        "electronic_column": SUTUN_ADI, "country_column": SUTUN_ADI, "valid_column": SUTUN_ADI,
        "reason_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["compact-form", "grouped-form"]
SINIRLAR = ["country-lengths-count", "last-group-size", "length-match", "length-range", "min-format-length",
            "no-rows"]
UCLAR = ["check-digits-unrestricted", "check-order", "duplicate-numbers", "exact-names", "format-defects",
         "letter-values", "near-checksum", "untouched-columns"]
KAPSAM = {
    "compact-form": "Boşluksuz numaralar, üç ülke (16, 18, 22 karakter); geçerli satırlar ve bir `checksum` reddi.",
    "grouped-form": "Dörtlü gruplu numaralar, son grup 2 ve 3 karakter; elektronik biçim boşluksuz yazılır.",
    "country-lengths-count": "`country_lengths` 1 ve 100 öğe geçerli (100 öğede son ülke de aranır); boş dizi ve "
                             "101 öğe INVALID_INPUT.",
    "length-range": "`length` 15 ve 34 geçerli (34 karakterlik numara 56 haneli tam sayıyla kesin hesaplanır); "
                    "14, 35, `\"16\"` ve `true` INVALID_INPUT.",
    "length-match": "QZ için 16: mod 97'si tutan 15 ve 17 karakterlik numaralar `length`, 16 karakter geçerli.",
    "last-group-size": "Gruplu biçimde son grup 1 ve 4 karakter geçerli; 5 karakter ve sondaki boşluk (boş son "
                       "grup) `format`.",
    "min-format-length": "4 karakterlik `QZ45` biçime uyar ve `length` olur; 3 karakter ve 1 karakter `format`; "
                         "tabloda olmayan `XQ12` `country`.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; yinelenen ülke satırsız tabloda da INVALID_INPUT.",
    "check-digits-unrestricted": "Kontrol haneleri `00`, `01`, `02`, `97`, `98`, `99` mod 97 tutunca geçerli "
                                 "(02–98 aralığı denetlenmez).",
    "check-order": "İlk tutmayan sınamada durulur: bilinmeyen ülke ve yanlış uzunluk `country`; yanlış uzunluk ve "
                   "tutmayan mod 97 `length`; küçük harfli ülke `format`. `country`, `length`, `checksum` "
                   "satırlarında elektronik biçim ve ülke yazılır.",
    "duplicate-numbers": "Aynı numara (boşluksuz ve gruplu yazımıyla) ve aynı hatalı numara her satırda ayrı "
                         "denetlenir.",
    "exact-names": "Yalnız boşluktan oluşan sütun adı ` ` numara sütunu; `Hesap` varken `hesap`, `e` varken `E`, "
                   "` e`, `e ` yeni sütun adı olarak geçerli; `Hesap` yerine `hesap` aranırsa INVALID_INPUT.",
    "format-defects": "Tire, nokta, sekme, baştaki ve sondaki boşluk, sondaki satır sonu, bölünmez boşluk, dörtlü "
                      "olmayan grup, yanlış yerde boşluk, tam genişlikli rakam, Türkçe harf, küçük harf, 1–4. "
                      "karakter kuralı ihlalleri `format`.",
    "letter-values": "Hesap kısmında A = 10 ve Z = 35; `0` yerine `O` (24) ya da `Z` yerine `A` `checksum`.",
    "near-checksum": "Kalan 0, 2, 28 ve 50 (bir hane değişmiş, iki hane yer değiştirmiş) `checksum`.",
    "untouched-columns": "Adı geçmeyen sütunlardaki IBAN'a benzeyen küçük harfli, boş ve Türkçe metin hücreler "
                         "denetlenmez, aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "duplicate-country"
OGRETI = ("Numara önce biçimce okunur (boşluksuz ya da dörtlü gruplu, büyük harf ve rakam); sonra ülke istekteki "
          "tabloda aranır, uzunluk karşılaştırılır ve en son mod 97 hesaplanır: ilk dört karakter sona alınır, "
          "harfler iki haneli sayılara (A = 10 … Z = 35) açılır, kalan 1 olmalıdır. İlk tutmayan sınama gerekçe "
          "olur. Hatalı numara veri sonucudur; yalnız tablo, adlar ve ülke tablosu girdiyi reddeder.")
KAYNAK = ("IBAN'ın kamuya açık genel yapı ve doğrulama tanımı (iki harfli ülke kodu, iki haneli kontrol numarası, "
          "ülkeye özgü hesap kısmı; ilk dört karakter sona alınır, A = 10 … Z = 35, 97'ye bölümden kalan 1). "
          "ISO 13616 ve ISO/IEC 7064 metinleri ile IBAN kayıt tablosu kopyalanmadı; ülke kodları (QZ, ZY, XQ, "
          "QM, XA, XB, XC, ZZ, YV ve 100 öğelik listedekiler) ve hesap kısımları elle kurulmuştur, gerçek ülke "
          "uzunluklarına ya da hesaplara ait değildir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; "
          "harf açılımı ve kalanlar yalnız aritmetik denetimi için ayrı küçük bir tam sayı hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda sınamalar sözleşmedeki sırayla uygulanır (biçim, ülke, uzunluk, mod 97) ve ilk
tutmayan gerekçe yazılır. Mod 97: ilk dört karakter sona alınır, harfler A = 10, B = 11, …, Z = 35 ile açılır;
açılım 9 haneli parçalarla, her adımda önceki kalan başa yazılarak bölünür. Aşağıdaki açılımlar boşluksuz tek
sayıdır. Ülke kodları ve hesap kısımları elle kurulmuştur, gerçek değildir.

Harf değerleri: A 10, B 11, C 12, D 13, E 14, F 15, G 16, H 17, I 18, J 19, K 20, L 21, M 22, N 23, O 24, P 25,
Q 26, R 27, S 28, T 29, U 30, V 31, W 32, X 33, Y 34, Z 35.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- Sonuç ortak tablo sonucudur: `{"table": {...}}`; dört yeni sütun en sona, sözleşmedeki sırayla.
- "Desene tam uyma" bütün dizginin desene uyması demektir; sondaki satır sonu (`\\n`) `[A-Z0-9]` içinde
  olmadığından biçim bozukluğudur.
- Bölünmez boşluk (U+00A0) desendeki tek boşluk (U+0020) değildir, `format`.
- Yeni sütun adları için şema boş olmayan metin ister (ortak tablo sütun adları boş olamaz). Boş yeni sütun adını
  sınayan vektör yazılmadı; sözleşme bunu yalnız ortak tablo kuralından dolaylı söylüyor.
- `length` için `15.0`: sözleşmede geçersiz örneği olarak geçer, ama vectors.json JCS ile yazıldığından `15.0`
  `15` olur ve girdi geçerli hâle gelir; bu yüzden vektör yazılmadı. Yinelenen JSON anahtarı INVALID_JSON
  olduğundan nesne vektörüyle sınanamaz.

## contract-example-1
Sözleşme Örnek 1. QZ 16, ZY 18.
- `QZ45 WXYZ 1234 5678` → `QZ45WXYZ12345678` → `WXYZ12345678QZ45` → 3233343512345678263545:
  323334351 mod 97 = 80; 802345678 mod 97 = 90; 90263545 mod 97 = 1 → geçerli.
- `ZY46AB01C234567890` → `AB01C234567890ZY46` → 10110112234567890353446, mod 97 = 1 → geçerli.
- `QZ45 WXYZ 1234 5679` → 3233343512345679263545, mod 97 = 28 → `checksum`.

## contract-example-2
Sözleşme Örnek 2 (elle değerlendirme sözleşmede): küçük harf, çift boşluk, `QZAB` (3–4. karakter harf), boş
hücre → `format`; `XQ12 3456` → `XQ123456`, XQ yok → `country`; `QZ45WXYZ1234567` 15 ≠ 16 → `length`;
`ZY46 AB01 C234 5678 90` (son grup 2) → geçerli.

## compact-form
QZ 16, ZY 18, ZZ 22. `musteri` ve `not` sütunları aynen.
- `QZ64KLMN98765432` → `KLMN98765432QZ64` → 2021222398765432263564: 202122239 mod 97 = 41; 418765432 mod 97 = 39;
  39263564 mod 97 = 1 → geçerli.
- `ZY50PQ7RS0123456AB` → 25267272801234561011353450, mod 97 = 1 → geçerli.
- `ZZ27AB12CD34EF56GH78IJ` → 1011121213341415561617781819353527, mod 97 = 1 → geçerli.
- `ZY50PQ7RS0123456BA` (son iki harf yer değiştirmiş) → 25267272801234561110353450, mod 97 = 55 → `checksum`.

## grouped-form
ZY 18, XC 19, ZZ 22.
- `ZY50 PQ7R S012 3456 AB` (son grup 2) → `ZY50PQ7RS0123456AB`, yukarıdaki gibi geçerli.
- `XC31 MN3P Q6RS 9TV2 WX8` (son grup 3) → `XC31MN3PQ6RS9TV2WX8` → 2223325266272892931232338331231, mod 97 = 1 →
  geçerli.
- `ZZ27 AB12 CD34 EF56 GH78 IJ` → geçerli (compact-form ile aynı değer).
- `XC31 MN3P Q6RS 9TV2 WX9` → 2223325266272892931232339331231, mod 97 = 28 → `checksum`.

## last-group-size
QZ 16, XB 17.
- `QZ64 KLMN 9876 5432` son grup 4 → geçerli (compact-form).
- `XB73 GH2J K7LM 9NP3 Q` son grup 1 → `XB73GH2JK7LM9NP3Q` → 1617219207212292325326331173, mod 97 = 1 → geçerli.
- `QZ64 KLMN 9876 54321` son grup 5 → `format`. `QZ64 KLMN 9876 5432 ` (sondaki boşluk, boş son grup) → `format`.
  `XB73 GH2J K7LM 9NP3Q` son grup 5 → `format`.

## length-range
QM 15, XA 34.
- `QM16RS7TV2WX8YZ` → 2728729312323383435262216: 272872931 mod 97 = 0; 023233834 mod 97 = 6;
  635262216 mod 97 = 1 → geçerli. Gruplu `QM16 RS7T V2WX 8YZ` aynı.
- `XA45AB1CD2EF3GH4IJ5KL6MN7PQ8RS9TV0` (34 karakter) → 56 haneli
  10111121321415316174181952021622237252682728929310331045: 101111213 mod 97 = 62; 622141531 mod 97 = 21;
  216174181 mod 97 = 78; 789520216 mod 97 = 65; 652223725 mod 97 = 90; 902682728 mod 97 = 49;
  499293103 mod 97 = 56; 5631045 mod 97 = 1 → geçerli. Gruplu yazımı (son grup 2) aynı.
- `length` 14, 35, `"16"`, `true` → INVALID_INPUT.

## length-match
QZ 16.
- `QZ18KLMN9876543` (15) → mod 97 = 1 ama 15 ≠ 16 → `length`.
- `QZ64KLMN98765432` (16) → geçerli.
- `QZ66KLMN987654321` (17) → mod 97 = 1 ama 17 ≠ 16 → `length`.

## country-lengths-count
100 öğe: QA–QZ 16, XA–XZ 22, ZA–ZZ 18, YA–YV 20 (26 + 26 + 26 + 22 = 100, hepsi farklı).
- `QA45RS7TV2WX8YZK` → 272872931232338343520261045: 272872931 mod 97 = 0; 023233834 mod 97 = 6;
  635202610 mod 97 = 50; 5045 mod 97 = 1 → geçerli (QA 16).
- `YV60GH2JK7LM9NP3QR6S` (listenin son öğesi, 20) → 161721920721229232532627628343160: 161721920 mod 97 = 28;
  287212292 mod 97 = 45; 453253262 mod 97 = 4; 476283431 mod 97 = 45; 4560 mod 97 = 1 → geçerli.
- `ZY46AB01C234567890` ZY 18 → geçerli.
- `XQ12 3456` → XQ bu listede var (22), 8 ≠ 22 → `length`.
Tek öğeli liste min-format-length ve başka vektörlerde. Boş dizi ve YW eklenmiş 101 öğe → INVALID_INPUT.

## min-format-length
QZ 16.
- `QZ45` biçime uyar (4 karakter, 1–2 harf, 3–4 rakam), QZ var, 4 ≠ 16 → `length`.
- `QZ4` 4 karakterden kısa → `format`. `Q` → `format`.
- `XQ12` → XQ yok → `country`; elektronik `XQ12`, ülke `XQ`.
- `QZ45 W` gruplu (son grup 1) → `QZ45W`, 5 ≠ 16 → `length`.

## no-rows
columns [hesap, not], rows [] → columns [hesap, not, e, c, v, r], rows []. Satırsız tabloda QZ iki kez →
INVALID_INPUT.

## check-digits-unrestricted
QZ 16. Hesap kısmı X için 100·X + kontrol ≡ 1 (mod 97) olmalı.
- `CDEF00000041`: `QZ00CDEF00000041` → 1213141500000041263500: 121314150 mod 97 = 33; 330000041 mod 97 = 27;
  27263500 mod 97 = 1 → geçerli. Kontrol 97 = 00 + 97 → 1213141500000041263597 mod 97 = 1 → geçerli.
- `CDEF00000023`: kontrol 01 → 1213141500000023263501 mod 97 = 1; 98 → 1213141500000023263598 mod 97 = 1 → geçerli.
- `CDEF00000005`: kontrol 02 → 1213141500000005263502 mod 97 = 1; 99 → 1213141500000005263599 mod 97 = 1 → geçerli.

## near-checksum
QZ 16, temel `QZ45WXYZ12345678` (kalan 1). Kontrol hanesi sayının son iki hanesidir:
- `QZ44WXYZ12345678` → 3233343512345678263544, kalan 0 → `checksum`.
- `QZ46WXYZ12345678` → 3233343512345678263546, kalan 2 → `checksum`.
- `QZ45WXYZ12345687` (son iki hane yer değiştirmiş) → 3233343512345687263545, kalan 50 → `checksum`.
- `QZ45WXYZ12345679` → kalan 28 → `checksum`.

## letter-values
ZY 18.
- `ZY58AZ09AZ09AZ09AZ` → `AZ09AZ09AZ09AZZY58` → 1035091035091035091035353458: 103509103 mod 97 = 15;
  155091035 mod 97 = 63; 630910353 mod 97 = 43; 4353458 mod 97 = 1 → geçerli.
- `ZY58AZO9AZ09AZ09AZ` (`0` yerine `O` = 24) → 10352491035091035091035353458, kalan 18 → `checksum`.
- `ZY58AZ09AZ09AZ09AA` (son `Z` yerine `A`) → 1035091035091035091010353458, kalan 5 → `checksum`.

## check-order
QZ 16, ZY 18.
- `XQ12 3456` → XQ yok (uzunluk da yanlış) → `country`, `XQ123456`, `XQ`.
- `XQ00ABCDEFGHIJKL` → `country`.
- `QZ45WXYZ123456789` (17) → uzunluk tutmaz (mod 97 kalanı 95, ama sıra uzunlukta durur) → `length`.
- `QZ45WXYZ1234567` (15; kalan 4) → `length`.
- `ZY83KLMN98765432` (16; ZY 18 bekler; 2021222398765432353483: 202122239 mod 97 = 41; 418765432 mod 97 = 39;
  39353483 mod 97 = 1) → `length`.
- `qZ45WXYZ12345678` → küçük harf → `format` (ülke sınamasına gelinmez, ülke `""`).
- `XQ12-3456` → tire → `format`.

## format-defects
QZ 16. Hepsi `format`; elektronik ve ülke `""`, geçerlik `false`.
Tire; nokta; sekme; baştaki boşluk; sondaki boşluk; sondaki satır sonu; bölünmez boşluk (U+00A0); 3 karakterli
ara grup `WXY`; `QZ45WXYZ 12345678` (ilk grup 8); `QZ45 WXYZ12345678` (ara grup 12); tam genişlikli `８`
(U+FF18); `Ş`; 2. karakter rakam `Q745…`; 1. karakter rakam `1Z45…`; 4. karakter harf `QZ4A…`; hesap kısmında
küçük harf `wxyz`; 1. karakter `Ç`.

## exact-names
columns [` `, Hesap, e]; numara sütunu ` `; yeni sütunlar `hesap`, `E`, ` e`, `e ` (tabloda yok, birbirinden
farklı). `QZ64KLMN98765432` ve `ZY50PQ7RS0123456AB` → geçerli. `number_column` `hesap` iken tabloda yalnız
`Hesap` → INVALID_INPUT.

## duplicate-numbers
QZ 16. `QZ64KLMN98765432` üç kez (biri gruplu `QZ64 KLMN 9876 5432`) → üçü geçerli, elektronik aynı.
`QZ64KLMN98765423` iki kez → 2021222398765423263564, kalan 49 → ikisi de `checksum`.

## untouched-columns
compact-form vektöründe `not` sütunu: `abc`, boş, `qz45 wxyz` (küçük harfli, IBAN'a benzer), `Ç ı` aynen
kopyalanır, denetlenmez.

## Geçersiz girdiler (sözleşme)
Boş ve 101 öğeli `country_lengths`; `length` 14, 35, `"16"`, `true`; `country` `qz`, `Q1`, ` QZ`; aynı ülke iki
kez (satırlı ve satırsız); öğede fazla alan; `number_column` tabloda yok; harf duyarlı ad; `valid_column`
tabloda var; iki yeni sütun adı aynı; numara hücresi JSON sayısı; adı geçmeyen sütunda `null` hücre; satır
genişliği; eksik alan; fazla alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
UL = lambda *ciftler: [{"country": c, "length": n} for c, n in ciftler]  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
YENI = ["e", "c", "v", "r"]


def B(tablo, ulkeler, numara="no", e="e", c="c", v="v", r="r"):
    return {"table": tablo, "number_column": numara, "country_lengths": ulkeler, "electronic_column": e,
            "country_column": c, "valid_column": v, "reason_column": r}


def G(e, c):  # geçerli satırın dört değeri
    return [e, c, "true", ""]


def R(e, c, neden):  # reddedilen satırın dört değeri
    return [e, c, "false", neden]


F = ["", "", "false", "format"]


def EK(satirlar, dortluler):
    return [s + d for s, d in zip(satirlar, dortluler)]


def TEK(hucreler, dortluler, sutunlar=("no",)):
    """Tek numara sütunlu tablo: (girdi, beklenen)."""
    satirlar = [[h] for h in hucreler]
    return T(list(sutunlar), satirlar), SONUC(list(sutunlar) + YENI, EK(satirlar, dortluler))


QZ = ("QZ", 16)
ZY = ("ZY", 18)

# Sözleşme örnekleri
ORN1_SATIR = [["QZ45 WXYZ 1234 5678", "m1"], ["ZY46AB01C234567890", "m2"], ["QZ45 WXYZ 1234 5679", "m3"]]
ORN1_G = {"table": T(["hesap", "musteri"], ORN1_SATIR), "number_column": "hesap", "country_lengths": UL(QZ, ZY),
          "electronic_column": "elektronik", "country_column": "ulke", "valid_column": "gecerli",
          "reason_column": "neden"}
ORN1_B = SONUC(["hesap", "musteri", "elektronik", "ulke", "gecerli", "neden"], EK(ORN1_SATIR, [
    G("QZ45WXYZ12345678", "QZ"), G("ZY46AB01C234567890", "ZY"), R("QZ45WXYZ12345679", "QZ", "checksum")]))
ORN2_T, ORN2_B = TEK(
    ["qz45 wxyz 1234 5678", "QZ45  WXYZ 1234 5678", "QZAB WXYZ 1234 5678", "", "XQ12 3456", "QZ45 WXYZ 1234 567",
     "ZY46 AB01 C234 5678 90"],
    [F, F, F, F, R("XQ123456", "XQ", "country"), R("QZ45WXYZ1234567", "QZ", "length"),
     G("ZY46AB01C234567890", "ZY")])

# Tipik
KOMPAKT = [["QZ64KLMN98765432", "m1", "abc"], ["ZY50PQ7RS0123456AB", "m2", ""],
           ["ZZ27AB12CD34EF56GH78IJ", "m3", "qz45 wxyz"], ["ZY50PQ7RS0123456BA", "m4", "Ç ı"]]
KOMPAKT_B = [G("QZ64KLMN98765432", "QZ"), G("ZY50PQ7RS0123456AB", "ZY"), G("ZZ27AB12CD34EF56GH78IJ", "ZZ"),
             R("ZY50PQ7RS0123456BA", "ZY", "checksum")]
GRUPLU_T, GRUPLU_B = TEK(
    ["ZY50 PQ7R S012 3456 AB", "XC31 MN3P Q6RS 9TV2 WX8", "ZZ27 AB12 CD34 EF56 GH78 IJ", "XC31 MN3P Q6RS 9TV2 WX9"],
    [G("ZY50PQ7RS0123456AB", "ZY"), G("XC31MN3PQ6RS9TV2WX8", "XC"), G("ZZ27AB12CD34EF56GH78IJ", "ZZ"),
     R("XC31MN3PQ6RS9TV2WX9", "XC", "checksum")])

# Sınırlar
SONGRUP_T, SONGRUP_B = TEK(
    ["QZ64 KLMN 9876 5432", "XB73 GH2J K7LM 9NP3 Q", "QZ64 KLMN 9876 54321", "QZ64 KLMN 9876 5432 ",
     "XB73 GH2J K7LM 9NP3Q"],
    [G("QZ64KLMN98765432", "QZ"), G("XB73GH2JK7LM9NP3Q", "XB"), F, F, F])
XA34 = "XA45AB1CD2EF3GH4IJ5KL6MN7PQ8RS9TV0"
UZUNLUK_T, UZUNLUK_B = TEK(
    ["QM16RS7TV2WX8YZ", "QM16 RS7T V2WX 8YZ", XA34, "XA45 AB1C D2EF 3GH4 IJ5K L6MN 7PQ8 RS9T V0"],
    [G("QM16RS7TV2WX8YZ", "QM"), G("QM16RS7TV2WX8YZ", "QM"), G(XA34, "XA"), G(XA34, "XA")])
ESIT_T, ESIT_B = TEK(["QZ18KLMN9876543", "QZ64KLMN98765432", "QZ66KLMN987654321"],
                     [R("QZ18KLMN9876543", "QZ", "length"), G("QZ64KLMN98765432", "QZ"),
                      R("QZ66KLMN987654321", "QZ", "length")])
YUZ = (UL(*[("Q" + h, 16) for h in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"])
       + UL(*[("X" + h, 22) for h in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"])
       + UL(*[("Z" + h, 18) for h in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"])
       + UL(*[("Y" + h, 20) for h in "ABCDEFGHIJKLMNOPQRSTUV"]))
YUZ_T, YUZ_B = TEK(["QA45RS7TV2WX8YZK", "YV60GH2JK7LM9NP3QR6S", "ZY46AB01C234567890", "XQ12 3456"],
                   [G("QA45RS7TV2WX8YZK", "QA"), G("YV60GH2JK7LM9NP3QR6S", "YV"), G("ZY46AB01C234567890", "ZY"),
                    R("XQ123456", "XQ", "length")])
ENKISA_T, ENKISA_B = TEK(["QZ45", "QZ4", "XQ12", "QZ45 W", "Q"],
                         [R("QZ45", "QZ", "length"), F, R("XQ12", "XQ", "country"), R("QZ45W", "QZ", "length"), F])

# Uçlar
KONTROL = ["QZ00CDEF00000041", "QZ97CDEF00000041", "QZ01CDEF00000023", "QZ98CDEF00000023", "QZ02CDEF00000005",
           "QZ99CDEF00000005"]
KONTROL_T, KONTROL_B = TEK(KONTROL, [G(k, "QZ") for k in KONTROL])
YAKIN = ["QZ44WXYZ12345678", "QZ46WXYZ12345678", "QZ45WXYZ12345687", "QZ45WXYZ12345679"]
YAKIN_T, YAKIN_B = TEK(YAKIN, [R(k, "QZ", "checksum") for k in YAKIN])
HARF_T, HARF_B = TEK(["ZY58AZ09AZ09AZ09AZ", "ZY58AZO9AZ09AZ09AZ", "ZY58AZ09AZ09AZ09AA"],
                     [G("ZY58AZ09AZ09AZ09AZ", "ZY"), R("ZY58AZO9AZ09AZ09AZ", "ZY", "checksum"),
                      R("ZY58AZ09AZ09AZ09AA", "ZY", "checksum")])
SIRA_T, SIRA_B = TEK(
    ["XQ12 3456", "XQ00ABCDEFGHIJKL", "QZ45WXYZ123456789", "QZ45WXYZ1234567", "ZY83KLMN98765432",
     "qZ45WXYZ12345678", "XQ12-3456"],
    [R("XQ123456", "XQ", "country"), R("XQ00ABCDEFGHIJKL", "XQ", "country"),
     R("QZ45WXYZ123456789", "QZ", "length"), R("QZ45WXYZ1234567", "QZ", "length"),
     R("ZY83KLMN98765432", "ZY", "length"), F, F])
BOZUK = ["QZ45-WXYZ-1234-5678", "QZ45.WXYZ.1234.5678", "QZ45\tWXYZ 1234 5678", " QZ45WXYZ12345678",
         "QZ45WXYZ12345678 ", "QZ45WXYZ12345678\n", "QZ45\u00a0WXYZ 1234 5678", "QZ45 WXY Z123 4567 8",
         "QZ45WXYZ 12345678", "QZ45 WXYZ12345678", "QZ45WXYZ1234567\uff18", "QZ45WXYZ1234\u015e678",
         "Q745WXYZ12345678", "1Z45WXYZ12345678", "QZ4AWXYZ12345678", "QZ45wxyz12345678", "\u00c7Z45WXYZ12345678"]
BOZUK_T, BOZUK_B = TEK(BOZUK, [F] * len(BOZUK))
AD_SATIR = [["QZ64KLMN98765432", "x", "y"], ["ZY50PQ7RS0123456AB", "", ""]]
YINELENEN_T, YINELENEN_B = TEK(
    ["QZ64KLMN98765432", "QZ64 KLMN 9876 5432", "QZ64KLMN98765423", "QZ64KLMN98765432", "QZ64KLMN98765423"],
    [G("QZ64KLMN98765432", "QZ"), G("QZ64KLMN98765432", "QZ"), R("QZ64KLMN98765423", "QZ", "checksum"),
     G("QZ64KLMN98765432", "QZ"), R("QZ64KLMN98765423", "QZ", "checksum")])

GT = T(["no"], [["QZ45WXYZ12345678"]])  # geçersiz girdilerde kullanılan küçük tablo

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["compact-form", "grouped-form"],
     "oracle": "contract-example-1", "input": ORN1_G, "expected": ORN1_B},
    {"id": "contract-example-2", "case": "edge", "covers": ["check-order", "format-defects", "grouped-form"],
     "oracle": "contract-example-2", "input": B(ORN2_T, UL(QZ, ZY)), "expected": ORN2_B},
    {"id": "compact-form", "case": "typical", "covers": ["compact-form", "untouched-columns"],
     "oracle": "compact-form",
     "input": {"table": T(["hesap", "musteri", "not"], KOMPAKT), "number_column": "hesap",
               "country_lengths": UL(QZ, ZY, ("ZZ", 22)), "electronic_column": "elektronik",
               "country_column": "ulke", "valid_column": "gecerli", "reason_column": "neden"},
     "expected": SONUC(["hesap", "musteri", "not", "elektronik", "ulke", "gecerli", "neden"],
                       EK(KOMPAKT, KOMPAKT_B))},
    {"id": "grouped-form", "case": "typical", "covers": ["grouped-form"], "oracle": "grouped-form",
     "input": B(GRUPLU_T, UL(ZY, ("XC", 19), ("ZZ", 22))), "expected": GRUPLU_B},
    # sınırlar
    {"id": "last-group-size", "case": "boundary", "covers": ["grouped-form", "last-group-size"],
     "oracle": "last-group-size", "input": B(SONGRUP_T, UL(QZ, ("XB", 17))), "expected": SONGRUP_B},
    {"id": "length-range", "case": "boundary", "covers": ["length-range"], "oracle": "length-range",
     "input": B(UZUNLUK_T, UL(("QM", 15), ("XA", 34))), "expected": UZUNLUK_B},
    {"id": "length-below-min", "case": "invalid", "covers": ["length-range"], "oracle": "sozlesme",
     "input": B(GT, UL(("QZ", 14)))},
    {"id": "length-above-max", "case": "invalid", "covers": ["length-range"], "oracle": "sozlesme",
     "input": B(GT, UL(("QZ", 35)))},
    {"id": "length-string", "case": "invalid", "covers": ["length-range"], "oracle": "sozlesme",
     "input": B(GT, [{"country": "QZ", "length": "16"}])},
    {"id": "length-bool", "case": "invalid", "covers": ["length-range"], "oracle": "sozlesme",
     "input": B(GT, [{"country": "QZ", "length": True}])},
    {"id": "length-match", "case": "boundary", "covers": ["length-match"], "oracle": "length-match",
     "input": B(ESIT_T, UL(QZ)), "expected": ESIT_B},
    {"id": "country-lengths-100", "case": "boundary", "covers": ["country-lengths-count"],
     "oracle": "country-lengths-count", "input": B(YUZ_T, YUZ), "expected": YUZ_B},
    {"id": "country-lengths-101", "case": "invalid", "covers": ["country-lengths-count"], "oracle": "sozlesme",
     "input": B(GT, YUZ + UL(("YW", 20)))},
    {"id": "country-lengths-empty", "case": "invalid", "covers": ["country-lengths-count"], "oracle": "sozlesme",
     "input": B(GT, [])},
    {"id": "min-format-length", "case": "boundary", "covers": ["country-lengths-count", "min-format-length"],
     "oracle": "min-format-length", "input": B(ENKISA_T, UL(QZ)), "expected": ENKISA_B},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": {"table": T(["hesap", "not"], []), "number_column": "hesap", "country_lengths": UL(QZ),
               "electronic_column": "e", "country_column": "c", "valid_column": "v", "reason_column": "r"},
     "expected": SONUC(["hesap", "not", "e", "c", "v", "r"], [])},
    {"id": "no-rows-duplicate-country", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["no"], []), UL(QZ, QZ))},
    # uçlar
    {"id": "check-digits-unrestricted", "case": "edge", "covers": ["check-digits-unrestricted"],
     "oracle": "check-digits-unrestricted", "input": B(KONTROL_T, UL(QZ)), "expected": KONTROL_B},
    {"id": "near-checksum", "case": "edge", "covers": ["near-checksum"], "oracle": "near-checksum",
     "input": B(YAKIN_T, UL(QZ)), "expected": YAKIN_B},
    {"id": "letter-values", "case": "edge", "covers": ["letter-values"], "oracle": "letter-values",
     "input": B(HARF_T, UL(ZY)), "expected": HARF_B},
    {"id": "check-order", "case": "edge", "covers": ["check-order"], "oracle": "check-order",
     "input": B(SIRA_T, UL(QZ, ZY)), "expected": SIRA_B},
    {"id": "format-defects", "case": "edge", "covers": ["format-defects"], "oracle": "format-defects",
     "input": B(BOZUK_T, UL(QZ)), "expected": BOZUK_B},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T([" ", "Hesap", "e"], AD_SATIR), UL(QZ, ZY), " ", "hesap", "E", " e", "e "),
     "expected": SONUC([" ", "Hesap", "e", "hesap", "E", " e", "e "],
                       EK(AD_SATIR, [G("QZ64KLMN98765432", "QZ"), G("ZY50PQ7RS0123456AB", "ZY")]))},
    {"id": "number-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(["Hesap"], [["QZ45WXYZ12345678"]]), UL(QZ), "hesap")},
    {"id": "duplicate-numbers", "case": "edge", "covers": ["duplicate-numbers"], "oracle": "duplicate-numbers",
     "input": B(YINELENEN_T, UL(QZ)), "expected": YINELENEN_B},
    # önkoşullar ve şema
    {"id": "duplicate-country", "case": "invalid", "oracle": "sozlesme", "input": B(GT, UL(QZ, ZY, QZ))},
    {"id": "country-lowercase", "case": "invalid", "oracle": "sozlesme", "input": B(GT, UL(("qz", 16)))},
    {"id": "country-digit", "case": "invalid", "oracle": "sozlesme", "input": B(GT, UL(("Q1", 16)))},
    {"id": "country-leading-space", "case": "invalid", "oracle": "sozlesme", "input": B(GT, UL((" QZ", 16)))},
    {"id": "country-item-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(GT, [{"country": "QZ", "length": 16, "bank": "x"}])},
    {"id": "number-column-unknown", "case": "invalid", "oracle": "sozlesme", "input": B(GT, UL(QZ), "hesap")},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["no", "v"], [["QZ45WXYZ12345678", "x"]]), UL(QZ))},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(GT, UL(QZ), "no", "e", "c", "v", "c")},
    {"id": "number-cell-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["no"], [["QZ45WXYZ12345678"], [12345]]), UL(QZ))},
    {"id": "other-cell-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["no", "not"], [["QZ45WXYZ12345678", None]]), UL(QZ))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["no", "not"], [["QZ45WXYZ12345678", "x"], ["QZ45WXYZ12345678"]]), UL(QZ))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(GT, UL(QZ)).items() if k != "country_lengths"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(GT, UL(QZ)), "uppercase": True}},
]
