from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "temperature-excursion-duration"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count threshold excursion events and total minutes outside the limits per group in time-ordered "
            "readings of the shared table. Use it for cold chain and storage temperature reports.")
GOVDE = (
    "Zaman sıralı ölçümlerde, grup başına eşik dışına çıkma olayı sayısını ve eşik dışında geçen toplam dakikayı "
    "hesaplar.\n\n"
    "Girdi: `table`, `group_column`, `time_column`, `value_column`, `lower`, `upper`, `count_column`, "
    "`minutes_column`; `lower` ve `upper`'dan en az biri bulunur; başka alan yoktur.\n\n"
    "- Zaman biçimi `YYYY-MM-DD HH:MM` (takvimde var olan gün, proleptik Gregoryen; saat 00–23, dakika 00–59). "
    "Değerler ve eşikler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır).\n"
    "- Eşik dışı: değer < `lower` ya da değer > `upper` (eşikler dahil değil, eşitlik eşik içidir). İkisi de "
    "verilmişse `lower` ≤ `upper`.\n"
    "- Bir grubun satırları tablodaki sırayla zamanca kesin artan olmalıdır (eşit ya da geri giden zaman → "
    "geçersiz); gruplar araya karışabilir.\n"
    "- Süre: grubun her ölçümü bir sonraki ölçüme kadar geçerli sayılır; eşik dışı bir ölçümden sonraki ölçüme "
    "kadar geçen dakikalar toplanır. Grubun son ölçümü süreye 0 katar.\n"
    "- Olay sayısı: grubun ardışık eşik dışı ölçüm dizilerinin sayısı (son ölçümde başlayan dizi de 1 olaydır).\n"
    "- Çıkış sütunları: `group_column`, `count_column`, `minutes_column`; gruplar ilk görüldükleri sırayla; sayılar "
    "ondalıksız tam sayı metni. Satırsız tablo: satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; yeni yazılacak sütunlar "
    "tabloda yoktur ve birbirinden farklıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
ESIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "group_column", "time_column", "value_column", "count_column", "minutes_column"],
    "anyOf": [{"required": ["lower"]}, {"required": ["upper"]}],
    "description": "Ölçüm tablosu, grup, zaman ve değer sütunları, en az bir eşik ve iki sonuç sütununun adı.",
    "properties": {
        "table": TABLO, "group_column": SUTUN_ADI, "time_column": SUTUN_ADI, "value_column": SUTUN_ADI,
        "lower": ESIK, "upper": ESIK, "count_column": SUTUN_ADI, "minutes_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["both-thresholds", "lower-only", "upper-only"]
SINIRLAR = ["last-measurement-out", "lower-equals-upper", "no-rows", "single-measurement", "threshold-equality",
            "time-strictly-increasing"]
UCLAR = ["calendar-rollover", "event-runs", "interleaved-groups", "long-gap", "negative-zero"]
KAPSAM = {
    "both-thresholds": "2–8 aralığı, iki depo araya karışık; üst ve alt ihlal ayrı olaylar, eşik değerleri içeride.",
    "upper-only": "Yalnız üst eşik (-18): çok soğuk değer ihlal değildir; son ölçümde başlayan olay 0 dakika.",
    "lower-only": "Yalnız alt eşik (2): yüksek değer ihlal değildir.",
    "threshold-equality": "Eşite eşit değer içeride; 8.00000001 ve 1.99999999 dışarıda (1 dakikalık adımlar).",
    "last-measurement-out": "Son ölçüm eşik dışıysa olay sayılır, süreye 0 katar.",
    "single-measurement": "Tek ölçümlü grup: dışarıdaysa 1 olay 0 dakika, içerideyse 0 ve 0.",
    "no-rows": "Satırsız tablo: grup, olay ve dakika sütunları, `rows` boş.",
    "lower-equals-upper": "`lower` = `upper` geçerli, yalnız o değer içeride; `lower` > `upper` INVALID_INPUT.",
    "time-strictly-increasing": "Grup içinde 1 dakika ileri geçerli; eşit ya da geri giden zaman INVALID_INPUT.",
    "calendar-rollover": "Yıl ve ay sonu, artık yılda 29 Şubat, artık olmayan yılda 28 Şubat → 1 Mart geçişleri; "
                         "`2025-02-29` INVALID_INPUT.",
    "event-runs": "Ardışık dışarıdaki ölçümler tek olaydır; araya giren içerideki ölçüm yeni olay başlatır.",
    "interleaved-groups": "Gruplar araya karışır, iki grupta aynı zaman damgası geçerlidir; sıra yalnız grup içinde "
                          "denetlenir.",
    "long-gap": "Günler ve yıllar süren aralık dakikaya çevrilir (365 ve 366 günlük yıl).",
    "negative-zero": "Eşik ve değerde `-0` sıfırdır; `-0.00000001` ve `0.00000001` dışarıdadır.",
}
ORNEK_GECERLI = "both-thresholds"
ORNEK_GECERSIZ = "equal-time-in-group"
OGRETI = ("Her ölçüm, grubundaki bir sonraki ölçüme kadar geçerli sayılır. Eşik dışı bir ölçümün aralığı ihlal "
          "dakikasına eklenir; grubun son ölçümü 0 katar. Ardışık eşik dışı ölçümler tek olaydır. Eşitlik eşik "
          "içidir. Grup içinde zaman kesin artmazsa ya da tek hücre bozuksa bütün girdi reddedilir.")
KAYNAK = ("Süre tanımı: ölçüm bir sonraki ölçüme kadar geçerli (basamak fonksiyonu), soğuk zincir sıcaklık "
          "kayıtlarındaki ihlal süresi hesabının yaygın kullanımı; 2–8 °C aralığı yalnız örnek verisidir. Dakikalar "
          "beceri koşusundan önce elle, ay uzunlukları ve artık yıl kuralıyla hesaplandı; ayrıca yalnız aritmetik "
          "denetimi için CPython `datetime` farkıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Dakika: sonraki ölçümün zamanı − bu ölçümün zamanı, yalnız bu ölçüm eşik dışıysa. Olay: ardışık
eşik dışı ölçüm dizisi. Sütunlar her vektörde depo, zaman, deger; sonuç sütunları olay, dakika.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; sayılar baştaki sıfırsız (`0`, `85`).
- Zaman deseni bütün dizgiye uygulanır: `T` ayracı, saniye, tek basamaklı saat, `24:00`, `10:60`, boş hücre
  INVALID_INPUT. Yıl `0000` sınanmadı.
- Eşik verilmemişse o yönde ihlal yoktur (yalnız `upper` verilince çok düşük değer içeridedir).
- `count_column` ya da `minutes_column` tablodaki herhangi bir sütunla (grup sütunu dahil) aynıysa ya da ikisi
  aynıysa girdi geçersizdir ("yeni yazılacak sütunlar tabloda yoktur ve birbirinden farklıdır").
- Grup hücresi için kural yoktur; yalnız zaman ve değer hücreleri denetlenir.

## both-thresholds
lower 2, upper 8. D1: 10:00 5.0 içeride; 10:15 8.5 dışarıda → 10:30'a 15 dk, olay 1 başlar; 10:30 9.1 dışarıda →
11:00'e 30 dk (aynı olay); 11:00 7.9 içeride; 11:20 1.5 dışarıda → 12:00'ye 40 dk, olay 2; 12:00 2.0 (= lower)
içeride; 12:30 8.0 (= upper) içeride, son. D1: 2 olay, 15 + 30 + 40 = 85 dk.
D2: 10:05 4.0, 10:35 4.2 içeride → 0, 0. Sıra D1, D2 (ilk görülme).

## upper-only
upper -18. F1: 00:00 -20 içeride; 00:30 -17.5 > -18 dışarıda → 01:30'a 60 dk, olay 1; 01:30 -18 eşit, içeride;
02:00 -15 dışarıda, son → olay 2, 0 dk. F1: 2, 60. F2: -25, -30 (alt eşik yok) → 0, 0.

## lower-only
lower 2. G: 08:00 1.9 dışarıda → 08:10'a 10 dk, olay 1; 08:10 50 içeride (üst eşik yok); 08:40 1.99999999
dışarıda → 09:00'a 20 dk, olay 2; 09:00 2 eşit, içeride, son. G: 2, 30.

## threshold-equality
lower 2, upper 8. E: 10:00 2 içeride; 10:01 8 içeride; 10:02 8.00000001 dışarıda → 1 dk; 10:03 1.99999999
dışarıda → 1 dk (aynı olay); 10:04 8.0 içeride, son. E: 1 olay, 2 dk.

## last-measurement-out ve single-measurement
L: 10:00 5 içeride, 10:30 9 dışarıda ve son → 1 olay, 0 dk. M: tek ölçüm 9 dışarıda → 1, 0. N: tek ölçüm 3
içeride → 0, 0. Sıra L, M, N.

## no-rows
Satır yok → sütunlar depo, olay, dakika; rows [].

## lower-equals-upper
lower 5, upper 5. Q: 00:00 5 içeride; 00:10 5.1 dışarıda → 00:20'ye 10 dk, olay 1; 00:20 4.9 dışarıda →
00:40'a 20 dk, aynı olay; 00:40 5.0 içeride; 01:00 5.00000001 dışarıda, son → olay 2, 0 dk. Q: 2, 10 + 20 = 30.
Hemen dışı: lower 5.00000001, upper 5 → INVALID_INPUT.

## time-strictly-increasing
Aynı grupta 10:00 ve 10:01 (1 dakika ileri) geçerli (threshold-equality). Aynı grupta iki kez 10:00 →
INVALID_INPUT. 10:30'dan sonra 10:29 → INVALID_INPUT. Aynı zaman iki ayrı grupta geçerli (interleaved-groups).

## calendar-rollover
Y: 2026-12-31 23:50 9 dışarıda → 2027-01-01 00:10'a 20 dk; 00:10 5 içeride; 2027-01-31 23:30 1 dışarıda →
2027-02-01 00:30'a 60 dk; 00:30 5 içeride. Y: 2 olay, 80 dk.
Z (artık yıl): 2024-02-28 23:00 10 dışarıda → 2024-02-29 01:00'e 120 dk; 2024-02-29 01:00 10 dışarıda →
2024-03-01 00:00'a 23 saat = 1380 dk (aynı olay); 2024-03-01 00:00 5 içeride. Z: 1, 1500.
W (2025 artık değil): 2025-02-28 23:30 10 dışarıda → 2025-03-01 00:30'a 60 dk; 00:30 5 içeride. W: 1, 60.
`2025-02-29 10:00` takvimde yok → INVALID_INPUT.

## event-runs
R, 10 dakika arayla 00:00–01:10: dış, dış, iç, dış, iç, dış, dış, dış(son) (değerler 9, 9, 5, 1, 5, 9, 1, 9).
Olaylar: (1–2), (4), (6–8) → 3. Dakika: 1., 2., 4., 6., 7. ölçüm 10'ar dk, 8. ölçüm 0 → 50.

## interleaved-groups
A 10:00 9 dışarıda; B 10:00 9 dışarıda (aynı zaman, ayrı grup); A 10:20 5 içeride; B 10:05 5 içeride (tablo
sırasında A'nın 10:20'sinden sonra gelir; yalnız grup içi sıra denetlenir). A: 1, 20. B: 1, 5. Sıra A, B.

## long-gap
G: 2026-12-01 00:00 9 dışarıda → 2026-12-04 00:00'a 3 gün = 4320 dk; sonra 5 içeride. G: 1, 4320.
H: 2025-01-01 00:00 9 dışarıda → 2026-01-01 00:00'a 365 gün = 525600 dk; sonra 5. H: 1, 525600.
K: 2024-01-01 00:00 9 dışarıda → 2025-01-01 00:00'a 366 gün = 527040 dk; sonra 5. K: 1, 527040.

## negative-zero
lower -0, upper 0.0 (ikisi de 0; lower ≤ upper). P: 00:00 -0 içeride; 00:05 -0.00000001 dışarıda → 5 dk, olay 1;
00:10 0 içeride; 00:15 0.00000001 dışarıda, son → olay 2, 0 dk. P: 2, 5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["depo", "zaman", "deger"]
SO = ["depo", "olay", "dakika"]


def TED(satirlar, lower="2", upper="8", sutunlar=S3, grup="depo", zaman="zaman", deger="deger", olay="olay",
        dakika="dakika"):
    g = {"table": T(sutunlar, satirlar), "group_column": grup, "time_column": zaman, "value_column": deger,
         "count_column": olay, "minutes_column": dakika}
    if lower is not None:
        g["lower"] = lower
    if upper is not None:
        g["upper"] = upper
    return g


def SONUC(satirlar, sutunlar=SO):
    return {"table": T(sutunlar, satirlar)}


def GUN(grup, gun, olcumler):
    """Aynı gün içinde (saat, değer) ölçümleri."""
    return [[grup, f"{gun} {s}", d] for s, d in olcumler]


def TEK(zaman):
    """Geçersiz vektörler için: geçerli bir satır ve sınanan zaman."""
    return TED([["D", "2026-12-12 09:00", "5"], ["D", zaman, "5"]])


G1 = "2026-12-12"
VEKTORLER = [
    {"id": "both-thresholds", "case": "typical", "covers": ["both-thresholds", "interleaved-groups"],
     "oracle": "both-thresholds",
     "input": TED([["D1", f"{G1} 10:00", "5.0"], ["D2", f"{G1} 10:05", "4.0"], ["D1", f"{G1} 10:15", "8.5"],
                   ["D1", f"{G1} 10:30", "9.1"], ["D2", f"{G1} 10:35", "4.2"], ["D1", f"{G1} 11:00", "7.9"],
                   ["D1", f"{G1} 11:20", "1.5"], ["D1", f"{G1} 12:00", "2.0"], ["D1", f"{G1} 12:30", "8.0"]]),
     "expected": SONUC([["D1", "2", "85"], ["D2", "0", "0"]])},
    {"id": "upper-only", "case": "typical", "covers": ["last-measurement-out", "upper-only"], "oracle": "upper-only",
     "input": TED(GUN("F1", G1, [("00:00", "-20"), ("00:30", "-17.5")]) + GUN("F2", G1, [("00:10", "-25")])
                  + GUN("F1", G1, [("01:30", "-18"), ("02:00", "-15")]) + GUN("F2", G1, [("00:40", "-30")]),
                  lower=None, upper="-18"),
     "expected": SONUC([["F1", "2", "60"], ["F2", "0", "0"]])},
    {"id": "lower-only", "case": "typical", "covers": ["lower-only"], "oracle": "lower-only",
     "input": TED(GUN("G", G1, [("08:00", "1.9"), ("08:10", "50"), ("08:40", "1.99999999"), ("09:00", "2")]),
                  upper=None),
     "expected": SONUC([["G", "2", "30"]])},
    # sınırlar
    {"id": "threshold-equality", "case": "boundary", "covers": ["threshold-equality", "time-strictly-increasing"],
     "oracle": "threshold-equality",
     "input": TED(GUN("E", G1, [("10:00", "2"), ("10:01", "8"), ("10:02", "8.00000001"), ("10:03", "1.99999999"),
                                ("10:04", "8.0")])),
     "expected": SONUC([["E", "1", "2"]])},
    {"id": "last-measurement-out", "case": "boundary", "covers": ["last-measurement-out", "single-measurement"],
     "oracle": "last-measurement-out",
     "input": TED([["L", f"{G1} 10:00", "5"], ["M", f"{G1} 10:00", "9"], ["L", f"{G1} 10:30", "9"],
                   ["N", f"{G1} 11:00", "3"]]),
     "expected": SONUC([["L", "1", "0"], ["M", "1", "0"], ["N", "0", "0"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": TED([]), "expected": SONUC([])},
    {"id": "lower-equals-upper", "case": "boundary", "covers": ["lower-equals-upper"], "oracle": "lower-equals-upper",
     "input": TED(GUN("Q", G1, [("00:00", "5"), ("00:10", "5.1"), ("00:20", "4.9"), ("00:40", "5.0"),
                                ("01:00", "5.00000001")]), lower="5", upper="5"),
     "expected": SONUC([["Q", "2", "30"]])},
    {"id": "lower-above-upper", "case": "invalid", "covers": ["lower-equals-upper"], "oracle": "sozlesme",
     "input": TED(GUN("Q", G1, [("00:00", "5")]), lower="5.00000001", upper="5")},
    {"id": "equal-time-in-group", "case": "invalid", "covers": ["time-strictly-increasing"], "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 10:00", "5"], ["D", "2026-12-12 10:00", "6"]])},
    {"id": "time-goes-back", "case": "invalid", "covers": ["time-strictly-increasing"], "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 10:00", "5"], ["E", "2026-12-12 09:00", "5"], ["D", "2026-12-12 10:30", "5"],
                   ["D", "2026-12-12 10:29", "5"]])},
    # uçlar
    {"id": "calendar-rollover", "case": "edge", "covers": ["calendar-rollover"], "oracle": "calendar-rollover",
     "input": TED([["Y", "2026-12-31 23:50", "9"], ["Y", "2027-01-01 00:10", "5"], ["Y", "2027-01-31 23:30", "1"],
                   ["Y", "2027-02-01 00:30", "5"], ["Z", "2024-02-28 23:00", "10"], ["Z", "2024-02-29 01:00", "10"],
                   ["Z", "2024-03-01 00:00", "5"], ["W", "2025-02-28 23:30", "10"], ["W", "2025-03-01 00:30", "5"]]),
     "expected": SONUC([["Y", "2", "80"], ["Z", "1", "1500"], ["W", "1", "60"]])},
    {"id": "feb-29-nonleap", "case": "invalid", "covers": ["calendar-rollover"], "oracle": "sozlesme",
     "input": TEK("2025-02-29 10:00")},
    {"id": "event-runs", "case": "edge", "covers": ["event-runs"], "oracle": "event-runs",
     "input": TED(GUN("R", G1, [("00:00", "9"), ("00:10", "9"), ("00:20", "5"), ("00:30", "1"), ("00:40", "5"),
                                ("00:50", "9"), ("01:00", "1"), ("01:10", "9")])),
     "expected": SONUC([["R", "3", "50"]])},
    {"id": "interleaved-groups", "case": "edge", "covers": ["interleaved-groups"], "oracle": "interleaved-groups",
     "input": TED([["A", f"{G1} 10:00", "9"], ["B", f"{G1} 10:00", "9"], ["A", f"{G1} 10:20", "5"],
                   ["B", f"{G1} 10:05", "5"]]),
     "expected": SONUC([["A", "1", "20"], ["B", "1", "5"]])},
    {"id": "long-gap", "case": "edge", "covers": ["long-gap"], "oracle": "long-gap",
     "input": TED([["G", "2026-12-01 00:00", "9"], ["G", "2026-12-04 00:00", "5"], ["H", "2025-01-01 00:00", "9"],
                   ["H", "2026-01-01 00:00", "5"], ["K", "2024-01-01 00:00", "9"], ["K", "2025-01-01 00:00", "5"]]),
     "expected": SONUC([["G", "1", "4320"], ["H", "1", "525600"], ["K", "1", "527040"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": TED(GUN("P", G1, [("00:00", "-0"), ("00:05", "-0.00000001"), ("00:10", "0"), ("00:15", "0.00000001")]),
                  lower="-0", upper="0.0"),
     "expected": SONUC([["P", "2", "5"]])},
    # zaman deseni
    {"id": "time-t-separator", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-12-12T10:00")},
    {"id": "time-with-seconds", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-12-12 10:00:00")},
    {"id": "time-hour-24", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-12-12 24:00")},
    {"id": "time-minute-60", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-12-12 10:60")},
    {"id": "time-single-digit-hour", "case": "invalid", "oracle": "sozlesme", "input": TEK("2026-12-12 9:30")},
    {"id": "time-empty", "case": "invalid", "oracle": "sozlesme", "input": TEK("")},
    # değer ve eşik
    {"id": "value-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"], ["D", "2026-12-12 09:10", "5,5"]])},
    {"id": "value-empty", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", ""]])},
    {"id": "no-threshold", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"]], lower=None, upper=None)},
    {"id": "threshold-comma", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"]], lower="2,0")},
    # sütunlar ve şema
    {"id": "count-column-exists", "case": "invalid", "oracle": "sozlesme", "input": TED([], olay="deger")},
    {"id": "count-is-group-column", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"]], olay="depo")},
    {"id": "same-output-columns", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"]], dakika="olay")},
    {"id": "unknown-time-column", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"]], zaman="tarih")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": TED([["D", "2026-12-12 09:00", "5"], ["D", "2026-12-12 09:10"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**TED([]), "unit": "C"}},
]
