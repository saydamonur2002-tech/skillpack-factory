from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "timestamp-to-shift"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Map each timestamp of the shared table to a shift code and shift day from a shift table that covers "
            "the whole day, with overnight shifts dated by their start day. Use it for shift reports.")
GOVDE = (
    "Her satırdaki zaman damgasını verilen vardiya tablosuna göre vardiya koduna ve vardiya gününe çevirir; ikisini "
    "`shift_column` ve `shift_day_column` adlarıyla iki yeni sütun olarak tablonun en sonuna ekler. Diğer sütunlar "
    "ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `time_column`, `shifts` (`code`, `start`, `end` alanlı nesneler), `shift_column`, "
    "`shift_day_column`; başka alan yoktur; vardiya nesnelerinde başka alan yoktur.\n\n"
    "- Zaman damgası `YYYY-MM-DD HH:MM` ya da `YYYY-MM-DD HH:MM:SS`; gün takvimde var olmalı (proleptik Gregoryen, "
    "`0001-01-01`–`9999-12-31`); saat 00–23, dakika ve saniye 00–59. Saat dilimi ve yaz saati yoktur. Saniye "
    "karşılaştırmaya girer (`05:59:59` 06:00'dan öncedir).\n"
    "- Vardiya saati `HH:MM` (00:00–23:59). Vardiya [start, end) aralığıdır: başlangıç dahil, bitiş hariç. `end` < "
    "`start` ise vardiya gece yarısını aşar (22:00–06:00 = 22:00'dan ertesi gün 06:00'ya); `start` = `end` "
    "geçersizdir.\n"
    "- `shifts` en az 2 öğe; kodlar boş olmayan ve birbirinden farklı; aralıklar örtüşmez ve birlikte günün 1440 "
    "dakikasını boşluksuz kaplar. Vardiya tablosu satır olmasa da doğrulanır.\n"
    "- Vardiya günü, vardiyanın başladığı takvim günüdür: gece yarısını aşan vardiyada 00:00'dan sonraki zaman "
    "damgaları bir önceki güne yazılır (22:00–06:00 vardiyasında `2026-03-02 03:15` → `2026-03-01`). Diğer "
    "vardiyalarda gün zaman damgasının tarihidir. Gün `YYYY-MM-DD` yazılır; `0001-01-01` öncesine düşerse girdi "
    "geçersizdir.\n"
    "- Satırsız tablo: yalnız iki sütun adı eklenir. Bu beceride ondalık hücre yoktur.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; `time_column` tabloda vardır; iki çıkış sütunu tabloda yoktur ve "
    "birbirinden farklıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
SAAT = {"type": "string", "pattern": "^([01][0-9]|2[0-3]):[0-5][0-9]$"}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "time_column", "shifts", "shift_column", "shift_day_column"],
    "description": "Tablo, zaman damgası sütunu, vardiya tablosu ve iki yeni sütunun adları.",
    "properties": {
        "table": TABLO, "time_column": SUTUN_ADI, "shift_column": SUTUN_ADI, "shift_day_column": SUTUN_ADI,
        "shifts": {"type": "array", "minItems": 2, "items": {
            "type": "object", "additionalProperties": False, "required": ["code", "start", "end"],
            "properties": {"code": {"type": "string", "minLength": 1}, "start": SAAT, "end": SAAT}}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["three-shifts", "two-shifts"]
SINIRLAR = ["calendar-range", "coverage", "interval-edges", "midnight-day", "min-shift-day", "no-rows",
            "shift-count", "shift-time-range", "timestamp-fields"]
UCLAR = ["crossing-shift-first", "end-at-midnight", "seconds-compare", "unsorted-shift-list"]
KAPSAM = {
    "three-shifts": "06–14, 14–22, 22–06 vardiyaları; sözleşme örnekleri `2026-03-02 03:15` → C, `2026-03-01`.",
    "two-shifts": "İki vardiyalı yarım saatlik sınırlar 07:30–19:30, 19:30–07:30; en az 2 vardiya geçerli.",
    "interval-edges": "Başlangıç dahil, bitiş hariç: 06:00, 14:00, 22:00, 00:00 ve bir saniye öncesi.",
    "midnight-day": "Gece yarısından sonra önceki gün: ay sonu, artık yıl 29 Şubat, yıl dönümü.",
    "calendar-range": "`0001-01-01` ve `9999-12-31`, 2024 ve 2000'de 29 Şubat geçerli; 2026 ve 1900'de 29 Şubat, "
                      "yıl `0000` INVALID_INPUT.",
    "min-shift-day": "`0001-01-01 22:00` ve `0001-01-02 03:00` gün `0001-01-01`; `0001-01-01` 06:00 öncesi gece "
                     "vardiyası günü `0000-12-31` olur, INVALID_INPUT.",
    "timestamp-fields": "Saat 23, dakika ve saniye 59 geçerli; saat 24, dakika 60, saniye 60 ve `T` ayraç "
                        "INVALID_INPUT.",
    "shift-time-range": "Vardiya saati `23:59` geçerli; `24:00`, `6:00` ve `12:60` INVALID_INPUT.",
    "shift-count": "Tek vardiya, boş liste ve `start` = `end` vardiya INVALID_INPUT.",
    "coverage": "Bir dakikalık vardiya bile boşluksuz kaplamada geçerli; boşluk, örtüşme ve toplamı 1440 olan "
                "örtüşme artı boşluk INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; boşluklu vardiya tablosu ve tek vardiya yine "
               "INVALID_INPUT.",
    "seconds-compare": "`05:59:59` 06:00'dan önce; `06:00` ile `06:00:00` aynı an.",
    "end-at-midnight": "16:00–00:00 vardiyası (end < start) gece yarısında biter: 23:59:59 aynı gün, 00:00 sonraki "
                       "vardiya.",
    "unsorted-shift-list": "Vardiyalar listede saat sırasıyla verilmese de aynı sonuç.",
    "crossing-shift-first": "Gece vardiyası 23:30–07:30 listede ilk; 00:15 ve 07:29 önceki güne yazılır.",
}
ORNEK_GECERLI = "three-shifts"
ORNEK_GECERSIZ = "shift-coverage-gap"
OGRETI = ("Vardiya tablosu günü boşluksuz ve örtüşmesiz böler; her vardiya başlangıcı dahil, bitişi hariç bir "
          "aralıktır ve bitişi başlangıcından önce olan vardiya gece yarısını aşar. Zaman damgası saniyesiyle hangi "
          "aralığa düşüyorsa o vardiyanın kodu yazılır. Vardiya günü vardiyanın başladığı gündür: gece yarısını aşan "
          "vardiyanın 00:00 sonrasındaki kısmı önceki güne aittir.")
KAYNAK = ("Takvim kuralı: proleptik Gregoryen takvim (ISO 8601), artık yıl 4'e bölünen, 100'e bölünüp 400'e "
          "bölünmeyen yıllar hariç. Vardiya günü tanımı sözleşmeden: gece vardiyası başladığı güne yazılır. "
          "Beklenen değerler beceri koşusundan önce elle bulundu; önceki gün ve artık yıl yalnız aritmetik denetimi "
          "için `datetime.date` ile ayrıca karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: zaman damgasının saati (saniyesiyle) vardiya aralıklarıyla karşılaştırıldı; [start, end), end < start
ise aralık start'tan 24:00'e ve 00:00'dan end'e. Damga 00:00–end kısmına düşerse vardiya günü önceki takvim günü,
değilse damganın tarihi. Sütunlar her vektörde olay, zaman; yeni sütunlar vardiya, vardiya_gunu.
Vardiya tablosu S3: A 06:00–14:00, B 14:00–22:00, C 22:00–06:00. S2: D 07:30–19:30, N 19:30–07:30.

Biçim (fabrika ortak kuralı): sonuç `{"table": {...}}`; girdi hücreleri aynen kalır.

Sözleşmenin sessiz kaldığı noktalar (bu noktaları sınayan vektör yazılmadı):
- Vardiya kodlarının farklılığı birebir dizgi eşitliğiyle mi (`A` ile `a`, `A` ile `A `) karşılaştırılır,
  yazılmamış.
- Yalnız boşluktan oluşan kod (`" "`) "boş olmayan" sayılır mı, yazılmamış.
- `time_column` dışındaki sütunların hücreleri için kural yok; vektörlerde yalnız sıradan etiketler var.
Yorum (sessiz sayılmadı, vektör yazıldı): sözleşme vardiyaların listede saat sırasıyla verilmesini koşul
saymıyor; sırasız liste geçerli kabul edildi (unsorted-shift-list).

## three-shifts
S3. `2026-03-01 10:30` → A, 2026-03-01. `2026-03-01 17:45:10` → B, 2026-03-01. `2026-03-01 23:00` → C, 2026-03-01
(sözleşme örneği). `2026-03-02 03:15` → C, 2026-03-01 (sözleşme örneği). `2026-03-02 08:00` → A, 2026-03-02.

## two-shifts
S2. `2026-06-15 12:00` → D, 2026-06-15. `2026-06-15 20:00` → N, 2026-06-15. `2026-06-16 07:00` → N, 2026-06-15
(00:00–07:30 kısmı). `2026-06-16 07:30` → D, 2026-06-16 (başlangıç dahil). `2026-06-16 19:29:59` → D, 2026-06-16.

## interval-edges
S3, 2026-03-02. 06:00 → A (A başlangıcı dahil). 13:59:59 → A. 14:00:00 → B (A bitişi hariç). 21:59:59 → B.
22:00 → C, 2026-03-02 (gece yarısından önce). 05:59:59 → C, 2026-03-01. 00:00 → C, 2026-03-01 (00:00 C'nin
gece yarısı sonrası kısmının ilk anı). 23:59:59 → C, 2026-03-02. 06:00:00 → A (`06:00` ile aynı an).

## midnight-day
S3. `2026-03-01 02:00` → C, 2026-02-28 (2026 artık değil). `2024-03-01 02:00` → C, 2024-02-29 (2024 artık).
`2027-01-01 05:59:59` → C, 2026-12-31. `2027-01-01 06:00` → A, 2027-01-01. `2026-05-01 00:00:00` → C, 2026-04-30.

## calendar-range
S3. `0001-01-01 06:00` → A, 0001-01-01. `9999-12-31 23:59:59` → C, 9999-12-31. `2024-02-29 12:00` → A,
2024-02-29. `2000-02-29 15:00` → B, 2000-02-29 (2000, 400'e bölünür).
Geçersiz: `2026-02-29 12:00` (2026 artık değil), `1900-02-29 12:00` (1900, 100'e bölünür, 400'e bölünmez),
`0000-06-15 12:00` (yıl 0001'den küçük) → INVALID_INPUT.

## min-shift-day
S3. `0001-01-01 22:00` → C, 0001-01-01. `0001-01-02 03:00` → C, 0001-01-01.
`0001-01-01 05:59:59` ve `0001-01-01 00:00` → C, gün 0000-12-31 → INVALID_INPUT.

## timestamp-fields
S3. `2026-03-01 23:59:59` → C, 2026-03-01. `2026-03-01 00:00:00` → C, 2026-02-28. `2026-03-01 12:59:59` → A.
Geçersiz: `2026-03-01 24:00`, `2026-03-01 10:60`, `2026-03-01 10:00:60`, `2026-03-01T10:00`.

## shift-time-range
X 00:00–23:59, Y 23:59–00:00 (Y'de end < start; gece yarısı sonrası kısmı boş). `2026-03-01 00:00` → X,
2026-03-01. `2026-03-01 23:58:59` → X. `2026-03-01 23:59` → Y, 2026-03-01. `2026-03-01 23:59:59` → Y,
2026-03-01. Toplam 1439 + 1 = 1440 dakika, boşluk ve örtüşme yok.
Geçersiz: A 00:00–12:00, B 12:00–24:00 (`24:00` saat dışı); `6:00` (iki basamak değil); `12:60` (dakika 60).

## shift-count
Geçersiz: tek vardiya (T 06:00–06:00); boş liste; A 06:00–14:00, B 14:00–14:00, C 14:00–06:00 (B'de start = end;
toplam 1440 tutsa da).

## coverage
Geçerli taraf shift-time-range vektöründe (Y bir dakikalık). Geçersiz: A 06–14, B 14–21, C 22–06 (21–22 boşluk);
A 06–14, B 13–22, C 22–06 (13–14 örtüşme); A 06–14, B 13–21, C 22–06 (toplam 8 + 8 + 8 = 24 saat ama 13–14
örtüşme ve 21–22 boşluk).

## no-rows
S3, columns [olay, zaman], rows [] → columns [olay, zaman, vardiya, vardiya_gunu], rows [].
Satırsızken 21–22 boşluklu vardiya tablosu ve tek vardiya → INVALID_INPUT.

## end-at-midnight
F1 00:00–08:00, F2 08:00–16:00, F3 16:00–00:00. `2026-03-01 07:59:59` → F1, 2026-03-01. `2026-03-01 16:00` →
F3, 2026-03-01. `2026-03-01 23:59:59` → F3, 2026-03-01. `2026-03-02 00:00` → F1, 2026-03-02 (F3'ün gece yarısı
sonrası kısmı boş).

## unsorted-shift-list
S3, liste sırası C, A, B. `2026-03-02 03:15` → C, 2026-03-01. `2026-03-02 09:00` → A, 2026-03-02.
`2026-03-02 22:30` → C, 2026-03-02.

## crossing-shift-first
N 23:30–07:30 (ilk), D 07:30–15:30, E 15:30–23:30. `2026-03-01 23:29:59` → E, 2026-03-01. `2026-03-01 23:30` →
N, 2026-03-01. `2026-03-02 00:15` → N, 2026-03-01. `2026-03-02 07:29` → N, 2026-03-01. `2026-03-02 07:30` → D,
2026-03-02.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S = lambda kod, bas, bit: {"code": kod, "start": bas, "end": bit}  # noqa: E731
S3 = [S("A", "06:00", "14:00"), S("B", "14:00", "22:00"), S("C", "22:00", "06:00")]
S2 = [S("D", "07:30", "19:30"), S("N", "19:30", "07:30")]
OZ = ["olay", "zaman"]
OZV = ["olay", "zaman", "vardiya", "vardiya_gunu"]


def VS(satirlar, vardiyalar=S3, sutunlar=OZ, zaman="zaman", kod="vardiya", gun="vardiya_gunu"):
    return {"table": T(sutunlar, satirlar), "time_column": zaman, "shifts": vardiyalar, "shift_column": kod,
            "shift_day_column": gun}


def SATIR(zamanlar):
    return [[f"E{i + 1}", z] for i, z in enumerate(zamanlar)]


def GEC(vid, case, covers, beklenen, vardiyalar=S3, oracle=None):
    satirlar = SATIR([z for z, _, _ in beklenen])
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or covers[0],
            "input": VS(satirlar, vardiyalar),
            "expected": {"table": T(OZV, [s + [k, g] for s, (_, k, g) in zip(satirlar, beklenen)])}}


def RED(vid, girdi, covers=()):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


TEK = lambda z: VS(SATIR(["2026-03-01 10:00", z]))  # noqa: E731
VAR = lambda vardiyalar: VS(SATIR(["2026-03-01 10:00"]), vardiyalar)  # noqa: E731
VEKTORLER = [
    GEC("three-shifts", "typical", ["three-shifts"],
        [("2026-03-01 10:30", "A", "2026-03-01"), ("2026-03-01 17:45:10", "B", "2026-03-01"),
         ("2026-03-01 23:00", "C", "2026-03-01"), ("2026-03-02 03:15", "C", "2026-03-01"),
         ("2026-03-02 08:00", "A", "2026-03-02")]),
    GEC("two-shifts", "typical", ["shift-count", "two-shifts"],
        [("2026-06-15 12:00", "D", "2026-06-15"), ("2026-06-15 20:00", "N", "2026-06-15"),
         ("2026-06-16 07:00", "N", "2026-06-15"), ("2026-06-16 07:30", "D", "2026-06-16"),
         ("2026-06-16 19:29:59", "D", "2026-06-16")], S2, "two-shifts"),
    # sınırlar
    GEC("interval-edges", "boundary", ["interval-edges", "seconds-compare"],
        [("2026-03-02 06:00", "A", "2026-03-02"), ("2026-03-02 13:59:59", "A", "2026-03-02"),
         ("2026-03-02 14:00:00", "B", "2026-03-02"), ("2026-03-02 21:59:59", "B", "2026-03-02"),
         ("2026-03-02 22:00", "C", "2026-03-02"), ("2026-03-02 05:59:59", "C", "2026-03-01"),
         ("2026-03-02 00:00", "C", "2026-03-01"), ("2026-03-02 23:59:59", "C", "2026-03-02"),
         ("2026-03-02 06:00:00", "A", "2026-03-02")]),
    GEC("midnight-day", "boundary", ["midnight-day"],
        [("2026-03-01 02:00", "C", "2026-02-28"), ("2024-03-01 02:00", "C", "2024-02-29"),
         ("2027-01-01 05:59:59", "C", "2026-12-31"), ("2027-01-01 06:00", "A", "2027-01-01"),
         ("2026-05-01 00:00:00", "C", "2026-04-30")]),
    GEC("calendar-range", "boundary", ["calendar-range"],
        [("0001-01-01 06:00", "A", "0001-01-01"), ("9999-12-31 23:59:59", "C", "9999-12-31"),
         ("2024-02-29 12:00", "A", "2024-02-29"), ("2000-02-29 15:00", "B", "2000-02-29")]),
    RED("not-leap-year", TEK("2026-02-29 12:00"), ["calendar-range"]),
    RED("century-not-leap", TEK("1900-02-29 12:00"), ["calendar-range"]),
    RED("year-zero", TEK("0000-06-15 12:00"), ["calendar-range"]),
    GEC("min-shift-day", "boundary", ["min-shift-day"],
        [("0001-01-01 22:00", "C", "0001-01-01"), ("0001-01-02 03:00", "C", "0001-01-01")]),
    RED("shift-day-before-min", TEK("0001-01-01 05:59:59"), ["min-shift-day"]),
    RED("shift-day-before-min-midnight", VS(SATIR(["0001-01-01 00:00"])), ["min-shift-day"]),
    GEC("timestamp-fields", "boundary", ["timestamp-fields"],
        [("2026-03-01 23:59:59", "C", "2026-03-01"), ("2026-03-01 00:00:00", "C", "2026-02-28"),
         ("2026-03-01 12:59:59", "A", "2026-03-01")]),
    RED("hour-24", TEK("2026-03-01 24:00"), ["timestamp-fields"]),
    RED("minute-60", TEK("2026-03-01 10:60"), ["timestamp-fields"]),
    RED("second-60", TEK("2026-03-01 10:00:60"), ["timestamp-fields"]),
    RED("t-separator", TEK("2026-03-01T10:00"), ["timestamp-fields"]),
    GEC("shift-time-range", "boundary", ["coverage", "shift-time-range"],
        [("2026-03-01 00:00", "X", "2026-03-01"), ("2026-03-01 23:58:59", "X", "2026-03-01"),
         ("2026-03-01 23:59", "Y", "2026-03-01"), ("2026-03-01 23:59:59", "Y", "2026-03-01")],
        [S("X", "00:00", "23:59"), S("Y", "23:59", "00:00")]),
    RED("shift-time-24", VAR([S("A", "00:00", "12:00"), S("B", "12:00", "24:00")]), ["shift-time-range"]),
    RED("shift-time-one-digit-hour", VAR([S("A", "6:00", "18:00"), S("B", "18:00", "6:00")]), ["shift-time-range"]),
    RED("shift-time-minute-60", VAR([S("A", "00:00", "12:60"), S("B", "12:60", "00:00")]), ["shift-time-range"]),
    RED("single-shift", VAR([S("T", "06:00", "06:00")]), ["shift-count"]),
    RED("no-shifts", VAR([]), ["shift-count"]),
    RED("zero-length-shift", VAR([S("A", "06:00", "14:00"), S("B", "14:00", "14:00"), S("C", "14:00", "06:00")]),
        ["shift-count"]),
    RED("shift-coverage-gap", VAR([S("A", "06:00", "14:00"), S("B", "14:00", "21:00"), S("C", "22:00", "06:00")]),
        ["coverage"]),
    RED("shift-overlap", VAR([S("A", "06:00", "14:00"), S("B", "13:00", "22:00"), S("C", "22:00", "06:00")]),
        ["coverage"]),
    RED("shift-overlap-and-gap", VAR([S("A", "06:00", "14:00"), S("B", "13:00", "21:00"), S("C", "22:00", "06:00")]),
        ["coverage"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": VS([]), "expected": {"table": T(OZV, [])}},
    RED("no-rows-coverage-gap", VS([], [S("A", "06:00", "14:00"), S("B", "14:00", "21:00"), S("C", "22:00", "06:00")]),
        ["coverage", "no-rows"]),
    RED("no-rows-single-shift", VS([], [S("T", "06:00", "06:00")]), ["no-rows", "shift-count"]),
    # uçlar
    GEC("end-at-midnight", "edge", ["end-at-midnight"],
        [("2026-03-01 07:59:59", "F1", "2026-03-01"), ("2026-03-01 16:00", "F3", "2026-03-01"),
         ("2026-03-01 23:59:59", "F3", "2026-03-01"), ("2026-03-02 00:00", "F1", "2026-03-02")],
        [S("F1", "00:00", "08:00"), S("F2", "08:00", "16:00"), S("F3", "16:00", "00:00")]),
    GEC("unsorted-shift-list", "edge", ["unsorted-shift-list"],
        [("2026-03-02 03:15", "C", "2026-03-01"), ("2026-03-02 09:00", "A", "2026-03-02"),
         ("2026-03-02 22:30", "C", "2026-03-02")], [S3[2], S3[0], S3[1]]),
    GEC("crossing-shift-first", "edge", ["crossing-shift-first"],
        [("2026-03-01 23:29:59", "E", "2026-03-01"), ("2026-03-01 23:30", "N", "2026-03-01"),
         ("2026-03-02 00:15", "N", "2026-03-01"), ("2026-03-02 07:29", "N", "2026-03-01"),
         ("2026-03-02 07:30", "D", "2026-03-02")],
        [S("N", "23:30", "07:30"), S("D", "07:30", "15:30"), S("E", "15:30", "23:30")]),
    # önkoşullar ve şema
    RED("duplicate-codes", VAR([S("A", "06:00", "14:00"), S("A", "14:00", "22:00"), S("C", "22:00", "06:00")])),
    RED("empty-code", VAR([S("", "06:00", "18:00"), S("N", "18:00", "06:00")])),
    RED("unknown-time-column", VS(SATIR(["2026-03-01 10:00"]), zaman="tarih")),
    RED("shift-column-exists", VS(SATIR(["2026-03-01 10:00"]), kod="olay")),
    RED("same-output-columns", VS(SATIR(["2026-03-01 10:00"]), gun="vardiya")),
    RED("row-width", VS([["E1", "2026-03-01 10:00"], ["E2"]])),
    RED("extra-shift-field", VAR([{**S3[0], "break": "00:30"}, S3[1], S3[2]])),
    RED("extra-field", {**VS(SATIR(["2026-03-01 10:00"])), "timezone": "UTC"}),
]
