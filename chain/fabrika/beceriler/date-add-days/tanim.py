from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "date-add-days"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Add a number of days, from a column or a constant, to a YYYY-MM-DD date in each row of the shared "
            "table and append the result as one new column. Use it for expiry, due or delivery dates.")
GOVDE = (
    "Her satırda `date_column` sütunundaki tarihe gün sayısı ekler ve sonucu `output_column` adlı tek yeni sütun "
    "olarak tablonun en sonuna yazar. Diğer sütunlar ve hücreler değişmez.\n\n"
    "Gün sayısı `days` nesnesinden gelir; nesnede tam olarak bir alan bulunur: `{\"column\": ad}` her satırda o "
    "sütunun hücresini, `{\"constant\": metin}` bütün satırlar için aynı değeri kullanır. Negatif gün geri gider.\n\n"
    "- Tarih biçimi `YYYY-MM-DD` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`) ve takvimde var olan bir gün "
    "(proleptik Gregoryen; `2025-02-29` geçersiz, `2024-02-29` geçerli). Aralık `0001-01-01` ile `9999-12-31`.\n"
    "- Gün sayısı desen `^-?[0-9]{1,7}$` (tam sayı; `-0` sıfırdır).\n"
    "- Sonuç tarihi aynı biçimde yazılır; aralık dışına çıkarsa bütün girdi INVALID_INPUT olur.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; `date_column` ve `days.column` tabloda vardır; `output_column` "
    "tabloda yoktur. Kurallara uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız "
    "sütun adı eklenir. `days.constant` satır olmasa da desene uymalıdır.")
GUN_DESENI = "^-?[0-9]{1,7}$"
GUN = {
    "description": "Gün sayısı kaynağı: tam olarak bir alan, column ya da constant.",
    "oneOf": [
        {"type": "object", "additionalProperties": False, "required": ["column"],
         "properties": {"column": SUTUN_ADI}},
        {"type": "object", "additionalProperties": False, "required": ["constant"],
         "properties": {"constant": {"type": "string", "pattern": GUN_DESENI}}},
    ],
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "date_column", "days", "output_column"],
    "description": "Tablo, tarih sütunu, gün sayısı kaynağı ve sonuç sütununun adı.",
    "properties": {"table": TABLO, "date_column": SUTUN_ADI, "days": GUN, "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-days", "constant-days"]
SINIRLAR = ["date-max", "date-min", "days-digits-max", "no-rows"]
UCLAR = ["leading-zeros", "leap-year", "month-end", "negative-days", "negative-zero", "proleptic-gregorian",
         "year-rollover"]
KAPSAM = {
    "column-days": "Gün sayısı her satırda bir sütundan; artı, eksi ve sıfır gün. Sonuç sütunu en sona eklenir; "
                   "tarih ve gün dışındaki sütun denetlenmez.",
    "constant-days": "Bütün satırlara aynı sabit gün sayısı eklenir.",
    "date-min": "`0001-01-01` girdi ve sonuç olarak geçerli; bir gün öncesine taşma ve `0000-12-31` INVALID_INPUT.",
    "date-max": "`9999-12-31` girdi ve sonuç olarak geçerli; bir gün sonrasına taşma INVALID_INPUT.",
    "days-digits-max": "7 basamaklı gün (3652058, -3652058, 1000000, -0000001) geçerli; 8 basamak (`00000001`) ve "
                       "aralığı aşan 7 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; sabit gün yine desene uymalı.",
    "leap-year": "Artık yıl kuralı: 2024 ve 2000 artık, 1900 ve 2100 değil, 1600 artık. `2025-02-29` ve "
                 "`1900-02-29` INVALID_INPUT.",
    "month-end": "Ay sonu geçişleri gün ekleyerek yapılır: 31 Ocak + 30 gün 2 Mart olur, ay sonuna kırpılmaz.",
    "year-rollover": "Yıl sonu ileri ve geri geçilir; 365 ve 366 günlük yıllar.",
    "negative-days": "Negatif gün sütundan ve sabitten geri gider, artık gün ve yıl sınırından geçerek.",
    "negative-zero": "`-0` sıfırdır: tarih değişmez.",
    "leading-zeros": "Baştaki sıfırlar desene uyar ve değeri değiştirmez (`007` = 7, `-001` = -1).",
    "proleptic-gregorian": "1582 Ekim geçişi atlanmaz: 1582-10-04 + 1 = 1582-10-05; 1582-10-10 geçerli bir gündür.",
}
ORNEK_GECERLI = "column-days"
ORNEK_GECERSIZ = "date-feb-29-nonleap"
OGRETI = ("Tarih proleptik Gregoryen takvimde bir gündür; gün sayısı gün gün eklenir, ay ya da yıl birimi yoktur. "
          "Artık yıl: 4'e bölünen yıl, 100'e bölünüp 400'e bölünmeyenler hariç. Sonuç 0001-01-01–9999-12-31 "
          "dışına çıkarsa ya da tek bir hücre kurala uymazsa bütün girdi reddedilir.")
KAYNAK = ("Takvim kuralı: Gregoryen takvim, ISO 8601'deki proleptik kullanım (4/100/400 artık yıl kuralı, "
          "0001-01-01'den 9999-12-31'e 3 652 059 gün). Beklenen tarihler beceri koşusundan önce elle, ay uzunlukları "
          "ve 400 yıllık 146 097 günlük döngüyle hesaplandı; ayrıca yalnız aritmetik denetimi için CPython "
          "`datetime.date + timedelta` ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Ay uzunlukları: Oca 31, Şub 28 (artık yılda 29), Mar 31, Nis 30, May 31, Haz 30, Tem 31, Ağu 31,
Eyl 30, Eki 31, Kas 30, Ara 31. Artık yıl: 4'e bölünür; 100'e bölünüyorsa 400'e de bölünmeli. Sonuç sütunu her
vektörde `son`, tablonun son sütunu olarak eklenir; diğer hücreler değişmez.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}` (diğer tablo becerileri gibi).
- Desen bütün dizgiye uygulanır: sondaki satır sonu (`2024-02-29\\n`, `5\\n`), baştaki boşluk ve ASCII dışı
  rakamlar (tam genişlikli `２`) desene uymaz → INVALID_INPUT.
- `+5` gibi artı işareti desene uymaz. Baştaki sıfırlar desene uyar (`007` = 7, 7 basamak sınırı sıfırlar dahil
  sayılır: `00000001` 8 basamaktır → INVALID_INPUT). Eksi işareti basamak sayılmaz (`-0000001` geçerli).
- Yıl `0000` desene uyar ama aralık dışıdır → INVALID_INPUT.
- Sonuç yılı her zaman 4 basamak, ay ve gün 2 basamak yazılır (`0001-01-01`).
- `days.column` sütunundaki her hücre de desene uymalıdır ("kurallara uymayan tek bir hücre"); tarih ve gün
  dışındaki sütunlar denetlenmez.

## column-days
Sütunlar parti, tarih, gun, not; gün `gun` sütunundan.
P1 2026-12-12 + 30: Ara'da 19 gün kalır (31−12) → 2026-12-31 (+19), +11 → 2027-01-11.
P2 2026-01-15 + 45: Oca 31'e +16, Şub 28'e +44 (2026 artık değil), +1 → 2026-03-01.
P3 2026-03-01 + (−1) → 2026-02-28.
P4 2026-07-20 + 0 → 2026-07-20.
`not` sütunundaki `15 gün`, `-`, boş hücre denetlenmez.

## constant-days
Sabit `30`. 2026-01-01 + 30 → 2026-01-31. 2025-04-30 + 30 → 2025-05-30 (Nis 30'da biter, May'ın 30'u).
2024-02-29 + 30: Şub 29'da biter, Mar'ın 30'u → 2024-03-30.

## date-min
0001-01-01 + 0 → 0001-01-01. 0001-01-02 + (−1) → 0001-01-01. Hemen dışı: 0001-01-01 + (−1) = 0000-12-31,
aralık dışı → INVALID_INPUT. Girdi tarihi 0000-12-31 (yıl 0000) aralık dışı → INVALID_INPUT (+1 ile 0001-01-01
verecek olsa da).

## date-max
9999-12-31 + 0 → 9999-12-31. 9999-12-30 + 1 → 9999-12-31. Hemen dışı: 9999-12-31 + 1 = 10000-01-01 aralık
dışı → INVALID_INPUT; aynı girdideki geçerli satır (2026-01-01 + 1) sonucu kurtarmaz.

## days-digits-max
1..9999 yılları: 9999 × 365 + artık yıl sayısı (2499 − 99 + 24 = 2424) = 3 652 059 gün; ilk günden son güne
fark 3 652 058.
0001-01-01 + 3652058 → 9999-12-31. 9999-12-31 + (−3652058) → 0001-01-01.
2000-01-01 + 1000000: 400 yıllık döngü 146 097 gün; 6 döngü = 876 582 → 4400-01-01, kalan 123 418.
4400 yüzyılı 36 525 (4400 artık), 4500 ve 4600 yüzyılları 36 524'er → 109 573 → 4700-01-01, kalan 13 845.
4700–4736: 37 yıl, artık yıllar 4704…4736 = 9 (4700 artık değil) → 13 514 → 4737-01-01, kalan 331.
4737 artık değil; 1 Ocak + 331 gün = yılın 332. günü: Kas 30 sonu 334 → Kas 28 → 4737-11-28.
4737-11-28 + (−1000000) → 2000-01-01 (ters işlem).
2026-01-01 + (−0000001) → 2025-12-31 (eksi işaretten sonra 7 basamak).
Hemen dışı: `00000001` 8 basamak → INVALID_INPUT (değeri 1 olsa da). `-00000001` 8 basamak → INVALID_INPUT.
0001-01-01 + 3652059 → 10000-01-01, aralık dışı → INVALID_INPUT. 0001-01-01 + 9999999 → aralık dışı.

## no-rows
Sütunlar kod, tarih, gun; satır yok; gün `gun` sütunundan → sütunlar kod, tarih, gun, son; rows [].
Sabit `-5` ile satırsız tablo → sütunlar kod, tarih, son; rows []. Sabit `5.0` satırsız tabloda da desene
uymaz → INVALID_INPUT.

## leap-year
2024-02-28 + 1 → 2024-02-29 (2024 artık). 2024-02-29 + 1 → 2024-03-01.
2000-02-29 + 365: 2000-03-01'e 1 gün, 2001-03-01'e 365 daha (2001 artık değil) = 366 → 365 gün 2001-02-28.
1900-02-28 + 1 → 1900-03-01 (1900 100'e bölünür, 400'e bölünmez). 2100-02-28 + 1 → 2100-03-01.
1600-02-28 + 1 → 1600-02-29 (1600 400'e bölünür). 2024-02-29 + (−366) → 2023-02-28 (2023-03-01..2024-02-29
arası 366 gün; 2023-03-01'den bir gün geri).
Geçersiz: 2025-02-29, 1900-02-29, 2100-02-29 takvimde yok → INVALID_INPUT.

## month-end
2025-01-31 + 1 → 2025-02-01. 2025-01-31 + 28 → 2025-02-28. 2025-01-31 + 30 → 2025-03-02 (Şub 28 + 2).
2024-01-31 + 29 → 2024-02-29. 2025-03-31 + (−31) → 2025-02-28. 2025-04-30 + 1 → 2025-05-01.
Geçersiz: 2025-04-31, 2025-01-32, 2025-01-00, 2025-13-01, 2025-00-10.

## year-rollover
2025-12-31 + 1 → 2026-01-01. 2026-01-01 + (−1) → 2025-12-31. 2024-12-31 + 365 → 2025-12-31 (2025: 365 gün).
2023-12-31 + 366 → 2024-12-31 (2024: 366 gün).

## negative-days
Sütundan: 2026-03-01 + (−1) → 2026-02-28. 2024-03-01 + (−1) → 2024-02-29. 2026-12-12 + (−365) → 2025-12-12
(2025-12-12..2026-12-12 arasında 29 Şubat yok).
Sabit `-365`: 2026-12-12 → 2025-12-12; 2027-12-12 → 2026-12-12.

## negative-zero
Sütun `-0`: 2026-07-20 → 2026-07-20. Sabit `-0`: 2024-02-29 → 2024-02-29.

## leading-zeros
2026-01-01 + `007` → 2026-01-08. 2026-01-01 + `0000030` → 2026-01-31. 2026-03-01 + `-001` → 2026-02-28.
2026-02-01 + `-0005` → 2026-01-27.

## proleptic-gregorian
1582-10-04 + 1 → 1582-10-05 (tarihî geçişte 1582-10-15 olurdu; beklenen o değildir).
1582-10-15 + (−1) → 1582-10-14. 1582-10-10 + 0 → 1582-10-10 (proleptik takvimde var olan gün).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
GS = lambda sutun="gun": {"column": sutun}  # noqa: E731
SB = lambda deger: {"constant": deger}  # noqa: E731
EKLE = lambda tablo, gun, tarih="tarih", cikti="son": {  # noqa: E731
    "table": tablo, "date_column": tarih, "days": gun, "output_column": cikti}
SONUC = lambda tablo: {"table": tablo}  # noqa: E731
S3 = ["kod", "tarih", "gun"]
S3S = S3 + ["son"]
S2 = ["kod", "tarih"]
S2S = S2 + ["son"]


def SUTUNLU(satirlar):
    """(tarih, gün) çiftlerinden kod, tarih, gun tablosu; gün gun sütunundan."""
    return EKLE(T(S3, [[str(i + 1), t, g] for i, (t, g) in enumerate(satirlar)]), GS())


def SUTUNLU_SONUC(satirlar):
    return SONUC(T(S3S, [[str(i + 1), t, g, s] for i, (t, g, s) in enumerate(satirlar)]))


def TEK(tarih, gun):
    """Geçersiz vektörler için: geçerli bir satır ve sınanan satır."""
    return SUTUNLU([("2026-01-01", "1"), (tarih, gun)])


S4 = ["parti", "tarih", "gun", "not"]
VEKTORLER = [
    {"id": "column-days", "case": "typical", "covers": ["column-days"], "oracle": "column-days",
     "input": EKLE(T(S4, [["P1", "2026-12-12", "30", "x"], ["P2", "2026-01-15", "45", ""],
                         ["P3", "2026-03-01", "-1", "15 gün"], ["P4", "2026-07-20", "0", "-"]]), GS()),
     "expected": SONUC(T(S4 + ["son"], [["P1", "2026-12-12", "30", "x", "2027-01-11"],
                                        ["P2", "2026-01-15", "45", "", "2026-03-01"],
                                        ["P3", "2026-03-01", "-1", "15 gün", "2026-02-28"],
                                        ["P4", "2026-07-20", "0", "-", "2026-07-20"]]))},
    {"id": "constant-days", "case": "typical", "covers": ["constant-days"], "oracle": "constant-days",
     "input": EKLE(T(S2, [["a", "2026-01-01"], ["b", "2025-04-30"], ["c", "2024-02-29"]]), SB("30")),
     "expected": SONUC(T(S2S, [["a", "2026-01-01", "2026-01-31"], ["b", "2025-04-30", "2025-05-30"],
                               ["c", "2024-02-29", "2024-03-30"]]))},
    # sınırlar
    {"id": "date-min", "case": "boundary", "covers": ["date-min"], "oracle": "date-min",
     "input": SUTUNLU([("0001-01-01", "0"), ("0001-01-02", "-1")]),
     "expected": SUTUNLU_SONUC([("0001-01-01", "0", "0001-01-01"), ("0001-01-02", "-1", "0001-01-01")])},
    {"id": "date-min-underflow", "case": "invalid", "covers": ["date-min"], "oracle": "sozlesme",
     "input": TEK("0001-01-01", "-1")},
    {"id": "date-year-zero", "case": "invalid", "covers": ["date-min"], "oracle": "sozlesme",
     "input": TEK("0000-12-31", "1")},
    {"id": "date-max", "case": "boundary", "covers": ["date-max"], "oracle": "date-max",
     "input": SUTUNLU([("9999-12-31", "0"), ("9999-12-30", "1")]),
     "expected": SUTUNLU_SONUC([("9999-12-31", "0", "9999-12-31"), ("9999-12-30", "1", "9999-12-31")])},
    {"id": "date-max-overflow", "case": "invalid", "covers": ["date-max"], "oracle": "sozlesme",
     "input": TEK("9999-12-31", "1")},
    {"id": "days-digits-max", "case": "boundary", "covers": ["days-digits-max"], "oracle": "days-digits-max",
     "input": SUTUNLU([("0001-01-01", "3652058"), ("9999-12-31", "-3652058"), ("2000-01-01", "1000000"),
                       ("4737-11-28", "-1000000"), ("2026-01-01", "-0000001")]),
     "expected": SUTUNLU_SONUC([("0001-01-01", "3652058", "9999-12-31"), ("9999-12-31", "-3652058", "0001-01-01"),
                                ("2000-01-01", "1000000", "4737-11-28"), ("4737-11-28", "-1000000", "2000-01-01"),
                                ("2026-01-01", "-0000001", "2025-12-31")])},
    {"id": "days-eight-digits", "case": "invalid", "covers": ["days-digits-max"], "oracle": "sozlesme",
     "input": TEK("2026-01-01", "00000001")},
    {"id": "days-eight-digits-negative", "case": "invalid", "covers": ["days-digits-max"], "oracle": "sozlesme",
     "input": TEK("2026-01-01", "-00000001")},
    {"id": "days-constant-eight-digits", "case": "invalid", "covers": ["days-digits-max"], "oracle": "sozlesme",
     "input": EKLE(T(S2, [["a", "2026-01-01"]]), SB("10000000"))},
    {"id": "days-span-overflow", "case": "invalid", "covers": ["date-max", "days-digits-max"], "oracle": "sozlesme",
     "input": TEK("0001-01-01", "3652059")},
    {"id": "days-seven-nines", "case": "invalid", "covers": ["days-digits-max"], "oracle": "sozlesme",
     "input": TEK("0001-01-01", "9999999")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": EKLE(T(S3, []), GS()), "expected": SONUC(T(S3S, []))},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["constant-days", "no-rows"], "oracle": "no-rows",
     "input": EKLE(T(S2, []), SB("-5")), "expected": SONUC(T(S2S, []))},
    {"id": "no-rows-bad-constant", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": EKLE(T(S2, []), SB("5.0"))},
    # uçlar
    {"id": "leap-year", "case": "edge", "covers": ["leap-year"], "oracle": "leap-year",
     "input": SUTUNLU([("2024-02-28", "1"), ("2024-02-29", "1"), ("2000-02-29", "365"), ("1900-02-28", "1"),
                       ("2100-02-28", "1"), ("1600-02-28", "1"), ("2024-02-29", "-366")]),
     "expected": SUTUNLU_SONUC([("2024-02-28", "1", "2024-02-29"), ("2024-02-29", "1", "2024-03-01"),
                                ("2000-02-29", "365", "2001-02-28"), ("1900-02-28", "1", "1900-03-01"),
                                ("2100-02-28", "1", "2100-03-01"), ("1600-02-28", "1", "1600-02-29"),
                                ("2024-02-29", "-366", "2023-02-28")])},
    {"id": "date-feb-29-nonleap", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": TEK("2025-02-29", "1")},
    {"id": "date-feb-29-1900", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": TEK("1900-02-29", "0")},
    {"id": "date-feb-29-2100", "case": "invalid", "covers": ["leap-year"], "oracle": "sozlesme",
     "input": TEK("2100-02-29", "-1")},
    {"id": "month-end", "case": "edge", "covers": ["month-end"], "oracle": "month-end",
     "input": SUTUNLU([("2025-01-31", "1"), ("2025-01-31", "28"), ("2025-01-31", "30"), ("2024-01-31", "29"),
                       ("2025-03-31", "-31"), ("2025-04-30", "1")]),
     "expected": SUTUNLU_SONUC([("2025-01-31", "1", "2025-02-01"), ("2025-01-31", "28", "2025-02-28"),
                                ("2025-01-31", "30", "2025-03-02"), ("2024-01-31", "29", "2024-02-29"),
                                ("2025-03-31", "-31", "2025-02-28"), ("2025-04-30", "1", "2025-05-01")])},
    {"id": "date-april-31", "case": "invalid", "covers": ["month-end"], "oracle": "sozlesme",
     "input": TEK("2025-04-31", "1")},
    {"id": "date-day-32", "case": "invalid", "covers": ["month-end"], "oracle": "sozlesme",
     "input": TEK("2025-01-32", "1")},
    {"id": "date-day-00", "case": "invalid", "oracle": "sozlesme", "input": TEK("2025-01-00", "1")},
    {"id": "date-month-13", "case": "invalid", "oracle": "sozlesme", "input": TEK("2025-13-01", "1")},
    {"id": "date-month-00", "case": "invalid", "oracle": "sozlesme", "input": TEK("2025-00-10", "1")},
    {"id": "year-rollover", "case": "edge", "covers": ["year-rollover"], "oracle": "year-rollover",
     "input": SUTUNLU([("2025-12-31", "1"), ("2026-01-01", "-1"), ("2024-12-31", "365"), ("2023-12-31", "366")]),
     "expected": SUTUNLU_SONUC([("2025-12-31", "1", "2026-01-01"), ("2026-01-01", "-1", "2025-12-31"),
                                ("2024-12-31", "365", "2025-12-31"), ("2023-12-31", "366", "2024-12-31")])},
    {"id": "negative-days", "case": "edge", "covers": ["negative-days"], "oracle": "negative-days",
     "input": SUTUNLU([("2026-03-01", "-1"), ("2024-03-01", "-1"), ("2026-12-12", "-365")]),
     "expected": SUTUNLU_SONUC([("2026-03-01", "-1", "2026-02-28"), ("2024-03-01", "-1", "2024-02-29"),
                                ("2026-12-12", "-365", "2025-12-12")])},
    {"id": "negative-constant", "case": "edge", "covers": ["constant-days", "negative-days"],
     "oracle": "negative-days",
     "input": EKLE(T(S2, [["a", "2026-12-12"], ["b", "2027-12-12"]]), SB("-365")),
     "expected": SONUC(T(S2S, [["a", "2026-12-12", "2025-12-12"], ["b", "2027-12-12", "2026-12-12"]]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": SUTUNLU([("2026-07-20", "-0")]), "expected": SUTUNLU_SONUC([("2026-07-20", "-0", "2026-07-20")])},
    {"id": "negative-zero-constant", "case": "edge", "covers": ["constant-days", "negative-zero"],
     "oracle": "negative-zero",
     "input": EKLE(T(S2, [["a", "2024-02-29"]]), SB("-0")),
     "expected": SONUC(T(S2S, [["a", "2024-02-29", "2024-02-29"]]))},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": SUTUNLU([("2026-01-01", "007"), ("2026-01-01", "0000030"), ("2026-03-01", "-001"),
                       ("2026-02-01", "-0005")]),
     "expected": SUTUNLU_SONUC([("2026-01-01", "007", "2026-01-08"), ("2026-01-01", "0000030", "2026-01-31"),
                                ("2026-03-01", "-001", "2026-02-28"), ("2026-02-01", "-0005", "2026-01-27")])},
    {"id": "proleptic-gregorian", "case": "edge", "covers": ["proleptic-gregorian"], "oracle": "proleptic-gregorian",
     "input": SUTUNLU([("1582-10-04", "1"), ("1582-10-15", "-1"), ("1582-10-10", "0")]),
     "expected": SUTUNLU_SONUC([("1582-10-04", "1", "1582-10-05"), ("1582-10-15", "-1", "1582-10-14"),
                                ("1582-10-10", "0", "1582-10-10")])},
    # tarih deseni
    {"id": "date-single-digit-month", "case": "invalid", "oracle": "sozlesme", "input": TEK("2024-2-29", "1")},
    {"id": "date-slashes", "case": "invalid", "oracle": "sozlesme", "input": TEK("2024/02/29", "1")},
    {"id": "date-two-digit-year", "case": "invalid", "oracle": "sozlesme", "input": TEK("24-02-29", "1")},
    {"id": "date-five-digit-year", "case": "invalid", "oracle": "sozlesme", "input": TEK("10000-01-01", "0")},
    {"id": "date-with-time", "case": "invalid", "oracle": "sozlesme", "input": TEK("2024-02-29T00:00:00", "1")},
    {"id": "date-empty", "case": "invalid", "oracle": "sozlesme", "input": TEK("", "1")},
    {"id": "date-leading-space", "case": "invalid", "oracle": "sozlesme", "input": TEK(" 2024-02-28", "1")},
    {"id": "date-trailing-newline", "case": "invalid", "oracle": "sozlesme", "input": TEK("2024-02-28\n", "1")},
    {"id": "date-fullwidth-digits", "case": "invalid", "oracle": "sozlesme",
     "input": TEK("２０２６-０１-０１", "1")},
    # gün deseni
    {"id": "days-plus-sign", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "+5")},
    {"id": "days-decimal", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "5.0")},
    {"id": "days-exponent", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "1e3")},
    {"id": "days-empty", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "")},
    {"id": "days-minus-only", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "-")},
    {"id": "days-leading-space", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", " 5")},
    {"id": "days-trailing-newline", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "5\n")},
    {"id": "days-fullwidth-digit", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-01-01", "５")},
    {"id": "constant-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S2, [["a", "2026-01-01"]]), SB("+5"))},
    {"id": "constant-empty", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S2, [["a", "2026-01-01"]]), SB(""))},
    # şema ve önkoşullar
    {"id": "days-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, [["1", "2026-01-01", "1"]]), {"column": "gun", "constant": "1"})},
    {"id": "days-empty-object", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, [["1", "2026-01-01", "1"]]), {})},
    {"id": "days-constant-number", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S2, [["a", "2026-01-01"]]), {"constant": 5})},
    {"id": "days-bare-string", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S2, [["a", "2026-01-01"]]), "5")},
    {"id": "days-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S2, [["a", "2026-01-01"]]), {"constant": "5", "unit": "day"})},
    {"id": "unknown-date-column", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, [["1", "2026-01-01", "1"]]), GS(), tarih="uretim")},
    {"id": "unknown-days-column", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, [["1", "2026-01-01", "1"]]), GS("omur"))},
    {"id": "unknown-days-column-no-rows", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, []), GS("omur"))},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, [["1", "2026-01-01", "1"]]), GS(), cikti="kod")},
    {"id": "output-is-date-column", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, []), GS(), cikti="tarih")},
    {"id": "empty-output-name", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, []), GS(), cikti="")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": EKLE(T(S3, [["1", "2026-01-01", "1"], ["2", "2026-01-02"]]), GS())},
    {"id": "missing-days", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in EKLE(T(S3, []), GS()).items() if k != "days"}},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**EKLE(T(S3, []), GS()), "calendar": "gregorian"}},
]
