AD = "date-validate"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check whether a date written in one of four fixed formats is a valid proleptic Gregorian date and, if so, "
            "return its ISO 8601 form, ISO weekday and day of the year.")
GOVDE = (
    "Verilen biçimdeki bir tarihin Gregoryen takvimde geçerli olup olmadığını denetler; geçerliyse ISO tarihini, "
    "haftanın gününü ve yılın gününü verir. Kaynak: ISO 8601 (takvim tarihi, ISO hafta günü 1 = pazartesi), "
    "proleptik Gregoryen takvim; özgün uygulama.\n\n"
    "Girdi: `date` (metin, en çok 100 karakter) ve `format` (`YYYY-MM-DD`, `DD.MM.YYYY`, `DD/MM/YYYY`, "
    "`MM/DD/YYYY`); ikisi zorunlu, başka alan yok.\n\n"
    "Denetim sırası (ilk tutmayan kural `reason`):\n"
    "1. `format`: metin, biçimin tam deseni olmalı (YYYY 4, MM ve DD 2 ASCII rakam, ayraçlar birebir, başka karakter "
    "yok); değilse `format`.\n"
    "2. Yıl 0001–9999 değilse `year`.\n"
    "3. Ay 01–12 değilse `month`.\n"
    "4. Gün 01'den o ayın gün sayısına kadar değilse `day` (şubat artık yılda 29: 4'e bölünen, 100'e bölünüyorsa "
    "400'e de bölünen yıl).\n"
    "5. Hepsi tutuyorsa `ok`.\n\n"
    "Çıktı: `valid`, `reason`, `iso` (`YYYY-MM-DD`), `weekday` (1–7, 1 = pazartesi), `day_of_year` (1–366); geçersiz "
    "tarihte son üç alan null. Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. "
    "Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
BICIMLER = ["DD.MM.YYYY", "DD/MM/YYYY", "MM/DD/YYYY", "YYYY-MM-DD"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["date", "format"],
    "description": "Tarih metni (en çok 100 karakter) ve dört biçimden biri.",
    "properties": {"date": {"type": "string", "maxLength": 100}, "format": {"enum": BICIMLER}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["valid", "reason", "iso", "weekday", "day_of_year"],
    "description": "Geçerlilik, ilk tutmayan kural; geçerli tarihte ISO tarihi, ISO hafta günü ve yılın günü, "
                   "geçersizde üçü null.",
    "properties": {
        "valid": {"type": "boolean"},
        "reason": {"enum": ["day", "format", "month", "ok", "year"]},
        "iso": {"type": ["string", "null"], "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
        "weekday": {"type": ["integer", "null"], "minimum": 1, "maximum": 7},
        "day_of_year": {"type": ["integer", "null"], "minimum": 1, "maximum": 366},
    },
}
BOLUMLER = ["dotted-format", "iso-format", "invalid-day", "slash-dmy-format", "slash-mdy-format"]
SINIRLAR = ["date-length-100", "day-of-year-range", "day-range", "leap-year", "month-last-day", "month-range",
            "year-range"]
UCLAR = ["check-order", "dmy-mdy-order", "format-strict", "non-ascii-digits", "proleptic-gregorian",
         "weekday-all-days"]
KAPSAM = {
    "dotted-format": "`DD.MM.YYYY` (sözleşme örneği 29.02.2024).",
    "iso-format": "`YYYY-MM-DD`.",
    "slash-dmy-format": "`DD/MM/YYYY`: gün önce.",
    "slash-mdy-format": "`MM/DD/YYYY`: ay önce.",
    "invalid-day": "Desen doğru, gün ayda yok: `day`, üç alan null (sözleşme örneği 02/30/2026).",
    "year-range": "0000 `year`; 0001-01-01 ve 9999-12-31 geçerli.",
    "month-range": "00 ve 13 `month`; 01 ve 12 geçerli.",
    "day-range": "Gün 00 ve 32 `day`; 01 ve 31 geçerli.",
    "month-last-day": "30 günlük aylarda 31 `day` (nisan, haziran, eylül, kasım); 30 geçerli.",
    "leap-year": "Artık yıl: 2024 ve 2000 (400'e bölünür) 29 şubat geçerli; 1900 ve 2100 (100'e bölünür), 2023 "
                 "geçersiz; 29.02.2024'te 30 `day`; 1900-02-28 geçerli.",
    "day-of-year-range": "1 ve 366 (artık yıl 31 aralık), 365 (normal yıl 31 aralık); 1 mart 60 ya da 61.",
    "date-length-100": "100 karakterlik `date` kabul edilir (`format`); 101 INVALID_INPUT.",
    "format-strict": "Tek rakamlı ay ya da gün, eksik ya da fazla yıl rakamı, işaret, boşluk, sondaki LF, yanlış "
                     "ayraç, saat eki, boş metin: `format`.",
    "non-ascii-digits": "Arapça-Hint ve tam genişlikli rakamlar ASCII değil: `format`.",
    "check-order": "Önce yıl, sonra ay, sonra gün: `0000-13-32` `year`, `2024-13-32` `month`.",
    "dmy-mdy-order": "Aynı metin `DD/MM/YYYY` ve `MM/DD/YYYY` ile farklı tarih; 13 ay yerinde `month`.",
    "weekday-all-days": "Haftanın yedi günü 1–7 (pazartesi 1, pazar 7).",
    "proleptic-gregorian": "1582 geçişinden önceki günler de Gregoryen: 10.10.1582, 0004-02-29 ve 0400-02-29 "
                           "geçerli, 0100-02-29 ve 0001-02-29 `day`.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "format-unknown"
OGRETI = ("Önce metin seçilen biçimin desenine birebir uymalıdır (ASCII rakam, sabit genişlik, sabit ayraç). Sonra "
          "yıl 0001–9999, ay 01–12 ve gün o ayın gün sayısı içinde denetlenir; ilk tutmayan kural `reason` olur. "
          "Şubat, 4'e bölünen ama 100'e bölünüp 400'e bölünmeyen yıl dışında artık yılda 29 gündür. Geçerli tarihte "
          "yılın günü ay uzunluklarının toplamıyla, ISO hafta günü 0001-01-01 pazartesiden sayılan günle bulunur.")
KAYNAK = ("ISO 8601 takvim tarihi ve ISO hafta günü (1 = pazartesi), proleptik Gregoryen takvim (0001-01-01 "
          "pazartesi). Beklenen değerler beceri koşusundan önce elle yazıldı: yılın günü ay uzunluklarının toplamı; "
          "hafta günü N = 365(y−1) + ⌊(y−1)/4⌋ − ⌊(y−1)/100⌋ + ⌊(y−1)/400⌋ + gün − 1, weekday = (N mod 7) + 1. "
          "Bilinen tarihlerle karşılaştırıldı (1 ocak 2024 pazartesi, 15 ekim 1582 cuma). Aritmetik denetim için "
          "sözleşme metninden ayrı, Zeller uyum formülüyle yazılmış küçük bir karşı betikle karşılaştırıldı (beceri "
          "kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Gösterim: (date, format) → (reason, iso, weekday, day_of_year); geçersizde son üçü null.
Ay uzunlukları 31, 28/29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31; birikimli (normal yıl) ay başı öncesi:
0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334 (artık yılda mart ve sonrası +1).
Hafta günü: B(y) = 365(y−1) + ⌊(y−1)/4⌋ − ⌊(y−1)/100⌋ + ⌊(y−1)/400⌋ (y yılından önceki gün sayısı), N = B(y) + doy − 1,
weekday = (N mod 7) + 1 (0001-01-01 pazartesi, N = 0). 1 ocak 2024 pazartesi, 1 ocak 2023 pazar, 1 ocak 2026 perşembe.

Varsayımlar ve notlar: yok.

## dotted-format
Sözleşme örneği `29.02.2024` → 2024 artık; doy 31+29 = 60; 1 ocak 2024 pazartesi, (60−1) mod 7 = 3 → perşembe →
(ok, 2024-02-29, 4, 60).

## iso-format
`2026-12-19` → doy 334+19 = 353; 1 ocak 2026 perşembe, 352 mod 7 = 2 → cumartesi → (ok, 2026-12-19, 6, 353).
`2024-01-05` → doy 5; 4 mod 7 = 4 → cuma → (ok, 2024-01-05, 5, 5).

## slash-dmy-format
`13/01/2024` (DD/MM/YYYY) → 13 ocak 2024, doy 13; 12 mod 7 = 5 → cumartesi → (ok, 2024-01-13, 6, 13).

## slash-mdy-format
`01/13/2024` (MM/DD/YYYY) → aynı tarih → (ok, 2024-01-13, 6, 13).

## invalid-day
Sözleşme örneği `02/30/2026` (MM/DD/YYYY) → şubat 2026 28 gün → (day, null, null, null).

## year-range
`0000-01-01` → (year). `0001-01-01` → N = 0 → (ok, 0001-01-01, 1, 1).
`9999-12-31` → B = 365·9998 + 2499 − 99 + 24 = 3 651 694; 9999 artık değil, doy 365; N = 3 652 058;
3 652 058 − 7·521 722 = 4 → cuma → (ok, 9999-12-31, 5, 365). `00.06.0000` (DD.MM.YYYY) → (year).

## month-range
`2024-00-10` → (month). `2024-13-01` → (month). `2024-12-01` → doy 335+1 = 336; 335 mod 7 = 6 → pazar →
(ok, 2024-12-01, 7, 336). `2024-01-01` → (ok, 2024-01-01, 1, 1).

## day-range
`2024-01-00` → (day). `2024-01-32` → (day). `2024-01-31` → doy 31; 30 mod 7 = 2 → çarşamba → (ok, 2024-01-31, 3, 31).

## month-last-day
`30.04.2024` → doy 91+30 = 121; 120 mod 7 = 1 → salı → (ok, 2024-04-30, 2, 121). `31/04/2024` (DD/MM) → (day).
`06/31/2024` (MM/DD) → (day). `2024-09-31` → (day). `2024-11-31` → (day).

## leap-year
`29.02.1900` → 1900 100'e bölünür, 400'e bölünmez → (day). `2000-02-29` → B(2000) = 729 635 + 499 − 19 + 4 =
730 119; N = 730 178; 730 178 − 7·104 311 = 1 → salı → (ok, 2000-02-29, 2, 60). `2023-02-29` → (day).
`2100-02-29` → (day). `30.02.2024` → (day). `1900-02-28` → B(1900) = 693 135 + 474 − 18 + 4 = 693 595;
N = 693 653; 693 653 − 7·99 093 = 2 → çarşamba → (ok, 1900-02-28, 3, 59).
`1900-03-01` → doy 60, N = 693 654 → perşembe → (ok, 1900-03-01, 4, 60).

## day-of-year-range
`2024-12-31` → doy 335+31 = 366; 365 mod 7 = 1 → salı → (ok, 2024-12-31, 2, 366).
`2023-12-31` → doy 365; 1 ocak 2023 pazar, 364 mod 7 = 0 → pazar → (ok, 2023-12-31, 7, 365).
`2024-03-01` → doy 61; 60 mod 7 = 4 → cuma → (ok, 2024-03-01, 5, 61).
`2023-03-01` → doy 60; pazar + 59 mod 7 = 3 → çarşamba → (ok, 2023-03-01, 3, 60).

## date-length-100
`date` = `1`×100 → desene uymaz → (format). `1`×101 → INVALID_INPUT.

## format-strict
YYYY-MM-DD ile: `2026-1-05` (sözleşme), `2024-01-5`, `24-01-05`, `12024-01-05`, `+2024-01-05`, `␠2024-01-05`,
`2024-01-05\n`, `2024/01/05`, `2024-01-05T00:00`, `` → (format). DD/MM/YYYY ile `05.01.2024` → (format).
DD.MM.YYYY ile `5.1.2024` → (format). MM/DD/YYYY ile `2024-02-29` → (format).

## non-ascii-digits
`٢٠٢٤-٠١-٠٥` (U+0660 dizisi) ve `２０２４-01-05` (U+FF10 dizisi) YYYY-MM-DD ile → (format).

## check-order
`0000-13-32` → yıl önce → (year). `2024-13-32` → (month). `00/00/2024` (DD/MM) → ay 00 → (month).
`00.00.0000` → (year).

## dmy-mdy-order
`05/06/2024`: DD/MM → 5 haziran, doy 152+5 = 157; 156 mod 7 = 2 → çarşamba → (ok, 2024-06-05, 3, 157).
MM/DD → 6 mayıs, doy 121+6 = 127; 126 mod 7 = 0 → pazartesi → (ok, 2024-05-06, 1, 127).
`13/01/2024` MM/DD → ay 13 → (month).

## weekday-all-days
Pazartesi 0001-01-01 (1), salı 2000-02-29 (2), çarşamba `03/01/2024` DD/MM (3 ocak 2024, doy 3, 2 mod 7 = 2 → 3),
perşembe 29.02.2024 (4), cuma 9999-12-31 (5), cumartesi 2026-12-19 (6), pazar `07.01.2024` (doy 7, 6 mod 7 = 6 → 7).

## proleptic-gregorian
`10.10.1582` → B(1582) = 577 065 + 395 − 15 + 3 = 577 448; doy 273+10 = 283; N = 577 730; 577 730 − 7·82 532 = 6 →
pazar → (ok, 1582-10-10, 7, 283) (15 ekim 1582 cuma'dan 5 gün önce).
`0004-02-29` → B(4) = 1095; N = 1095 + 59 = 1154; 1154 − 7·164 = 6 → pazar → (ok, 0004-02-29, 7, 60).
`0400-02-29` → B(400) = 145 635 + 99 − 3 + 0 = 145 731; N = 145 790; 145 790 − 7·20 827 = 1 → salı →
(ok, 0400-02-29, 2, 60). `0100-02-29` → (day). `0001-02-29` → (day).
'''


def OK(iso, weekday, day_of_year):
    return {"valid": True, "reason": "ok", "iso": iso, "weekday": weekday, "day_of_year": day_of_year}


def NO(reason):
    return {"valid": False, "reason": reason, "iso": None, "weekday": None, "day_of_year": None}


def basari(kimlik, case, covers, oracle, date, fmt, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"date": date, "format": fmt},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ISO, DOT, DMY, MDY = "YYYY-MM-DD", "DD.MM.YYYY", "DD/MM/YYYY", "MM/DD/YYYY"

VEKTORLER = [
    basari("ornek", "typical", ["dotted-format", "leap-year", "weekday-all-days"], "dotted-format", "29.02.2024", DOT,
           OK("2024-02-29", 4, 60)),
    basari("iso-typical", "typical", ["iso-format", "weekday-all-days"], "iso-format", "2026-12-19", ISO,
           OK("2026-12-19", 6, 353)),
    basari("iso-january", "typical", ["iso-format"], "iso-format", "2024-01-05", ISO, OK("2024-01-05", 5, 5)),
    basari("dmy-typical", "typical", ["slash-dmy-format"], "slash-dmy-format", "13/01/2024", DMY,
           OK("2024-01-13", 6, 13)),
    basari("mdy-typical", "typical", ["slash-mdy-format"], "slash-mdy-format", "01/13/2024", MDY,
           OK("2024-01-13", 6, 13)),
    basari("ornek-invalid-day", "typical", ["invalid-day", "slash-mdy-format"], "invalid-day", "02/30/2026", MDY,
           NO("day")),
    # sınırlar
    basari("year-0000", "boundary", ["year-range"], "year-range", "0000-01-01", ISO, NO("year")),
    basari("year-0000-dotted", "boundary", ["year-range"], "year-range", "00.06.0000", DOT, NO("year")),
    basari("year-0001", "boundary", ["day-of-year-range", "weekday-all-days", "year-range"], "year-range",
           "0001-01-01", ISO, OK("0001-01-01", 1, 1)),
    basari("year-9999", "boundary", ["weekday-all-days", "year-range"], "year-range", "9999-12-31", ISO,
           OK("9999-12-31", 5, 365)),
    basari("month-00", "boundary", ["month-range"], "month-range", "2024-00-10", ISO, NO("month")),
    basari("month-13", "boundary", ["month-range"], "month-range", "2024-13-01", ISO, NO("month")),
    basari("month-12", "boundary", ["month-range"], "month-range", "2024-12-01", ISO, OK("2024-12-01", 7, 336)),
    basari("month-01", "boundary", ["day-of-year-range", "month-range"], "month-range", "2024-01-01", ISO,
           OK("2024-01-01", 1, 1)),
    basari("day-00", "boundary", ["day-range"], "day-range", "2024-01-00", ISO, NO("day")),
    basari("day-32", "boundary", ["day-range"], "day-range", "2024-01-32", ISO, NO("day")),
    basari("day-31", "boundary", ["day-range"], "day-range", "2024-01-31", ISO, OK("2024-01-31", 3, 31)),
    basari("april-30", "boundary", ["month-last-day"], "month-last-day", "30.04.2024", DOT, OK("2024-04-30", 2, 121)),
    basari("april-31", "boundary", ["month-last-day", "slash-dmy-format"], "month-last-day", "31/04/2024", DMY,
           NO("day")),
    basari("june-31", "boundary", ["month-last-day", "slash-mdy-format"], "month-last-day", "06/31/2024", MDY,
           NO("day")),
    basari("september-31", "boundary", ["month-last-day"], "month-last-day", "2024-09-31", ISO, NO("day")),
    basari("november-31", "boundary", ["month-last-day"], "month-last-day", "2024-11-31", ISO, NO("day")),
    basari("leap-1900", "boundary", ["leap-year"], "leap-year", "29.02.1900", DOT, NO("day")),
    basari("leap-2000", "boundary", ["leap-year", "weekday-all-days"], "leap-year", "2000-02-29", ISO,
           OK("2000-02-29", 2, 60)),
    basari("leap-2023", "boundary", ["leap-year"], "leap-year", "2023-02-29", ISO, NO("day")),
    basari("leap-2100", "boundary", ["leap-year"], "leap-year", "2100-02-29", ISO, NO("day")),
    basari("leap-2024-day-30", "boundary", ["leap-year"], "leap-year", "30.02.2024", DOT, NO("day")),
    basari("feb-28-1900", "boundary", ["leap-year"], "leap-year", "1900-02-28", ISO, OK("1900-02-28", 3, 59)),
    basari("march-1-1900", "boundary", ["day-of-year-range", "leap-year"], "leap-year", "1900-03-01", ISO,
           OK("1900-03-01", 4, 60)),
    basari("doy-366", "boundary", ["day-of-year-range"], "day-of-year-range", "2024-12-31", ISO,
           OK("2024-12-31", 2, 366)),
    basari("doy-365", "boundary", ["day-of-year-range", "weekday-all-days"], "day-of-year-range", "2023-12-31", ISO,
           OK("2023-12-31", 7, 365)),
    basari("march-1-leap", "boundary", ["day-of-year-range"], "day-of-year-range", "2024-03-01", ISO,
           OK("2024-03-01", 5, 61)),
    basari("march-1-common", "boundary", ["day-of-year-range"], "day-of-year-range", "2023-03-01", ISO,
           OK("2023-03-01", 3, 60)),
    basari("date-100", "boundary", ["date-length-100", "format-strict"], "date-length-100", "1" * 100, ISO,
           NO("format")),
    # uçlar
    basari("ornek-format", "edge", ["format-strict"], "format-strict", "2026-1-05", ISO, NO("format")),
    basari("single-digit-day", "edge", ["format-strict"], "format-strict", "2024-01-5", ISO, NO("format")),
    basari("two-digit-year", "edge", ["format-strict"], "format-strict", "24-01-05", ISO, NO("format")),
    basari("five-digit-year", "edge", ["format-strict"], "format-strict", "12024-01-05", ISO, NO("format")),
    basari("signed-year", "edge", ["format-strict"], "format-strict", "+2024-01-05", ISO, NO("format")),
    basari("leading-space", "edge", ["format-strict"], "format-strict", " 2024-01-05", ISO, NO("format")),
    basari("trailing-newline", "edge", ["format-strict"], "format-strict", "2024-01-05\n", ISO, NO("format")),
    basari("wrong-separator", "edge", ["format-strict"], "format-strict", "2024/01/05", ISO, NO("format")),
    basari("time-suffix", "edge", ["format-strict"], "format-strict", "2024-01-05T00:00", ISO, NO("format")),
    basari("empty-date", "edge", ["format-strict"], "format-strict", "", ISO, NO("format")),
    basari("dotted-for-slash", "edge", ["format-strict"], "format-strict", "05.01.2024", DMY, NO("format")),
    basari("dotted-single-digits", "edge", ["format-strict"], "format-strict", "5.1.2024", DOT, NO("format")),
    basari("iso-for-mdy", "edge", ["format-strict"], "format-strict", "2024-02-29", MDY, NO("format")),
    basari("arabic-indic-digits", "edge", ["non-ascii-digits"], "non-ascii-digits",
           "\u0662\u0660\u0662\u0664-\u0660\u0661-\u0660\u0665", ISO, NO("format")),
    basari("fullwidth-digits", "edge", ["non-ascii-digits"], "non-ascii-digits", "\uff12\uff10\uff12\uff14-01-05", ISO,
           NO("format")),
    basari("order-year-first", "edge", ["check-order"], "check-order", "0000-13-32", ISO, NO("year")),
    basari("order-month-before-day", "edge", ["check-order"], "check-order", "2024-13-32", ISO, NO("month")),
    basari("order-dmy-zeros", "edge", ["check-order"], "check-order", "00/00/2024", DMY, NO("month")),
    basari("order-dotted-zeros", "edge", ["check-order"], "check-order", "00.00.0000", DOT, NO("year")),
    basari("dmy-reading", "edge", ["dmy-mdy-order", "slash-dmy-format"], "dmy-mdy-order", "05/06/2024", DMY,
           OK("2024-06-05", 3, 157)),
    basari("mdy-reading", "edge", ["dmy-mdy-order", "slash-mdy-format"], "dmy-mdy-order", "05/06/2024", MDY,
           OK("2024-05-06", 1, 127)),
    basari("mdy-month-13", "edge", ["dmy-mdy-order", "month-range"], "dmy-mdy-order", "13/01/2024", MDY,
           NO("month")),
    basari("wednesday", "edge", ["weekday-all-days"], "weekday-all-days", "03/01/2024", DMY, OK("2024-01-03", 3, 3)),
    basari("sunday", "edge", ["weekday-all-days"], "weekday-all-days", "07.01.2024", DOT, OK("2024-01-07", 7, 7)),
    basari("gregorian-gap-day", "edge", ["proleptic-gregorian"], "proleptic-gregorian", "10.10.1582", DOT,
           OK("1582-10-10", 7, 283)),
    basari("leap-year-4", "edge", ["leap-year", "proleptic-gregorian"], "proleptic-gregorian", "0004-02-29", ISO,
           OK("0004-02-29", 7, 60)),
    basari("leap-year-400", "edge", ["leap-year", "proleptic-gregorian"], "proleptic-gregorian", "0400-02-29", ISO,
           OK("0400-02-29", 2, 60)),
    basari("leap-year-100", "edge", ["leap-year", "proleptic-gregorian"], "proleptic-gregorian", "0100-02-29", ISO,
           NO("day")),
    basari("leap-year-1", "edge", ["proleptic-gregorian"], "proleptic-gregorian", "0001-02-29", ISO, NO("day")),
    # sözleşmedeki geçersizler ve şema
    gecersiz("format-unknown", {"date": "2024/02/29", "format": "YYYY/MM/DD"}),
    gecersiz("date-number", {"date": 20240229, "format": ISO}),
    gecersiz("date-101", {"date": "1" * 101, "format": ISO}, ["date-length-100"]),
    gecersiz("format-lowercase", {"date": "2024-02-29", "format": "yyyy-mm-dd"}),
    gecersiz("format-number", {"date": "2024-02-29", "format": 1}),
    gecersiz("format-null", {"date": "2024-02-29", "format": None}),
    gecersiz("date-null", {"date": None, "format": ISO}),
    gecersiz("date-array", {"date": ["2024-02-29"], "format": ISO}),
    gecersiz("date-missing", {"format": ISO}),
    gecersiz("format-missing", {"date": "2024-02-29"}),
    gecersiz("extra-field", {"date": "2024-02-29", "format": ISO, "timezone": "UTC"}),
    gecersiz("empty-object", {}),
]
