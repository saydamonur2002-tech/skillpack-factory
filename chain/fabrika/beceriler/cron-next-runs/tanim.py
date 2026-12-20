"""KUDÜS: cron-next-runs 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce, sözleşme metninden elle sabitlendi (takvim günleri ve haftanın günleri elle
sayıldı). Karalamada ayrı bir karşı hesaplayıcıyla (kendi gün sayımı, `datetime` yok) aritmetik denetlendi.
Geçersiz vektörlerin hepsi `sozlesme` oracle'ıdır.
"""

AD = "cron-next-runs"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("List the next run times of a five-field cron expression strictly after a given wall-clock minute, "
            "using the POSIX field syntax with steps and ranges, the Vixie cron day rule, 0 or 7 for Sunday and a "
            "400-year search window ending at 9999-12-31T23:59.")
GOVDE = (
    "Beş alanlı cron ifadesinin verilen andan sonraki çalışma zamanlarını verir. Kaynak: POSIX crontab (IEEE Std "
    "1003.1, `crontab` yardımcı programı) ve Vixie cron'un gün kuralı. Saat dilimi ve yaz saati yoktur (duvar "
    "saati).\n\n"
    "Girdi: `expression` (metin), `start` (`YYYY-MM-DDTHH:MM`), `count` (1–100 tam sayı); hepsi zorunlu, başka alan "
    "yok.\n\n"
    "Alanlar tek U+0020 ile ayrılmış beş alandır: dakika 0–59, saat 0–23, ayın günü 1–31, ay 1–12, haftanın günü "
    "0–7 (0 ve 7 pazar). Ad (`JAN`, `MON`), `@daily`, `L`, `W`, `#`, `?` desteklenmez. Alan: virgülle ayrılmış "
    "öğeler; öğe `*`, `n`, `a-b` (a ≤ b), `*/s`, `a-b/s` ya da `n/s` (n'den alan sonuna s adımla); s ≥ 1; sayılar "
    "alan aralığında, baştaki sıfır izinli (`05`).\n\n"
    "Gün kuralı: ayın günü ve haftanın günü alanlarının ikisi de `*` ile başlamıyorsa gün, ikisinden biri tutunca "
    "uyar; biri `*` ile başlıyorsa ikisi birden tutmalıdır.\n\n"
    "`start` geçerli bir proleptik Gregoryen tarih ve saattir (yıl 0001–9999). Sonuç `runs`: `start`'tan kesin "
    "sonraki, uyan ilk `count` dakika, artan sırayla. Arama `start` yılından itibaren 400 yıl ile ve "
    "9999-12-31T23:59 ile sınırlıdır; daha az bulunursa bulunanlar verilir (hiç yoksa boş liste).")
ZAMAN = "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["expression", "start", "count"],
    "description": "Beş alanlı cron ifadesi, başlangıç anı (duvar saati, dakika çözünürlüğü) ve istenen sayı.",
    "properties": {
        "expression": {"type": "string"},
        "start": {"type": "string", "pattern": ZAMAN},
        "count": {"type": "integer", "minimum": 1, "maximum": 100},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["runs"],
    "description": "start'tan kesin sonraki uyan dakikalar, artan sırada; en çok count tane.",
    "properties": {"runs": {"type": "array", "maxItems": 100, "items": {"type": "string", "pattern": ZAMAN}}},
}
BOLUMLER = ["daily-hour-list", "minute-steps", "monthly-date", "weekday-schedule"]
SINIRLAR = ["count-range", "four-hundred-year-window", "no-match", "start-exclusive", "year-0001-start",
            "year-9999-end"]
UCLAR = ["leading-zero", "leap-february-29", "list-items", "n-step", "range-step", "star-day-and", "sunday-seven",
         "vixie-day-or", "year-rollover"]
KAPSAM = {
    "weekday-schedule": "Hafta içi 09:30 (`30 9 * * 1-5`), sözleşme örneği: cuma başlangıcından pazartesiye geçer.",
    "minute-steps": "`*/15` dakika adımı saat sınırını geçer.",
    "daily-hour-list": "Saat listesi `8,12,18`, gün sınırını geçer.",
    "monthly-date": "Ayın 31'i: 31 çekmeyen aylar atlanır.",
    "count-range": "`count` 1 ve 100 (100 dakika, yıl değişimi üstünden).",
    "start-exclusive": "`start` uyan bir dakikaysa sonuca girmez; ilk sonuç bir sonraki uyan dakikadır.",
    "no-match": "Hiç gerçekleşmeyen tarih (`30 2`, 31 Nisan/Haziran/Eylül/Kasım): boş liste.",
    "four-hundred-year-window": "29 Şubat, `count` 100 ile 2001'den: 400 yıllık pencerede yalnız 97 artık yıl var, "
                                "97 sonuç döner.",
    "year-9999-end": "Arama 9999-12-31T23:59'da biter: tek dakika ya da boş liste.",
    "year-0001-start": "Yıl 0001 başlangıcı, proleptik Gregoryen: 0001-01-01 pazartesidir; yıl dört hanedir.",
    "vixie-day-or": "Ayın günü ve haftanın günü ikisi de kısıtlıysa VEYA: şubatta 30 yok ama pazartesiler uyar; "
                    "13'ü ya da cuma; `1-31` ile pazartesi her gün; `0-7` `*` sayılmaz.",
    "star-day-and": "`*/10` ve `*/1` `*` ile başlar: gün kuralı VE olur.",
    "sunday-seven": "7 ve 0 pazardır; `5-7` cuma, cumartesi, pazar.",
    "range-step": "`a-b/s` dakika ve ay alanında (`10-20/5`, `1-12/3`).",
    "n-step": "`n/s` n'den alan sonuna (`50/5` dakikada 50, 55; `20/2` saatte 20, 22).",
    "leading-zero": "Baştaki sıfır: `05 07`, `01 01`.",
    "leap-february-29": "29 Şubat yalnız artık yıllarda; 2100 atlanır, 2000 artık yıldır; 29 Şubat'tan mart başına.",
    "year-rollover": "31 Aralık 23:59'dan sonraki yılın aynı dakikasına.",
    "list-items": "Virgülle liste, liste içinde aralık (`1,22-23`), yinelenen öğe (`0,0,30`).",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "minute-60"
OGRETI = ("Beş alan dakika, saat, ayın günü, ay, haftanın günü sırasıyla okunur; her alan öğe listesidir. Bir dakika "
          "dakika, saat ve ay alanlarına uyar ve gün kuralını sağlarsa çalışma zamanıdır. Gün kuralı: ayın günü ve "
          "haftanın günü alanlarından biri `*` ile başlıyorsa ikisi birden, başlamıyorsa biri yeter (Vixie). Sonuçlar "
          "`start`'tan kesin sonraki dakikalardır; arama 400 yıl ve 9999 sonunda durur.")
KAYNAK = (
    "Özgün kural (sözleşme): POSIX crontab alan sözdizimi, Vixie cron gün kuralı, proleptik Gregoryen takvim. "
    "Beklenen değerler beceri koşusundan önce elle yazıldı: haftanın günü sözleşmedeki sabit noktadan (2026-12-18 "
    "cuma) ve 0001-01-01 pazartesi (proleptik Gregoryen) noktasından gün sayılarak, artık yıl kuralı (4'e bölünür, "
    "100'e bölünüp 400'e bölünmeyen hariç) elle uygulanarak bulundu. Aritmetik denetim için ayrı, küçük bir karşı "
    "hesaplayıcıyla (kendi gün sayımı, beceri kodu değil, `datetime` kullanılmadı) karşılaştırıldı. 400 yıl "
    "vektörü, pencerenin `start` yılından 400 yıl sonrasının başına ya da `start` anından 400 yıl sonrasına kadar "
    "okunmasından bağımsız olacak biçimde seçildi (2001 → 2400-02-29 iki okumada da içeride, 2404 dışarıda).")

GUN_400 = [f"{y:04d}-02-29T00:00" for y in range(2004, 2401, 4) if y % 100 != 0 or y % 400 == 0]
YUZ_DAKIKA = [f"2026-12-31T23:{m:02d}" for m in range(1, 60)] + [f"2027-01-01T00:{m:02d}" for m in range(41)]

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Haftanın günleri: 2026-12-18 cuma (sözleşme). Aralık 2026: 19 cmt, 20 paz, 21 pzt, 25 cuma,
27 paz, 31 perşembe. 2027-01-01 cuma (25 Aralık + 7). 2026-01-01 perşembe (2026-12-18'den 351 gün geri, 351 = 7·50 + 1);
ocak 31 gün → 2026-02-01 pazar. 2026 365 gün → 2027-02-01 pazartesi. 0001-01-01 pazartesi (proleptik Gregoryen).
Artık yıl: 4'e bölünür, 100'e bölünüp 400'e bölünmeyen hariç.

Notlar (sözleşmenin okunuşu):
- "n/s": n'den alan sonuna; haftanın günü alanında n/s ve aşırı büyük adım (`*/60`) vektöre konmadı.
- 400 yıl penceresi: vektör iki okumada da aynı sonucu verir (aşağıda).

## weekday-schedule
`30 9 * * 1-5`, start 2026-12-18T09:30 (cuma, 09:30 dahil değil), 3 → 21, 22, 23 Aralık 09:30 (sözleşme).

## minute-steps
`*/15 * * * *` → dakika {0,15,30,45}. start 2026-12-18T09:30, 3 → 09:45, 10:00, 10:15.

## daily-hour-list
`0 8,12,18 * * *`, start 2026-12-18T12:00 (12:00 dahil değil), 4 → 18 Aralık 18:00; 19 Aralık 08:00, 12:00, 18:00.

## monthly-date
`0 0 31 * *`, start 2026-12-18T00:00, 3 → 2026-12-31, 2027-01-31, şubat atlanır, 2027-03-31 (00:00).

## count-range
`0 12 * * *`, start 2026-12-18T09:30, 1 → 2026-12-18T12:00.
`* * * * *`, start 2026-12-31T23:00, 100 → 23:01–23:59 (59 dakika) ve 2027-01-01T00:00–00:40 (41 dakika) = 100.

## start-exclusive
`* * * * *`, start 2026-12-18T09:30, 2 → 09:31, 09:32.

## no-match
`0 0 30 2 *` → [] (sözleşme). `0 0 31 4,6,9,11 *`, start 2026-01-01T00:00, 5: haftanın günü `*` olduğundan VE kuralı;
bu ayların 31'i yok → [].

## four-hundred-year-window
`0 0 29 2 *`, start 2001-01-01T00:00, 100. Pencere 2001'in başından 400 yıl (2400 sonu) ya da 2001-01-01T00:00'dan
400 yıl (2401-01-01T00:00) olarak okunsa da 2400-02-29 içeride, 2404-02-29 dışarıdadır. 2004–2400 arası 4'ün katları
(2400 − 2004)/4 + 1 = 100; 2100, 2200, 2300 artık değil → 97 sonuç: 2004-02-29, 2008-02-29, …, 2096-02-29,
2104-02-29, …, 2396-02-29, 2400-02-29 (hepsi 00:00). Sınır olmasaydı 2404, 2408, 2412 de gelirdi.

## year-9999-end
`* * * * *`, start 9999-12-31T23:58, 5 → yalnız 9999-12-31T23:59.
`* * * * *`, start 9999-12-31T23:59, 1 → [].
`0 0 1 1 *`, start 9999-06-01T00:00, 2 → sonraki 10000-01-01 aralık dışı → [].

## year-0001-start
`0 0 * * 1`, start 0001-01-01T00:00 (pazartesi, dahil değil), 2 → 0001-01-08T00:00, 0001-01-15T00:00.
`0 0 1 1 *`, start 0001-01-01T00:00, 2 → 0002-01-01T00:00, 0003-01-01T00:00.

## vixie-day-or
`0 0 30 2 1`, start 2026-01-01T00:00, 4: ikisi de kısıtlı → VEYA; şubat 2026'da 30 yok, pazartesiler 2, 9, 16, 23.
`0 0 13 * 5`, start 2026-12-18T00:00 (cuma, dahil değil), 4 → 2026-12-25 (cuma), 2027-01-01 (cuma), 2027-01-08
(cuma), 2027-01-13 (çarşamba, 13'ü).
`0 0 1-31 * 1`, start 2026-12-18T00:00, 3: `1-31` `*` ile başlamaz → VEYA, her gün uyar → 19, 20, 21 Aralık.
`0 0 13 * 0-7`, start 2026-12-18T00:00, 2: `0-7` `*` ile başlamaz → VEYA, her gün → 19, 20 Aralık.

## star-day-and
`0 0 */10 * 1`, start 2026-12-18T00:00, 3: `*/10` → ayın günü {1, 11, 21, 31}, VE pazartesi.
2026-12-21 pazartesi ✓; 28 Aralık, 4 Ocak değil; 2027-01-11 pazartesi ✓; 18, 25 Ocak değil; 2027-02-01 pazartesi ✓.
`0 0 13 * */1`, start 2026-12-18T00:00, 2: haftanın günü `*` ile başlar → VE, yalnız 13'ü → 2027-01-13, 2027-02-13.

## sunday-seven
`0 12 * * 7` ve `0 12 * * 0`, start 2026-12-18T09:30, 2 → 2026-12-20T12:00, 2026-12-27T12:00.
`0 12 * * 5-7`, start 2026-12-18T12:00, 4 → 19 (cmt), 20 (paz), 25 (cuma), 26 (cmt) Aralık 12:00.

## range-step
`10-20/5 * * * *` → {10, 15, 20}; start 2026-12-18T09:30, 4 → 10:10, 10:15, 10:20, 11:10.
`0 0 1 1-12/3 *` → ay {1, 4, 7, 10}; start 2026-12-18T00:00, 3 → 2027-01-01, 2027-04-01, 2027-07-01.

## n-step
`50/5 * * * *` → {50, 55}; start 2026-12-18T09:30, 3 → 09:50, 09:55, 10:50.
`0 20/2 * * *` → saat {20, 22}; start 2026-12-18T21:00, 3 → 18 Aralık 22:00, 19 Aralık 20:00, 22:00.

## leading-zero
`05 07 * * *`, start 2026-12-18T09:30, 2 → 2026-12-19T07:05, 2026-12-20T07:05.
`0 0 01 01 *`, start 2026-12-18T09:30, 1 → 2027-01-01T00:00.

## leap-february-29
`0 0 29 2 *`, start 2026-12-18T00:00, 3 → 2028-02-29, 2032-02-29, 2036-02-29.
Aynı ifade, start 2096-03-01T00:00, 2 → 2100 artık değil → 2104-02-29, 2108-02-29.
Aynı ifade, start 1999-03-01T00:00, 1 → 2000-02-29.
`* * * * *`, start 2028-02-29T23:59, 2 → 2028-03-01T00:00, 2028-03-01T00:01.

## year-rollover
`59 23 31 12 *`, start 2026-12-31T23:59 (dahil değil), 1 → 2027-12-31T23:59.

## list-items
`0 1,22-23 * * *`, start 2026-12-18T21:00, 4 → 18 Aralık 22:00, 23:00; 19 Aralık 01:00, 22:00.
`0,0,30 * * * *` → {0, 30}; start 2026-12-18T09:30, 2 → 10:00, 10:30.
'''


def basari(kimlik, case, covers, oracle, ifade, start, count, runs):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"expression": ifade, "start": start, "count": count}, "expected": {"runs": runs}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def G(ifade="0 0 * * *", start="2026-12-18T09:30", count=1):
    return {"expression": ifade, "start": start, "count": count}


S0 = "2026-12-18T00:00"
S930 = "2026-12-18T09:30"

VEKTORLER = [
    basari("ornek", "typical", ["start-exclusive", "weekday-schedule"], "weekday-schedule", "30 9 * * 1-5", S930, 3,
           ["2026-12-21T09:30", "2026-12-22T09:30", "2026-12-23T09:30"]),
    basari("minute-steps", "typical", ["minute-steps"], "minute-steps", "*/15 * * * *", S930, 3,
           ["2026-12-18T09:45", "2026-12-18T10:00", "2026-12-18T10:15"]),
    basari("daily-hour-list", "typical", ["daily-hour-list", "list-items", "start-exclusive"], "daily-hour-list",
           "0 8,12,18 * * *", "2026-12-18T12:00", 4,
           ["2026-12-18T18:00", "2026-12-19T08:00", "2026-12-19T12:00", "2026-12-19T18:00"]),
    basari("monthly-date", "typical", ["monthly-date"], "monthly-date", "0 0 31 * *", S0, 3,
           ["2026-12-31T00:00", "2027-01-31T00:00", "2027-03-31T00:00"]),
    # sınırlar
    basari("count-one", "boundary", ["count-range"], "count-range", "0 12 * * *", S930, 1, ["2026-12-18T12:00"]),
    basari("count-hundred", "boundary", ["count-range", "year-rollover"], "count-range", "* * * * *",
           "2026-12-31T23:00", 100, YUZ_DAKIKA),
    basari("start-exclusive", "boundary", ["start-exclusive"], "start-exclusive", "* * * * *", S930, 2,
           ["2026-12-18T09:31", "2026-12-18T09:32"]),
    basari("ornek-no-match", "boundary", ["no-match"], "no-match", "0 0 30 2 *", "2026-01-01T00:00", 1, []),
    basari("no-match-31", "boundary", ["list-items", "no-match"], "no-match", "0 0 31 4,6,9,11 *",
           "2026-01-01T00:00", 5, []),
    basari("four-hundred-years", "boundary", ["four-hundred-year-window", "leap-february-29"],
           "four-hundred-year-window", "0 0 29 2 *", "2001-01-01T00:00", 100, GUN_400),
    basari("year-9999-last", "boundary", ["year-9999-end"], "year-9999-end", "* * * * *", "9999-12-31T23:58", 5,
           ["9999-12-31T23:59"]),
    basari("year-9999-none", "boundary", ["year-9999-end"], "year-9999-end", "* * * * *", "9999-12-31T23:59", 1, []),
    basari("year-9999-yearly", "boundary", ["year-9999-end"], "year-9999-end", "0 0 1 1 *", "9999-06-01T00:00", 2,
           []),
    basari("year-0001-monday", "boundary", ["year-0001-start"], "year-0001-start", "0 0 * * 1", "0001-01-01T00:00",
           2, ["0001-01-08T00:00", "0001-01-15T00:00"]),
    basari("year-0001-yearly", "boundary", ["year-0001-start"], "year-0001-start", "0 0 1 1 *", "0001-01-01T00:00",
           2, ["0002-01-01T00:00", "0003-01-01T00:00"]),
    # uçlar
    basari("vixie-feb-mondays", "edge", ["vixie-day-or"], "vixie-day-or", "0 0 30 2 1", "2026-01-01T00:00", 4,
           ["2026-02-02T00:00", "2026-02-09T00:00", "2026-02-16T00:00", "2026-02-23T00:00"]),
    basari("vixie-friday-or-13", "edge", ["vixie-day-or"], "vixie-day-or", "0 0 13 * 5", S0, 4,
           ["2026-12-25T00:00", "2027-01-01T00:00", "2027-01-08T00:00", "2027-01-13T00:00"]),
    basari("vixie-range-all-days", "edge", ["vixie-day-or"], "vixie-day-or", "0 0 1-31 * 1", S0, 3,
           ["2026-12-19T00:00", "2026-12-20T00:00", "2026-12-21T00:00"]),
    basari("vixie-dow-0-7", "edge", ["sunday-seven", "vixie-day-or"], "vixie-day-or", "0 0 13 * 0-7", S0, 2,
           ["2026-12-19T00:00", "2026-12-20T00:00"]),
    basari("star-step-dom-and", "edge", ["star-day-and"], "star-day-and", "0 0 */10 * 1", S0, 3,
           ["2026-12-21T00:00", "2027-01-11T00:00", "2027-02-01T00:00"]),
    basari("star-step-dow-and", "edge", ["star-day-and"], "star-day-and", "0 0 13 * */1", S0, 2,
           ["2027-01-13T00:00", "2027-02-13T00:00"]),
    basari("sunday-7", "edge", ["sunday-seven"], "sunday-seven", "0 12 * * 7", S930, 2,
           ["2026-12-20T12:00", "2026-12-27T12:00"]),
    basari("sunday-0", "edge", ["sunday-seven"], "sunday-seven", "0 12 * * 0", S930, 2,
           ["2026-12-20T12:00", "2026-12-27T12:00"]),
    basari("friday-to-sunday", "edge", ["sunday-seven"], "sunday-seven", "0 12 * * 5-7", "2026-12-18T12:00", 4,
           ["2026-12-19T12:00", "2026-12-20T12:00", "2026-12-25T12:00", "2026-12-26T12:00"]),
    basari("range-step-minute", "edge", ["range-step"], "range-step", "10-20/5 * * * *", S930, 4,
           ["2026-12-18T10:10", "2026-12-18T10:15", "2026-12-18T10:20", "2026-12-18T11:10"]),
    basari("range-step-month", "edge", ["range-step"], "range-step", "0 0 1 1-12/3 *", S0, 3,
           ["2027-01-01T00:00", "2027-04-01T00:00", "2027-07-01T00:00"]),
    basari("n-step-minute", "edge", ["n-step"], "n-step", "50/5 * * * *", S930, 3,
           ["2026-12-18T09:50", "2026-12-18T09:55", "2026-12-18T10:50"]),
    basari("n-step-hour", "edge", ["n-step"], "n-step", "0 20/2 * * *", "2026-12-18T21:00", 3,
           ["2026-12-18T22:00", "2026-12-19T20:00", "2026-12-19T22:00"]),
    basari("leading-zero-time", "edge", ["leading-zero"], "leading-zero", "05 07 * * *", S930, 2,
           ["2026-12-19T07:05", "2026-12-20T07:05"]),
    basari("leading-zero-date", "edge", ["leading-zero", "year-rollover"], "leading-zero", "0 0 01 01 *", S930, 1,
           ["2027-01-01T00:00"]),
    basari("leap-next", "edge", ["leap-february-29"], "leap-february-29", "0 0 29 2 *", S0, 3,
           ["2028-02-29T00:00", "2032-02-29T00:00", "2036-02-29T00:00"]),
    basari("leap-century-2100", "edge", ["leap-february-29"], "leap-february-29", "0 0 29 2 *", "2096-03-01T00:00",
           2, ["2104-02-29T00:00", "2108-02-29T00:00"]),
    basari("leap-2000", "edge", ["leap-february-29"], "leap-february-29", "0 0 29 2 *", "1999-03-01T00:00", 1,
           ["2000-02-29T00:00"]),
    basari("leap-start-feb-29", "edge", ["leap-february-29"], "leap-february-29", "* * * * *", "2028-02-29T23:59",
           2, ["2028-03-01T00:00", "2028-03-01T00:01"]),
    basari("year-rollover", "edge", ["year-rollover"], "year-rollover", "59 23 31 12 *", "2026-12-31T23:59", 1,
           ["2027-12-31T23:59"]),
    basari("hour-list-range", "edge", ["list-items"], "list-items", "0 1,22-23 * * *", "2026-12-18T21:00", 4,
           ["2026-12-18T22:00", "2026-12-18T23:00", "2026-12-19T01:00", "2026-12-19T22:00"]),
    basari("duplicate-items", "edge", ["list-items"], "list-items", "0,0,30 * * * *", S930, 2,
           ["2026-12-18T10:00", "2026-12-18T10:30"]),
    # sözleşmedeki geçersizler
    gecersiz("minute-60", G("60 * * * *")),
    gecersiz("four-fields", G("* * * *")),
    gecersiz("step-zero", G("*/0 * * * *")),
    gecersiz("start-feb-30", G(start="2026-02-30T00:00")),
    # ifade sözdizimi
    gecersiz("six-fields", G("* * * * * *")),
    gecersiz("hour-24", G("0 24 * * *")),
    gecersiz("dom-0", G("0 0 0 * *")),
    gecersiz("dom-32", G("0 0 32 * *")),
    gecersiz("month-0", G("0 0 * 0 *")),
    gecersiz("month-13", G("0 0 * 13 *")),
    gecersiz("dow-8", G("0 0 * * 8")),
    gecersiz("range-reversed", G("5-1 * * * *")),
    gecersiz("range-step-zero", G("1-5/0 * * * *")),
    gecersiz("n-step-zero", G("5/0 * * * *")),
    gecersiz("name-dow", G("0 0 * * MON")),
    gecersiz("name-month", G("0 0 * JAN *")),
    gecersiz("macro-daily", G("@daily")),
    gecersiz("last-day-l", G("0 0 L * *")),
    gecersiz("question-mark", G("0 0 ? * *")),
    gecersiz("weekday-w", G("0 0 1W * *")),
    gecersiz("nth-hash", G("0 0 * * 1#2")),
    gecersiz("empty-list-item", G("1,,2 * * * *")),
    gecersiz("trailing-comma", G("1, * * * *")),
    gecersiz("negative-number", G("-1 * * * *")),
    gecersiz("open-range", G("1- * * * *")),
    gecersiz("step-without-base", G("/5 * * * *")),
    gecersiz("step-without-size", G("*/ * * * *")),
    gecersiz("leading-space", G(" 0 0 * * *")),
    gecersiz("trailing-space", G("0 0 * * * ")),
    gecersiz("double-space", G("0  0 * * *")),
    gecersiz("tab-separator", G("0\t0 * * *")),
    gecersiz("empty-expression", G("")),
    # start
    gecersiz("start-feb-29-2027", G(start="2027-02-29T00:00")),
    gecersiz("start-feb-29-1900", G(start="1900-02-29T00:00")),
    gecersiz("start-year-0000", G(start="0000-01-01T00:00")),
    gecersiz("start-month-13", G(start="2026-13-01T00:00")),
    gecersiz("start-day-00", G(start="2026-12-00T00:00")),
    gecersiz("start-hour-24", G(start="2026-12-18T24:00")),
    gecersiz("start-minute-60", G(start="2026-12-18T09:60")),
    gecersiz("start-space", G(start="2026-12-18 09:30")),
    gecersiz("start-seconds", G(start="2026-12-18T09:30:00")),
    gecersiz("start-short-month", G(start="2026-1-05T09:30")),
    gecersiz("start-year-10000", G(start="10000-01-01T00:00")),
    gecersiz("start-number", G(start=202612180930)),
    # count ve alanlar
    gecersiz("count-0", G(count=0)),
    gecersiz("count-101", G(count=101)),
    gecersiz("count-fraction", G(count=2.5)),
    gecersiz("count-string", G(count="3")),
    gecersiz("count-bool", G(count=True)),
    gecersiz("expression-number", G(5)),
    gecersiz("missing-expression", {"start": S930, "count": 1}),
    gecersiz("missing-start", {"expression": "* * * * *", "count": 1}),
    gecersiz("missing-count", {"expression": "* * * * *", "start": S930}),
    gecersiz("extra-field", {**G(), "timezone": "UTC"}),
]
