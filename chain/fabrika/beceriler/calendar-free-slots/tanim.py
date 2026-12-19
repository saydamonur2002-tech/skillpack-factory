AD = "calendar-free-slots"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("List the free slots of one day's working window that fall outside the busy intervals and are at least "
            "min_minutes long, using half-open HH:MM intervals on local wall-clock time with 24:00 as end of day.")
GOVDE = (
    "Bir günün çalışma aralığında dolu zamanlar dışında kalan, en az `min_minutes` uzunluğundaki boş aralıkları "
    "zaman sırasıyla verir. Saat dilimi yoktur; bütün saatler aynı günün yerel duvar saatidir.\n\n"
    "Girdi: `day_start`, `day_end` (saat), `busy` (her biri `start` ve `end` saatli nesnelerden oluşan dizi, en "
    "çok 500 öğe, sırasız ve örtüşebilir), `min_minutes` (JSON tam sayısı, 1–1440); dördü de zorunlu, başka alan "
    "yok.\n\n"
    "Saat: `HH:MM`, 2+2 ASCII rakam, `00:00`–`23:59`; ayrıca `24:00` günün sonu olarak kabul edilir. Dakikaya "
    "çevrilir. `day_start` < `day_end` olmalı; her dolu aralıkta `start` < `end` olmalı (çalışma aralığının "
    "dışındaki dolu aralıklar için de). Dolu aralığın çalışma aralığı dışına taşan kısmı yok sayılır.\n\n"
    "Aralıklar yarı açıktır [başlangıç, bitiş): 10:00'da biten ile 10:00'da başlayan arasında boşluk yoktur. Boş "
    "aralıklar [day_start, day_end) içinde hiçbir dolu aralığa düşmeyen en uzun parçalardır; uzunluğu "
    "`min_minutes`'tan kısa olanlar yazılmaz (eşit olan yazılır). Çıktıda her boş aralık `start`, `end` ve "
    "`minutes` (dakika) taşır; gün sonu `24:00` yazılır.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
SAAT = {"type": "string", "pattern": "^(?:(?:[01][0-9]|2[0-3]):[0-5][0-9]|24:00)$"}
BASLANGIC = {"type": "string", "pattern": "^(?:[01][0-9]|2[0-3]):[0-5][0-9]$"}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["day_start", "day_end", "busy", "min_minutes"],
    "description": ("Çalışma aralığı (HH:MM, 24:00 gün sonu), dolu aralıklar (en çok 500, sırasız, örtüşebilir; "
                    "yarı açık [start, end)) ve en kısa boş aralık uzunluğu (dakika, 1–1440). day_start < day_end ve "
                    "her dolu aralıkta start < end kuralları paket içinde denetlenir."),
    "properties": {
        "day_start": SAAT, "day_end": SAAT,
        "busy": {"type": "array", "maxItems": 500, "items": {
            "type": "object", "additionalProperties": False, "required": ["start", "end"],
            "properties": {"start": SAAT, "end": SAAT}}},
        "min_minutes": {"type": "integer", "minimum": 1, "maximum": 1440},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["slots"],
    "description": "Boş aralıklar zaman sırasıyla; minutes dakika cinsinden uzunluk, gün sonu 24:00.",
    "properties": {"slots": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["start", "end", "minutes"],
        "properties": {"start": BASLANGIC, "end": SAAT,
                       "minutes": {"type": "integer", "minimum": 1, "maximum": 1440}}}}},
}
BOLUMLER = ["disjoint-busy", "no-free-time", "overlapping-unsorted"]
SINIRLAR = ["busy-count-max", "day-end-24", "empty-busy", "min-minutes-range", "min-minutes-threshold",
            "one-minute-window", "time-range"]
UCLAR = ["busy-at-edges", "clip-overflow", "duplicate-busy", "half-open-adjacent", "nested-busy",
         "outside-window"]
KAPSAM = {
    "disjoint-busy": "Sıralı, örtüşmeyen dolu aralıklar: aralarındaki ve iki uçtaki boşluklar.",
    "overlapping-unsorted": "Sırasız, örtüşen dolu aralıklar birleşip fark alınır (sözleşme örneği dahil).",
    "no-free-time": "Boş aralık kalmaz: dolu aralıklar günü kaplar ya da kalan parçalar `min_minutes`'tan kısa; "
                    "sonuç boş dizi.",
    "empty-busy": "Dolu aralık yok (`busy` boş dizi): bütün çalışma aralığı tek boş aralık.",
    "min-minutes-threshold": "Uzunluğu tam `min_minutes` olan aralık yazılır, bir dakika kısası yazılmaz; "
                             "çalışma aralığı uzunluğuna eşit ve bir fazlası.",
    "min-minutes-range": "`min_minutes` 1 ve 1440 geçerli; 0, 1441, eksi, metin, kesirli sayı, mantıksal değer "
                         "INVALID_INPUT.",
    "time-range": "`00:00` ve `23:59` geçerli; `24:01`, `23:60`, `25:00`, `9:00`, `09:0`, `0900`, boşluklu, "
                  "ASCII olmayan rakamlı, sayı ya da null saat INVALID_INPUT.",
    "day-end-24": "`24:00` gün sonu: `day_end` ve dolu aralık `end` olarak geçerli, çıktıda `24:00` yazılır; "
                  "`start` = `24:00` (`end` daha büyük olamaz) INVALID_INPUT.",
    "one-minute-window": "Bir dakikalık çalışma aralığı (`00:00`–`00:01`, `23:59`–`24:00`) ve bir dakikalık boşluk.",
    "busy-count-max": "500 dolu aralık geçerli; 501 INVALID_INPUT.",
    "half-open-adjacent": "Bitişik dolu aralıklar arasında boşluk yok (11:00 biten, 11:00 başlayan); bir dakika "
                          "arayla bir dakikalık boşluk.",
    "nested-busy": "Bir dolu aralığın içinde kalan dolu aralık birleşimi değiştirmez.",
    "duplicate-busy": "Aynı dolu aralık iki kez verilir: tek aralık gibi davranır.",
    "clip-overflow": "Çalışma aralığının başından önce başlayan ya da sonundan sonra biten dolu aralık kırpılır; "
                     "günü tümüyle aşan dolu aralık.",
    "outside-window": "Tümüyle çalışma aralığı dışında ya da yalnız ucuna değen (bitişi `day_start`, başı "
                      "`day_end`) dolu aralık yok sayılır; ama kuralları yine denetlenir (dışarıda `start` ≥ `end` "
                      "ya da bozuk saat INVALID_INPUT).",
    "busy-at-edges": "Tam `day_start`'ta başlayan ve tam `day_end`'de biten dolu aralıklar: uçta boşluk kalmaz.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "time-24-01"
OGRETI = ("Saatler gün başından dakikaya çevrilir; aralıklar yarı açıktır, bu yüzden bitişik dolu aralıklar "
          "arasında boşluk doğmaz. Dolu aralıklar çalışma aralığına kırpılıp birleştirilir, çalışma aralığından "
          "çıkarılır; kalan en uzun parçalardan `min_minutes` ve üstü olanlar zaman sırasıyla yazılır. 24:00 yalnız "
          "bitiş olabilir.")
KAYNAK = ("Özgün kural (sözleşme): aralık birleşimi ve fark işlemi, yarı açık [başlangıç, bitiş) aralıklar. Beklenen "
          "değerler beceri koşusundan önce elle, dakikaya çevrilerek (saat × 60 + dakika) ve sayı doğrusu üzerinde "
          "birleştirilerek yazıldı. Aritmetik denetimi için ayrıca dakika dakika işaretleyen küçük bir karşı "
          "sayıcıyla karşılaştırıldı (beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her saat dakikaya çevrildi (HH × 60 + MM; `24:00` = 1440). Dolu aralıklar önce [day_start, day_end)
ile kesişime kırpıldı, sonra başlangıca göre dizilip birleştirildi (bir aralığın başı öncekinin bitişinden büyük
değilse birleşir; yarı açık olduğundan bitişik aralıklar da birleşir, aralarında 0 dakikalık boşluk doğmaz). Boş
aralıklar birleşik dolu aralıkların arasındaki ve iki uçtaki parçalardır; uzunluğu `min_minutes`'tan küçük olan
atıldı. Gösterim: başlangıç–bitiş (dakika).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- `busy` boş dizi geçerli sayıldı (sözleşme yalnız üst sınır, "en çok 500", koyar).
- `start` < `end` kuralı çalışma aralığı dışında kalan dolu aralıklara da uygulandı ("kurala uymayan tek bir alan").

## overlapping-unsorted
Sözleşme örneği: gün 09:00–17:00 (540–1020), min 30. Dolu 12:00–13:00 (720–780), 09:30–10:00 (570–600),
12:30–14:00 (750–840), 16:50–18:00 (1010–1080 → kırpılır 1010–1020). Birleşik: 570–600, 720–840, 1010–1020.
Boş: 540–570 (30, = min, yazılır), 600–720 (120), 840–1010 (170) →
09:00–09:30 (30), 10:00–12:00 (120), 14:00–16:50 (170).

`overlapping-unsorted`: gün 09:00–17:00, min 10. Dolu 14:00–15:00 (840–900), 09:15–11:00 (555–660),
10:45–12:00 (645–720), 11:30–11:45 (690–705), 13:00–14:30 (780–870). Sıralı: 555–660, 645–720, 690–705,
780–870, 840–900 → 555–720, 780–900. Boş: 540–555 (15), 720–780 (60), 900–1020 (120) →
09:00–09:15 (15), 12:00–13:00 (60), 15:00–17:00 (120).

## disjoint-busy
Gün 08:00–18:00 (480–1080), min 15. Dolu 09:00–10:30 (540–630), 12:00–13:00 (720–780), 15:15–16:00 (915–960).
Boş: 480–540 (60), 630–720 (90), 780–915 (135), 960–1080 (120) →
08:00–09:00 (60), 10:30–12:00 (90), 13:00–15:15 (135), 16:00–18:00 (120).

## no-free-time
`covered-by-adjacent`: gün 09:00–12:00 (540–720), min 1. Dolu 10:00–12:00 (600–720), 08:00–10:00 (480–600 →
540–600). Birleşik 540–720 (600'de bitişik) → boş yok → [].
`busy-covers-day`: gün 10:00–11:00, dolu 00:00–24:00 (0–1440 → 600–660), min 1 → [].
`gaps-below-min`: gün 09:00–10:00 (540–600), min 15. Dolu 09:10–09:30 (550–570), 09:35–10:00 (575–600).
Boş 540–550 (10), 570–575 (5); ikisi de 15'ten kısa → [].

## empty-busy
`empty-busy`: gün 09:00–17:00, dolu yok, min 60 → 09:00–17:00 (480).
`full-day-free`: gün 00:00–24:00 (0–1440), dolu yok, min 1440 → 00:00–24:00 (1440).

## min-minutes-threshold
Gün 09:00–10:00 (540–600), dolu 09:20–09:30 (560–570). Boş 540–560 (20), 570–600 (30).
min 20 → 09:00–09:20 (20), 09:30–10:00 (30). min 21 → yalnız 09:30–10:00 (30).
`window-equals-min`: gün 09:00–09:45 (45 dakika), dolu yok, min 45 → 09:00–09:45 (45); min 46 → [].

## min-minutes-range
min 1440 ve 1 geçerli (`full-day-free`, `half-open-adjacent`). 0, 1441, -5, `"30"`, 30.5, `true` → INVALID_INPUT.

## time-range
`time-range`: gün 00:00–23:59 (0–1439), dolu 00:05–09:05 (5–545), min 5. Boş 0–5 (5), 545–1439 (894) →
00:00–00:05 (5), 09:05–23:59 (894).

## day-end-24
`day-end-24`: gün 22:00–24:00 (1320–1440), dolu 22:30–23:00 (1350–1380), min 30 → 22:00–22:30 (30),
23:00–24:00 (60).
`busy-end-24`: gün 20:00–24:00 (1200–1440), dolu 23:00–24:00 (1380–1440), min 1 → 20:00–23:00 (180).

## one-minute-window
`one-minute-start`: gün 00:00–00:01, dolu yok, min 1 → 00:00–00:01 (1).
`one-minute-end`: gün 23:59–24:00 (1439–1440), dolu yok, min 1 → 23:59–24:00 (1).

## busy-count-max
`busy-500`: gün 00:00–24:00, min 2. Dolu i = 0…499 için [2i, 2i+1) (00:00–00:01, 00:02–00:03, …, son 998–999 =
16:38–16:39). Aralarındaki boşluklar [2i+1, 2i+2) birer dakika (< 2, atılır); gün başında boşluk yok (ilk dolu 0'da
başlar). Son boşluk 999–1440 (441) → 16:39–24:00 (441).
`busy-501`: aynı dizi ile 1000–1001 → 501 öğe → INVALID_INPUT.

## half-open-adjacent
Gün 09:00–13:00 (540–780), min 1. Dolu 10:00–11:00 (600–660), 11:00–11:30 (660–690), 11:31–13:00 (691–780).
600–660 ile 660–690 bitişik → 600–690; 691–780 ayrı. Boş 540–600 (60), 690–691 (1); 660'ta boşluk yok →
09:00–10:00 (60), 11:30–11:31 (1).

## nested-busy
Gün 08:00–12:00 (480–720), min 5. Dolu 09:00–11:00 (540–660), 09:30–10:00 (570–600, içte), 09:00–11:00 (yineleme).
Birleşik 540–660. Boş 480–540 (60), 660–720 (60) → 08:00–09:00 (60), 11:00–12:00 (60).

## duplicate-busy
`nested-busy` vektöründeki yinelenen 09:00–11:00 aralığı (yukarıda).

## clip-overflow
Gün 09:00–17:00, min 1. Dolu 07:00–09:30 (420–570 → 540–570), 16:30–23:00 (990–1380 → 990–1020).
Boş 570–990 (420) → 09:30–16:30 (420). Sözleşme örneğindeki 16:50–18:00 ve `busy-covers-day` de kırpmadır.

## outside-window
Gün 09:00–17:00 (540–1020), min 30. Dolu 06:00–09:00 (360–540, bitişi = day_start), 17:00–24:00 (1020–1440, başı =
day_end), 00:00–05:00, 20:00–21:00: kırpılınca hepsi boş küme → 09:00–17:00 (480).
Dışarıda 18:00–18:00, 20:00–19:00 ve `7:30` saatli dolu aralık → INVALID_INPUT.

## busy-at-edges
Gün 09:00–17:00, min 1. Dolu 09:00–10:00 (540–600), 16:00–17:00 (960–1020). Boş 600–960 (360) → 10:00–16:00 (360).
'''


def S(*slots):
    return {"slots": [{"start": a, "end": b, "minutes": n} for a, b, n in slots]}


def G(day_start, day_end, busy, min_minutes):
    return {"day_start": day_start, "day_end": day_end, "busy": [{"start": a, "end": b} for a, b in busy],
            "min_minutes": min_minutes}


def basari(kimlik, case, covers, oracle, girdi, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def _hhmm(n):
    return f"{n // 60:02d}:{n % 60:02d}"


# 500 dolu aralık: [2i, 2i+1) dakika, i = 0…499 (girdi kurulur; beklenen elle, BEKLENEN_MD busy-count-max).
DOLU_500 = [(_hhmm(2 * i), _hhmm(2 * i + 1)) for i in range(500)]


def bozuk(**degisen):
    girdi = {"day_start": "09:00", "day_end": "17:00", "busy": [{"start": "12:00", "end": "13:00"}],
             "min_minutes": 30}
    girdi.update(degisen)
    return girdi


def eksik(alan):
    girdi = bozuk()
    del girdi[alan]
    return girdi


VEKTORLER = [
    basari("ornek", "typical", ["clip-overflow", "min-minutes-threshold", "overlapping-unsorted"],
           "overlapping-unsorted",
           G("09:00", "17:00", [("12:00", "13:00"), ("09:30", "10:00"), ("12:30", "14:00"), ("16:50", "18:00")], 30),
           S(("09:00", "09:30", 30), ("10:00", "12:00", 120), ("14:00", "16:50", 170))),
    basari("overlapping-unsorted", "typical", ["overlapping-unsorted"], "overlapping-unsorted",
           G("09:00", "17:00", [("14:00", "15:00"), ("09:15", "11:00"), ("10:45", "12:00"), ("11:30", "11:45"),
                                ("13:00", "14:30")], 10),
           S(("09:00", "09:15", 15), ("12:00", "13:00", 60), ("15:00", "17:00", 120))),
    basari("disjoint-busy", "typical", ["disjoint-busy"], "disjoint-busy",
           G("08:00", "18:00", [("09:00", "10:30"), ("12:00", "13:00"), ("15:15", "16:00")], 15),
           S(("08:00", "09:00", 60), ("10:30", "12:00", 90), ("13:00", "15:15", 135), ("16:00", "18:00", 120))),
    basari("covered-by-adjacent", "typical", ["clip-overflow", "half-open-adjacent", "no-free-time"], "no-free-time",
           G("09:00", "12:00", [("10:00", "12:00"), ("08:00", "10:00")], 1), S()),
    basari("busy-covers-day", "typical", ["clip-overflow", "day-end-24", "no-free-time"], "no-free-time",
           G("10:00", "11:00", [("00:00", "24:00")], 1), S()),
    basari("gaps-below-min", "typical", ["min-minutes-threshold", "no-free-time"], "no-free-time",
           G("09:00", "10:00", [("09:10", "09:30"), ("09:35", "10:00")], 15), S()),
    # sınırlar
    basari("empty-busy", "boundary", ["empty-busy"], "empty-busy", G("09:00", "17:00", [], 60),
           S(("09:00", "17:00", 480))),
    basari("full-day-free", "boundary", ["day-end-24", "empty-busy", "min-minutes-range"], "empty-busy",
           G("00:00", "24:00", [], 1440), S(("00:00", "24:00", 1440))),
    basari("min-equal-slot", "boundary", ["min-minutes-threshold"], "min-minutes-threshold",
           G("09:00", "10:00", [("09:20", "09:30")], 20), S(("09:00", "09:20", 20), ("09:30", "10:00", 30))),
    basari("min-one-over-slot", "boundary", ["min-minutes-threshold"], "min-minutes-threshold",
           G("09:00", "10:00", [("09:20", "09:30")], 21), S(("09:30", "10:00", 30))),
    basari("window-equals-min", "boundary", ["empty-busy", "min-minutes-threshold"], "min-minutes-threshold",
           G("09:00", "09:45", [], 45), S(("09:00", "09:45", 45))),
    basari("window-below-min", "boundary", ["empty-busy", "min-minutes-threshold"], "min-minutes-threshold",
           G("09:00", "09:45", [], 46), S()),
    basari("time-range", "boundary", ["time-range"], "time-range", G("00:00", "23:59", [("00:05", "09:05")], 5),
           S(("00:00", "00:05", 5), ("09:05", "23:59", 894))),
    basari("day-end-24", "boundary", ["day-end-24"], "day-end-24", G("22:00", "24:00", [("22:30", "23:00")], 30),
           S(("22:00", "22:30", 30), ("23:00", "24:00", 60))),
    basari("busy-end-24", "boundary", ["day-end-24"], "day-end-24", G("20:00", "24:00", [("23:00", "24:00")], 1),
           S(("20:00", "23:00", 180))),
    basari("one-minute-start", "boundary", ["empty-busy", "min-minutes-range", "one-minute-window"],
           "one-minute-window", G("00:00", "00:01", [], 1), S(("00:00", "00:01", 1))),
    basari("one-minute-end", "boundary", ["day-end-24", "one-minute-window"], "one-minute-window",
           G("23:59", "24:00", [], 1), S(("23:59", "24:00", 1))),
    basari("busy-500", "boundary", ["busy-count-max", "day-end-24", "half-open-adjacent", "min-minutes-threshold"],
           "busy-count-max", G("00:00", "24:00", DOLU_500, 2), S(("16:39", "24:00", 441))),
    # uçlar
    basari("half-open-adjacent", "edge", ["half-open-adjacent", "min-minutes-range", "one-minute-window"],
           "half-open-adjacent", G("09:00", "13:00", [("10:00", "11:00"), ("11:00", "11:30"), ("11:31", "13:00")], 1),
           S(("09:00", "10:00", 60), ("11:30", "11:31", 1))),
    basari("nested-busy", "edge", ["duplicate-busy", "nested-busy"], "nested-busy",
           G("08:00", "12:00", [("09:00", "11:00"), ("09:30", "10:00"), ("09:00", "11:00")], 5),
           S(("08:00", "09:00", 60), ("11:00", "12:00", 60))),
    basari("clip-overflow", "edge", ["clip-overflow"], "clip-overflow",
           G("09:00", "17:00", [("07:00", "09:30"), ("16:30", "23:00")], 1), S(("09:30", "16:30", 420))),
    basari("outside-window", "edge", ["day-end-24", "outside-window"], "outside-window",
           G("09:00", "17:00", [("06:00", "09:00"), ("17:00", "24:00"), ("00:00", "05:00"), ("20:00", "21:00")], 30),
           S(("09:00", "17:00", 480))),
    basari("busy-at-edges", "edge", ["busy-at-edges"], "busy-at-edges",
           G("09:00", "17:00", [("09:00", "10:00"), ("16:00", "17:00")], 1), S(("10:00", "16:00", 360))),
    # sözleşmedeki geçersizler
    gecersiz("time-24-01", bozuk(day_end="24:01"), ["time-range"]),
    gecersiz("time-9-00", bozuk(day_start="9:00"), ["time-range"]),
    gecersiz("day-start-equals-end", bozuk(day_start="09:00", day_end="09:00")),
    gecersiz("busy-start-equals-end", bozuk(busy=[{"start": "12:00", "end": "12:00"}])),
    # alanlar arası kurallar
    gecersiz("day-start-after-end", bozuk(day_start="17:00", day_end="09:00")),
    gecersiz("busy-start-after-end", bozuk(busy=[{"start": "13:00", "end": "12:00"}])),
    gecersiz("day-start-24", bozuk(day_start="24:00", day_end="24:00"), ["day-end-24"]),
    gecersiz("busy-start-24", bozuk(day_end="24:00", busy=[{"start": "24:00", "end": "24:00"}]), ["day-end-24"]),
    gecersiz("busy-outside-equal", bozuk(busy=[{"start": "12:00", "end": "13:00"}, {"start": "18:00", "end": "18:00"}]),
             ["outside-window"]),
    gecersiz("busy-outside-reversed", bozuk(busy=[{"start": "20:00", "end": "19:00"}]), ["outside-window"]),
    gecersiz("busy-outside-bad-time", bozuk(busy=[{"start": "07:00", "end": "7:30"}]), ["outside-window", "time-range"]),
    # saat biçimi
    gecersiz("time-23-60", bozuk(day_end="23:60"), ["time-range"]),
    gecersiz("time-25-00", bozuk(busy=[{"start": "12:00", "end": "25:00"}]), ["time-range"]),
    gecersiz("time-short-minute", bozuk(day_start="09:0"), ["time-range"]),
    gecersiz("time-no-colon", bozuk(day_start="0900"), ["time-range"]),
    gecersiz("time-dot", bozuk(day_end="17.00"), ["time-range"]),
    gecersiz("time-leading-space", bozuk(day_start=" 09:00"), ["time-range"]),
    gecersiz("time-trailing-lf", bozuk(day_end="17:00\n"), ["time-range"]),
    gecersiz("time-arabic-indic", bozuk(day_start="\u0660\u0669:\u0660\u0660"), ["time-range"]),
    gecersiz("time-fullwidth", bozuk(busy=[{"start": "\uff11\uff12:00", "end": "13:00"}]), ["time-range"]),
    gecersiz("time-empty", bozuk(day_start=""), ["time-range"]),
    gecersiz("time-number", bozuk(day_start=900), ["time-range"]),
    gecersiz("time-null", bozuk(day_end=None), ["time-range"]),
    # min_minutes
    gecersiz("min-0", bozuk(min_minutes=0), ["min-minutes-range"]),
    gecersiz("min-1441", bozuk(day_start="00:00", day_end="24:00", busy=[], min_minutes=1441), ["min-minutes-range"]),
    gecersiz("min-negative", bozuk(min_minutes=-5), ["min-minutes-range"]),
    gecersiz("min-string", bozuk(min_minutes="30"), ["min-minutes-range"]),
    gecersiz("min-fraction", bozuk(min_minutes=30.5), ["min-minutes-range"]),
    gecersiz("min-bool", bozuk(min_minutes=True), ["min-minutes-range"]),
    # dolu aralık listesi
    gecersiz("busy-501", G("00:00", "24:00", DOLU_500 + [("16:40", "16:41")], 2), ["busy-count-max"]),
    gecersiz("busy-not-array", bozuk(busy={"start": "12:00", "end": "13:00"})),
    gecersiz("busy-null", bozuk(busy=None)),
    gecersiz("busy-item-string", bozuk(busy=["12:00-13:00"])),
    gecersiz("busy-item-missing-end", bozuk(busy=[{"start": "12:00"}])),
    gecersiz("busy-item-extra-field", bozuk(busy=[{"start": "12:00", "end": "13:00", "title": "toplantı"}])),
    # alanlar
    gecersiz("missing-day-start", eksik("day_start")),
    gecersiz("missing-day-end", eksik("day_end")),
    gecersiz("missing-busy", eksik("busy")),
    gecersiz("missing-min-minutes", eksik("min_minutes")),
    gecersiz("extra-field", bozuk(timezone="Europe/Istanbul")),
]
