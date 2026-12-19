from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "vin-check-digit"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check the format and the 49 CFR 565 check digit of vehicle identification numbers (VIN) in a column "
            "and decode the model year, appending status, check digit and year columns. Use it for fleet and stock "
            "lists.")
GOVDE = (
    "Her satırda araç şasi numarasının (VIN) biçimini ve 9. konumdaki kontrol hanesini denetler, 10. konum kodundan "
    "model yılını çözer ve sonucu üç yeni sütun olarak en sona ekler. Kaynak: ABD federal düzenlemesi 49 CFR Part "
    "565, § 565.15 (karakter kümesi, harf-sayı karşılıkları, konum ağırlıkları, model yılı kodları); kurallar kendi "
    "sözlerimizle yazılmıştır.\n\n"
    "Girdi: `table`, `vin_column`, `status_column`, `check_column`, `model_year_column`; hepsi zorunlu, başka alan "
    "yok. `vin_column` tabloda vardır; üç yeni ad boş olmayan dizgidir, tabloda yoktur ve birbirinden farklıdır. "
    "Adlar birebir, harf duyarlı ve kırpılmadan eşleşir; yalnız boşluktan oluşan ad (`\" \"`) geçerlidir.\n\n"
    "VIN hücresi girdiyi hiçbir zaman geçersiz yapmaz; her hücre bir işaret alır:\n"
    "- Biçim: tam 17 karakter, her biri `0`–`9` ya da `I`, `O`, `Q` dışındaki büyük ASCII harf "
    "(`^[A-HJ-NPR-Z0-9]{17}$`). Kırpma ve büyük harfe çevirme yok. Biçim hatasında `status` = `format`, "
    "`check` = `\"\"`, `model_year` = `\"\"`.\n"
    "- Kontrol hanesi: rakam kendi değeridir; A=1, B=2, C=3, D=4, E=5, F=6, G=7, H=8, J=1, K=2, L=3, M=4, N=5, "
    "P=7, R=9, S=2, T=3, U=4, V=5, W=6, X=7, Y=8, Z=9. Ağırlıklar 1–17. konum: 8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, "
    "7, 6, 5, 4, 3, 2. Ağırlıklı toplamın 11'e bölümünden kalan 0–9 ise o rakam, 10 ise `X`. `check` sütununa her "
    "zaman hesaplanan hane yazılır; 9. konum ona eşitse `ok`, değilse `check`.\n"
    "- Model yılı (kontrol sonucundan bağımsız): 10. konum A, B, C, D, E, F, G, H, J, K, L, M, N, P, R, S, T, V, "
    "W, X, Y, 1–9 dizisindeki sırası k (0–29); 7. konum rakamsa 1980 + k, harfse 2010 + k. 10. konum `U`, `Z`, "
    "`0` ise `model_year` = `\"\"`.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmez, satır sırası korunur; yeni sütunlar en sona `status_column`, "
    "`check_column`, `model_year_column` sırasıyla. Yinelenen VIN denetlenmez, adı geçmeyen sütunlar denetlenmez. "
    "Satırsız tablo: yalnız üç sütun adı eklenir.\n\n"
    "Uyarı: `check` işareti VIN'in sahte olduğunu, `ok` gerçek olduğunu kanıtlamaz; kontrol hanesi Kuzey Amerika "
    "pazarı için zorunludur ve model yılı kodu 30 yılda bir döner. WMI, ülke, araç tanım bölümü, fabrika, seri "
    "numarası ve ağır vasıta model yılı kuralı kapsam dışıdır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "vin_column", "status_column", "check_column", "model_year_column"],
    "description": "Tablo, VIN sütununun adı ve eklenecek durum, kontrol hanesi ve model yılı sütunlarının adları.",
    "properties": {
        "table": TABLO, "vin_column": SUTUN_ADI, "status_column": SUTUN_ADI, "check_column": SUTUN_ADI,
        "model_year_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["status-check", "status-format", "status-ok"]
SINIRLAR = ["check-remainder-ends", "excluded-letters", "length-17", "new-column-names", "no-rows",
            "position7-kind", "year-code-ends"]
UCLAR = ["all-digits", "duplicate-vins", "exact-name-match", "letter-values", "no-normalization",
         "other-columns-untouched", "position9-weight-zero", "year-code-sequence", "year-on-check"]
KAPSAM = {
    "status-ok": "Biçimi doğru, 9. konumu hesaplanan haneye eşit VIN: `ok`, hane ve model yılı yazılır.",
    "status-check": "Biçimi doğru, 9. konumu hesaplanan haneden farklı VIN: `check`; hesaplanan hane yine yazılır.",
    "status-format": "17 karakter ya da karakter kümesi kuralına uymayan hücre (boş dizgi dahil): `format`, iki "
                     "boş değer; girdi geçersiz olmaz.",
    "length-17": "17 karakter geçerli; 16, 18 ve sonuna satır sonu eklenmiş 17 karakter (18) `format`.",
    "check-remainder-ends": "Kalan 0 → `0`, 9 → `9`, 10 → `X`; `X` beklenirken `0` ve `0` beklenirken `X` `check`.",
    "year-code-ends": "Kod dizisinin uçları `A` (1980/2010) ve `9` (2009/2039), harf-rakam geçişi `Y` (2000) ve `1` "
                      "(2031); dizide olmayan `U`, `Z`, `0` boş yıl.",
    "position7-kind": "7. konumun rakam uçları `0`, `9` (1980 + k) ve harf uçları `A`, `Z` (2010 + k).",
    "excluded-letters": "`Q`, `O`, `I` (9. ve 10. konum dahil) `format`; komşuları `H`, `J`, `N`, `P`, `R` geçerli.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; ad kuralları satırsız tabloda da geçerli.",
    "new-column-names": "Yalnız boşluktan oluşan ad (`\" \"`) geçerli, boş ad `\"\"` INVALID_INPUT; tabloda var olan "
                        "ad ve birbirine eşit yeni adlar INVALID_INPUT.",
    "position9-weight-zero": "9. konumun ağırlığı 0: yalnız 9. konumu farklı VIN'lerin hesaplanan hanesi aynı.",
    "letter-values": "23 harfin hepsi değer tablosuyla (J=1, R=9, S=2 sıçramaları dahil) toplanır.",
    "no-normalization": "Küçük harf, sondaki boşluk, iç boşluk, tire, sekme, `Ş`, `İ`, tam genişlikte `６` "
                        "kırpılmaz, çevrilmez: `format`.",
    "duplicate-vins": "Aynı VIN birden çok satırda: her satır ayrı ve aynı işaretlenir.",
    "all-digits": "Yalnız rakamdan oluşan VIN geçerli: `00000000000000000`, `11111111111111111`, "
                  "`99999999999999999` hepsi `ok`.",
    "year-code-sequence": "Atlanan harflerin (I, O, Q, U, Z) çevresindeki kodlar `H`…`X`: 1987–1999 ardışık.",
    "exact-name-match": "`VIN` ile `vin`, `vin ` ve `Vin` farklı adlar; `vin_column` birebir aranır.",
    "other-columns-untouched": "Diğer sütunlardaki boş, `abc`, `1e3`, ASCII dışı hücreler denetlenmez, değişmez.",
    "year-on-check": "`check` işaretli VIN'de de model yılı çözülür.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "vin-column-missing"
OGRETI = ("Her VIN hücresi üç işaretten birini alır: biçim bozuksa `format`, 9. konum ağırlıklı toplamın 11'e "
          "bölümünden kalana (10 ise `X`) eşitse `ok`, değilse `check`. 9. konumun ağırlığı 0 olduğu için kendi "
          "değeri hesaba girmez. Model yılı 10. konum kodunun 30'luk dizideki sırasından ve 7. konumun rakam ya da "
          "harf olmasından çözülür. Hücre içeriği girdiyi asla geçersiz yapmaz; yalnız şema ve sütun adı kuralları "
          "INVALID_INPUT verir.")
KAYNAK = ("Kurallar: ABD 49 CFR Part 565, § 565.15 (VIN karakter kümesi, kontrol hanesi için harf-sayı "
          "karşılıkları ve konum ağırlıkları, model yılı kodları ve 7. konum kuralı); ABD devlet eseri, kamu malı. "
          "ISO 3779 metni ve ticari VIN çözücü tabloları kullanılmadı; örnek VIN'ler gerçek araçlara ait değildir, "
          "elle kuruldu. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (her konum için değer × ağırlık, "
          "toplam, 11'e bölümden kalan); toplamlar yalnız aritmetik denetimi için ayrı küçük bir toplama hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her VIN için konum değerleri (rakam kendi değeri; A1 B2 C3 D4 E5 F6 G7 H8 J1 K2 L3 M4 N5 P7 R9
S2 T3 U4 V5 W6 X7 Y8 Z9) konum ağırlıklarıyla (8 7 6 5 4 3 2 10 0 9 8 7 6 5 4 3 2) çarpıldı, toplandı, 11'e
bölümden kalan bulundu (10 → X). Model yılı: 10. konum kodunun sırası k (A0 B1 C2 D3 E4 F5 G6 H7 J8 K9 L10 M11
N12 P13 R14 S15 T16 V17 W18 X19 Y20 1:21 2:22 3:23 4:24 5:25 6:26 7:27 8:28 9:29); 7. konum rakamsa 1980 + k,
harfse 2010 + k. Sütun adları aksi yazılmadıkça vin → durum, kontrol, model_yili.

Bu vektörlerde sözleşmede olmayan bir varsayım yoktur. Sözleşmenin sessiz kaldığı ve bu yüzden vektör
yazılmayan noktalar:
- Sütun adlarında Unicode denklik (NFC/NFD ayrışık yazım) birebir eşleşmeye girer mi: sözleşme "birebir" der
  ama kod noktası eşitliğini açıkça tanımlamaz.
- "17 karakter" ASCII dışı hücrede kod noktası mı bayt mı: sonuç değişmez, çünkü ASCII dışı her karakter zaten
  biçim hatasıdır; yine de bu ayrımı sınayan vektör yok.
- Satır sayısı ya da hücre uzunluğu üst sınırı: sözleşmede yok (yalnız sarmalayıcının 65536 bayt sınırı).
- Girdide yinelenen JSON anahtarı: sözleşmede yok.
- Bu becerinin tam sayı alanı yoktur. Not: tam sayı alanlı becerilerde JSON `2.0` değeriyle geçersiz vektör
  yazılmaz; vectors.json JCS ile yazıldığından `2.0`, `2` olur ve girdi geçerli hâle gelir.

## contract-example-1
Sözleşmedeki Örnek 1, aynı hesap:
`1ABCD23EXFG123456`: 8+7+12+15+16+6+6+50+0+54+56+7+12+15+16+15+12 = 307; 307 = 27×11 + 10 → X; 9. konum X → ok.
10. konum F (k 5), 7. konum `3` rakam → 1985.
`2XYZW4K70NA000123`: 16+49+48+45+24+12+4+70+0+45+8+0+0+0+4+6+6 = 337; 337 = 30×11 + 7 → 7; 9. konum 0 → check.
7. konum K harf, 10. konum N (k 12) → 2022.
`JT2AE91A0M3045678`: 8+21+12+5+20+27+2+10+0+36+24+0+24+25+24+21+16 = 275 = 25×11 → 0; 9. konum 0 → ok.
7. konum `1`, 10. konum M (k 11) → 1991.
`3ZZZZZZZZUZ999999`: 24 + 9×37 + 4×9 + 9×8 + 9×27 = 24+333+36+72+243 = 708 = 64×11 + 4 → 4; 9. konum Z → check.
10. konum U dizide yok → yıl boş.

## contract-example-2
Sözleşmedeki Örnek 2: küçük harf; `I` içeriyor; 16 karakter; boş dizgi; baştaki boşlukla 18 karakter → hepsi
format, kontrol ve yıl boş.

## fleet-mixed
Sütunlar stok, vin, not, fiyat; not ve fiyat hücreleri (boş, `abc`, `x`, `-`, `1e3`, `çok eski`, `?`) denetlenmez.
S10 `ABCDEFGH5JKLMNPRS`: toplam 346 → 5 (bkz. letter-values) → ok, 2018.
S11 `1FTEW12P6UKD98765`: toplam 424 → 6 (bkz. year-code-ends) → ok; 10. konum U → yıl boş.
S12 `WBA3N5C5XPK123456`: 9. konum ağırlığı 0, toplam 330 → 0 (bkz. length-17); 9. konum X → check, hane 0;
7. konum C harf, 10. konum P (k 13) → 2023.
S13 `wba3n5c50pk123456`: küçük harf → format.

## length-17
`WBA3N5C50PK123456`: W6×8=48, B2×7=14, A1×6=6, 3×5=15, N5×4=20, 5×3=15, C3×2=6, 5×10=50, (9. konum 0), P7×9=63,
K2×8=16, 1×7=7, 2×6=12, 3×5=15, 4×4=16, 5×3=15, 6×2=12; toplam 330 = 30×11 → 0; 9. konum 0 → ok;
C harf, P (k 13) → 2023.
`WBA3N5C50PK12345` 16 karakter, `WBA3N5C50PK1234567` 18 karakter, `WBA3N5C50PK123456` + satır sonu 18 karakter →
format.

## check-remainder-ends
Kalan 0: `WBA3N5C50PK123456` toplam 330 → 0 → ok, 2023.
Kalan 9: `TUVWXYZ19YZXWVUT0` toplam 471 = 42×11 + 9 → 9 → ok, 2030 (bkz. letter-values).
Kalan 10: `ABCDEFGHXJKLMNPPS`: letter-values'taki ilk VIN'in 16. konumu R9 yerine P7: 346 − 27 + 21 = 340 =
30×11 + 10 → X; 9. konum X → ok; 7. konum G harf, 10. konum J (k 8) → 2018.
`WBA3N5C5XPK123456`: hane 0, 9. konum X → check, 2023. `ABCDEFGH0JKLMNPPS`: hane X, 9. konum 0 → check, 2018.

## year-code-ends
Taban `1FTEW1?P??KD98765` (7., 9. ve 10. konum değişir). Sabit konumlar: 1×8=8, F6×7=42, T3×6=18, E5×5=25,
W6×4=24, 1×3=3, P7×10=70, K2×8=16, D4×7=28, 9×6=54, 8×5=40, 7×4=28, 6×3=18, 5×2=10; toplam 384.
7. konum `2` → +4, `C` → +6. 10. konum ×9.
`1FTEW12P1AKD98765`: 384+4+9 = 397 = 36×11 + 1 → 1, ok; A k 0, rakam → 1980.
`1FTEW1CP3AKD98765`: 384+6+9 = 399 → 3, ok; harf → 2010.
`1FTEW12P79KD98765`: 384+4+81 = 469 = 42×11 + 7 → 7, ok; 9 k 29 → 2009.
`1FTEW1CP99KD98765`: 384+6+81 = 471 → 9, ok → 2039.
`1FTEW12P9YKD98765`: 384+4+72 = 460 = 41×11 + 9 → 9, ok; Y k 20 → 2000.
`1FTEW1CP31KD98765`: 384+6+9 = 399 → 3, ok; 1 k 21, harf → 2031.
`1FTEW12P6UKD98765`: 384+4+36 = 424 = 38×11 + 6 → 6, ok; U → yıl boş.
`1FTEW1CP9ZKD98765`: 384+6+81 = 471 → 9, ok; Z → yıl boş.
`1FTEW12P30KD98765`: 384+4+0 = 388 = 35×11 + 3 → 3, ok; 0 → yıl boş.

## position7-kind
Taban year-code-ends ile aynı, 10. konum M (4×9 = 36, k 11).
`1FTEW10P2MKD98765`: 384+0+36 = 420 = 38×11 + 2 → 2, ok; 7. konum 0 rakam → 1991.
`1FTEW19P9MKD98765`: 384+18+36 = 438 = 39×11 + 9 → 9, ok → 1991.
`1FTEW1AP4MKD98765`: 384+2+36 = 422 = 38×11 + 4 → 4, ok; 7. konum A harf → 2021.
`1FTEW1ZP9MKD98765`: 384+18+36 = 438 → 9, ok → 2021.

## excluded-letters
`QBA3N5C50PK123456` (1. konum Q), `WBA3N5C5OPK123456` (9. konum O), `WBA3N5C50IK123456` (10. konum I) → format,
kontrol ve yıl boş (I, O, Q 10. ya da 9. konumda da yıl ya da hane üretmez).
`ABCDEFGH5JKLMNPRS` H, J, N, P, R içerir → ok, 5, 2018 (bkz. letter-values).

## no-rows
columns [vin], rows [] → columns [vin, durum, kontrol, model_yili], rows []. Satırsızken status_column tabloda
var → INVALID_INPUT.

## new-column-names
columns [VIN, vin]; vin_column `VIN`, status_column `" "`, check_column `vin ` (sondaki boşlukla), model_year_column
`Vin`: üçü de tabloda yok (birebir, harf duyarlı, kırpmasız) ve birbirinden farklı → geçerli. Yalnız `VIN`
sütunu denetlenir; `vin` sütunundaki `wba3n5c50pk123456` ve boş hücre işaretlenmez.
`ABCDEFGH5JKLMNPRS` → ok, 5, 2018. `JT2AE91A0M3045678` → ok, 0, 1991 (bkz. contract-example-1).
Çıkış sütunları: VIN, vin, " ", "vin ", Vin.
Geçersiz: status_column tabloda var, status_column = vin_column, check_column = model_year_column,
status_column = check_column, model_year_column `""`.

## position9-weight-zero
`ABCDEFGH?JKLMNPRS`, 9. konum dışı toplam 346 → 5 (bkz. letter-values); 9. konum ne olursa olsun hane 5, yıl 2018.
9. konum 5 → ok; 6 → check; A → check; Z → check; X → check (X yalnız hane X iken ok).

## letter-values
`ABCDEFGH5JKLMNPRS`: A1×8=8, B2×7=14, C3×6=18, D4×5=20, E5×4=20, F6×3=18, G7×2=14, H8×10=80 (192);
J1×9=9, K2×8=16, L3×7=21, M4×6=24, N5×5=25, P7×4=28, R9×3=27, S2×2=4 (154); toplam 346 = 31×11 + 5 → 5;
9. konum 5 → ok; 7. konum G harf, 10. konum J (k 8) → 2018.
`TUVWXYZ19YZXWVUT0`: T3×8=24, U4×7=28, V5×6=30, W6×5=30, X7×4=28, Y8×3=24, Z9×2=18, 1×10=10 (192);
Y8×9=72, Z9×8=72, X7×7=49, W6×6=36, V5×5=25, U4×4=16, T3×3=9, 0×2=0 (279); toplam 471 = 42×11 + 9 → 9;
9. konum 9 → ok; 7. konum Z harf, 10. konum Y (k 20) → 2030.

## no-normalization
Hepsi format (kontrol ve yıl boş): `wba3n5c50pk123456` (küçük), `WBA3N5C50pK123456` (tek küçük harf, 17
karakter), `WBA3N5C50PK123456 ` (sondaki boşlukla 18), `WBA3N5C-0PK123456` (tire, 17), `WBA3N5C 0PK123456` (iç
boşluk, 17), `WBA3N5C50PK12345` + sekme (17), `WBA3N5C50PK12345Ş`, `WBA3N5C50PK12345İ` (ASCII dışı harf),
`WBA3N5C50PK12345６` (tam genişlikte altı, U+FF16; ASCII rakamı değil).

## duplicate-vins
`TUVWXYZ19YZXWVUT0` üç satırda (iki satırda stok A1) → her biri ok, 9, 2030. `TUVWXYZ10YZXWVUT0` (9. konum 0) →
check, 9, 2030.

## all-digits
Hepsi aynı rakam d olan VIN: toplam d × (ağırlıklar toplamı − 0) = d × 89; 89 = 8×11 + 1, kalan d mod 11 = d → hane d
= 9. konum → ok.
`00000000000000000`: 0 → ok; 10. konum 0 → yıl boş. `11111111111111111`: 89 → 1 → ok; 10. konum 1 (k 21), 7. konum
rakam → 2001. `99999999999999999`: 801 = 72×11 + 9 → 9 → ok; 10. konum 9 (k 29) → 2009.

## year-code-sequence
Taban year-code-ends, 7. konum `2` (384+4 = 388), 10. konum değişir.
H8: 388+72 = 460 → 9 → `1FTEW12P9HKD98765`, k 7 → 1987. J1: 397 → 1 → `1FTEW12P1JKD98765`, 1988.
N5: 433 = 39×11 + 4 → 4 → `1FTEW12P4NKD98765`, 1992. P7: 451 = 41×11 → 0 → `1FTEW12P0PKD98765`, 1993.
R9: 469 → 7 → `1FTEW12P7RKD98765`, 1994. S2: 406 = 36×11 + 10 → X → `1FTEW12PXSKD98765`, 1995.
T3: 415 = 37×11 + 8 → 8 → `1FTEW12P8TKD98765`, 1996. V5: 433 → 4 → `1FTEW12P4VKD98765`, 1997.
W6: 442 = 40×11 + 2 → 2 → `1FTEW12P2WKD98765`, 1998. X7: 451 → 0 → `1FTEW12P0XKD98765`, 1999.
Hepsi ok. (I, O, Q zaten biçim hatası; U ve Z yıl üretmez: year-code-ends.)
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, vin="vin", durum="durum", kontrol="kontrol", yil="model_yili"):
    return {"table": tablo, "vin_column": vin, "status_column": durum, "check_column": kontrol,
            "model_year_column": yil}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
TEK = lambda vinler: [[v] for v in vinler]  # noqa: E731
V = ["vin"]
VS = ["vin", "durum", "kontrol", "model_yili"]
F = ("format", "", "")

OK0 = "WBA3N5C50PK123456"
L1 = "ABCDEFGH5JKLMNPRS"
L2 = "TUVWXYZ19YZXWVUT0"

ORNEK1 = [["S1", "1ABCD23EXFG123456", "beyaz"], ["S2", "2XYZW4K70NA000123", ""], ["S3", "JT2AE91A0M3045678", "gri"],
          ["S4", "3ZZZZZZZZUZ999999", "siyah"]]
ORNEK2 = ["1abcd23exfg123456", "1IBCD23EXFG123456", "1ABCD23EXFG12345", "", " 1ABCD23EXFG123456"]
FILO = [["S10", L1, "", "abc"], ["S11", "1FTEW12P6UKD98765", "x", ""], ["S12", "WBA3N5C5XPK123456", "-", "1e3"],
        ["S13", "wba3n5c50pk123456", "çok eski", "?"]]
UZUNLUK = [OK0, "WBA3N5C50PK12345", "WBA3N5C50PK1234567", OK0 + "\n"]
KALAN = [OK0, L2, "ABCDEFGHXJKLMNPPS", "WBA3N5C5XPK123456", "ABCDEFGH0JKLMNPPS"]
YIL_UC = ["1FTEW12P1AKD98765", "1FTEW1CP3AKD98765", "1FTEW12P79KD98765", "1FTEW1CP99KD98765", "1FTEW12P9YKD98765",
          "1FTEW1CP31KD98765", "1FTEW12P6UKD98765", "1FTEW1CP9ZKD98765", "1FTEW12P30KD98765"]
YEDI = ["1FTEW10P2MKD98765", "1FTEW19P9MKD98765", "1FTEW1AP4MKD98765", "1FTEW1ZP9MKD98765"]
HARIC = ["QBA3N5C50PK123456", "WBA3N5C5OPK123456", "WBA3N5C50IK123456", L1]
DOKUZ = [L1, "ABCDEFGH6JKLMNPRS", "ABCDEFGHAJKLMNPRS", "ABCDEFGHZJKLMNPRS", "ABCDEFGHXJKLMNPRS"]
NORM = ["wba3n5c50pk123456", "WBA3N5C50pK123456", OK0 + " ", "WBA3N5C-0PK123456", "WBA3N5C 0PK123456",
        "WBA3N5C50PK12345\t", "WBA3N5C50PK12345\u015e", "WBA3N5C50PK12345\u0130", "WBA3N5C50PK12345\uff16"]
YINELEN = [["A1", L2], ["A2", L2], ["A3", "TUVWXYZ10YZXWVUT0"], ["A1", L2]]
RAKAM = ["00000000000000000", "11111111111111111", "99999999999999999"]
DIZI = ["1FTEW12P9HKD98765", "1FTEW12P1JKD98765", "1FTEW12P4NKD98765", "1FTEW12P0PKD98765", "1FTEW12P7RKD98765",
        "1FTEW12PXSKD98765", "1FTEW12P8TKD98765", "1FTEW12P4VKD98765", "1FTEW12P2WKD98765", "1FTEW12P0XKD98765"]
ADLAR = [["ABCDEFGH5JKLMNPRS", "wba3n5c50pk123456"], ["JT2AE91A0M3045678", ""]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["status-check", "status-ok", "year-on-check"],
     "oracle": "contract-example-1",
     "input": G(T(["stok", "vin", "renk"], ORNEK1)),
     "expected": SONUC(["stok", "vin", "renk", "durum", "kontrol", "model_yili"],
                       EK(ORNEK1, [("ok", "X", "1985"), ("check", "7", "2022"), ("ok", "0", "1991"),
                                   ("check", "4", "")]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["status-format"], "oracle": "contract-example-2",
     "input": G(T(V, TEK(ORNEK2))), "expected": SONUC(VS, EK(TEK(ORNEK2), [F] * 5))},
    {"id": "fleet-mixed", "case": "typical", "covers": ["other-columns-untouched", "status-check", "status-format",
                                                         "status-ok"],
     "oracle": "fleet-mixed",
     "input": G(T(["stok", "vin", "not", "fiyat"], FILO)),
     "expected": SONUC(["stok", "vin", "not", "fiyat", "durum", "kontrol", "model_yili"],
                       EK(FILO, [("ok", "5", "2018"), ("ok", "6", ""), ("check", "0", "2023"), F]))},
    # sınırlar
    {"id": "length-17", "case": "boundary", "covers": ["length-17"], "oracle": "length-17",
     "input": G(T(V, TEK(UZUNLUK))), "expected": SONUC(VS, EK(TEK(UZUNLUK), [("ok", "0", "2023"), F, F, F]))},
    {"id": "check-remainder-ends", "case": "boundary", "covers": ["check-remainder-ends", "year-on-check"],
     "oracle": "check-remainder-ends",
     "input": G(T(V, TEK(KALAN))),
     "expected": SONUC(VS, EK(TEK(KALAN), [("ok", "0", "2023"), ("ok", "9", "2030"), ("ok", "X", "2018"),
                                           ("check", "0", "2023"), ("check", "X", "2018")]))},
    {"id": "year-code-ends", "case": "boundary", "covers": ["year-code-ends"], "oracle": "year-code-ends",
     "input": G(T(V, TEK(YIL_UC))),
     "expected": SONUC(VS, EK(TEK(YIL_UC), [("ok", "1", "1980"), ("ok", "3", "2010"), ("ok", "7", "2009"),
                                            ("ok", "9", "2039"), ("ok", "9", "2000"), ("ok", "3", "2031"),
                                            ("ok", "6", ""), ("ok", "9", ""), ("ok", "3", "")]))},
    {"id": "position7-kind", "case": "boundary", "covers": ["position7-kind"], "oracle": "position7-kind",
     "input": G(T(V, TEK(YEDI))),
     "expected": SONUC(VS, EK(TEK(YEDI), [("ok", "2", "1991"), ("ok", "9", "1991"), ("ok", "4", "2021"),
                                          ("ok", "9", "2021")]))},
    {"id": "excluded-letters", "case": "boundary", "covers": ["excluded-letters"], "oracle": "excluded-letters",
     "input": G(T(V, TEK(HARIC))), "expected": SONUC(VS, EK(TEK(HARIC), [F, F, F, ("ok", "5", "2018")]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(V, [])), "expected": SONUC(VS, [])},
    {"id": "name-space-valid", "case": "boundary", "covers": ["exact-name-match", "new-column-names"],
     "oracle": "new-column-names",
     "input": G(T(["VIN", "vin"], ADLAR), "VIN", " ", "vin ", "Vin"),
     "expected": SONUC(["VIN", "vin", " ", "vin ", "Vin"],
                       EK(ADLAR, [("ok", "5", "2018"), ("ok", "0", "1991")]))},
    # uçlar
    {"id": "position9-weight-zero", "case": "edge", "covers": ["position9-weight-zero"],
     "oracle": "position9-weight-zero",
     "input": G(T(V, TEK(DOKUZ))),
     "expected": SONUC(VS, EK(TEK(DOKUZ), [("ok", "5", "2018")] + [("check", "5", "2018")] * 4))},
    {"id": "letter-values", "case": "edge", "covers": ["letter-values"], "oracle": "letter-values",
     "input": G(T(V, TEK([L1, L2]))),
     "expected": SONUC(VS, EK(TEK([L1, L2]), [("ok", "5", "2018"), ("ok", "9", "2030")]))},
    {"id": "no-normalization", "case": "edge", "covers": ["no-normalization"], "oracle": "no-normalization",
     "input": G(T(V, TEK(NORM))), "expected": SONUC(VS, EK(TEK(NORM), [F] * 9))},
    {"id": "duplicate-vins", "case": "edge", "covers": ["duplicate-vins"], "oracle": "duplicate-vins",
     "input": G(T(["stok", "vin"], YINELEN)),
     "expected": SONUC(["stok", "vin", "durum", "kontrol", "model_yili"],
                       EK(YINELEN, [("ok", "9", "2030"), ("ok", "9", "2030"), ("check", "9", "2030"),
                                    ("ok", "9", "2030")]))},
    {"id": "all-digits", "case": "edge", "covers": ["all-digits"], "oracle": "all-digits",
     "input": G(T(V, TEK(RAKAM))),
     "expected": SONUC(VS, EK(TEK(RAKAM), [("ok", "0", ""), ("ok", "1", "2001"), ("ok", "9", "2009")]))},
    {"id": "year-code-sequence", "case": "edge", "covers": ["year-code-sequence"], "oracle": "year-code-sequence",
     "input": G(T(V, TEK(DIZI))),
     "expected": SONUC(VS, EK(TEK(DIZI), [("ok", "9", "1987"), ("ok", "1", "1988"), ("ok", "4", "1992"),
                                          ("ok", "0", "1993"), ("ok", "7", "1994"), ("ok", "X", "1995"),
                                          ("ok", "8", "1996"), ("ok", "4", "1997"), ("ok", "2", "1998"),
                                          ("ok", "0", "1999")]))},
    # ad kuralları ve şema
    {"id": "vin-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["stok", "vin"], [["S1", OK0]]), "sasi")},
    {"id": "vin-column-case", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(T(V, [[OK0]]), "VIN")},
    {"id": "vin-column-trailing-space", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(T(V, [[OK0]]), "vin ")},
    {"id": "status-column-exists", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(["vin", "renk"], [[OK0, "gri"]]), durum="renk")},
    {"id": "status-equals-vin-column", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(V, [[OK0]]), durum="vin")},
    {"id": "check-equals-model-year", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(V, [[OK0]]), kontrol="sonuc", yil="sonuc")},
    {"id": "status-equals-check", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(V, [[OK0]]), durum="kontrol")},
    {"id": "model-year-name-empty", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(V, [[OK0]]), yil="")},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["new-column-names", "no-rows"], "oracle": "sozlesme",
     "input": G(T(["vin", "durum"], []))},
    {"id": "vin-column-empty", "case": "invalid", "oracle": "sozlesme", "input": G(T(V, [[OK0]]), "")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(V, [[OK0]]), "vin_column": "vin", "status_column": "durum", "check_column": "kontrol"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(V, [[OK0]])), "decode_wmi": True}},
    {"id": "row-short", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["stok", "vin"], [["S1", OK0], ["S2"]]))},
    {"id": "row-long", "case": "invalid", "oracle": "sozlesme", "input": G(T(V, [[OK0, "fazla"]]))},
    {"id": "vin-cell-number", "case": "invalid", "oracle": "sozlesme", "input": G(T(V, [[OK0], [12345]]))},
    {"id": "vin-cell-null", "case": "invalid", "oracle": "sozlesme", "input": G(T(V, [[None]]))},
    {"id": "duplicate-table-columns", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["vin", "vin"], [[OK0, OK0]]))},
    {"id": "no-columns", "case": "invalid", "oracle": "sozlesme", "input": G(T([], []))},
]
