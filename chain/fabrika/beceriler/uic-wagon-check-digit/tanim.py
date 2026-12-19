from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "uic-wagon-check-digit"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Validate the 12th digit of 12-digit UIC railway wagon numbers in a column with the 2-1 weighted digit "
            "sum (mod 10) and append the bare digits and a true or false flag. Use it for rolling stock lists.")
GOVDE = (
    "Her satırda 12 haneli UIC demiryolu aracı (vagon) numarasının 12. hanesinin, ilk 11 haneden ağırlıklı (2-1) "
    "rakam toplamıyla hesaplanan kontrol hanesine eşit olup olmadığını doğrular ve iki yeni sütunu en sona ekler. "
    "Kaynak: genel bilinen mod 10 ağırlıklı rakam toplamı yöntemi (H. P. Luhn, ABD patenti 2,950,048, 1960; süresi "
    "dolmuş, kamuya açık); yöntem kendi sözlerimizle yazılmıştır, UIC broşürlerinden metin ya da tablo alınmaz.\n\n"
    "Girdi: `table`, `number_column`, `digits_column`, `valid_column`; hepsi zorunlu, başka alan yok. Ortak "
    "tablonun sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre "
    "JSON metnidir (sayı, `null`, `true`/`false` geçersiz; numara hücresi de metin olmalıdır). Adlar birebir, harf "
    "duyarlı ve kırpılmadan eşleşir; yalnız boşluktan oluşan ad geçerlidir. `number_column` tabloda vardır; "
    "`digits_column` ve `valid_column` tabloda yoktur ve birbirinden farklıdır. Adı geçmeyen sütunlar denetlenmez "
    "ve aynen korunur.\n\n"
    "Hücre biçimi: ASCII rakam grupları aralarında tek bir boşluk (U+0020) ya da tek bir tire (`-`) ile ayrılır "
    "(`^[0-9]+([ -][0-9]+)*$`), ayırıcılar atıldığında tam 12 rakam kalır; grup uzunlukları serbest, boşluk ve "
    "tire karışık olabilir. Başka her hücre (boş, baştaki ya da sondaki ayırıcı, art arda iki ayırıcı, sekme ya da "
    "başka boşluk karakteri, nokta, harf, ASCII dışı rakam, 12'den az ya da çok rakam) biçimsizdir: girdiyi "
    "geçersiz yapmaz, o satırda `digits_column` `\"\"`, `valid_column` `\"false\"` yazılır.\n\n"
    "Hesap: d1 … d11 sırasıyla 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ile çarpılır; her çarpımın rakamları toplanır "
    "(14 → 5) ve bu toplamlar toplanarak S bulunur. k = (10 − (S mod 10)) mod 10. k = d12 ise `\"true\"`, değilse "
    "`\"false\"`. Biçimi geçerli hücrede `digits_column` 12 rakamı ayırıcısız yazar (kontrol hanesi tutmasa da). "
    "Yinelenen numara serbesttir; numaranın tahsisli olup olmadığı denetlenmez.\n\n"
    "Çıkış: girdi sütunları ve satır sırası aynen korunur; yeni sütunlar en sona `digits_column`, `valid_column` "
    "sırasıyla eklenir. Satırsız tablo: yalnız iki sütun adı eklenir. Ülke kodu, araç tipi, teknik haneler, seri "
    "numarası ve araç tutucu işareti anlamlandırılmaz; beceri işletme onayı, güvenlik kararı ya da hukuki görüş "
    "vermez.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "number_column", "digits_column", "valid_column"],
    "description": "Tablo, numara sütununun adı ve eklenecek rakamlar ile geçerlilik sütunlarının adları.",
    "properties": {
        "table": TABLO, "number_column": SUTUN_ADI, "digits_column": SUTUN_ADI, "valid_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["check-mismatch", "check-ok", "malformed-cell"]
SINIRLAR = ["check-digit-ends", "digit-count-12", "new-column-names", "no-rows", "product-digit-sum",
            "separator-count", "separator-position"]
UCLAR = ["all-check-values", "duplicate-numbers", "exact-name-match", "group-lengths-free", "mixed-separators",
         "no-normalization", "other-columns-untouched", "uniform-digits"]
KAPSAM = {
    "check-ok": "Biçimi geçerli, 12. hanesi hesaplanan k'ye eşit numara: 12 rakam bitişik yazılır, `true`.",
    "check-mismatch": "Biçimi geçerli, 12. hanesi k'den farklı numara: 12 rakam yine yazılır, `false`.",
    "malformed-cell": "Biçimsiz hücre (boş dizgi dahil) girdiyi geçersiz yapmaz: `\"\"` ve `false`.",
    "digit-count-12": "Ayırıcılı ya da ayırıcısız tam 12 rakam geçerli; 11 ve 13 rakam biçimsiz.",
    "check-digit-ends": "S mod 10 = 0 → k = 0 (10 değil); S mod 10 = 1 → k = 9; 0 ile 9 yer değiştirince `false`.",
    "product-digit-sum": "2 ağırlıklı konumda 4 → 8, 5 → 10 → 1, 9 → 18 → 9; rakam toplamı atlanınca çıkacak "
                         "hane `false`.",
    "separator-count": "Her rakam arasında tek ayırıcı (11 ayırıcı) geçerli; art arda iki boşluk, iki tire, "
                       "boşluk-tire ve tire-boşluk biçimsiz.",
    "separator-position": "Baştaki ya da sondaki boşluk ve tire biçimsiz; iç ayırıcılı aynı numara geçerli.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; ad kuralları satırsız tabloda da geçerli.",
    "new-column-names": "Yalnız boşluktan oluşan adlar (`\" \"`, `\"  \"`) geçerli; boş ad, tabloda var olan ad, "
                        "numara sütununun adı ve birbirine eşit iki yeni ad INVALID_INPUT.",
    "all-check-values": "Aynı ilk dokuz hane, 10. hane 0–9: k'nin on değerinin hepsi (3, 2, 1, 0, 9, 8, 7, 6, 5, 4).",
    "uniform-digits": "`000000000000` (S = 0), `111111111113`, `999999999991` `true`; son hanesi değişince `false`.",
    "group-lengths-free": "Tek grup, 1+11, 11+1, 4+4+4, 3+3+3+3 gruplar aynı rakamları verir.",
    "mixed-separators": "Boşluk ve tire aynı hücrede karışık kullanılabilir.",
    "no-normalization": "Sekme, U+00A0, U+3000, sondaki satır sonu, nokta, harf O, en tire U+2013, `+`, "
                        "Arap-Hint ve tam genişlikte rakamlar kırpılmaz, çevrilmez: biçimsiz.",
    "duplicate-numbers": "Aynı numara birden çok satırda: her satır bağımsız ve aynı değerlendirilir.",
    "exact-name-match": "`Numara` ile `numara`, `numara ` ve `NUMARA` farklı adlar; `number_column` birebir aranır.",
    "other-columns-untouched": "Diğer sütunlardaki boş, `abc`, `1e3`, ASCII dışı hücreler denetlenmez, değişmez.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "number-column-missing"
OGRETI = ("İlk 11 hane soldan 2, 1, 2, 1 … ağırlıklarıyla çarpılır; iki basamaklı çarpımın rakamları toplanır "
          "(10 → 1, 18 → 9). Toplam S'nin birler basamağı 0 ise kontrol hanesi 0, değilse 10'dan farkıdır. "
          "Biçim kuralı yalnız tek boşluk ya da tek tireyle ayrılmış ASCII rakam gruplarını ve tam 12 rakamı kabul "
          "eder; biçimsiz hücre girdiyi geçersiz yapmaz, boş rakam ve `false` alır. Yalnız şema ve sütun adı "
          "kuralları INVALID_INPUT verir.")
KAYNAK = ("Yöntem: mod 10 ağırlıklı rakam toplamı (H. P. Luhn, ABD patenti 2,950,048, 1960; süresi dolmuş, kamuya "
          "açık), sözleşmedeki 2-1 ağırlık sırasıyla. UIC broşürlerinden metin ya da tablo alınmadı; örnek "
          "numaralar gerçek araçlara ait değildir, elle kuruldu. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı (her konum için çarpım, rakam toplamı, S, k); toplamlar yalnız aritmetik denetimi için ayrı "
          "küçük bir toplama hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her numarada ayırıcılar atılır, d1 … d11 ağırlıkları 2 1 2 1 2 1 2 1 2 1 2; 2 ağırlıklı konumda
çarpımın rakam toplamı 0→0 1→2 2→4 3→6 4→8 5→1 6→3 7→5 8→7 9→9; 1 ağırlıklı konumda rakamın kendisi. S bu
değerlerin toplamı, k = (10 − S mod 10) mod 10. Sütun adları aksi yazılmadıkça numara → rakamlar, gecerli.

Bu vektörlerde sözleşmede olmayan bir varsayım yoktur. Sözleşmenin sessiz kaldığı ve bu yüzden vektör
yazılmayan noktalar:
- Sütun adlarında Unicode denklik (NFC/NFD ayrışık yazım): sözleşme "birebir dizgi eşitliği" der, kod noktası
  eşitliğini açıkça tanımlamaz.
- Satır sayısı ya da hücre uzunluğu üst sınırı: sözleşmede yok (yalnız sarmalayıcının 65536 bayt sınırı).
- Girdide yinelenen JSON anahtarı: sözleşmede yok.
- Tablo `columns` dizisinin boş olması: sözleşme ayrıca söylemez; `number_column` tabloda bulunamayacağı için
  zaten geçersizdir, ayrı vektör yazılmadı.
- Bu becerinin tam sayı alanı yoktur. Not: tam sayı alanlı becerilerde JSON `2.0` değeriyle geçersiz vektör
  yazılmaz; vectors.json JCS ile yazıldığından `2.0`, `2` olur ve girdi geçerli hâle gelir.

## contract-example-1
Sözleşmedeki Örnek 1, aynı hesap. V1 ve V2 ilk 11 hane 3 1 8 0 6 6 5 1 2 3 4: 6+1+7+0+3+6+1+1+4+3+8 = 40 →
k = 0. V1 `31 80 6651 234-0` → 318066512340, true. V2 `318066512345` → 318066512345, false (5 ≠ 0).
V3 `21 52 2474 008-8`: 2 1 5 2 2 4 7 4 0 0 8 → 4+1+1+2+4+4+5+4+0+0+7 = 32 → k = 8 = d12 → 215224740088, true.
V4 boş, V5 baştaki boşluk, V6 art arda iki boşluk, V7 13 rakam → "" ve false.

## contract-example-2
Sözleşmedeki Örnek 2: `31-80-6651-2340` → 318066512340 (S = 40, k = 0) → true.

## wagon-list
Sütunlar sira, tip, numara, not; tip ve not hücreleri (`Habbins`, boş, `ü`, `1e3`, `abc`, `-`) denetlenmez.
W1 `33 84 4950 016-8`: 3 3 8 4 4 9 5 0 0 1 6 → 6+3+7+4+8+9+1+0+0+1+3 = 42 → k = 8 = d12 → 338449500168, true.
W2 `21 81 2471 217-4`: 2 1 8 1 2 4 7 1 2 1 7 → 4+1+7+1+4+4+5+1+4+1+5 = 37 → k = 3 ≠ 4 → 218124712174, false.
W3 `37-80-4560-125-9`: 3 7 8 0 4 5 6 0 1 2 5 → 6+7+7+0+8+5+3+0+2+2+1 = 41 → k = 9 = d12 → 378045601259, true.
W4 `33 84 4950 016`: 11 rakam → "", false. W5 `33 84 4950 O16-8`: harf O → "", false.

## digit-count-12
`318066512340` ve `31 80 6651 234-0`: 12 rakam, S = 40, k = 0 → 318066512340, true.
`31806651234` (11), `3180665123400` (13), `31 80 6651 234` (11), `31 80 6651 234-00` (13),
`0318066512340` (13) → "", false.

## check-digit-ends
`318066512340`: S = 40, S mod 10 = 0 → k = (10 − 0) mod 10 = 0 → true.
`318066512449`: 10. hane 3 yerine 4 → S = 41, S mod 10 = 1 → k = 9 → true.
`318066512349`: k = 0, d12 = 9 → false. `318066512440`: k = 9, d12 = 0 → false. Rakamlar dört satırda da yazılır.

## product-digit-sum
`404040404042`: 2 ağırlıklı altı konumda 4 → 8, 1 ağırlıklı beşte 0 → S = 48 → k = 2 → true.
`505050505054`: 5 × 2 = 10 → 1, altı kez → S = 6 → k = 4 → true (rakam toplamı atlanırsa 60 → 0 çıkardı).
`909090909096`: 9 × 2 = 18 → 9, altı kez → S = 54 → k = 6 → true (atlanırsa 108 → 2 çıkardı).
`505050505050`: k = 4 ≠ 0 → false. `909090909092`: k = 6 ≠ 2 → false.

## separator-count
`3 1 8 0 6 6 5 1 2 3 4 0` ve `3-1-8-0-6-6-5-1-2-3-4-0` (11 tek ayırıcı) → 318066512340, true.
`31  80 6651 234-0` (iki boşluk), `31--80-6651-2340` (iki tire), `31 -80 6651 234-0` (boşluk-tire),
`31- 80 6651 234-0` (tire-boşluk) → "", false.

## separator-position
`31 80 6651 234-0` → 318066512340, true. ` 318066512340`, `318066512340 `, `-318066512340`, `318066512340-` →
"", false.

## no-rows
Sözleşmedeki Örnek 2'nin ikinci isteği: columns [no], rows [], digits d, valid v → columns [no, d, v], rows [].
Satırsızken digits_column tabloda var → INVALID_INPUT.

## new-column-names
columns [no]; digits_column `" "`, valid_column `"  "` (iki boşluk): tabloda yok, birbirinden farklı → geçerli.
`31 80 6651 234-0` → 318066512340, true; `318066512345` → 318066512345, false. Çıkış sütunları no, " ", "  ".
Geçersiz: digits_column `""`, valid_column `""`, digits_column tabloda var, valid_column tabloda var,
digits_column = valid_column, digits_column = number_column.

## all-check-values
İlk dokuz hane 3 1 8 0 6 6 5 1 2 → 6+1+7+0+3+6+1+1+4 = 29; 11. hane 4 (× 2 = 8) → 37; 10. hane d10 (× 1):
S = 37 + d10. d10 = 0 … 9 → S = 37 … 46 → k = 3, 2, 1, 0, 9, 8, 7, 6, 5, 4.
`318066512043`, `318066512142`, `318066512241`, `318066512340`, `318066512449`, `318066512548`, `318066512647`,
`318066512746`, `318066512845`, `318066512944` → hepsi true.

## uniform-digits
`000000000000`: S = 0 → k = 0 → true. `000000000001`: k = 0 ≠ 1 → false.
`111111111113`: 2 ağırlıklı altı konumda 2, 1 ağırlıklı beşte 1 → S = 12 + 5 = 17 → k = 3 → true.
`111111111111` → false.
`999999999991`: altı kez 18 → 9 (54) + beş kez 9 (45) → S = 99 → k = 1 → true. `999999999999` → false.

## group-lengths-free
`318066512340`, `3 18066512340`, `31806651234 0`, `3180 6651 2340`, `318-066-512-340` → hepsi 318066512340, true.

## mixed-separators
`31 80-6651 234-0`, `31-80 6651-234 0`, `3 1-8 0-6 6-5 1-2 3-4 0` → 318066512340, true.
`21-52 2474-008 8` → 215224740088 (S = 32, k = 8) → true. `21 52-2474 008-7` → 215224740087, false.

## no-normalization
Hepsi "" ve false: `31` + sekme + `80 6651 234-0`; `31` + U+00A0 + `80 6651 234-0`; `31` + U+3000 +
`80 6651 234-0`; `318066512340` + satır sonu; `31.80.6651.234-0`; `31 80 6651 234-O` (harf O);
`31 80 6651 234` + U+2013 + `0` (en tire); `+318066512340`; Arap-Hint rakamlarıyla ٣١٨٠٦٦٥١٢٣٤٠;
tam genişlikte rakamlarla ３１８０６６５１２３４０.

## duplicate-numbers
Satırlar V1 `318066512340`, V2 `318066512340`, V1 `318066512345`, V1 `318066512340` → true, true, false, true;
rakamlar her satırda yazılır.

## exact-name-match
columns [Numara, numara]; number_column `Numara`, digits_column `numara ` (sondaki boşlukla), valid_column
`NUMARA`: yeni adlar tabloda yok → geçerli. Yalnız `Numara` sütunu denetlenir.
Satır 1 `31 80 6651 234-0` → 318066512340, true (yanındaki `abc` dokunulmaz). Satır 2 boş → "", false
(yanındaki `318066512340` işaretlenmez). Geçersiz: number_column `NUMARA` ya da `numara ` tabloda yok.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, numara="numara", rakam="rakamlar", gecerli="gecerli"):
    return {"table": tablo, "number_column": numara, "digits_column": rakam, "valid_column": gecerli}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
TEK = lambda hucreler: [[h] for h in hucreler]  # noqa: E731
N = ["numara"]
NS = ["numara", "rakamlar", "gecerli"]
B = ("", "false")
A = "318066512340"
OK = (A, "true")

ORNEK1 = [["V1", "31 80 6651 234-0"], ["V2", "318066512345"], ["V3", "21 52 2474 008-8"], ["V4", ""],
          ["V5", " 318066512340"], ["V6", "31  80 6651 234-0"], ["V7", "3180665123401"]]
VAGON = [["W1", "Habbins", "33 84 4950 016-8", "abc"], ["W2", "", "21 81 2471 217-4", "-"],
         ["W3", "\u00fc", "37-80-4560-125-9", ""], ["W4", "1e3", "33 84 4950 016", "abc"],
         ["W5", "Habbins", "33 84 4950 O16-8", "\u00fc"]]
UZUNLUK = [A, "31 80 6651 234-0", "31806651234", "3180665123400", "31 80 6651 234", "31 80 6651 234-00",
           "0318066512340"]
UCLAR_K = [A, "318066512449", "318066512349", "318066512440"]
CARPIM = ["404040404042", "505050505054", "909090909096", "505050505050", "909090909092"]
AYIRICI = ["3 1 8 0 6 6 5 1 2 3 4 0", "3-1-8-0-6-6-5-1-2-3-4-0", "31  80 6651 234-0", "31--80-6651-2340",
           "31 -80 6651 234-0", "31- 80 6651 234-0"]
KONUM = ["31 80 6651 234-0", " 318066512340", "318066512340 ", "-318066512340", "318066512340-"]
TUM_K = ["318066512043", "318066512142", "318066512241", "318066512340", "318066512449", "318066512548",
         "318066512647", "318066512746", "318066512845", "318066512944"]
TEKDUZE = ["000000000000", "000000000001", "111111111113", "111111111111", "999999999991", "999999999999"]
GRUP = ["318066512340", "3 18066512340", "31806651234 0", "3180 6651 2340", "318-066-512-340"]
KARISIK = ["31 80-6651 234-0", "31-80 6651-234 0", "3 1-8 0-6 6-5 1-2 3-4 0", "21-52 2474-008 8",
           "21 52-2474 008-7"]
NORM = ["31\t80 6651 234-0", "31\u00a080 6651 234-0", "31\u300080 6651 234-0", A + "\n", "31.80.6651.234-0",
        "31 80 6651 234-O", "31 80 6651 234\u20130", "+318066512340",
        "\u0663\u0661\u0668\u0660\u0666\u0666\u0665\u0661\u0662\u0663\u0664\u0660",
        "\uff13\uff11\uff18\uff10\uff16\uff16\uff15\uff11\uff12\uff13\uff14\uff10"]
YINELEN = [["V1", A], ["V2", A], ["V1", "318066512345"], ["V1", A]]
ADLAR = [["31 80 6651 234-0", "abc"], ["", A]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["check-mismatch", "check-ok", "malformed-cell"],
     "oracle": "contract-example-1",
     "input": G(T(["arac", "numara"], ORNEK1)),
     "expected": SONUC(["arac", "numara", "rakamlar", "gecerli"],
                       EK(ORNEK1, [OK, ("318066512345", "false"), ("215224740088", "true"), B, B, B, B]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["check-ok"], "oracle": "contract-example-2",
     "input": G(T(["no"], [["31-80-6651-2340"]]), "no", "d", "v"),
     "expected": SONUC(["no", "d", "v"], [["31-80-6651-2340", A, "true"]])},
    {"id": "wagon-list", "case": "typical",
     "covers": ["check-mismatch", "check-ok", "malformed-cell", "other-columns-untouched"],
     "oracle": "wagon-list",
     "input": G(T(["sira", "tip", "numara", "not"], VAGON)),
     "expected": SONUC(["sira", "tip", "numara", "not", "rakamlar", "gecerli"],
                       EK(VAGON, [("338449500168", "true"), ("218124712174", "false"), ("378045601259", "true"),
                                  B, B]))},
    # sınırlar
    {"id": "digit-count-12", "case": "boundary", "covers": ["digit-count-12"], "oracle": "digit-count-12",
     "input": G(T(N, TEK(UZUNLUK))), "expected": SONUC(NS, EK(TEK(UZUNLUK), [OK, OK, B, B, B, B, B]))},
    {"id": "check-digit-ends", "case": "boundary", "covers": ["check-digit-ends"], "oracle": "check-digit-ends",
     "input": G(T(N, TEK(UCLAR_K))),
     "expected": SONUC(NS, EK(TEK(UCLAR_K), [OK, ("318066512449", "true"), ("318066512349", "false"),
                                             ("318066512440", "false")]))},
    {"id": "product-digit-sum", "case": "boundary", "covers": ["product-digit-sum"], "oracle": "product-digit-sum",
     "input": G(T(N, TEK(CARPIM))),
     "expected": SONUC(NS, EK(TEK(CARPIM), [(c, s) for c, s in zip(CARPIM, ["true"] * 3 + ["false"] * 2)]))},
    {"id": "separator-count", "case": "boundary", "covers": ["separator-count"], "oracle": "separator-count",
     "input": G(T(N, TEK(AYIRICI))), "expected": SONUC(NS, EK(TEK(AYIRICI), [OK, OK, B, B, B, B]))},
    {"id": "separator-position", "case": "boundary", "covers": ["separator-position"],
     "oracle": "separator-position",
     "input": G(T(N, TEK(KONUM))), "expected": SONUC(NS, EK(TEK(KONUM), [OK, B, B, B, B]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["no"], []), "no", "d", "v"), "expected": SONUC(["no", "d", "v"], [])},
    {"id": "name-space-valid", "case": "boundary", "covers": ["new-column-names"], "oracle": "new-column-names",
     "input": G(T(["no"], [["31 80 6651 234-0"], ["318066512345"]]), "no", " ", "  "),
     "expected": SONUC(["no", " ", "  "], [["31 80 6651 234-0", A, "true"],
                                           ["318066512345", "318066512345", "false"]])},
    # uçlar
    {"id": "all-check-values", "case": "edge", "covers": ["all-check-values"], "oracle": "all-check-values",
     "input": G(T(N, TEK(TUM_K))), "expected": SONUC(NS, EK(TEK(TUM_K), [(n, "true") for n in TUM_K]))},
    {"id": "uniform-digits", "case": "edge", "covers": ["uniform-digits"], "oracle": "uniform-digits",
     "input": G(T(N, TEK(TEKDUZE))),
     "expected": SONUC(NS, EK(TEK(TEKDUZE), [(n, "true" if i % 2 == 0 else "false")
                                             for i, n in enumerate(TEKDUZE)]))},
    {"id": "group-lengths-free", "case": "edge", "covers": ["group-lengths-free"], "oracle": "group-lengths-free",
     "input": G(T(N, TEK(GRUP))), "expected": SONUC(NS, EK(TEK(GRUP), [OK] * 5))},
    {"id": "mixed-separators", "case": "edge", "covers": ["mixed-separators"], "oracle": "mixed-separators",
     "input": G(T(N, TEK(KARISIK))),
     "expected": SONUC(NS, EK(TEK(KARISIK), [OK, OK, OK, ("215224740088", "true"),
                                             ("215224740087", "false")]))},
    {"id": "no-normalization", "case": "edge", "covers": ["no-normalization"], "oracle": "no-normalization",
     "input": G(T(N, TEK(NORM))), "expected": SONUC(NS, EK(TEK(NORM), [B] * 10))},
    {"id": "duplicate-numbers", "case": "edge", "covers": ["duplicate-numbers"], "oracle": "duplicate-numbers",
     "input": G(T(["arac", "numara"], YINELEN)),
     "expected": SONUC(["arac", "numara", "rakamlar", "gecerli"],
                       EK(YINELEN, [OK, OK, ("318066512345", "false"), OK]))},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match", "new-column-names"],
     "oracle": "exact-name-match",
     "input": G(T(["Numara", "numara"], ADLAR), "Numara", "numara ", "NUMARA"),
     "expected": SONUC(["Numara", "numara", "numara ", "NUMARA"], EK(ADLAR, [OK, B]))},
    # ad kuralları ve şema
    {"id": "number-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["arac", "numara"], [["V1", A]]), "no")},
    {"id": "number-column-case", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(T(["Numara", "numara"], [[A, A]]), "NUMARA")},
    {"id": "number-column-trailing-space", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(T(N, [[A]]), "numara ")},
    {"id": "digits-column-exists", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(["numara", "rakamlar"], [[A, "x"]]))},
    {"id": "valid-column-exists", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(["numara", "gecerli"], [[A, "x"]]))},
    {"id": "digits-equals-valid", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(N, [[A]]), rakam="sonuc", gecerli="sonuc")},
    {"id": "digits-equals-number-column", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(N, [[A]]), rakam="numara")},
    {"id": "digits-name-empty", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(N, [[A]]), rakam="")},
    {"id": "valid-name-empty", "case": "invalid", "covers": ["new-column-names"], "oracle": "sozlesme",
     "input": G(T(N, [[A]]), gecerli="")},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["new-column-names", "no-rows"], "oracle": "sozlesme",
     "input": G(T(["no", "d"], []), "no", "d", "v")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(N, [[A]]), "number_column": "numara", "digits_column": "rakamlar"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(N, [[A]])), "country_column": "ulke"}},
    {"id": "name-wrong-type", "case": "invalid", "oracle": "sozlesme", "input": G(T(N, [[A]]), 1)},
    {"id": "cell-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(N, [[A], [318066512340]]))},
    {"id": "cell-null", "case": "invalid", "oracle": "sozlesme", "input": G(T(["arac", "numara"], [[None, A]]))},
    {"id": "cell-boolean", "case": "invalid", "oracle": "sozlesme", "input": G(T(N, [[True]]))},
    {"id": "row-short", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["arac", "numara"], [["V1", A], ["V2"]]))},
    {"id": "row-long", "case": "invalid", "oracle": "sozlesme", "input": G(T(N, [[A, "fazla"]]))},
    {"id": "duplicate-table-columns", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["numara", "numara"], [[A, A]]))},
]
