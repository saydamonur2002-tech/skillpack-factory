from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "date-to-period"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert a YYYY-MM-DD date column of the shared table to a month, quarter, year or ISO 8601 week label "
            "and append the label as one new column.")
GOVDE = (
    "Her satırda `date_column` sütunundaki `YYYY-MM-DD` tarihini `period` ile seçilen dönem etiketine çevirir ve "
    "etiketi `output_column` adıyla tablonun en sonuna ekler. Girdi sütunları, hücreleri, satır sayısı ve sırası "
    "değişmez.\n\n"
    "Girdi: `table`, `date_column`, `period` (`month`, `quarter`, `year` ya da `iso_week`; harf duyarlı, kırpma "
    "yok) ve `output_column`; dördü zorunludur, başka alan yoktur.\n\n"
    "- Tarih hücresi `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` desenine tam uyar; proleptik Gregoryen, `0001-01-01` ile "
    "`9999-12-31` arası (uçlar dahil). Ay 01–12; gün 01 ile ayın gün sayısı arası (şubat artık yılda 29). Artık "
    "yıl: 4'e bölünür ve (100'e bölünmez ya da 400'e bölünür). Boş, boşluklu, saatli ya da başka biçimli hücre "
    "geçersizdir.\n"
    "- Etiketler: `month` `YYYY-MM`; `quarter` `YYYY-Qn`, n = ⌊(m − 1) / 3⌋ + 1; `year` `YYYY`; `iso_week` "
    "`GGGG-Www`. Yıllar 4 hane, ay ve hafta 2 hane, baştaki sıfırlarla.\n"
    "- ISO haftası: haftanın günü g (pazartesi 1 … pazar 7; `0001-01-01` pazartesidir); perşembe P = tarih + "
    "(4 − g) gün; GGGG = P'nin yılı; ww = ⌊(s − 1) / 7⌋ + 1, s P'nin yıl içindeki sıra günü. ISO hafta yılı "
    "takvim yılından farklı olabilir (`2024-12-30` → `2025-W01`, `2027-01-01` → `2026-W53`).\n"
    "- Satırsız tablo: yalnız `output_column` adı eklenir; `period` ve adlar yine denetlenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; ad eşleşmesi birebir dizgi eşitliğidir; `date_column` tabloda "
    "vardır; `output_column` tabloda yoktur. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün "
    "girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "date_column", "period", "output_column"],
    "description": "Tablo, tarih sütununun adı, dönem türü ve eklenecek etiket sütununun adı.",
    "properties": {"table": TABLO, "date_column": SUTUN_ADI, "output_column": SUTUN_ADI,
                   "period": {"enum": ["month", "quarter", "year", "iso_week"]}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["iso-week", "month", "quarter", "year"]
SINIRLAR = ["date-range", "iso-week-year-edges", "leap-year", "month-days", "month-range", "no-rows",
            "quarter-edges"]
UCLAR = ["blank-name", "duplicate-dates", "exact-names", "leading-zero-labels", "proleptic-dates",
         "unchecked-columns", "week-53", "weekday-anchor"]
KAPSAM = {
    "month": "Aylık etiket `YYYY-MM`; aralık uçları `0001-01` ve `9999-12`.",
    "quarter": "Çeyrek etiketi `YYYY-Qn`, büyük `Q`; her çeyreğin sınır günleri.",
    "year": "Yıl etiketi `YYYY`; `0001` ve `9999`.",
    "iso-week": "ISO haftası `GGGG-Www`: yıl sınırında hafta yılı değişen tarihler ve 29 şubat.",
    "date-range": "`0001-01-01` ve `9999-12-31` geçerli; yıl `0000` ve 5 haneli yıl INVALID_INPUT.",
    "month-range": "Ay `01` ve `12` geçerli; `00` ve `13` INVALID_INPUT.",
    "month-days": "Her ayın son günü (31, 30, 28) geçerli; `2026-04-31`, `2026-01-32`, `2026-01-00` INVALID_INPUT.",
    "leap-year": "`2024-02-29`, `2000-02-29`, `2400-02-29` geçerli; `1900-02-29`, `2027-02-29` INVALID_INPUT.",
    "quarter-edges": "31 mart/1 nisan, 30 haziran/1 temmuz, 30 eylül/1 ekim, 31 aralık/1 ocak çeyrek değiştirir.",
    "iso-week-year-edges": "Aralık sonu/ocak başı: pazar 52. ya da 53. haftanın sonu, pazartesi yeni hafta; "
                           "`2025-12-29` → `2026-W01`, `2000-01-02` → `1999-W52`.",
    "no-rows": "Satırsız tablo: yalnız çıkış adı eklenir; geçersiz `period` ya da tabloda olmayan `date_column` "
               "satırsızken de INVALID_INPUT.",
    "week-53": "53 haftalı yıllar (2004, 2009, 2015, 2020, 2026, 2032): perşembe başlayan ya da artık yılda "
               "çarşamba başlayan yıllar.",
    "weekday-anchor": "`0001-01-01` pazartesi dayanağıyla aralık uçlarında hafta: `0001-01-07` W01, `0001-01-08` W02, "
                      "`9999-12-26` W51, `9999-12-27` W52.",
    "leading-zero-labels": "Dört haneli, baştaki sıfırlı yıl etiketleri (`0099`, `0004`); `0001-12-31` → "
                           "`0002-W01`, `0999-12-31` → `1000-W01`.",
    "proleptic-dates": "1582 ekim ve 1752 eylül geçişlerinde Jülyen takvimde olmayan günler proleptik Gregoryen'de "
                       "geçerlidir ve sıradan günler gibi hesaplanır.",
    "exact-names": "`Tarih` ile `tarih` ayrı sütunlardır; `Ay` varken `ay` çıkış adı geçerli.",
    "blank-name": "Yalnız boşluktan oluşan adlar (`\" \"`, `\"  \"`) geçerlidir ve birebir eşlenir.",
    "duplicate-dates": "Aynı tarih birden çok satırda: her satır ayrı etiketlenir, sıra korunur.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `2026-13-45` hücreleri denetlenmez, aynen taşınır.",
}
ORNEK_GECERLI = "iso-week"
ORNEK_GECERSIZ = "feb-29-non-leap"
OGRETI = ("Tarih önce desen ve takvimle doğrulanır (ayın gün sayısı, artık yıl kuralı), sonra etiket üretilir. Ay, "
          "çeyrek ve yıl tarihin kendi yılıyla yazılır; ISO haftası ise aynı haftanın perşembesinin yılıyla "
          "yazılır, bu yüzden aralık sonu ve ocak başı başka yılın haftasına düşebilir. Geçersiz tek bir tarih "
          "bütün girdiyi reddeder.")
KAYNAK = ("Gregoryen takvimin artık yıl kuralı ve ISO 8601 hafta tarihinin yaygın yayımlanmış tanımı (pazartesi "
          "başlayan hafta; 1. hafta ilk perşembeyi içerir), sözleşmede algoritma olarak yazılmış biçimiyle. Haftanın "
          "günleri `0001-01-01` pazartesi dayanağından gün sayısıyla ve bilinen günlerden (ör. `2026-01-01` "
          "perşembe) sayılarak elle bulundu; sıra günleri ay uzunlukları toplanarak hesaplandı. Yalnız aritmetik "
          "denetimi için ayrı küçük bir `datetime` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Ay, çeyrek ve yıl doğrudan tarihten okunur; çeyrek n = ⌊(m − 1) / 3⌋ + 1. ISO haftası için:
g haftanın günü (pazartesi 1 … pazar 7), P = tarih + (4 − g) gün, GGGG = P'nin yılı, s = P'nin sıra günü,
ww = ⌊(s − 1) / 7⌋ + 1. Sıra günü için kümülatif ay uzunlukları (artık olmayan yıl): oca 0, şub 31, mar 59,
nis 90, may 120, haz 151, tem 181, ağu 212, eyl 243, eki 273, kas 304, ara 334 (artık yılda mart ve sonrası +1).
Bilinen günler: `2026-01-01` perşembe; `0001-01-01` pazartesi (dayanak); g = (dayanaktan gün farkı mod 7) + 1.

Varsayımlar: sonuç `{"table": {...}}` biçimindedir; çıkış sütunu en sona eklenir. Sözleşmenin sessiz kaldığı
noktalar için vektör yazılmadı.

## iso-week
Sözleşme Örnek 1. `2026-12-31` perşembe, s 365 → 53 → 2026-W53. `2027-01-01` cuma, P 2026-12-31 → 2026-W53.
`2027-01-04` pazartesi, P 2027-01-07, s 7 → 2027-W01. `2024-12-30` pazartesi, P 2025-01-02, s 2 → 2025-W01.
`2021-01-03` pazar, P 2020-12-31, s 366 → ⌊365/7⌋ + 1 = 53 → 2020-W53. `2024-02-29` perşembe, s 60 → 9 → 2024-W09.

## quarter
Sözleşme Örnek 2: 2026-03-31 Q1, 2026-04-01 Q2, 2026-09-30 Q3, 2026-10-01 Q4, 0001-01-01 0001-Q1,
9999-12-31 9999-Q4.

## month
Örnek 2 girdisi `month` ile: 2026-03, 2026-04, 2026-09, 2026-10, 0001-01, 9999-12.

## year
Örnek 2 girdisi `year` ile: 2026, 2026, 2026, 2026, 0001, 9999.

## iso-week-quarter-dates
Örnek 2 girdisi `iso_week` ile. `2026-03-31` salı, P 2026-04-02, s 90 + 2 = 92 → ⌊91/7⌋ + 1 = 14 → 2026-W14.
`2026-04-01` çarşamba, P aynı → 2026-W14. `2026-09-30` çarşamba, P 2026-10-01, s 273 + 1 = 274 → ⌊273/7⌋ + 1 =
40 → 2026-W40. `2026-10-01` perşembe → 2026-W40. `0001-01-01` pazartesi, P 0001-01-04, s 4 → 0001-W01.
`9999-12-31` cuma, P 9999-12-30, s 364 (9999 artık değil) → ⌊363/7⌋ + 1 = 52 → 9999-W52.

## month-days
`month`: 2026-01-31, 2026-02-28, 2026-03-31, 2026-04-30, 2026-05-31, 2026-06-30, 2026-07-31, 2026-08-31,
2026-09-30, 2026-10-31, 2026-11-30, 2026-12-31 → 2026-01 … 2026-12 (ay 01 ve 12 month-range alt ve üst ucu).
Geçersiz: `2026-04-31` (30 günlük ay), `2026-01-32`, `2026-01-00`, `2026-00-10`, `2026-13-01`.

## leap-year
`iso_week`. `2024-02-29` perşembe → s 60 → 2024-W09. `2000-02-29` salı (2000 artık, 400'e bölünür), P 2000-03-02,
s 31 + 29 + 2 = 62 → ⌊61/7⌋ + 1 = 9 → 2000-W09. `2400-02-29` salı (400'e bölünür; 400 yıllık döngüde 2000 ile
aynı gün), P 2400-03-02, s 62 → 2400-W09. `2020-12-31` perşembe, 2020 artık, s 366 → 2020-W53.
Geçersiz: `1900-02-29` (100'e bölünür, 400'e bölünmez), `2027-02-29`.

## date-range
`iso_week`, uçlar: `0001-01-07` pazar (dayanaktan 6 gün), P 0001-01-04 → 0001-W01; `0001-01-08` pazartesi
(7 gün, mod 7 = 0 → g 1), P 0001-01-11, s 11 → 0001-W02. `9999-12-26` pazar, P 9999-12-23, s 334 + 23 = 357 →
⌊356/7⌋ + 1 = 51 → 9999-W51. `9999-12-27` pazartesi, P 9999-12-30, s 364 → 9999-W52. `9999-12-31` cuma → 9999-W52.
Geçersiz: `0000-12-31` (yıl 0000), `10000-01-01` (5 haneli yıl, desen dışı).

## iso-week-year-edges
`2025-12-28` pazar, P 2025-12-25, s 334 + 25 = 359 → ⌊358/7⌋ + 1 = 52 → 2025-W52.
`2025-12-29` pazartesi, P 2026-01-01, s 1 → 2026-W01. `2026-01-01` perşembe → 2026-W01.
`2026-12-28` pazartesi, P 2026-12-31, s 365 → 2026-W53. `2027-01-03` pazar, P 2026-12-31 → 2026-W53.
`2027-01-04` pazartesi → 2027-W01. `2008-12-29` pazartesi, P 2009-01-01 → 2009-W01.
`2010-01-03` pazar, P 2009-12-31, s 365 → 2009-W53. `1999-12-31` cuma, P 1999-12-30, s 364 → 1999-W52.
`2000-01-02` pazar, P 1999-12-30 → 1999-W52. `2000-01-03` pazartesi, P 2000-01-06, s 6 → 2000-W01.

## quarter-edges
`quarter`: 2026-01-01 Q1, 2026-03-31 Q1, 2026-04-01 Q2, 2026-06-30 Q2, 2026-07-01 Q3, 2026-09-30 Q3,
2026-10-01 Q4, 2026-12-31 Q4, 2027-01-01 2027-Q1.

## week-53
`iso_week`. `2015-12-31` perşembe, s 365 → 2015-W53; `2016-01-03` pazar, P 2015-12-31 → 2015-W53.
`2004-12-31` cuma, P 2004-12-30, 2004 artık, s 335 + 30 = 365 → 53 → 2004-W53; `2005-01-02` pazar, P 2004-12-30 →
2004-W53. `2032-12-31` cuma, P 2032-12-30, 2032 artık, s 365 → 2032-W53. `2037-01-01` perşembe, s 1 → 2037-W01.

## leading-zero-labels
`year`: `0099-07-15` → 0099; `0004-02-29` (4'e bölünür, artık) → 0004; `0999-12-31` → 0999.
`iso_week`: `0001-12-31` pazartesi (dayanaktan 364 gün, mod 7 = 0), P 0002-01-03, s 3 → 0002-W01.
`0999-12-31` salı, P 1000-01-02, s 2 → 1000-W01. `0099-07-15` çarşamba, P 0099-07-16, s 181 + 16 = 197 →
⌊196/7⌋ + 1 = 29 → 0099-W29. `0004-02-29` pazar, P 0004-02-26, s 31 + 26 = 57 → ⌊56/7⌋ + 1 = 9 → 0004-W09.

## proleptic-dates
`iso_week`. `1582-10-05` (dayanaktan 577725 gün, mod 7 = 1 → salı), P 1582-10-07, 1582 artık değil, s 273 + 7 = 280 →
⌊279/7⌋ + 1 = 40 → 1582-W40. `1582-10-14` perşembe, s 287 → ⌊286/7⌋ + 1 = 41 → 1582-W41. `1752-09-05` salı
(639787 gün, mod 7 = 1), P 1752-09-07, 1752 artık, s 244 + 7 = 251 → ⌊250/7⌋ + 1 = 36 → 1752-W36.

## exact-names
Sütunlar [Tarih, tarih, Ay]; `date_column` tarih, `output_column` ay, `month`. `Tarih` hücreleri (`x`, boş)
denetlenmez. 2026-05-05 → 2026-05; 2026-08-31 → 2026-08.

## blank-name
Sütun `" "` tarih, çıkış `"  "` (iki boşluk), `quarter`: 2026-02-14 → 2026-Q1; 2026-11-02 → 2026-Q4.

## duplicate-dates
`month`: 2026-06-01, 2026-06-01, 2026-01-15, 2026-06-01 → 2026-06, 2026-06, 2026-01, 2026-06. `kod` sütunu
(`A`, `A`, boş, `abc`) ve `ek` sütunu (`2026-13-45`, boş, `x`, `2026-02-30`) denetlenmez, aynen taşınır.

## no-rows
Sözleşme Örnek 3: columns [tarih] → [tarih, ay], rows []. Satırsızken `period` `"Month"` ya da tabloda olmayan
`date_column` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, etiketler: [s + [e] for s, e in zip(satirlar, etiketler)]  # noqa: E731
NT = ["no", "t"]


def DTP(satirlar, period, sutunlar=NT, tarih="t", cikti="p"):
    return {"table": T(sutunlar, satirlar), "date_column": tarih, "period": period, "output_column": cikti}


def TARIHLER(tarihler):
    return [[str(i + 1), t] for i, t in enumerate(tarihler)]


def GEC(vid, case, covers, oracle, period, tarihler, etiketler):
    satirlar = TARIHLER(tarihler)
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle, "input": DTP(satirlar, period),
            "expected": SONUC(NT + ["p"], EK(satirlar, etiketler))}


def RED(vid, tarih, covers=(), period="month"):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": DTP(TARIHLER(["2026-03-01", tarih]), period)}


ORNEK1 = [["S1", "2026-12-31", ""], ["S2", "2027-01-01", "x"], ["S3", "2027-01-04", ""], ["S4", "2024-12-30", ""],
          ["S5", "2021-01-03", ""], ["S6", "2024-02-29", ""]]
ORNEK2 = [["1", "2026-03-31"], ["2", "2026-04-01"], ["3", "2026-09-30"], ["4", "2026-10-01"], ["5", "0001-01-01"],
          ["6", "9999-12-31"]]
AYSONU = ["2026-01-31", "2026-02-28", "2026-03-31", "2026-04-30", "2026-05-31", "2026-06-30", "2026-07-31",
          "2026-08-31", "2026-09-30", "2026-10-31", "2026-11-30", "2026-12-31"]
TEKRAR = [["A", "2026-06-01", "2026-13-45"], ["A", "2026-06-01", ""], ["", "2026-01-15", "x"],
          ["abc", "2026-06-01", "2026-02-30"]]


def ORNEK2_ILE(vid, period, covers, etiketler):
    return {"id": vid, "case": "typical", "covers": covers, "oracle": vid,
            "input": DTP(ORNEK2, period, cikti="ceyrek"), "expected": SONUC(NT + ["ceyrek"], EK(ORNEK2, etiketler))}


VEKTORLER = [
    {"id": "iso-week", "case": "typical", "covers": ["iso-week", "leap-year", "week-53"], "oracle": "iso-week",
     "input": DTP(ORNEK1, "iso_week", ["sikayet", "tarih", "not"], "tarih", "hafta"),
     "expected": SONUC(["sikayet", "tarih", "not", "hafta"],
                       EK(ORNEK1, ["2026-W53", "2026-W53", "2027-W01", "2025-W01", "2020-W53", "2024-W09"]))},
    ORNEK2_ILE("quarter", "quarter", ["date-range", "quarter", "quarter-edges"],
               ["2026-Q1", "2026-Q2", "2026-Q3", "2026-Q4", "0001-Q1", "9999-Q4"]),
    ORNEK2_ILE("month", "month", ["date-range", "month"],
               ["2026-03", "2026-04", "2026-09", "2026-10", "0001-01", "9999-12"]),
    ORNEK2_ILE("year", "year", ["date-range", "year"], ["2026", "2026", "2026", "2026", "0001", "9999"]),
    ORNEK2_ILE("iso-week-quarter-dates", "iso_week", ["date-range", "iso-week"],
               ["2026-W14", "2026-W14", "2026-W40", "2026-W40", "0001-W01", "9999-W52"]),
    # sınırlar
    GEC("month-days", "boundary", ["month-days", "month-range"], "month-days", "month", AYSONU,
        ["2026-%02d" % i for i in range(1, 13)]),
    RED("day-31-in-april", "2026-04-31", ["month-days"]),
    RED("day-32", "2026-01-32", ["month-days"]),
    RED("day-00", "2026-01-00", ["month-days"]),
    RED("month-00", "2026-00-10", ["month-range"]),
    RED("month-13", "2026-13-01", ["month-range"]),
    GEC("leap-year", "boundary", ["leap-year"], "leap-year", "iso_week",
        ["2024-02-29", "2000-02-29", "2400-02-29", "2020-12-31"], ["2024-W09", "2000-W09", "2400-W09", "2020-W53"]),
    RED("feb-29-century", "1900-02-29", ["leap-year"]),
    RED("feb-29-non-leap", "2027-02-29", ["leap-year"]),
    GEC("date-range", "boundary", ["date-range", "weekday-anchor"], "date-range", "iso_week",
        ["0001-01-07", "0001-01-08", "9999-12-26", "9999-12-27", "9999-12-31"],
        ["0001-W01", "0001-W02", "9999-W51", "9999-W52", "9999-W52"]),
    RED("year-0000", "0000-12-31", ["date-range"]),
    RED("year-five-digits", "10000-01-01", ["date-range"]),
    GEC("iso-week-year-edges", "boundary", ["iso-week-year-edges"], "iso-week-year-edges", "iso_week",
        ["2025-12-28", "2025-12-29", "2026-01-01", "2026-12-28", "2027-01-03", "2027-01-04", "2008-12-29",
         "2010-01-03", "1999-12-31", "2000-01-02", "2000-01-03"],
        ["2025-W52", "2026-W01", "2026-W01", "2026-W53", "2026-W53", "2027-W01", "2009-W01", "2009-W53", "1999-W52",
         "1999-W52", "2000-W01"]),
    GEC("quarter-edges", "boundary", ["quarter-edges"], "quarter-edges", "quarter",
        ["2026-01-01", "2026-03-31", "2026-04-01", "2026-06-30", "2026-07-01", "2026-09-30", "2026-10-01",
         "2026-12-31", "2027-01-01"],
        ["2026-Q1", "2026-Q1", "2026-Q2", "2026-Q2", "2026-Q3", "2026-Q3", "2026-Q4", "2026-Q4", "2027-Q1"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": DTP([], "month", ["tarih"], "tarih", "ay"), "expected": SONUC(["tarih", "ay"], [])},
    {"id": "no-rows-bad-period", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DTP([], "Month", ["tarih"], "tarih", "ay")},
    {"id": "no-rows-missing-date-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": DTP([], "month", ["tarih"], "t", "ay")},
    # uçlar
    GEC("week-53", "edge", ["week-53"], "week-53", "iso_week",
        ["2015-12-31", "2016-01-03", "2004-12-31", "2005-01-02", "2032-12-31", "2037-01-01"],
        ["2015-W53", "2015-W53", "2004-W53", "2004-W53", "2032-W53", "2037-W01"]),
    GEC("leading-zero-year", "edge", ["leading-zero-labels"], "leading-zero-labels", "year",
        ["0099-07-15", "0004-02-29", "0999-12-31"], ["0099", "0004", "0999"]),
    GEC("leading-zero-iso-week", "edge", ["leading-zero-labels", "weekday-anchor"], "leading-zero-labels",
        "iso_week", ["0001-12-31", "0999-12-31", "0099-07-15", "0004-02-29"],
        ["0002-W01", "1000-W01", "0099-W29", "0004-W09"]),
    GEC("proleptic-dates", "edge", ["proleptic-dates", "weekday-anchor"], "proleptic-dates", "iso_week",
        ["1582-10-05", "1582-10-14", "1752-09-05"], ["1582-W40", "1582-W41", "1752-W36"]),
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": DTP([["x", "2026-05-05", "m"], ["", "2026-08-31", "n"]], "month", ["Tarih", "tarih", "Ay"], "tarih",
                  "ay"),
     "expected": SONUC(["Tarih", "tarih", "Ay", "ay"], [["x", "2026-05-05", "m", "2026-05"],
                                                       ["", "2026-08-31", "n", "2026-08"]])},
    {"id": "blank-name", "case": "edge", "covers": ["blank-name"], "oracle": "blank-name",
     "input": DTP([["2026-02-14", "a"], ["2026-11-02", "b"]], "quarter", [" ", "x"], " ", "  "),
     "expected": SONUC([" ", "x", "  "], [["2026-02-14", "a", "2026-Q1"], ["2026-11-02", "b", "2026-Q4"]])},
    {"id": "duplicate-dates", "case": "edge", "covers": ["duplicate-dates", "unchecked-columns"],
     "oracle": "duplicate-dates", "input": DTP(TEKRAR, "month", ["kod", "t", "ek"]),
     "expected": SONUC(["kod", "t", "ek", "p"], EK(TEKRAR, ["2026-06", "2026-06", "2026-01", "2026-06"]))},
    # tarih biçimi
    RED("date-no-leading-zeros", "2026-3-1"),
    RED("date-slashes", "2026/03/01"),
    RED("date-with-time", "2026-03-01 08:00", period="iso_week"),
    RED("date-empty", "", period="year"),
    RED("date-trailing-space", "2026-03-01 ", period="quarter"),
    RED("date-arabic-indic-digits", "٢٠٢٦-٠٣-٠١"),
    # parametreler ve adlar
    {"id": "period-week", "case": "invalid", "oracle": "sozlesme", "input": DTP(TARIHLER(["2026-03-01"]), "week")},
    {"id": "period-missing", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(NT, TARIHLER(["2026-03-01"])), "date_column": "t", "output_column": "p"}},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": DTP(TARIHLER(["2026-03-01"]), "month", cikti="no")},
    {"id": "output-equals-date", "case": "invalid", "oracle": "sozlesme",
     "input": DTP(TARIHLER(["2026-03-01"]), "month", cikti="t")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**DTP(TARIHLER(["2026-03-01"]), "iso_week"), "week_start": "monday"}},
]
