from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tooth-number-convert"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert the tooth number in each row of the shared table from FDI, Universal or Palmer notation and "
            "append its FDI, Universal and Palmer forms as three new columns. A notation lookup, not a diagnosis.")
GOVDE = (
    "Ortak tablonun her satırındaki diş numarasını `source_system` ile bildirilen gösterimden okur ve 52 dişlik tek "
    "eşleme tablosundaki karşılığını `fdi_column`, `universal_column`, `palmer_column` adlarıyla, bu sırayla, "
    "tablonun sonuna ekler. Bir satır bir diştir. Tıbbi tanı, tedavi planı ya da klinik karar değildir; dişin "
    "varlığı, durumu ya da hastanın yaşı yorumlanmaz.\n\n"
    "Girdi: `table`, `tooth_column`, `source_system` (`fdi`, `universal` ya da `palmer`, yalnız küçük harf, satır "
    "olmasa da doğrulanır), `fdi_column`, `universal_column`, `palmer_column`; altısı zorunlu, başka alan yok. "
    "`tooth_column` tabloda vardır; üç yeni ad birbirinden farklıdır ve tabloda yoktur. Ad karşılaştırmaları "
    "birebirdir (harf duyarlı, kırpma yok); yalnız boşluktan oluşan ad geçerlidir, boş ad geçersizdir.\n\n"
    "Gösterimler (yön hastaya göre):\n"
    "- FDI: tam iki ASCII rakam, kadran sonra diş. Kalıcı kadran 1 üst sağ, 2 üst sol, 3 alt sol, 4 alt sağ, diş "
    "1–8; süt kadran 5–8 aynı sırayla, diş 1–5. Desen `^[1-8][1-8]$`, süt kadranında diş 1–5.\n"
    "- Universal: kalıcı `1`–`32` (baştaki sıfır yok), üst sağ üçüncü büyük azıdan (1) üst çeneyi sağdan sola "
    "(16), alt sol üçüncü büyük azıdan (17) alt çeneyi soldan sağa (32); süt `A`–`T` aynı yönde (A üst sağ ikinci "
    "azı, J üst sol ikinci azı, K alt sol ikinci azı, T alt sağ ikinci azı). Küçük harf kabul, büyük yazılır.\n"
    "- Palmer (ASCII, boşluksuz): `UR`, `UL`, `LL`, `LR` öneki, ardından kalıcı dişte `1`–`8`, süt dişte `A`–`E` "
    "(A orta kesici … E ikinci azı). Harf duyarsız okunur, büyük yazılır.\n"
    "- Harf duyarsızlık yalnız ASCII harflerdir: hücre önce desenle denetlenir, sonra büyütülür; ASCII dışı "
    "karakter geçersizdir. Kırpma yoktur (baştaki, sondaki, iç boşluk, sekme, ayraç geçersiz); baştaki sıfır ve "
    "boş hücre geçersizdir. Hücre yalnız bildirilen gösterime göre yorumlanır.\n\n"
    "Eşleme (FDI → Universal → Palmer): 1x kadranı 11–18 → 8…1 → UR1–UR8; 2x 21–28 → 9…16 → UL1–UL8; 3x 31–38 → "
    "24…17 → LL1–LL8; 4x 41–48 → 25…32 → LR1–LR8; 5x 51–55 → E…A → URA–URE; 6x 61–65 → F…J → ULA–ULE; 7x 71–75 → "
    "O…K → LLA–LLE; 8x 81–85 → P…T → LRA–LRE.\n\n"
    "Çıktı: girdi sütunları aynı sırayla, ardından üç yeni sütun; satır sırası ve sayısı değişmez; girdi hücreleri "
    "(`tooth_column` dahil) aynen kopyalanır, kaynak gösterimin kendi yeni sütunu normalize yazımla dolar. Adı "
    "geçmeyen sütunlar denetlenmez. Yinelenen diş hata değildir. Satırsız tablo: üç sütun adı eklenir. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "tooth_column", "source_system", "fdi_column", "universal_column", "palmer_column"],
    "description": "Tablo, diş numarası sütunu, kaynak gösterim ve üç yeni sütunun adları.",
    "properties": {
        "table": TABLO, "tooth_column": SUTUN_ADI,
        "source_system": {"enum": ["fdi", "universal", "palmer"]},
        "fdi_column": SUTUN_ADI, "universal_column": SUTUN_ADI, "palmer_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fdi-source", "palmer-source", "universal-source"]
SINIRLAR = ["fdi-permanent-range", "fdi-primary-range", "fdi-quadrant-range", "no-rows", "palmer-range",
            "universal-letter-range", "universal-number-range"]
UCLAR = ["ascii-only", "case-insensitive", "duplicate-teeth", "exact-names", "mixed-dentition", "same-spelling",
         "unchecked-columns"]
KAPSAM = {
    "fdi-source": "52 dişin hepsi FDI yazımıyla, karışık sırada; her satır üç gösterimle.",
    "universal-source": "52 dişin hepsi Universal yazımıyla (1–32 ve A–T), karışık sırada.",
    "palmer-source": "52 dişin hepsi Palmer yazımıyla (UR1–LR8 ve URA–LRE), karışık sırada.",
    "fdi-permanent-range": "Kalıcı kadranlarda diş 1 ve 8 geçerli; diş 9 (`19`) ve diş 0 (`10`) INVALID_INPUT.",
    "fdi-primary-range": "Süt kadranlarında diş 1 ve 5 geçerli; diş 6 (`56`) INVALID_INPUT.",
    "fdi-quadrant-range": "Kadran 1 ve 8 geçerli; kadran 9 (`91`) ve kadran 0 (`01`) INVALID_INPUT.",
    "universal-number-range": "`1` ve `32` ile çene dönüş noktaları (8/9, 16/17, 24/25) geçerli; `0`, `33` ve "
                              "baştaki sıfırlı `01` INVALID_INPUT.",
    "universal-letter-range": "`A` ve `T` (küçük `a`, `t`) ile dönüş noktaları (E/F, J/K, O/P) geçerli; `u` "
                              "INVALID_INPUT.",
    "palmer-range": "Kalıcı `1` ve `8`, süt `A` ve `E` geçerli; `UR9` ve `URF` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı eklenir; `source_system` `Palmer` ya da tabloda olmayan "
               "`tooth_column` satırsız da INVALID_INPUT.",
    "same-spelling": "`11`–`16` Universal okununca FDI 23, 22, 21, 11, 12, 13 olur; FDI okunuşundan farklıdır.",
    "case-insensitive": "Palmer `ur8`, `Ur8`, `uR8`, `UR8` ve Universal küçük harfler aynı dişe; yeni sütunda büyük "
                        "harf, diş sütununda girdi yazımı.",
    "ascii-only": "ASCII `i`, `k`, `s` geçerli (I, K, S); noktasız `ı` ve Kelvin işareti `K` INVALID_INPUT.",
    "duplicate-teeth": "Aynı diş birçok satırda (FDI `36` üç kez) ve farklı yazımlarla (Palmer `ur8`, `Ur8`, `uR8`, `UR8`); her satır ayrı çevrilir.",
    "exact-names": "`Dis`, `dis`, `dis ` ayrı adlardır; yalnız boşluk ` ` geçerli yeni sütun adıdır.",
    "mixed-dentition": "Kalıcı ve süt dişler aynı tabloda; her hücre kendi yazımıyla çevrilir.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, boşluklu ve ASCII dışı metin aynen kopyalanır.",
}
ORNEK_GECERLI = "fdi-source"
ORNEK_GECERSIZ = "fdi-tooth-nine"
OGRETI = ("Diş numarası bir hesap değil, bir gösterim dönüşümüdür: hücre bildirilen gösterimin deseniyle denetlenir, "
          "ASCII büyük harfe çevrilir ve 52 dişlik tek eşleme tablosunda tam bir satıra düşer; o satırın FDI, "
          "Universal ve Palmer hücreleri yazılır. Aynı yazım iki gösterimde farklı dişleri gösterebildiği için "
          "gösterim hücreden tahmin edilmez. Tek bir geçersiz hücre bütün girdiyi reddeder.")
KAYNAK = ("Gösterim yapısı: FDI iki haneli diş numaralama sistemi (ISO 3950), ADA Universal numaralama sistemi ve "
          "Palmer (Zsigmondy) kadran gösterimi; atıf sözleşmedeki gibi bellekten, doğrulanmadı. Beklenen satırlar "
          "beceri koşusundan önce elle, sözleşmedeki sayım kurallarından (kadran, diş sırası, Universal yönü) "
          "kurulan eşlemeyle bulundu; ayrıca yalnız denetim için kurallardan türetilen eşleme sözleşmenin 52 satırlık "
          "tablosuyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu. Her hücre önce bildirilen gösterimin deseniyle denetlendi, sonra ASCII büyük harfe çevrildi ve
aşağıdaki sayım kurallarıyla diş belirlendi; yeni üç sütun FDI, Universal, Palmer sırasıyla eklendi.

Sayım kuralları (sözleşmedeki gösterim kurallarından, kadran q ve diş t ile):
- Kalıcı: q1 (üst sağ) Universal = 9 − t, Palmer UR t; q2 (üst sol) 8 + t, UL t; q3 (alt sol) 25 − t, LL t;
  q4 (alt sağ) 24 + t, LR t.
- Süt (harf sırası A=1 … T=20): q5 6 − t, URx; q6 5 + t, ULx; q7 16 − t, LLx; q8 15 + t, LRx; Palmer harfi
  t = 1 … 5 için A … E.
- Denetim: 11 → 9 − 1 = 8, 18 → 1, 21 → 9, 28 → 16, 38 → 25 − 8 = 17, 31 → 24, 41 → 25, 48 → 32; 55 → 6 − 5 = 1
  = A, 51 → 5 = E, 61 → F, 65 → J, 75 → 16 − 5 = 11 = K, 71 → 15 = O, 81 → 16 = P, 85 → 20 = T.

Varsayımlar (sözleşme açıkça söylemiyor ya da yorum gerektiriyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- FDI `18\\n` (sonda satır sonu) "tam iki ASCII rakam" kuralına göre geçersizdir. Universal ve Palmer için sondaki
  satır sonu sınanmadı (aşağıdaki not).
- `decimals` benzeri tam sayı alanı yoktur; JSON `2.0` notu bu beceride uygulanmaz.

Sınanmayan, sözleşmenin sessiz kaldığı noktalar:
- Universal ve Palmer hücresinde yalnız sonda satır sonu (`5\\n`, `UR8\\n`): sözleşme desenleri `^…$` ile verir ve
  sekme ile boşluğu sayar; satır sonunu açıkça saymaz.
- Ad alanlarında Unicode eşdeğerliği (NFC/NFD) ayrıca söylenmez; birebir dizgi eşitliği kuralı yeterli sayıldı ve
  sınanmadı.

## fdi-source
Sütunlar sira, dis. 52 FDI kodu karışık sırada; her biri yukarıdaki kuralla: ör. 37 → q3 t7 → 25 − 7 = 18, LL7;
52 → q5 t2 → 6 − 2 = 4 = D, URB; 14 → 9 − 4 = 5, UR4; 85 → T, LRE; 26 → 14, UL6; 63 → 5 + 3 = 8 = H, ULC;
74 → 16 − 4 = 12 = L, LLD; 82 → 17 = Q, LRB; 46 → 30, LR6. `sira` ve `dis` aynen.

## universal-source
Sütunlar dis, kayit. 52 Universal kodu karışık sırada. Ters yön: 1–8 → 18…11, 9–16 → 21…28, 17–24 → 38…31,
25–32 → 41…48; A–E → 55…51, F–J → 61…65, K–O → 75…71, P–T → 81…85. Ör. 20 → 25 − 20 = 5 → 35, LL5;
5 → 9 − 5 = 4 → 14, UR4; C → 6 − 3 = 3 → 53, URC; M → 16 − 13 = 3 → 73, LLC; R → 18 − 15 = 3 → 83, LRC.

## palmer-source
Sütun dis. 52 Palmer kodu karışık sırada. UR t → 1t, UL t → 2t, LL t → 3t, LR t → 4t; URx → 5t … LRx → 8t;
Universal yukarıdaki kuralla. Ör. LL3 → 33 → 22; ULD → 64 → I; LRA → 81 → P; UR7 → 17 → 2; LLE → 75 → K.

## fdi-permanent-range
11, 18, 21, 28, 31, 38, 41, 48 → 8, 1, 9, 16, 24, 17, 25, 32; UR1, UR8, UL1, UL8, LL1, LL8, LR1, LR8.
`19` (diş 9 yok) ve `10` (diş 0 yok) → INVALID_INPUT.

## fdi-primary-range
51, 55, 61, 65, 71, 75, 81, 85 → E, A, F, J, O, K, P, T; URA, URE, ULA, ULE, LLA, LLE, LRA, LRE.
`56` (süt kadranında diş 6 yok) → INVALID_INPUT.

## fdi-quadrant-range
Kadran 1 (11, 18) ve kadran 8 (81, 85) yukarıda geçerli. `91` (kadran 9) ve `01` (kadran 0) → INVALID_INPUT.

## universal-number-range
1, 32, 8, 9, 16, 17, 24, 25 → 18, 48, 11, 21, 28, 38, 31, 41; UR8, LR8, UR1, UL1, UL8, LL8, LL1, LR1.
`0`, `33` ve `01` (baştaki sıfır) → INVALID_INPUT.

## universal-letter-range
A, T, a, t, E, F, J, K, O, P → 55, 85, 55, 85, 51, 61, 65, 75, 71, 81; URE, LRE, URE, LRE, URA, ULA, ULE, LLE,
LLA, LRA; universal sütunu A, T, A, T, E, F, J, K, O, P (küçük harf büyür). `u` (U yok) → INVALID_INPUT.

## palmer-range
UR1, UR8, LR8, URA, URE, lre, LLa → 11/8, 18/1, 48/32, 51/E, 55/A, 85/T, 71/O; palmer sütunu UR1, UR8, LR8,
URA, URE, LRE, LLA. `UR9` (diş 9 yok) ve `URF` (süt harfi E'de biter) → INVALID_INPUT.

## no-rows
Palmer kaynak, sütunlar kayit, dis, rows [] → kayit, dis, fdi, universal, palmer; rows []. Satırsız tabloda
`source_system` `Palmer` → INVALID_INPUT; `tooth_column` `dis` ama tablo sütunları yalnız `kayit` → INVALID_INPUT.

## same-spelling
Universal kaynak: 11 → 23, UL3 (FDI'da 11 üst sağ orta kesiciydi); 12 → 24, UL4; 13 → 25, UL5; 14 → 26, UL6;
15 → 27, UL7; 16 → 28, UL8. Her satırın yazımı FDI okunuşundaki dişten farklı bir dişe gider.

## case-insensitive
Palmer kaynak: ur8, Ur8, uR8, UR8 → hepsi 18, 1, UR8; llc → 73, M, LLC; Ule → 65, J, ULE. dis sütunu girdi
yazımıyla kalır.

## ascii-only
Universal kaynak: i → I → 64, ULD; k → K → 75, LLE; s → S → 84, LRD; I → 64, ULD. `ı` (U+0131, büyütülünce I
olurdu) ve Kelvin işareti `K` (U+212A, harf duyarsız eşleşmede K'ye eşlenebilirdi) desene uymaz → INVALID_INPUT.

## duplicate-teeth
FDI kaynak: 36, 36, 75, 36 → 19, 19, K, 19; LL6, LL6, LLE, LL6. Farklı yazımla yinelenen diş case-insensitive vektöründe (ur8, Ur8, uR8, UR8 → dört kez
18, 1, UR8).

## exact-names
Sütunlar Dis, dis, dis (sonda boşluk); tooth_column `dis`; yeni adlar `DIS`, ` ` (tek boşluk), `dis  ` (iki
boşluk). FDI kaynak: dis 47 → 31, LR7; 62 → G, ULB. Dis sütunundaki `x`, `UR8` ve `dis ` sütunundaki `99`, boş metin denetlenmez, aynen kalır.

## mixed-dentition
FDI kaynak: 16, 55, 26, 65, 36, 75, 46, 85, 11, 51 → 3, A, 14, J, 19, K, 30, T, 8, E; UR6, URE, UL6, ULE, LL6,
LLE, LR6, LRE, UR1, URA.

## unchecked-columns
Universal kaynak; not sütununda boş metin, tek boşluk, `ığü`, `null` metni, `33`: denetlenmez, aynen. dis 32 → 48, LR8;
T → 85, LRE; 1 → 18, UR8; A → 55, URE; 17 → 38, LL8.
"""

# (FDI, Universal, Palmer): sözleşmedeki sayım kurallarıyla elle yazıldı.
ESLEME = [
    ("11", "8", "UR1"), ("12", "7", "UR2"), ("13", "6", "UR3"), ("14", "5", "UR4"),
    ("15", "4", "UR5"), ("16", "3", "UR6"), ("17", "2", "UR7"), ("18", "1", "UR8"),
    ("21", "9", "UL1"), ("22", "10", "UL2"), ("23", "11", "UL3"), ("24", "12", "UL4"),
    ("25", "13", "UL5"), ("26", "14", "UL6"), ("27", "15", "UL7"), ("28", "16", "UL8"),
    ("31", "24", "LL1"), ("32", "23", "LL2"), ("33", "22", "LL3"), ("34", "21", "LL4"),
    ("35", "20", "LL5"), ("36", "19", "LL6"), ("37", "18", "LL7"), ("38", "17", "LL8"),
    ("41", "25", "LR1"), ("42", "26", "LR2"), ("43", "27", "LR3"), ("44", "28", "LR4"),
    ("45", "29", "LR5"), ("46", "30", "LR6"), ("47", "31", "LR7"), ("48", "32", "LR8"),
    ("51", "E", "URA"), ("52", "D", "URB"), ("53", "C", "URC"), ("54", "B", "URD"), ("55", "A", "URE"),
    ("61", "F", "ULA"), ("62", "G", "ULB"), ("63", "H", "ULC"), ("64", "I", "ULD"), ("65", "J", "ULE"),
    ("71", "O", "LLA"), ("72", "N", "LLB"), ("73", "M", "LLC"), ("74", "L", "LLD"), ("75", "K", "LLE"),
    ("81", "P", "LRA"), ("82", "Q", "LRB"), ("83", "R", "LRC"), ("84", "S", "LRD"), ("85", "T", "LRE"),
]
_ANAHTAR = {"fdi": 0, "universal": 1, "palmer": 2}
UC = lambda kaynak, hucre: list(next(s for s in ESLEME if s[_ANAHTAR[kaynak]] == hucre.upper()))  # noqa: E731

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def D(satirlar, kaynak, sutunlar=("dis",), dis="dis", f="fdi", u="universal", p="palmer"):
    return {"table": T(list(sutunlar), satirlar), "tooth_column": dis, "source_system": kaynak,
            "fdi_column": f, "universal_column": u, "palmer_column": p}


def SONUC(girdi):
    """Beklenen: girdi satırı + elle eşlenen üç hücre (kaynak hücre `tooth_column` sütunundan)."""
    c = girdi["table"]["columns"]
    i = c.index(girdi["tooth_column"])
    yeni = [girdi["fdi_column"], girdi["universal_column"], girdi["palmer_column"]]
    return {"table": T(c + yeni, [r + UC(girdi["source_system"], r[i]) for r in girdi["table"]["rows"]])}


TEK = lambda hucreler: [[h] for h in hucreler]  # noqa: E731
FDI_KARISIK = ["37", "52", "14", "85", "26", "63", "74", "18", "31", "55", "22", "48", "61", "15", "81", "36",
               "72", "27", "41", "54", "13", "65", "38", "82", "24", "11", "71", "46", "53", "32", "84", "17",
               "62", "28", "44", "75", "21", "33", "51", "47", "83", "12", "64", "35", "73", "42", "16", "25",
               "34", "45", "23", "43"]
UNI_KARISIK = ["20", "C", "5", "M", "31", "R", "9", "A", "26", "J", "14", "O", "1", "T", "17", "F", "32", "K",
               "8", "P", "24", "E", "13", "Q", "2", "L", "28", "G", "11", "S", "22", "B", "16", "N", "29", "H",
               "3", "D", "19", "I", "25", "15", "7", "21", "10", "30", "4", "27", "6", "23", "12", "18"]
PAL_KARISIK = ["LL3", "ULD", "LRA", "UR7", "LLE", "UL5", "LR2", "URB", "LL8", "ULA", "UR1", "LRE", "UL8", "LL1",
               "URE", "LR6", "LLC", "UL2", "UR4", "LRC", "LL6", "ULE", "LR8", "URA", "UL3", "LLA", "UR8", "LR4",
               "ULB", "LL5", "URD", "LR1", "UL6", "LLD", "UR2", "LRB", "LL2", "ULC", "LR7", "URC", "UL1", "LLB",
               "UR5", "LRD", "LL7", "UL4", "LR3", "UR3", "LL4", "UL7", "UR6", "LR5"]
FDI_SIRA = [[str(n + 1), h] for n, h in enumerate(FDI_KARISIK)]
UNI_KAYIT = [[h, "k" + str(n + 1)] for n, h in enumerate(UNI_KARISIK)]

GECERLI = {
    "fdi-source": D(FDI_SIRA, "fdi", ("sira", "dis")),
    "universal-source": D(UNI_KAYIT, "universal", ("dis", "kayit")),
    "palmer-source": D(TEK(PAL_KARISIK), "palmer"),
    "fdi-permanent-edges": D(TEK(["11", "18", "21", "28", "31", "38", "41", "48"]), "fdi"),
    "fdi-primary-edges": D(TEK(["51", "55", "61", "65", "71", "75", "81", "85"]), "fdi"),
    "universal-number-edges": D(TEK(["1", "32", "8", "9", "16", "17", "24", "25"]), "universal"),
    "universal-letter-edges": D(TEK(["A", "T", "a", "t", "E", "F", "J", "K", "O", "P"]), "universal"),
    "palmer-edges": D(TEK(["UR1", "UR8", "LR8", "URA", "URE", "lre", "LLa"]), "palmer"),
    "no-rows": D([], "palmer", ("kayit", "dis")),
    "same-spelling": D(TEK(["11", "12", "13", "14", "15", "16"]), "universal"),
    "case-insensitive": D(TEK(["ur8", "Ur8", "uR8", "UR8", "llc", "Ule"]), "palmer"),
    "ascii-case": D(TEK(["i", "k", "s", "I"]), "universal"),
    "duplicate-teeth": D(TEK(["36", "36", "75", "36"]), "fdi"),
    "exact-names": D([["x", "47", "99"], ["UR8", "62", ""]], "fdi", ("Dis", "dis", "dis "), "dis", "DIS", " ",
                     "dis  "),
    "mixed-dentition": D(TEK(["16", "55", "26", "65", "36", "75", "46", "85", "11", "51"]), "fdi"),
    "unchecked-columns": D([["32", ""], ["T", " "], ["1", "ığü"], ["A", "null"], ["17", "33"]], "universal",
                           ("dis", "not")),
}


def V(kimlik, case, covers, oracle, girdi=None):
    girdi = GECERLI[kimlik] if girdi is None else girdi
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": SONUC(girdi)}


def X(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


FDI_GECERLI = ["11", "48", "55"]
VEKTORLER = [
    V("fdi-source", "typical", ["fdi-source", "mixed-dentition"], "fdi-source"),
    V("universal-source", "typical", ["universal-source"], "universal-source"),
    V("palmer-source", "typical", ["palmer-source"], "palmer-source"),
    # sınırlar
    V("fdi-permanent-edges", "boundary", ["fdi-permanent-range", "fdi-quadrant-range"], "fdi-permanent-range"),
    X("fdi-tooth-nine", D(TEK(FDI_GECERLI + ["19"]), "fdi"), ["fdi-permanent-range"]),
    X("fdi-tooth-zero", D(TEK(FDI_GECERLI + ["10"]), "fdi"), ["fdi-permanent-range"]),
    V("fdi-primary-edges", "boundary", ["fdi-primary-range", "fdi-quadrant-range"], "fdi-primary-range"),
    X("fdi-primary-tooth-six", D(TEK(FDI_GECERLI + ["56"]), "fdi"), ["fdi-primary-range"]),
    X("fdi-quadrant-nine", D(TEK(FDI_GECERLI + ["91"]), "fdi"), ["fdi-quadrant-range"]),
    X("fdi-quadrant-zero", D(TEK(FDI_GECERLI + ["01"]), "fdi"), ["fdi-quadrant-range"]),
    V("universal-number-edges", "boundary", ["universal-number-range"], "universal-number-range"),
    X("universal-zero", D(TEK(["1", "32", "0"]), "universal"), ["universal-number-range"]),
    X("universal-thirty-three", D(TEK(["1", "32", "33"]), "universal"), ["universal-number-range"]),
    X("universal-leading-zero", D(TEK(["1", "32", "01"]), "universal"), ["universal-number-range"]),
    V("universal-letter-edges", "boundary", ["case-insensitive", "universal-letter-range"],
      "universal-letter-range"),
    X("universal-letter-u", D(TEK(["A", "t", "u"]), "universal"), ["universal-letter-range"]),
    V("palmer-edges", "boundary", ["case-insensitive", "palmer-range"], "palmer-range"),
    X("palmer-tooth-nine", D(TEK(["UR1", "UR8", "UR9"]), "palmer"), ["palmer-range"]),
    X("palmer-letter-f", D(TEK(["URA", "URE", "URF"]), "palmer"), ["palmer-range"]),
    V("no-rows", "boundary", ["no-rows"], "no-rows"),
    X("no-rows-bad-source", D([], "Palmer", ("kayit", "dis")), ["no-rows"]),
    X("no-rows-missing-tooth-column", D([], "palmer", ("kayit",)), ["no-rows"]),
    # uçlar
    V("same-spelling", "edge", ["same-spelling"], "same-spelling"),
    V("case-insensitive", "edge", ["case-insensitive", "duplicate-teeth"], "case-insensitive"),
    V("ascii-case", "edge", ["ascii-only", "case-insensitive"], "ascii-only"),
    X("ascii-dotless-i", D(TEK(["i", "\u0131"]), "universal"), ["ascii-only"]),
    X("ascii-kelvin-sign", D(TEK(["k", "\u212a"]), "universal"), ["ascii-only"]),
    V("duplicate-teeth", "edge", ["duplicate-teeth"], "duplicate-teeth"),
    V("exact-names", "edge", ["exact-names", "unchecked-columns"], "exact-names"),
    V("mixed-dentition", "edge", ["mixed-dentition"], "mixed-dentition"),
    V("unchecked-columns", "edge", ["unchecked-columns"], "unchecked-columns"),
    # gösterim ve şema
    X("wrong-system-cell", D(TEK(["11", "UR8"]), "fdi")),
    X("palmer-inner-space", D(TEK(["UR1", "UR 8"]), "palmer")),
    X("fdi-leading-space", D(TEK(["18", " 11"]), "fdi")),
    X("fdi-trailing-newline", D(TEK(["11", "18\n"]), "fdi")),
    X("universal-empty-cell", D(TEK(["1", ""]), "universal")),
    X("new-column-exists", D([["H-1", "11"]], "fdi", ("hasta", "dis"), p="hasta")),
    X("new-columns-same", D(TEK(["11"]), "fdi", u="fdi")),
    X("missing-field", {k: v for k, v in D(TEK(["11"]), "fdi").items() if k != "palmer_column"}),
    X("extra-field", {**D(TEK(["11"]), "fdi"), "haderup_column": "h"}),
]
