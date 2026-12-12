from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "oee-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute OEE (availability, performance, quality and their product) as percentages for each row of the "
            "shared table. Use it for production line or machine efficiency reports.")
GOVDE = (
    "Her satır için OEE bileşenlerini hesaplar ve dört yeni sütunu bu sırayla tablonun sonuna ekler: "
    "kullanılabilirlik, performans, kalite, OEE. Sütun adları `columns` (girdi) ve `output_columns` (çıktı) ile "
    "verilir.\n\n"
    "Formüller ve birimler: planlı süre ve çalışma süresi dakika, ideal çevrim süresi saniye/adet, adetler tam "
    "sayı.\n\n"
    "- Kullanılabilirlik = çalışma_dk / planlı_dk\n"
    "- Performans = ideal_çevrim_sn × toplam_adet / (çalışma_dk × 60)\n"
    "- Kalite = sağlam_adet / toplam_adet\n"
    "- OEE = kullanılabilirlik × performans × kalite\n\n"
    "Her oran kesin kesirle hesaplanır, yüzdeye çevrilir ve 2 kesir basamağına yarım yukarı yuvarlanır (`72.92`). "
    "OEE yuvarlanmış bileşenlerden değil kesin oranlardan hesaplanır.\n\n"
    "Önkoşullar (her satır): 0 < çalışma ≤ planlı; ideal çevrim > 0; toplam adet > 0 ve tam sayı; 0 ≤ sağlam ≤ "
    "toplam, tam sayı; performans %100'ü aşamaz (ideal_çevrim × toplam ≤ çalışma × 60). Bir satır uymazsa bütün "
    "girdi INVALID_INPUT olur. Çıktı adları birbirinden ve tablodaki adlardan farklıdır.")
_GIRDI_ADLARI = ["planned_minutes", "run_minutes", "ideal_cycle_seconds", "total_count", "good_count"]
_CIKTI_ADLARI = ["availability", "performance", "quality", "oee"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "columns", "output_columns"],
    "description": "Tablo, OEE girdilerinin sütun adları ve dört çıktı sütununun adları.",
    "properties": {
        "table": TABLO,
        "columns": {"type": "object", "additionalProperties": False, "required": _GIRDI_ADLARI,
                    "properties": {ad: SUTUN_ADI for ad in _GIRDI_ADLARI}},
        "output_columns": {"type": "object", "additionalProperties": False, "required": _CIKTI_ADLARI,
                           "properties": {ad: SUTUN_ADI for ad in _CIKTI_ADLARI}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["line-rows"]
SINIRLAR = ["full-efficiency", "no-rows", "performance-limit", "zero-good"]
UCLAR = ["half-up-rounding"]
KAPSAM = {
    "line-rows": "Hat başına bir satır, dakika ve adet değerleri.",
    "full-efficiency": "Kayıpsız satır: dört değer de `100.00`.",
    "performance-limit": "Performans tam %100 geçerli; bir adet fazlası INVALID_INPUT.",
    "zero-good": "Sağlam adet 0: kalite ve OEE `0.00`.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir.",
    "half-up-rounding": "Tam yarıdaki yüzde yukarı yuvarlanır (12.345 → 12.35); ondalık dakika kabul edilir.",
}
ORNEK_GECERLI = "line-rows"
ORNEK_GECERSIZ = "run-over-planned"
OGRETI = ("OEE = kullanılabilirlik × performans × kalite. Bileşenler ve OEE kesin oranlardan bir kez yuvarlanır. "
          "Veride çelişki varsa (çalışma planlıdan uzun, sağlam toplamdan çok, performans %100'ün üstünde) sonuç "
          "üretilmez, girdi reddedilir.")
KAYNAK = ("OEE tanımı: Nakajima, TPM (1988) ve yaygın OEE kullanımı; yüzde gösterimi bu paketin sözleşmesidir. "
          "Hesap: CPython standart kütüphanesi `fractions` (kesin kesir), ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Satır biçimi: planlı_dk, çalışma_dk, çevrim_sn, toplam, sağlam. Yüzdeler 2 kesir, yarım yukarı.

## line-rows
H1 480, 420, 30, 720, 700: A = 420/480 = 0.875 → 87.50; P = 30×720/(420×60) = 21600/25200 = 0.857142… → 85.71;
Q = 700/720 = 0.972222… → 97.22; OEE = 0.875 × 0.857142… × 0.972222… = 21000/28800 = 0.729166… → 72.92.
H2 480, 360, 20, 1000, 950: A = 360/480 = 0.75 → 75.00; P = 20000/21600 = 0.925925… → 92.59;
Q = 950/1000 = 0.95 → 95.00; OEE = 19000/28800 = 0.659722… → 65.97.

## full-efficiency
450, 450, 45, 600, 600: A = 1, P = 27000/27000 = 1, Q = 1, OEE = 1 → 100.00 dördü de.

## performance-limit
480, 400, 40, 600, 540: A = 400/480 = 0.833333… → 83.33; P = 24000/24000 = 1 → 100.00; Q = 540/600 = 0.9 → 90.00;
OEE = 21600/28800 = 0.75 → 75.00. Toplam 601 olursa P = 24040/24000 > 1 → INVALID_INPUT.

## zero-good
480, 420, 30, 720, 0: A 87.50, P 85.71, Q = 0 → 0.00, OEE 0.00.

## no-rows
columns: tablonun altı sütunu, ardından kullanilabilirlik, performans, kalite, oee; rows [].

## half-up-rounding
2000, 246.9, 1, 14814, 14814: A = 246.9/2000 = 0.12345 → 12.345 → 12.35 (yarım yukarı); P = 14814/(246.9×60) =
14814/14814 = 1 → 100.00; Q = 1 → 100.00; OEE = 0.12345 → 12.35.
"""

SUTUNLAR = ["hat", "planlanan_dk", "calisma_dk", "cevrim_sn", "toplam_adet", "saglam_adet"]
GIRDI = dict(zip(_GIRDI_ADLARI, SUTUNLAR[1:]))
CIKTI = {"availability": "kullanilabilirlik", "performance": "performans", "quality": "kalite", "oee": "oee"}
YENI = SUTUNLAR + ["kullanilabilirlik", "performans", "kalite", "oee"]
OEE = lambda satirlar, girdi=GIRDI, cikti=CIKTI: {  # noqa: E731
    "table": {"columns": SUTUNLAR, "rows": satirlar}, "columns": girdi, "output_columns": cikti}
SONUC = lambda satirlar: {"table": {"columns": YENI, "rows": satirlar}}  # noqa: E731
VEKTORLER = [
    {"id": "line-rows", "case": "typical", "covers": ["line-rows"], "oracle": "line-rows",
     "input": OEE([["H1", "480", "420", "30", "720", "700"], ["H2", "480", "360", "20", "1000", "950"]]),
     "expected": SONUC([["H1", "480", "420", "30", "720", "700", "87.50", "85.71", "97.22", "72.92"],
                        ["H2", "480", "360", "20", "1000", "950", "75.00", "92.59", "95.00", "65.97"]])},
    {"id": "full-efficiency", "case": "boundary", "covers": ["full-efficiency"], "oracle": "full-efficiency",
     "input": OEE([["H1", "450", "450", "45", "600", "600"]]),
     "expected": SONUC([["H1", "450", "450", "45", "600", "600", "100.00", "100.00", "100.00", "100.00"]])},
    {"id": "performance-limit", "case": "boundary", "covers": ["performance-limit"], "oracle": "performance-limit",
     "input": OEE([["H1", "480", "400", "40", "600", "540"]]),
     "expected": SONUC([["H1", "480", "400", "40", "600", "540", "83.33", "100.00", "90.00", "75.00"]])},
    {"id": "performance-over", "case": "invalid", "covers": ["performance-limit"], "oracle": "sozlesme",
     "input": OEE([["H1", "480", "400", "40", "601", "540"]])},
    {"id": "zero-good", "case": "boundary", "covers": ["zero-good"], "oracle": "zero-good",
     "input": OEE([["H1", "480", "420", "30", "720", "0"]]),
     "expected": SONUC([["H1", "480", "420", "30", "720", "0", "87.50", "85.71", "0.00", "0.00"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": OEE([]), "expected": SONUC([])},
    {"id": "half-up-rounding", "case": "edge", "covers": ["half-up-rounding"], "oracle": "half-up-rounding",
     "input": OEE([["H1", "2000", "246.9", "1", "14814", "14814"]]),
     "expected": SONUC([["H1", "2000", "246.9", "1", "14814", "14814", "12.35", "100.00", "100.00", "12.35"]])},
    {"id": "run-over-planned", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([["H1", "480", "500", "30", "720", "700"]])},
    {"id": "good-over-total", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([["H1", "480", "420", "30", "720", "721"]])},
    {"id": "zero-total", "case": "invalid", "oracle": "sozlesme", "input": OEE([["H1", "480", "420", "30", "0", "0"]])},
    {"id": "zero-cycle", "case": "invalid", "oracle": "sozlesme", "input": OEE([["H1", "480", "420", "0", "720", "700"]])},
    {"id": "fractional-count", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([["H1", "480", "420", "30", "720.5", "700"]])},
    {"id": "not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([["H1", "480", "7 saat", "30", "720", "700"]])},
    {"id": "same-output-names", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([], cikti={**CIKTI, "oee": "kalite"})},
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([], cikti={**CIKTI, "oee": "hat"})},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": OEE([], girdi={**GIRDI, "good_count": "fire"})},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**OEE([]), "decimals": 2}},
]
