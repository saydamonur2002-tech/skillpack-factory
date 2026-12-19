from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "overtime-hours"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split each weekly hours value into normal hours min(hours, limit) and overtime hours max(0, hours - "
            "limit) against a given weekly limit, exactly and unrounded. Use it for timesheet overtime tables.")
GOVDE = (
    "Her satırda haftalık çalışılan saati, istekte verilen haftalık sınırla karşılaştırarak normal saati "
    "(min(saat, sınır)) ve sınırı aşan fazla mesai saatini (max(0, saat − sınır)) hesaplar ve `normal_hours` ile "
    "`overtime_hours` sütunlarını bu sırayla tablonun sonuna ekler. Bir satır bir çalışanın bir haftasıdır. "
    "Katsayı ve ücret hesabı, günlük saatten haftalık toplam üretme, günlük sınır, gece ve tatil çalışması yoktur. "
    "Haftalık sınır gömülü değildir; girdidir.\n\n"
    "Girdi: `table`, `hours_column` ve `weekly_limit` (ondalık metin); üç alan zorunlu, başka alan yok (`decimals` "
    "alanı yoktur).\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerlidir). Boş hücre, boşluk, `+`, `.5`, `5.`, virgül, `07:30`, `%` ve üslü gösterim geçersizdir; saat "
    "saat cinsinden ondalıktır (`7.5` = 7 saat 30 dakika).\n"
    "- `weekly_limit` (S) > 0 (`0`, `-0` ve negatif geçersiz; satır olmasa da doğrulanır). Saat (h) ≥ 0 (`0` ve `-0` "
    "geçerli). Haftanın 168 saati denetlenmez.\n"
    "- Hesap kesindir ve yuvarlama yoktur: normal = min(h, S), fazla mesai = max(0, h − S), sayısal değerle "
    "(`45.0` = `45`); her satırda normal + fazla mesai = h.\n"
    "- Yazım en kısa biçimdir: sondaki kesir sıfırları ve boş kalan nokta atılır, tam kısımda baştaki sıfırlar "
    "atılır, `-0` yazılmaz (`45.50` → `45.5`, `40.0` → `40`, `007.25` → `7.25`, `-0` → `0`); sıfır fazla mesai `0`.\n"
    "- Girdi sütunları, satırları ve hücreleri aynen kalır; adı geçmeyen sütunlar denetlenmez; aynı değerli "
    "satırlar ayrı işlenir. Sütun adları birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma yok). Tabloda "
    "`normal_hours` ya da `overtime_hours` adlı sütun varsa girdi geçersizdir. Satırsız tablo: `weekly_limit` ve "
    "adlar doğrulanır, yalnız iki ad eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; `hours_column` tabloda vardır. Kurala uymayan tek bir hücre ya da "
    "alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "hours_column", "weekly_limit"],
    "description": "Puantaj tablosu, haftalık saat sütununun adı ve haftalık sınır (saat).",
    "properties": {"table": TABLO, "hours_column": SUTUN_ADI, "weekly_limit": {"type": "string", "pattern": ONDALIK}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["above-limit", "below-limit"]
SINIRLAR = ["fraction-digits-max", "hours-equals-limit", "hours-zero", "integer-digits-max", "limit-positive",
            "no-rows"]
UCLAR = ["above-week-length", "column-name-exact", "limit-forms", "negative-zero", "shortest-form",
         "untouched-columns"]
KAPSAM = {
    "above-limit": "Saat sınırı aşar: normal = sınır, fazla mesai = saat − sınır (52.5 → 45 + 7.5, 45.10 → 45 + 0.1).",
    "below-limit": "Saat sınırın altında: normal = saat, fazla mesai `0` (38.25, 0, `00012`).",
    "fraction-digits-max": "8 kesir basamaklı saat ve sınır kesin çıkarılır (1.00000001 − 0.12345678); saatte ya "
                           "da sınırda 9 kesir basamağı INVALID_INPUT.",
    "hours-equals-limit": "Saat sınıra eşit (`45`, `45.0`, `045`, `45.00000000`) fazla mesaisiz; hemen üstü "
                          "45.00000001 → 0.00000001 fazla mesai; hemen altı 44.99999999 olduğu gibi.",
    "hours-zero": "Saat `0`, `-0`, `0.0`, `-0.00000000` geçerli; `0.00000001` olduğu gibi; `-0.00000001` ve `-1` "
                  "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı saat ve sınır geçerli (32 dokuz − 1 = 31 dokuz + 8); 33 basamak "
                          "INVALID_INPUT.",
    "limit-positive": "Sınır `0.00000001` geçerli; `0`, `-0` ve `-0.00000001` (satırsız tabloda da) INVALID_INPUT; "
                      "JSON sayısı ve sondaki boşluk (satırsız tabloda da) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki ad eklenir; bilinmeyen `hours_column` ya da var olan `normal_hours` "
               "satırsızken de INVALID_INPUT.",
    "above-week-length": "168 saat denetlenmez: 168, 200.5 ve 1000 saat olduğu gibi bölünür.",
    "column-name-exact": "Yalnız boşluktan oluşan ad (`\" \"`) ve `Normal_Hours`, `Overtime_Hours` aynen taşınır; "
                         "`Saat` ≠ `saat`; `\"saat \"` eşleşmez; tabloda `overtime_hours` varsa INVALID_INPUT.",
    "limit-forms": "Sınır `040.50` = 40.5 sayısal değerle karşılaştırılır ve en kısa biçimde yazılır.",
    "negative-zero": "`-0`, `-0.0`, `-000.00` saat sıfırdır; `0` yazılır, girdi hücresi aynen kalır.",
    "shortest-form": "En kısa yazım: `45.50` → `5.5`, `40.0` → `40`, `007.25` → `7.25`, tam kısımdaki sondaki "
                     "sıfır korunur (`100` − 40 → `60`, `140.000` − 40 → `100`).",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `1e3` hücreleri denetlenmez; aynı çalışan ve aynı "
                         "hafta yinelenmiş satırlar ayrı ayrı işlenir.",
}
ORNEK_GECERLI = "weekly-limit-45"
ORNEK_GECERSIZ = "hours-colon"
OGRETI = ("Haftalık saat sınırda ikiye bölünür: sınıra kadarı normal, sınırın üstü fazla mesaidir. Hesap kesindir "
          "ve yuvarlama yoktur; iki sonuç toplanınca girdi saatini verir. Sonuçlar en kısa ondalık biçimde yazılır. "
          "Sınır her çağrıda girdidir; ücret katsayısı bu becerinin işi değildir.")
KAYNAK = ("Fazla çalışmanın genel tanımı: belirlenmiş haftalık süreyi aşan çalışma saatleri. Kamu malı dayanak: ABD "
          "Fair Labor Standards Act, 29 U.S.C. § 207(a)(1) ve 29 CFR Part 778; aynı tanım için 4857 sayılı İş Kanunu "
          "md. 41 (resmî mevzuat metni; FSEK md. 31). Hiçbir yasal sınır değeri kullanılmadı; vektörlerdeki sınırlar "
          "yalnız örnek değerleridir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve yalnız aritmetik "
          "denetimi için ayrı bir `decimal.Decimal` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: normal = min(h, S), fazla mesai = max(0, h − S), kesin ondalık çıkarma; yuvarlama yok. Yazım en
kısa biçim (sondaki kesir sıfırları ve boş nokta atılır, baştaki tam sıfırlar atılır, `-0` yazılmaz). Aksi
yazılmadıkça sütunlar id ve h, sınır 45.

Notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sınır `-0.0` gibi sıfır değerli başka yazımlar: desen kuralı gereği sıfırdır, S > 0'ı sağlamaz; `-0` ve `0`
  vektörle sınandı.
- JSON'da yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemediğinden sınanmadı.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.

## weekly-limit-45
Sözleşmedeki Örnek 1 (sütunlar personel, hafta, saat; S 45). P1: min(52.5, 45) = 45 → `45`; 7.5 → `7.5`. P2: 45 =
S → `45`, `0`. P3: 38.25 → `38.25`, `0`. P4: `0`, `0`. P5: 45.10 → `45`; 0.10 → `0.1`.

## fractional-limit
Sözleşmedeki Örnek 2 (S `40.50` = 40.5). a: 40.5 → `40.5`, `0`. b: 41 → `40.5`, `0.5`. c: `00012` → `12`, `0`.
d: `-0` → `0`, `0`. e: 60.125 → `40.5`, 60.125 − 40.5 = `19.625`.

## limit-positive
S `0.00000001`: 0 → `0`, `0`; 0.00000001 → `0.00000001`, `0`; 0.00000002 → `0.00000001`, `0.00000001`; 1 →
`0.00000001`, 1 − 0.00000001 = `0.99999999`. S `0`, `-0` → INVALID_INPUT; satırsız tabloda S `-0.00000001`, `45 `
→ INVALID_INPUT; S JSON sayısı 45 → INVALID_INPUT.

## hours-equals-limit
S 45: `45`, `45.0`, `045`, `45.00000000` → `45`, `0`. 45.00000001 → `45`, `0.00000001`. 44.99999999 →
`44.99999999`, `0`.

## hours-zero
S 40: `0`, `-0`, `0.0`, `-0.00000000` → `0`, `0`. 0.00000001 → `0.00000001`, `0`. Saat `-0.00000001` ve `-1` →
INVALID_INPUT.

## integer-digits-max
S 1: 32 dokuz → `1`, 32 dokuz − 1 = 31 dokuz + `8`. 1 → `1`, `0`. 0 → `0`, `0`.
S 32 dokuz: 32 dokuz → 32 dokuz, `0`. 0.00000001 → `0.00000001`, `0`. 31 dokuz + `8.99999999` (S'den küçük) →
aynen, `0`. 33 basamaklı saat (1 ve 32 sıfır) → desen dışı → INVALID_INPUT.

## fraction-digits-max
S `0.12345678`: 0.12345679 → `0.12345678`, `0.00000001`. 1.00000001 → `0.12345678`, 1.00000001 − 0.12345678 =
`0.87654323`. 0.12345677 → `0.12345677`, `0`. Saat `1.000000001` ve sınır `0.123456789` (9 kesir) → INVALID_INPUT.

## no-rows
Sözleşmedeki Örnek 3: sütun h, satır yok, S 45 → sütunlar h, normal_hours, overtime_hours; rows []. Satırsızken
`hours_column` tabloda yok ya da tabloda `normal_hours` → INVALID_INPUT.

## shortest-form
S 40: `45.50` → `40`, `5.5`. `40.0` → `40`, `0`. `007.25` → `7.25`, `0`. 100 → `40`, `60` (tam kısımdaki sıfır
korunur). `50.10` → `40`, `10.1`. `140.000` → `40`, `100`. `0040.50000` → `40`, `0.5`.

## negative-zero
S 45: `-0`, `-0.0`, `-000.00` → `0`, `0`; girdi hücreleri aynen kalır.

## column-name-exact
Sütunlar ` ` (tek boşluk), Saat, saat, Normal_Hours, Overtime_Hours; `hours_column` Saat; S 45. 50 → `45`, `5`.
` ` ve saat sütunlarındaki `x`, `abc` denetlenmez. `hours_column` `"saat "` → tabloda yok → INVALID_INPUT. Tabloda
`overtime_hours` → INVALID_INPUT.

## untouched-columns
Sütunlar personel, hafta, saat, not; S 45. P1 2026-W10 50 (üç kez, ikisi bayt bayt aynı) → `45`, `5`. P2, boş
hafta, 38 → `38`, `0`. not sütunundaki boş, `abc`, `1e3` denetlenmez.

## above-week-length
S 45: 168 → `45`, `123`. 200.5 → `45`, `155.5`. 1000 → `45`, `955`.

## limit-forms
S `040.50` (= 40.5): 40.5 → `40.5`, `0`. 41 → `40.5`, `0.5`. 60.125 → `40.5`, `19.625`. 40.49999999 →
`40.49999999`, `0`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["normal_hours", "overtime_hours"]
IH = ["id", "h"]


def OH(tablo, sinir, saat="h"):
    return {"table": tablo, "hours_column": saat, "weekly_limit": sinir}


def OS(saatler, sinir="45"):
    return OH(T(IH, [[f"r{i + 1}", s] for i, s in enumerate(saatler)]), sinir)


def BEK(saatler, sonuclar):
    return SONUC(IH + YENI, EK([[f"r{i + 1}", s] for i, s in enumerate(saatler)], sonuclar))


N = "9" * 32
ORNEK1_S = ["personel", "hafta", "saat"]
ORNEK1 = [["P1", "2026-W10", "52.5"], ["P2", "2026-W10", "45"], ["P3", "2026-W10", "38.25"],
          ["P4", "2026-W10", "0"], ["P5", "2026-W10", "45.10"]]
ORNEK2 = [["a", "40.5"], ["b", "41"], ["c", "00012"], ["d", "-0"], ["e", "60.125"]]
SINIRMIN = ["0", "0.00000001", "0.00000002", "1"]
ESIT = ["45", "45.0", "045", "45.00000000", "45.00000001", "44.99999999"]
SIFIR = ["0", "-0", "0.0", "-0.00000000", "0.00000001"]
BUYUK1 = [N, "1", "0"]
BUYUKN = [N, "0.00000001", "9" * 31 + "8.99999999"]
KESIR = ["0.12345679", "1.00000001", "0.12345677"]
KISA = ["45.50", "40.0", "007.25", "100", "50.10", "140.000", "0040.50000"]
EKSI = ["-0", "-0.0", "-000.00"]
ADLAR = [" ", "Saat", "saat", "Normal_Hours", "Overtime_Hours"]
AD_SATIR = [["x", "50", "abc", "y", "z"]]
S4 = ["personel", "hafta", "saat", "not"]
DOKUNMA = [["P1", "2026-W10", "50", ""], ["P1", "2026-W10", "50", "abc"], ["P2", "", "38", "1e3"],
           ["P1", "2026-W10", "50", ""]]
UZUN = ["168", "200.5", "1000"]
BICIM = ["40.5", "41", "60.125", "40.49999999"]

VEKTORLER = [
    {"id": "weekly-limit-45", "case": "typical", "covers": ["above-limit", "below-limit", "hours-zero"],
     "oracle": "weekly-limit-45", "input": OH(T(ORNEK1_S, ORNEK1), "45", "saat"),
     "expected": SONUC(ORNEK1_S + YENI, EK(ORNEK1, [("45", "7.5"), ("45", "0"), ("38.25", "0"), ("0", "0"),
                                                   ("45", "0.1")]))},
    {"id": "fractional-limit", "case": "typical", "covers": ["above-limit", "below-limit", "negative-zero",
                                                            "shortest-form"],
     "oracle": "fractional-limit", "input": OH(T(IH, ORNEK2), "40.50"),
     "expected": SONUC(IH + YENI, EK(ORNEK2, [("40.5", "0"), ("40.5", "0.5"), ("12", "0"), ("0", "0"),
                                             ("40.5", "19.625")]))},
    # sınırlar
    {"id": "limit-min", "case": "boundary", "covers": ["limit-positive"], "oracle": "limit-positive",
     "input": OS(SINIRMIN, "0.00000001"),
     "expected": BEK(SINIRMIN, [("0", "0"), ("0.00000001", "0"), ("0.00000001", "0.00000001"),
                                ("0.00000001", "0.99999999")])},
    {"id": "limit-zero", "case": "invalid", "covers": ["limit-positive"], "oracle": "sozlesme",
     "input": OS(["40"], "0")},
    {"id": "limit-negative-zero", "case": "invalid", "covers": ["limit-positive"], "oracle": "sozlesme",
     "input": OS(["40"], "-0")},
    {"id": "limit-below-zero-no-rows", "case": "invalid", "covers": ["limit-positive", "no-rows"],
     "oracle": "sozlesme", "input": OH(T(["h"], []), "-0.00000001")},
    {"id": "limit-json-number", "case": "invalid", "covers": ["limit-positive"], "oracle": "sozlesme",
     "input": OS(["40"], 45)},
    {"id": "limit-trailing-space-no-rows", "case": "invalid", "covers": ["limit-positive", "no-rows"],
     "oracle": "sozlesme", "input": OH(T(["h"], []), "45 ")},
    {"id": "hours-equals-limit", "case": "boundary", "covers": ["hours-equals-limit"],
     "oracle": "hours-equals-limit", "input": OS(ESIT),
     "expected": BEK(ESIT, [("45", "0")] * 4 + [("45", "0.00000001"), ("44.99999999", "0")])},
    {"id": "hours-zero", "case": "boundary", "covers": ["hours-zero", "negative-zero"], "oracle": "hours-zero",
     "input": OS(SIFIR, "40"),
     "expected": BEK(SIFIR, [("0", "0")] * 4 + [("0.00000001", "0")])},
    {"id": "hours-below-zero", "case": "invalid", "covers": ["hours-zero"], "oracle": "sozlesme",
     "input": OS(["40", "-0.00000001"])},
    {"id": "hours-negative", "case": "invalid", "covers": ["hours-zero"], "oracle": "sozlesme",
     "input": OS(["-1"])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": OS(BUYUK1, "1"),
     "expected": BEK(BUYUK1, [("1", "9" * 31 + "8"), ("1", "0"), ("0", "0")])},
    {"id": "integer-digits-max-limit", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": OS(BUYUKN, N),
     "expected": BEK(BUYUKN, [(N, "0"), ("0.00000001", "0"), ("9" * 31 + "8.99999999", "0")])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": OS(["1" + "0" * 32], "45")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": OS(KESIR, "0.12345678"),
     "expected": BEK(KESIR, [("0.12345678", "0.00000001"), ("0.12345678", "0.87654323"), ("0.12345677", "0")])},
    {"id": "fraction-digits-over-hours", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": OS(["1.000000001"], "0.12345678")},
    {"id": "fraction-digits-over-limit", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": OS(["1"], "0.123456789")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": OH(T(["h"], []), "45"),
     "expected": SONUC(["h"] + YENI, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": OH(T(["h"], []), "45", "saat")},
    {"id": "no-rows-normal-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": OH(T(["h", "normal_hours"], []), "45")},
    # uçlar
    {"id": "shortest-form", "case": "edge", "covers": ["above-limit", "shortest-form"], "oracle": "shortest-form",
     "input": OS(KISA, "40"),
     "expected": BEK(KISA, [("40", "5.5"), ("40", "0"), ("7.25", "0"), ("40", "60"), ("40", "10.1"),
                            ("40", "100"), ("40", "0.5")])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": OS(EKSI), "expected": BEK(EKSI, [("0", "0")] * 3)},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": OH(T(ADLAR, AD_SATIR), "45", "Saat"),
     "expected": SONUC(ADLAR + YENI, EK(AD_SATIR, [("45", "5")]))},
    {"id": "hours-name-trailing-space", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": OH(T(ADLAR, AD_SATIR), "45", "saat ")},
    {"id": "overtime-exists", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": OH(T(IH + ["overtime_hours"], [["r1", "50", "5"]]), "45")},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": OH(T(S4, DOKUNMA), "45", "saat"),
     "expected": SONUC(S4 + YENI, EK(DOKUNMA, [("45", "5"), ("45", "5"), ("38", "0"), ("45", "5")]))},
    {"id": "above-week-length", "case": "edge", "covers": ["above-week-length"], "oracle": "above-week-length",
     "input": OS(UZUN), "expected": BEK(UZUN, [("45", "123"), ("45", "155.5"), ("45", "955")])},
    {"id": "limit-forms", "case": "edge", "covers": ["limit-forms"], "oracle": "limit-forms",
     "input": OS(BICIM, "040.50"),
     "expected": BEK(BICIM, [("40.5", "0"), ("40.5", "0.5"), ("40.5", "19.625"), ("40.49999999", "0")])},
    # önkoşullar ve şema
    {"id": "hours-empty", "case": "invalid", "oracle": "sozlesme", "input": OS(["40", ""])},
    {"id": "hours-leading-space", "case": "invalid", "oracle": "sozlesme", "input": OS([" 45"])},
    {"id": "hours-comma", "case": "invalid", "oracle": "sozlesme", "input": OS(["45,5"])},
    {"id": "hours-colon", "case": "invalid", "oracle": "sozlesme", "input": OS(["07:30"])},
    {"id": "hours-exponent", "case": "invalid", "oracle": "sozlesme", "input": OS(["4.5e1"])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": OH(T(IH, [["r1", "40"], ["r2"]]), "45")},
    {"id": "missing-weekly-limit", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(IH, [["r1", "40"]]), "hours_column": "h"}},
    {"id": "extra-decimals", "case": "invalid", "oracle": "sozlesme", "input": {**OS(["40"]), "decimals": 2}},
    {"id": "extra-multiplier", "case": "invalid", "oracle": "sozlesme", "input": {**OS(["40"]), "multiplier": "1.5"}},
]
