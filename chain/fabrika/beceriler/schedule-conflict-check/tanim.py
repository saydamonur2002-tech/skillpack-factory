from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "schedule-conflict-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find every pair of jobs on the same resource whose half-open time intervals overlap, with the overlap "
            "start, end and length in minutes. Use it to check machine or line schedules for double booking.")
GOVDE = (
    "Aynı kaynağa (makine, hat) planlanmış işlerin zaman aralıklarını denetler ve çakışan her iş çiftini bir satır "
    "olarak yazar.\n\n"
    "Girdi: `table`, `resource_column`, `job_column`, `start_column`, `end_column` (dört ad birbirinden farklı); "
    "başka alan yoktur.\n\n"
    "- Zaman biçimi `YYYY-MM-DD HH:MM` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$`); gün takvimde var "
    "olmalı (proleptik Gregoryen, `0001-01-01`–`9999-12-31`); saat 00–23, dakika 00–59. Saat dilimi yoktur. Her "
    "satırda başlangıç < bitiş (sıfır süreli ya da ters iş geçersiz).\n"
    "- Kaynak ve iş hücreleri boş olamaz; iş kimlikleri bütün tabloda birbirinden farklıdır. Eşitlik birebir dizgi "
    "eşitliğidir.\n"
    "- İş aralığı [başlangıç, bitiş) dir. Aynı kaynaktaki a ve b işleri a.başlangıç < b.bitiş ve b.başlangıç < "
    "a.bitiş ise çakışır. Uç uca değme (a.bitiş = b.başlangıç) çakışma değildir. Farklı kaynaklar çakışmaz.\n"
    "- Çıkış sütunları: `resource_column`, `job_a`, `job_b`, `overlap_start`, `overlap_end`, `overlap_minutes`. Her "
    "çakışan çift bir kez yazılır; `job_a` tabloda önce gelen satırın işidir. Satırlar `job_a` satırının tablo "
    "sırası, eşitlikte `job_b` satırının tablo sırasıyla.\n"
    "- `overlap_start` = iki başlangıcın büyüğü, `overlap_end` = iki bitişin küçüğü, girdiyle aynı biçimde; "
    "`overlap_minutes` ondalık metin desenine (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) uyan, ondalıksız, > 0 tam sayı "
    "metni.\n"
    "- Çakışma yoksa ya da tablo satırsızsa altı sütunlu satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: sabit "
    "adların girdi tablosunda bulunması sorun değildir, ama `resource_column` sabit adlardan biriyse girdi "
    "geçersizdir (çıkış sütunları birbirinden farklıdır). Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "resource_column", "job_column", "start_column", "end_column"],
    "description": "Plan tablosu, kaynak, iş, başlangıç ve bitiş sütunlarının adları.",
    "properties": {"table": TABLO, "resource_column": SUTUN_ADI, "job_column": SUTUN_ADI,
                   "start_column": SUTUN_ADI, "end_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-resource", "three-way"]
SINIRLAR = ["calendar-range", "clock-range", "leap-day", "no-conflict", "no-rows", "one-minute", "start-before-end",
            "touching"]
UCLAR = ["contained", "different-resources", "exact-equality", "fixed-name-columns", "identical-intervals",
         "midnight-crossing", "no-timezone", "pair-order", "row-order-not-time", "time-format", "unique-job-ids"]
KAPSAM = {
    "multi-resource": "İki makine, altı iş: içte kalan iş, kısmi çakışma, uç uca değen ve çakışmayan işler.",
    "three-way": "Tek hatta üç işin hepsi birbiriyle çakışır: üç çift.",
    "touching": "Uç uca değen işler (bitiş = başlangıç) çakışmaz.",
    "one-minute": "Bir dakikalık örtüşme (08:59–09:00) yazılır; `overlap_minutes` `1`.",
    "start-before-end": "Bir dakikalık iş geçerli; başlangıç = bitiş ve ters iş INVALID_INPUT.",
    "calendar-range": "`0001-01-01 00:00` ve `9999-12-31 23:59` geçerli; `0000` yılı, 31 Nisan, 13. ay ve 0. gün "
                      "INVALID_INPUT.",
    "clock-range": "`00:00` ve `23:59` geçerli; `24:00` ve `12:60` INVALID_INPUT.",
    "leap-day": "2024-02-29 ve 2000-02-29 var (26 saatlik örtüşme); 2100'de 28 Şubat'tan 1 Mart'a 2 saat; 2023-02-29 "
                "ve 1900-02-29 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütun, `rows` boş; `resource_column` sabit adsa yine INVALID_INPUT.",
    "no-conflict": "Satır var ama çakışma yok: altı sütunlu satırsız sonuç.",
    "contained": "Biri ötekinin içinde kalan işte örtüşme içteki işin kendisidir.",
    "identical-intervals": "Aynı aralıklı iki iş: örtüşme aralığın tamamı.",
    "pair-order": "Satırlar `job_a` satırının tablo sırasıyla; kaynaklar araya karışık yazılır, kaynağa göre "
                  "gruplanmaz.",
    "row-order-not-time": "`job_a` tabloda önce gelen iştir, önce başlayan değil.",
    "midnight-crossing": "Yıl dönümünü aşan iş ve örtüşme (2026-12-31 → 2027-01-01).",
    "no-timezone": "29 Mart 2026 yaz saati geçişi yoktur: 30 saatlik örtüşme 1800 dakikadır.",
    "different-resources": "Farklı kaynaklarda aynı saatteki işler çakışmaz.",
    "exact-equality": "`M1`, `m1`, `M1 ` ayrı kaynaklardır; `J4` ve `j4` ayrı iş kimlikleridir.",
    "fixed-name-columns": "İş, başlangıç, bitiş sütunları `job_a`, `overlap_start`, `overlap_end` adını taşıyabilir; "
                          "`resource_column` sabit adsa INVALID_INPUT.",
    "unique-job-ids": "Aynı iş kimliği farklı kaynaklarda da olsa INVALID_INPUT.",
    "time-format": "`T` ayracı, sıfırsız ay ya da saat, saniyeli zaman INVALID_INPUT.",
}
ORNEK_GECERLI = "multi-resource"
ORNEK_GECERSIZ = "zero-duration"
OGRETI = ("Her iş yarı açık bir aralıktır: başlangıç dahil, bitiş hariç. Aynı kaynaktaki iki iş, her biri ötekinin "
          "bitişinden önce başlıyorsa çakışır; uç uca değme çakışma değildir. Örtüşme büyük başlangıçtan küçük "
          "bitişe kadardır ve dakika olarak sayılır. Saat dilimi ve yaz saati yoktur; takvim proleptik Gregoryen'dir.")
KAYNAK = ("Aralık kesişimi: yarı açık aralıklar için Allen aralık cebiri (Allen, 1983, Maintaining knowledge about "
          "temporal intervals) 'overlaps/during/equals' ilişkileri; takvim kuralı proleptik Gregoryen (ISO 8601). "
          "Beklenen satırlar beceri koşusundan önce elle bulundu; gün ve dakika sayıları yalnız aritmetik denetimi "
          "için ayrıca Python `datetime` farkıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: aynı kaynaktaki her iş çifti için başlangıç ve bitişler karşılaştırıldı; örtüşme = [büyük başlangıç,
küçük bitiş), dakika = saat farkı × 60 + dakika farkı. Sütunlar (aksi yazılmadıkça) makine, is, bas, bit; çıkış
makine, job_a, job_b, overlap_start, overlap_end, overlap_minutes.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; `overlap_minutes` baştaki sıfırsız tam sayı metni.
- Vektörlerde adı geçmeyen başka sütun yoktur; böyle sütunların hücrelerinin denetlenip denetlenmediği sınanmadı.

## multi-resource
Gün 2026-03-02. Satırlar: 1 M1 J1 08:00–12:00; 2 M2 J2 08:00–10:00; 3 M1 J3 11:30–14:00; 4 M2 J4 10:00–11:00;
5 M1 J5 09:00–09:45; 6 M2 J6 10:30–12:15.
M1: J1–J3 11:30–12:00 → 30; J1–J5 J5 J1'in içinde → 09:00–09:45 → 45; J3–J5 09:45 ≤ 11:30 → yok.
M2: J2–J4 uç uca (10:00) → yok; J2–J6 → yok; J4–J6 10:30–11:00 → 30.
Sıra: J1 (satır 1) ile J3 (3), J5 (5); sonra J4 (4) ile J6 (6).

## three-way
Gün 2026-04-15, HAT-1: A 08:00–12:00, B 09:00–10:00, C 09:30–11:00. A–B 09:00–10:00 60; A–C 09:30–11:00 90;
B–C 09:30–10:00 30.

## touching
Gün 2026-03-03, M1: A 08:00–09:00, B 09:00–10:00, C 07:00–08:00. A–B ve A–C uç uca, B–C ayrık → rows [].

## one-minute
Gün 2026-03-04, M1: A 08:00–09:00, B 08:59–10:00 → 08:59–09:00, 1 dakika.

## start-before-end
Gün 2026-03-05, M1: A 08:00–08:01, B 08:00–08:01 (her biri 1 dakika, aynı aralık) → 08:00–08:01, 1.
A 08:00–08:00 (sıfır süre) ve A 09:00–08:00 (ters) → INVALID_INPUT.

## calendar-range
R: A ve B `0001-01-01 00:00`–`9999-12-31 23:59`. 0001-01-01'den 9999-01-01'e 9998 yıl: 9998 × 365 = 3649270 gün;
artık yıllar 1–9998: ⌊9998/4⌋ − ⌊9998/100⌋ + ⌊9998/400⌋ = 2499 − 99 + 24 = 2424 → 3651694 gün. 9999 artık değil,
1 Ocak'tan 31 Aralık'a 364 gün → 3652058 gün. 3652058 × 1440 = 5258963520; + 23 × 60 + 59 = 1439 → 5258964959.
`0000-12-31 23:59`, `2026-04-31 08:00`, `2026-13-01 08:00`, `2026-01-00 08:00` → INVALID_INPUT.

## clock-range
M1: A 2026-05-01 00:00–2026-05-01 23:59; B 2026-05-01 23:00–2026-05-02 00:00 → 2026-05-01 23:00–23:59, 59.
`24:00` ve `12:60` → INVALID_INPUT.

## leap-day
L: A 2024-02-28 23:00–2024-03-01 01:00, B 2024-02-28 00:00–2024-03-02 00:00 → 2024-02-28 23:00–2024-03-01 01:00:
1 saat (28 Şubat) + 24 saat (29 Şubat) + 1 saat = 26 saat = 1560.
Y: C 2100-02-28 23:00–2100-03-01 01:00, D 2100-02-28 22:00–2100-03-02 00:00 → C'nin aralığı, 2100 artık değil →
2 saat = 120.
Z: E 2000-02-29 10:00–12:00, F 2000-02-29 11:00–2000-03-01 00:00 → 11:00–12:00, 60 (2000 artık yıl).
`2023-02-29 08:00` ve `1900-02-29 08:00` → INVALID_INPUT.

## no-rows
Satır yok → makine, job_a, job_b, overlap_start, overlap_end, overlap_minutes; rows []. Satırsız tabloda
`resource_column` = `job_a` → INVALID_INPUT.

## no-conflict
Gün 2026-03-06: M1 A 08:00–10:00, M2 B 08:00–10:00, M3 C 09:00–11:00 → kaynaklar farklı, rows [].

## pair-order
Gün 2026-06-02. Satırlar: 1 R1 P1 08:00–10:00; 2 R2 Q1 08:00–09:00; 3 R1 P2 09:00–11:00; 4 R2 Q2 08:30–09:30;
5 R1 P3 09:30–09:40.
R1: P1–P2 09:00–10:00 60; P1–P3 09:30–09:40 10; P2–P3 09:30–09:40 10. R2: Q1–Q2 08:30–09:00 30.
Sıra job_a satırı: P1 (1) ile P2, P3; Q1 (2) ile Q2; P2 (3) ile P3 → P1P2, P1P3, Q1Q2, P2P3.

## row-order-not-time
Gün 2026-06-01, R: satır 1 X1 10:00–11:00, satır 2 X2 09:00–10:30 → job_a X1, job_b X2, 10:00–10:30, 30.

## midnight-crossing
R: A 2026-12-31 23:00–2027-01-01 01:00; B 2027-01-01 00:30–02:00 → 2027-01-01 00:30–01:00, 30.

## no-timezone
R: A 2026-03-28 22:00–2026-03-30 06:00; B 2026-03-29 00:00–2026-03-31 00:00 → 2026-03-29 00:00–2026-03-30 06:00 =
24 + 6 = 30 saat = 1800 (yaz saati uygulansaydı 1740).

## exact-equality
Gün 2026-07-01: M1 J1 08:00–10:00; m1 J2 08:00–10:00; `M1 ` J3 08:00–10:00; M2 J4 08:00–10:00; M2 j4 09:00–11:00.
M1, m1, `M1 ` ayrı kaynaklar → çift yok. M2: J4–j4 09:00–10:00, 60.

## fixed-name-columns
Sütunlar kaynak, job_a (iş), overlap_start (başlangıç), overlap_end (bitiş). Gün 2026-08-03, K: X 08:00–09:00,
Y 08:30–09:30 → çıkış sütunları kaynak, job_a, job_b, overlap_start, overlap_end, overlap_minutes; K X Y 08:30–09:00,
30. `resource_column` = `overlap_minutes` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["makine", "is", "bas", "bit"]
SABIT = ["job_a", "job_b", "overlap_start", "overlap_end", "overlap_minutes"]


def SC(satirlar, sutunlar=S4, kaynak="makine", is_="is", bas="bas", bit="bit"):
    return {"table": T(sutunlar, [list(s) for s in satirlar]), "resource_column": kaynak, "job_column": is_,
            "start_column": bas, "end_column": bit}


def SONUC(satirlar, ad="makine"):
    return {"table": T([ad] + SABIT, [list(s) for s in satirlar])}


def G(gun, *isler):
    """Aynı gündeki işler: (kaynak, iş, HH:MM, HH:MM)."""
    return [(k, j, f"{gun} {b}", f"{gun} {e}") for k, j, b, e in isler]


D1 = "2026-03-02"
COKLU = G(D1, ("M1", "J1", "08:00", "12:00"), ("M2", "J2", "08:00", "10:00"), ("M1", "J3", "11:30", "14:00"),
          ("M2", "J4", "10:00", "11:00"), ("M1", "J5", "09:00", "09:45"), ("M2", "J6", "10:30", "12:15"))
D2 = "2026-06-02"
SIRA = G(D2, ("R1", "P1", "08:00", "10:00"), ("R2", "Q1", "08:00", "09:00"), ("R1", "P2", "09:00", "11:00"),
         ("R2", "Q2", "08:30", "09:30"), ("R1", "P3", "09:30", "09:40"))
UC = "0001-01-01 00:00", "9999-12-31 23:59"


def TEK(bas, bit):
    """Geçerli bir iş yanında tek bozuk zamanlı iş."""
    return SC([("M1", "A", "2026-03-05 08:00", "2026-03-05 09:00"), ("M1", "B", bas, bit)])


VEKTORLER = [
    {"id": "multi-resource", "case": "typical", "covers": ["contained", "multi-resource", "touching"],
     "oracle": "multi-resource", "input": SC(COKLU),
     "expected": SONUC([("M1", "J1", "J3", f"{D1} 11:30", f"{D1} 12:00", "30"),
                        ("M1", "J1", "J5", f"{D1} 09:00", f"{D1} 09:45", "45"),
                        ("M2", "J4", "J6", f"{D1} 10:30", f"{D1} 11:00", "30")])},
    {"id": "three-way", "case": "typical", "covers": ["contained", "three-way"], "oracle": "three-way",
     "input": SC(G("2026-04-15", ("HAT-1", "A", "08:00", "12:00"), ("HAT-1", "B", "09:00", "10:00"),
                   ("HAT-1", "C", "09:30", "11:00"))),
     "expected": SONUC([("HAT-1", "A", "B", "2026-04-15 09:00", "2026-04-15 10:00", "60"),
                        ("HAT-1", "A", "C", "2026-04-15 09:30", "2026-04-15 11:00", "90"),
                        ("HAT-1", "B", "C", "2026-04-15 09:30", "2026-04-15 10:00", "30")])},
    # sınırlar
    {"id": "touching", "case": "boundary", "covers": ["no-conflict", "touching"], "oracle": "touching",
     "input": SC(G("2026-03-03", ("M1", "A", "08:00", "09:00"), ("M1", "B", "09:00", "10:00"),
                   ("M1", "C", "07:00", "08:00"))),
     "expected": SONUC([])},
    {"id": "one-minute", "case": "boundary", "covers": ["one-minute"], "oracle": "one-minute",
     "input": SC(G("2026-03-04", ("M1", "A", "08:00", "09:00"), ("M1", "B", "08:59", "10:00"))),
     "expected": SONUC([("M1", "A", "B", "2026-03-04 08:59", "2026-03-04 09:00", "1")])},
    {"id": "one-minute-jobs", "case": "boundary", "covers": ["identical-intervals", "one-minute", "start-before-end"],
     "oracle": "start-before-end",
     "input": SC(G("2026-03-05", ("M1", "A", "08:00", "08:01"), ("M1", "B", "08:00", "08:01"))),
     "expected": SONUC([("M1", "A", "B", "2026-03-05 08:00", "2026-03-05 08:01", "1")])},
    {"id": "zero-duration", "case": "invalid", "covers": ["start-before-end"], "oracle": "sozlesme",
     "input": TEK("2026-03-05 10:00", "2026-03-05 10:00")},
    {"id": "reversed-job", "case": "invalid", "covers": ["start-before-end"], "oracle": "sozlesme",
     "input": TEK("2026-03-05 09:00", "2026-03-05 08:00")},
    {"id": "calendar-extremes", "case": "boundary", "covers": ["calendar-range", "identical-intervals"],
     "oracle": "calendar-range", "input": SC([("R", "A") + UC, ("R", "B") + UC]),
     "expected": SONUC([("R", "A", "B") + UC + ("5258964959",)])},
    {"id": "year-zero", "case": "invalid", "covers": ["calendar-range"], "oracle": "sozlesme",
     "input": TEK("0000-12-31 23:59", "2026-03-05 08:00")},
    {"id": "april-31", "case": "invalid", "covers": ["calendar-range"], "oracle": "sozlesme",
     "input": TEK("2026-04-30 08:00", "2026-04-31 08:00")},
    {"id": "month-13", "case": "invalid", "covers": ["calendar-range"], "oracle": "sozlesme",
     "input": TEK("2026-12-31 08:00", "2026-13-01 08:00")},
    {"id": "day-zero", "case": "invalid", "covers": ["calendar-range"], "oracle": "sozlesme",
     "input": TEK("2026-01-00 08:00", "2026-01-01 08:00")},
    {"id": "clock-extremes", "case": "boundary", "covers": ["clock-range", "midnight-crossing"],
     "oracle": "clock-range",
     "input": SC([("M1", "A", "2026-05-01 00:00", "2026-05-01 23:59"),
                  ("M1", "B", "2026-05-01 23:00", "2026-05-02 00:00")]),
     "expected": SONUC([("M1", "A", "B", "2026-05-01 23:00", "2026-05-01 23:59", "59")])},
    {"id": "hour-24", "case": "invalid", "covers": ["clock-range"], "oracle": "sozlesme",
     "input": TEK("2026-03-05 10:00", "2026-03-05 24:00")},
    {"id": "minute-60", "case": "invalid", "covers": ["clock-range"], "oracle": "sozlesme",
     "input": TEK("2026-03-05 12:60", "2026-03-05 14:00")},
    {"id": "leap-day", "case": "boundary", "covers": ["leap-day"], "oracle": "leap-day",
     "input": SC([("L", "A", "2024-02-28 23:00", "2024-03-01 01:00"), ("L", "B", "2024-02-28 00:00", "2024-03-02 00:00"),
                  ("Y", "C", "2100-02-28 23:00", "2100-03-01 01:00"), ("Y", "D", "2100-02-28 22:00", "2100-03-02 00:00"),
                  ("Z", "E", "2000-02-29 10:00", "2000-02-29 12:00"),
                  ("Z", "F", "2000-02-29 11:00", "2000-03-01 00:00")]),
     "expected": SONUC([("L", "A", "B", "2024-02-28 23:00", "2024-03-01 01:00", "1560"),
                        ("Y", "C", "D", "2100-02-28 23:00", "2100-03-01 01:00", "120"),
                        ("Z", "E", "F", "2000-02-29 11:00", "2000-02-29 12:00", "60")])},
    {"id": "feb-29-2023", "case": "invalid", "covers": ["leap-day"], "oracle": "sozlesme",
     "input": TEK("2023-02-29 08:00", "2023-03-01 08:00")},
    {"id": "feb-29-1900", "case": "invalid", "covers": ["leap-day"], "oracle": "sozlesme",
     "input": TEK("1900-02-28 08:00", "1900-02-29 08:00")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SC([]), "expected": SONUC([])},
    {"id": "no-rows-fixed-resource", "case": "invalid", "covers": ["fixed-name-columns", "no-rows"],
     "oracle": "sozlesme", "input": SC([], sutunlar=["job_a", "is", "bas", "bit"], kaynak="job_a")},
    {"id": "no-conflict", "case": "boundary", "covers": ["different-resources", "no-conflict"],
     "oracle": "no-conflict",
     "input": SC(G("2026-03-06", ("M1", "A", "08:00", "10:00"), ("M2", "B", "08:00", "10:00"),
                   ("M3", "C", "09:00", "11:00"))),
     "expected": SONUC([])},
    # uçlar
    {"id": "pair-order", "case": "edge", "covers": ["pair-order"], "oracle": "pair-order", "input": SC(SIRA),
     "expected": SONUC([("R1", "P1", "P2", f"{D2} 09:00", f"{D2} 10:00", "60"),
                        ("R1", "P1", "P3", f"{D2} 09:30", f"{D2} 09:40", "10"),
                        ("R2", "Q1", "Q2", f"{D2} 08:30", f"{D2} 09:00", "30"),
                        ("R1", "P2", "P3", f"{D2} 09:30", f"{D2} 09:40", "10")])},
    {"id": "row-order-not-time", "case": "edge", "covers": ["row-order-not-time"], "oracle": "row-order-not-time",
     "input": SC(G("2026-06-01", ("R", "X1", "10:00", "11:00"), ("R", "X2", "09:00", "10:30"))),
     "expected": SONUC([("R", "X1", "X2", "2026-06-01 10:00", "2026-06-01 10:30", "30")])},
    {"id": "midnight-crossing", "case": "edge", "covers": ["midnight-crossing"], "oracle": "midnight-crossing",
     "input": SC([("R", "A", "2026-12-31 23:00", "2027-01-01 01:00"), ("R", "B", "2027-01-01 00:30", "2027-01-01 02:00")]),
     "expected": SONUC([("R", "A", "B", "2027-01-01 00:30", "2027-01-01 01:00", "30")])},
    {"id": "no-timezone", "case": "edge", "covers": ["no-timezone"], "oracle": "no-timezone",
     "input": SC([("R", "A", "2026-03-28 22:00", "2026-03-30 06:00"), ("R", "B", "2026-03-29 00:00", "2026-03-31 00:00")]),
     "expected": SONUC([("R", "A", "B", "2026-03-29 00:00", "2026-03-30 06:00", "1800")])},
    {"id": "exact-equality", "case": "edge", "covers": ["different-resources", "exact-equality"],
     "oracle": "exact-equality",
     "input": SC(G("2026-07-01", ("M1", "J1", "08:00", "10:00"), ("m1", "J2", "08:00", "10:00"),
                   ("M1 ", "J3", "08:00", "10:00"), ("M2", "J4", "08:00", "10:00"), ("M2", "j4", "09:00", "11:00"))),
     "expected": SONUC([("M2", "J4", "j4", "2026-07-01 09:00", "2026-07-01 10:00", "60")])},
    {"id": "fixed-name-columns", "case": "edge", "covers": ["fixed-name-columns"], "oracle": "fixed-name-columns",
     "input": SC(G("2026-08-03", ("K", "X", "08:00", "09:00"), ("K", "Y", "08:30", "09:30")),
                 sutunlar=["kaynak", "job_a", "overlap_start", "overlap_end"], kaynak="kaynak", is_="job_a",
                 bas="overlap_start", bit="overlap_end"),
     "expected": SONUC([("K", "X", "Y", "2026-08-03 08:30", "2026-08-03 09:00", "30")], ad="kaynak")},
    {"id": "resource-column-fixed-name", "case": "invalid", "covers": ["fixed-name-columns"], "oracle": "sozlesme",
     "input": SC(G("2026-08-03", ("K", "X", "08:00", "09:00")), sutunlar=["overlap_minutes", "is", "bas", "bit"],
                 kaynak="overlap_minutes")},
    {"id": "duplicate-job-id", "case": "invalid", "covers": ["unique-job-ids"], "oracle": "sozlesme",
     "input": SC(G("2026-03-07", ("M1", "J1", "08:00", "09:00"), ("M2", "J1", "10:00", "11:00")))},
    {"id": "time-t-separator", "case": "invalid", "covers": ["time-format"], "oracle": "sozlesme",
     "input": TEK("2026-03-05T10:00", "2026-03-05 11:00")},
    {"id": "time-unpadded", "case": "invalid", "covers": ["time-format"], "oracle": "sozlesme",
     "input": TEK("2026-03-05 8:00", "2026-03-05 11:00")},
    {"id": "time-seconds", "case": "invalid", "covers": ["time-format"], "oracle": "sozlesme",
     "input": TEK("2026-03-05 10:00", "2026-03-05 11:00:00")},
    # geçersiz
    {"id": "empty-resource", "case": "invalid", "oracle": "sozlesme",
     "input": SC(G("2026-03-07", ("M1", "J1", "08:00", "09:00"), ("", "J2", "10:00", "11:00")))},
    {"id": "empty-job", "case": "invalid", "oracle": "sozlesme",
     "input": SC(G("2026-03-07", ("M1", "J1", "08:00", "09:00"), ("M1", "", "10:00", "11:00")))},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": SC(G("2026-03-07", ("M1", "J1", "08:00", "09:00")), bit="bas")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": SC(G("2026-03-07", ("M1", "J1", "08:00", "09:00")), is_="siparis")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": SC([("M1", "J1", "2026-03-07 08:00", "2026-03-07 09:00"), ("M1", "J2", "2026-03-07 10:00")])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in SC([]).items() if k != "end_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**SC([]), "timezone": "UTC"}},
]
