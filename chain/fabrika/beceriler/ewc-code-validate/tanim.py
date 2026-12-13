from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ewc-code-validate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Validate and normalise six-digit European Waste Catalogue (EWC/LoW) codes in a column of the shared "
            "table and append code, chapter, hazardous flag and status columns. Use it for waste register checks.")
GOVDE = (
    "Her satırda `code_column` hücresini Avrupa Atık Kataloğu (EWC/LoW) altı haneli kod biçimine göre denetler, "
    "normalleştirir ve sonucu dört yeni sütun olarak en sona ekler: `ewc_code`, `ewc_chapter`, `ewc_hazardous`, "
    "`ewc_status`. Kaynak yalnız yapıdır (2000/532/EC ve 2014/955/EU; altı hane, üç düzey, sonda `*` tehlikeli); "
    "kod listesi ve atık tanımları gömülmez.\n\n"
    "Girdi: `table`, `code_column` ve isteğe bağlı `allowed_codes` (en az 1 öğeli metin dizisi); başka alan yoktur.\n\n"
    "- Kabul edilen yazımlar (bütün dizgi, `re.fullmatch` anlamında): boşluklu `^[0-9]{2} [0-9]{2} [0-9]{2}\\*?$` "
    "ve bitişik `^[0-9]{6}\\*?$`. Rakam yalnız ASCII `0`–`9`, boşluk yalnız tek U+0020, yıldız yalnız U+002A. "
    "Kırpma, harf dönüşümü ya da Unicode normalleştirmesi yoktur.\n"
    "- Bölüm: ilk iki hane 01–20; diğer iki hane çiftleri için aralık denetimi yoktur.\n"
    "- Üyelik (yalnız `allowed_codes` verilmişse): normalleştirilmiş hücre, izinli öğelerin normalleştirilmiş "
    "biçimlerinden birine birebir eşit olmalıdır; yıldız karşılaştırmaya dahildir.\n"
    "- Normalleştirilmiş biçim `AA BB CC`, yıldız varsa hemen sonunda `*`.\n"
    "- Geçerli satır: `ewc_code` normalleştirilmiş kod, `ewc_chapter` ilk iki hane (baştaki sıfırla), "
    "`ewc_hazardous` `yes`/`no` (yalnız yıldızdan), `ewc_status` `ok`. Geçersiz satır: ilk üç hücre `\"\"`, "
    "`ewc_status` `invalid`; satır korunur.\n"
    "- Satır sayısı ve sırası değişmez; tekilleştirme yoktur. Diğer sütunlar denetlenmez ve aynen kopyalanır.\n\n"
    "Önkoşullar: `allowed_codes` verilirse boş olmayan dizidir ve her öğesi aynı biçim ve bölüm kurallarına uyar "
    "(normalleştirmeden sonra aynı öğeler bir kez sayılır); `code_column` tabloda vardır; dört sabit ad tabloda "
    "yoktur (birebir eşitlik); bütün hücreler metindir, her satır başlık genişliğindedir. Kod sütunundaki biçim, "
    "bölüm ya da üyelik hatası yalnız satır düzeyindedir; diğer ihlaller INVALID_INPUT verir. Satırsız tablo: "
    "yalnız dört sütun adı eklenir, koşullar yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "code_column"],
    "description": "Tablo, atık kodu sütununun adı ve isteğe bağlı izinli kodlar listesi.",
    "properties": {
        "table": TABLO, "code_column": SUTUN_ADI,
        "allowed_codes": {"type": "array", "minItems": 1, "items": {"type": "string"},
                          "description": "İzinli EWC kodları; her öğe hücrelerle aynı biçim ve bölüm kurallarına uyar."},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["allowed-list", "compact-form", "spaced-form"]
SINIRLAR = ["allowed-codes-min", "chapter-range", "digit-count", "no-rows", "star-count"]
UCLAR = ["allowed-normalised", "column-names", "duplicate-rows", "inner-groups-unchecked", "non-ascii-chars",
         "separators", "star-membership", "whitespace-strict"]
KAPSAM = {
    "spaced-form": "Boşluklu yazım `17 01 01`, `17 01 06 *` değil; satır düzeyi geçersizlik girdiyi düşürmez.",
    "compact-form": "Bitişik yazım `170101`, `170106*` normalleştirilir (`17 01 06*`); özgün hücre korunur.",
    "allowed-list": "`allowed_codes` ile üyelik; yinelenen izinli öğe bir kez sayılır, aynı kod ayrı satırlarda "
                    "ayrı yazılır.",
    "chapter-range": "Bölüm 01 ve 20 (yıldızlı ve yıldızsız) geçerli; 00, 21, 99 satırda `invalid`.",
    "digit-count": "Altı hane geçerli; beş ve yedi hane, eksik ya da fazla grup `invalid`.",
    "star-count": "Sıfır ya da bir sondaki yıldız geçerli; iki yıldız, baştaki ya da ortadaki yıldız `invalid`.",
    "allowed-codes-min": "Tek öğeli `allowed_codes` geçerli; `[]` ve `null` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı; `allowed_codes`, sütun varlığı ve sabit adlar yine "
               "denetlenir.",
    "whitespace-strict": "Baştaki/sondaki boşluk, çift boşluk, sekme, U+00A0, U+2003, sondaki satır sonu, yalnız "
                         "boşluk ve boş hücre `invalid`; kırpma yok.",
    "separators": "Nokta, tire, eğik çizgi, alt çizgi, virgül ve karışık gruplama (`17 0101`, `1701 01`) `invalid`.",
    "non-ascii-chars": "Tam genişlik, Arapça-Hint ve Farsça rakamlar, `∗` (U+2217), `＊` (U+FF0A), harfler `invalid`.",
    "star-membership": "Üyelikte yıldız dahil: izinli `17 01 06*` iken `170106` üye değil; izinli `150110` iken "
                       "`15 01 10*` üye değil.",
    "allowed-normalised": "İzinli öğeler normalleştirilerek karşılaştırılır; `170101` ve `17 01 01` aynı öğedir.",
    "inner-groups-unchecked": "İkinci ve üçüncü hane çiftlerinde aralık denetimi yok (`17 00 00`, `17 99 99`); "
                              "yıldızsız kod `no`.",
    "duplicate-rows": "Aynı kod ya da aynı geçersiz hücre birden çok satırda: her satır ayrı yazılır.",
    "column-names": "Sütun adları birebir: `Kod`, `kod`, `EWC_CODE`, `ewc_status ` (sondaki boşlukla) ayrı adlardır; "
                    "yalnız boşluklu ad ` ` kod sütunu olabilir; diğer sütunlar denetlenmez.",
}
ORNEK_GECERLI = "format-only"
ORNEK_GECERSIZ = "allowed-empty"
OGRETI = ("Kod iki yazımdan biriyle tam eşleşmeli, bölümü 01–20 olmalı ve izinli liste verilmişse normalleştirilmiş "
          "hâliyle listede bulunmalıdır. Hatalı kod girdiyi düşürmez: satır korunur ve `invalid` yazılır. Tehlikeli "
          "işareti yalnız sondaki yıldızdan okunur; katalog gömülü değildir.")
KAYNAK = ("Kod yapısı: 2000/532/EC sayılı Komisyon Kararı eki atık listesi (2014/955/EU ile değişik), Türkiye'de "
          "Atık Yönetimi Yönetmeliği Ek-4: altı hane, üç düzey, ikişer hane arasında boşluk, sonda `*` tehlikeli, "
          "20 bölüm. Kod listesi ve atık tanımları kullanılmadı. Beklenen satırlar beceri koşusundan önce elle, her "
          "hücre iki desen, bölüm ve izinli küme sırasıyla denetlenerek yazıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: her kod hücresi sırayla (1) iki desenden birine tam eşleşme, (2) bölüm 01–20, (3) verilmişse izinli
kümeye üyelik denetlendi. Geçerli satıra normalleştirilmiş kod `AA BB CC` (+`*`), ilk iki hane, `yes`/`no`, `ok`;
geçersiz satıra `""`, `""`, `""`, `invalid` eklendi. Girdi sütunları ve hücreleri aynen kalır.

Varsayımlar ve notlar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `allowed_codes` öğesinin biçimi girdi şemasında desenle değil sözleşme kuralıyla denetlenir; şemada yalnız metin
  dizisi ve en az 1 öğe vardır. Uymayan öğe yine INVALID_INPUT'tur.
- Bu becerinin tam sayı alanı yoktur; JSON `2.0` notu uygulanmaz.
- Yinelenen JSON anahtarı (`INVALID_JSON`) ve bozuk Unicode nesne vektörüyle ifade edilemez; sınanmadı.

## format-only
Sözleşme Örnek 1. `17 01 01` → 17, no, ok. `170106*` → `17 01 06*`, 17, yes. `20 03 01` → bölüm 20 üst sınır, ok.
`21 01 01` (bölüm 21), `""`, `17-01-01`, `17 01 06 *`, ` 170101`, `000101` (bölüm 00) → invalid. `02 01 99` → 02,
no, ok; `ton` sütunundaki `x` denetlenmez.

## allowed-list
Sözleşme Örnek 2. İzinli küme {`17 01 01`, `17 01 06*`, `20 03 01`}. `170101` ok; `17 01 06` yıldızsız üye değil
→ invalid; `17 01 06*` ok yes; `15 01 01` biçim ve bölüm doğru, üye değil → invalid; `200301` ok; `17 01 01` ok.

## compact-form
`150101` → `15 01 01`, 15, no. `160601*` → `16 06 01*`, 16, yes. `200108` → `20 01 08`, 20, no. `yer` sütunu
aynen.

## chapter-range
`01 01 01` → 01, no, ok. `010101*` → `01 01 01*`, 01, yes. `09 01 01` → 09. `10 01 01` → 10. `20 99 99` → 20, no.
`200301*` → `20 03 01*`, 20, yes. `00 01 01`, `000101*`, `21 01 01`, `210101`, `99 99 99` → invalid.

## digit-count
`170101` ok. `17010` (5 hane), `1701011` (7), `17 01 0`, `17 01 011`, `17 01 01 01`, `17010*`, `1701011*` →
invalid. `17 01 06*` ok yes.

## star-count
`170106*` ve `17 01 06*` → `17 01 06*`, yes, ok. `170106**`, `*170106`, `17 01 06**`, `17*01 06`, `*` → invalid.

## allowed-codes-min
`allowed_codes` = [`20 01 01`] (tek öğe). `200101` ok; `20 01 01` ok; `20 01 02` üye değil → invalid.
`[]` ve `null` → INVALID_INPUT (satırsız tabloda da).

## no-rows
Sözleşme Örnek 3: columns [kod] → [kod, ewc_code, ewc_chapter, ewc_hazardous, ewc_status], rows []. Geçerli
`allowed_codes` ile de aynı. Satırsızken `allowed_codes` `[]`, olmayan `code_column` ya da tabloda `ewc_hazardous`
→ INVALID_INPUT.

## whitespace-strict
Denetim satırı `17 01 01` ok. ` 170101`, `170101 `, `17  01 01`, `17<sekme>01 01`, `17<U+00A0>01 01`,
`17<U+2003>01 01`, `170101<LF>`, `17 01 01<CR>`, ` `, `   `, `""` → invalid.

## separators
Denetim satırı `170101` ok. `17.01.01`, `17-01-01`, `17/01/01`, `17 0101`, `1701 01`, `17_01_01`, `17,01,01` →
invalid.

## non-ascii-chars
Denetim satırı `17 01 06*` ok yes. `１７０１０１` (U+FF11…), `١٧٠١٠١` (U+0661…), `۱۷۰۱۰۱` (U+06F1…), `170106∗`
(U+2217), `170106＊` (U+FF0A), `17 O1 01` (harf O), `AB 01 01`, `17 01 0a` → invalid.

## star-membership
İzinli {`17 01 06*`, `15 01 10`}. `170106` → `17 01 06` üye değil → invalid. `17 01 06*` ok yes. `170106*` ok yes.
`15 01 10*` → `15 01 10*` üye değil → invalid. `15 01 10` ok no. `150110` ok no.

## allowed-normalised
İzinli [`170101`, `17 01 01`, `170101`, `200301`, `20 03 01`] → küme {`17 01 01`, `20 03 01`}. `17 01 01` ok;
`170101` ok; `17 01 02` invalid; `20 03 01` ok; `200301*` (yıldızlı, kümede yok) invalid.

## inner-groups-unchecked
`17 00 00` ok, `170000` → `17 00 00` ok, `17 99 99` ok, `179999*` → `17 99 99*` yes ok, `17 01 06` → no ok
(gömülü katalog yok), `200000` → `20 00 00` ok.

## duplicate-rows
`170101` iki satırda ve `17 01 01` → üç ayrı ok satırı; `x` iki satırda → iki ayrı invalid. Sıra ve sayı aynı.

## column-names
Sütunlar `Kod`, `kod`, ` `, `EWC_CODE`, `ewc_status ` (sondaki boşlukla); `code_column` ` `. Yalnız ` ` sütunu
denetlenir: `170106*` ok yes; `21 01 01` invalid; `17 01 01` ok. `Kod`/`kod` sütunlarındaki kodlar ve boş hücreler
denetlenmez. `EWC_CODE` ve `ewc_status ` sabit adlarla birebir eşit değildir, girdi geçerlidir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
EK4 = ["ewc_code", "ewc_chapter", "ewc_hazardous", "ewc_status"]
BAD = ["", "", "", "invalid"]


def E(tablo, kolon="kod", izin=None):
    girdi = {"table": tablo, "code_column": kolon}
    if izin is not None:
        girdi["allowed_codes"] = izin
    return girdi


def OK(kod):
    yildiz = kod.endswith("*")
    return [kod, kod[:2], "yes" if yildiz else "no", "ok"]


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar + EK4, [s + e for s, e in zip(satirlar, ekler)])}


def TEK(kodlar, ekler, izin=None):
    satirlar = [[k] for k in kodlar]
    return {"input": E(T(["kod"], satirlar), izin=izin), "expected": SONUC(["kod"], satirlar, ekler)}


ORNEK1 = [["1", "17 01 01", "12.5"], ["2", "170106*", "3"], ["3", "20 03 01", "8"], ["4", "21 01 01", "1"],
          ["5", "", "2"], ["6", "17-01-01", "1"], ["7", "17 01 06 *", "1"], ["8", " 170101", "1"],
          ["9", "000101", "1"], ["10", "02 01 99", "x"]]
ORNEK2_IZIN = ["17 01 01", "170106*", "200301", "170101"]
GECERLI = T(["kod"], [["170101"]])
KOLON_SATIR = [["17 01 01", "x", "170106*", "", "abc"], ["", "", "21 01 01", "1", ""],
               ["170101", "170101", "17 01 01", "17 01 01", ""]]
VEKTORLER = [
    {"id": "format-only", "case": "typical", "covers": ["chapter-range", "compact-form", "spaced-form"],
     "oracle": "format-only", "input": E(T(["no", "kod", "ton"], ORNEK1)),
     "expected": SONUC(["no", "kod", "ton"], ORNEK1,
                       [OK("17 01 01"), OK("17 01 06*"), OK("20 03 01"), BAD, BAD, BAD, BAD, BAD, BAD,
                        OK("02 01 99")])},
    {"id": "allowed-list", "case": "typical", "covers": ["allowed-list", "allowed-normalised", "duplicate-rows"],
     "oracle": "allowed-list",
     **TEK(["170101", "17 01 06", "17 01 06*", "15 01 01", "200301", "17 01 01"],
           [OK("17 01 01"), BAD, OK("17 01 06*"), BAD, OK("20 03 01"), OK("17 01 01")], ORNEK2_IZIN)},
    {"id": "compact-form", "case": "typical", "covers": ["compact-form"], "oracle": "compact-form",
     "input": E(T(["kod", "yer"], [["150101", "depo A"], ["160601*", ""], ["200108", "x"]])),
     "expected": SONUC(["kod", "yer"], [["150101", "depo A"], ["160601*", ""], ["200108", "x"]],
                       [OK("15 01 01"), OK("16 06 01*"), OK("20 01 08")])},
    # sınırlar
    {"id": "chapter-range", "case": "boundary", "covers": ["chapter-range"], "oracle": "chapter-range",
     **TEK(["01 01 01", "010101*", "09 01 01", "10 01 01", "20 99 99", "200301*", "00 01 01", "000101*",
            "21 01 01", "210101", "99 99 99"],
           [OK("01 01 01"), OK("01 01 01*"), OK("09 01 01"), OK("10 01 01"), OK("20 99 99"), OK("20 03 01*"),
            BAD, BAD, BAD, BAD, BAD])},
    {"id": "digit-count", "case": "boundary", "covers": ["digit-count"], "oracle": "digit-count",
     **TEK(["170101", "17010", "1701011", "17 01 0", "17 01 011", "17 01 01 01", "17010*", "1701011*", "17 01 06*"],
           [OK("17 01 01"), BAD, BAD, BAD, BAD, BAD, BAD, BAD, OK("17 01 06*")])},
    {"id": "star-count", "case": "boundary", "covers": ["star-count"], "oracle": "star-count",
     **TEK(["170106*", "17 01 06*", "170106**", "*170106", "17 01 06**", "17*01 06", "*"],
           [OK("17 01 06*"), OK("17 01 06*"), BAD, BAD, BAD, BAD, BAD])},
    {"id": "allowed-single", "case": "boundary", "covers": ["allowed-codes-min", "allowed-list"],
     "oracle": "allowed-codes-min",
     **TEK(["200101", "20 01 01", "20 01 02"], [OK("20 01 01"), OK("20 01 01"), BAD], ["20 01 01"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": E(T(["kod"], [])), "expected": {"table": T(["kod"] + EK4, [])}},
    {"id": "no-rows-allowed", "case": "boundary", "covers": ["allowed-list", "no-rows"], "oracle": "no-rows",
     "input": E(T(["kod", "ton"], []), izin=["170101", "17 01 06*"]),
     "expected": {"table": T(["kod", "ton"] + EK4, [])}},
    # uçlar
    {"id": "whitespace-strict", "case": "edge", "covers": ["whitespace-strict"], "oracle": "whitespace-strict",
     **TEK(["17 01 01", " 170101", "170101 ", "17  01 01", "17\t01 01", "17 01 01", "17 01 01",
            "170101\n", "17 01 01\r", " ", "   ", ""],
           [OK("17 01 01")] + [BAD] * 11)},
    {"id": "separators", "case": "edge", "covers": ["separators"], "oracle": "separators",
     **TEK(["170101", "17.01.01", "17-01-01", "17/01/01", "17 0101", "1701 01", "17_01_01", "17,01,01"],
           [OK("17 01 01")] + [BAD] * 7)},
    {"id": "non-ascii-chars", "case": "edge", "covers": ["non-ascii-chars"], "oracle": "non-ascii-chars",
     **TEK(["17 01 06*", "１７０１０１", "١٧٠١٠١",
            "۱۷۰۱۰۱", "170106∗", "170106＊", "17 O1 01", "AB 01 01",
            "17 01 0a"],
           [OK("17 01 06*")] + [BAD] * 8)},
    {"id": "star-membership", "case": "edge", "covers": ["allowed-list", "star-membership"],
     "oracle": "star-membership",
     **TEK(["170106", "17 01 06*", "170106*", "15 01 10*", "15 01 10", "150110"],
           [BAD, OK("17 01 06*"), OK("17 01 06*"), BAD, OK("15 01 10"), OK("15 01 10")], ["17 01 06*", "150110"])},
    {"id": "allowed-normalised", "case": "edge", "covers": ["allowed-normalised"], "oracle": "allowed-normalised",
     **TEK(["17 01 01", "170101", "17 01 02", "20 03 01", "200301*"],
           [OK("17 01 01"), OK("17 01 01"), BAD, OK("20 03 01"), BAD],
           ["170101", "17 01 01", "170101", "200301", "20 03 01"])},
    {"id": "inner-groups-unchecked", "case": "edge", "covers": ["inner-groups-unchecked"],
     "oracle": "inner-groups-unchecked",
     **TEK(["17 00 00", "170000", "17 99 99", "179999*", "17 01 06", "200000"],
           [OK("17 00 00"), OK("17 00 00"), OK("17 99 99"), OK("17 99 99*"), OK("17 01 06"), OK("20 00 00")])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": E(T(["s", "kod"], [["a", "170101"], ["b", "170101"], ["c", "17 01 01"], ["d", "x"], ["e", "x"]])),
     "expected": SONUC(["s", "kod"], [["a", "170101"], ["b", "170101"], ["c", "17 01 01"], ["d", "x"], ["e", "x"]],
                       [OK("17 01 01"), OK("17 01 01"), OK("17 01 01"), BAD, BAD])},
    {"id": "column-names", "case": "edge", "covers": ["column-names"], "oracle": "column-names",
     "input": E(T(["Kod", "kod", " ", "EWC_CODE", "ewc_status "], KOLON_SATIR), " "),
     "expected": SONUC(["Kod", "kod", " ", "EWC_CODE", "ewc_status "], KOLON_SATIR,
                       [OK("17 01 06*"), BAD, OK("17 01 01")])},
    # allowed_codes kuralları
    {"id": "allowed-empty", "case": "invalid", "covers": ["allowed-codes-min"], "oracle": "sozlesme",
     "input": E(GECERLI, izin=[])},
    {"id": "allowed-null", "case": "invalid", "covers": ["allowed-codes-min"], "oracle": "sozlesme",
     "input": {**E(GECERLI), "allowed_codes": None}},
    {"id": "allowed-not-array", "case": "invalid", "oracle": "sozlesme", "input": E(GECERLI, izin="17 01 01")},
    {"id": "allowed-item-dotted", "case": "invalid", "oracle": "sozlesme",
     "input": E(GECERLI, izin=["17 01 01", "17.01.01"])},
    {"id": "allowed-item-chapter-21", "case": "invalid", "covers": ["chapter-range"], "oracle": "sozlesme",
     "input": E(GECERLI, izin=["17 01 01", "21 01 01"])},
    {"id": "allowed-item-chapter-00", "case": "invalid", "covers": ["chapter-range"], "oracle": "sozlesme",
     "input": E(GECERLI, izin=["000101"])},
    {"id": "allowed-item-number", "case": "invalid", "oracle": "sozlesme", "input": E(GECERLI, izin=[170101])},
    {"id": "allowed-item-trailing-space", "case": "invalid", "covers": ["whitespace-strict"], "oracle": "sozlesme",
     "input": E(GECERLI, izin=["170101 "])},
    {"id": "allowed-item-double-star", "case": "invalid", "covers": ["star-count"], "oracle": "sozlesme",
     "input": E(GECERLI, izin=["170106**"])},
    {"id": "no-rows-allowed-empty", "case": "invalid", "covers": ["allowed-codes-min", "no-rows"],
     "oracle": "sozlesme", "input": E(T(["kod"], []), izin=[])},
    # sütun ve ad kuralları
    {"id": "code-column-missing", "case": "invalid", "covers": ["column-names"], "oracle": "sozlesme",
     "input": E(GECERLI, "KOD")},
    {"id": "code-column-empty", "case": "invalid", "oracle": "sozlesme", "input": E(GECERLI, "")},
    {"id": "fixed-name-in-table", "case": "invalid", "oracle": "sozlesme",
     "input": E(T(["kod", "ewc_status"], [["170101", "ok"]]))},
    {"id": "code-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": E(T(["ewc_code"], [["170101"]]), "ewc_code")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E(T(["kod"], []), "atik")},
    {"id": "no-rows-fixed-name", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": E(T(["kod", "ewc_hazardous"], []))},
    # ortak tablo ve şema
    {"id": "cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": E(T(["kod"], [["170101"], [170101]]))},
    {"id": "cell-null", "case": "invalid", "oracle": "sozlesme", "input": E(T(["kod"], [[None]]))},
    {"id": "other-cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": E(T(["kod", "ton"], [["170101", 12.5]]))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": E(T(["kod", "ton"], [["170101", "1"], ["170101"]]))},
    {"id": "duplicate-columns", "case": "invalid", "oracle": "sozlesme",
     "input": E(T(["kod", "kod"], [["170101", "170101"]]))},
    {"id": "missing-code-column", "case": "invalid", "oracle": "sozlesme", "input": {"table": GECERLI}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**E(GECERLI), "strict": True}},
]
