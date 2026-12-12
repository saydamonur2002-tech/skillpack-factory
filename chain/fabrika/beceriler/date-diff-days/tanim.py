from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "date-diff-days"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the signed number of calendar days from a start date to an end date (YYYY-MM-DD, column or "
            "constant) in each row and append it as one new column. Use it for lead times, ages and overdue days.")
GOVDE = (
    "Her satırda iki tarih arasındaki takvim günü farkını (bitiş − başlangıç) hesaplar ve tek yeni sütun olarak en "
    "sona yazar. Diğer sütunlar ve satır sırası değişmez. `start` ve `end` nesnelerinin her birinde tam olarak bir "
    "alan bulunur: `{\"column\": ad}` ya da `{\"constant\": tarih}`.\n\n"
    "- Tarih biçimi `YYYY-MM-DD` (desen `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`), takvimde var olan gün (proleptik "
    "Gregoryen; `2025-02-29` geçersiz, `2024-02-29` geçerli), aralık `0001-01-01`–`9999-12-31`. Boş hücre, saat "
    "kısmı ya da başka biçim geçersizdir.\n"
    "- Fark = bitiş tarihinin gün sırası − başlangıç tarihinin gün sırası. Bitiş sonra ise pozitif, önce ise "
    "negatif, aynı gün `0` (`2026-01-01` → `2026-01-31`: `30`; tersi `-30`). Takvim günü sayılır; iş günü, tatil, "
    "saat dilimi yoktur.\n"
    "- Sonuç ondalıksız tam sayı metnidir (`30`, `-30`, `0`); `-0` yazılmaz.\n"
    "- `start` ve `end` aynı sütunu gösterebilir. Sabit tarihler satır olmasa da doğrulanır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `output_column` tabloda yoktur. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
TARIH_DESENI = "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"
UC = {
    "description": "Tarih kaynağı: tam olarak bir alan, column ya da constant.",
    "oneOf": [
        {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
        {"type": "object", "additionalProperties": False, "required": ["constant"],
         "properties": {"constant": {"type": "string", "pattern": TARIH_DESENI}}},
    ],
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "start", "end", "output_column"],
    "description": "Tablo, başlangıç ve bitiş tarihi kaynakları (sütun ya da sabit) ve yeni sütunun adı.",
    "properties": {"table": TABLO, "start": UC, "end": UC, "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["both-columns", "both-constants", "constant-end", "constant-start"]
SINIRLAR = ["date-max", "date-min", "full-range", "no-rows"]
UCLAR = ["leap-year", "month-end", "negative-diff", "proleptic-gregorian", "same-column", "same-day",
         "year-boundary"]
KAPSAM = {
    "both-columns": "Başlangıç ve bitiş aynı satırdaki iki sütundan; artı ve eksi farklar; kullanılmayan tarih "
                    "sütunu değişmez.",
    "constant-start": "Başlangıç sabit tarih, bitiş sütundan.",
    "constant-end": "Bitiş sabit tarih (rapor günü), başlangıç sütundan.",
    "both-constants": "İki uç da sabit: her satıra aynı fark yazılır.",
    "date-min": "`0001-01-01` geçerli; `0000-12-31` hücrede ve sabitte INVALID_INPUT.",
    "date-max": "`9999-12-31` geçerli; `10000-01-01` (desene uymaz) INVALID_INPUT.",
    "full-range": "En büyük fark: `0001-01-01` → `9999-12-31` = 3652058, tersi -3652058.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; sabit tarih yine doğrulanır, sütun yine var olmalı.",
    "leap-year": "4/100/400 kuralı: 2024, 2000, 1600 artık; 2023, 1900, 2100 değil. `2025-02-29`, `1900-02-29` "
                 "INVALID_INPUT.",
    "month-end": "Ay uzunlukları 28/29/30/31; `2025-04-31`, `2025-01-32`, `2025-13-01`, `2025-00-10`, `2025-01-00` "
                 "INVALID_INPUT.",
    "negative-diff": "Bitiş başlangıçtan önce: eksi fark (`-30`, `-365`, `-366`).",
    "same-day": "Aynı gün `0`; `-0` yazılmaz.",
    "same-column": "`start` ve `end` aynı sütun: her satır `0`.",
    "proleptic-gregorian": "1582 Ekim ve 1752 Eylül geçişleri atlanmaz: 1582-10-04 → 1582-10-15 = 11 gün.",
    "year-boundary": "Yıl sonu geçişi ve çok yıllı farklar (365/366 günlük yıllar).",
}
ORNEK_GECERLI = "both-columns"
ORNEK_GECERSIZ = "date-feb-29-nonleap"
OGRETI = ("Her tarih proleptik Gregoryen takvimde bir gün sırasına çevrilir; fark bitişin sırasından başlangıcın "
          "sırası çıkarılarak bulunur, bu yüzden bitiş önceyse fark eksidir. Artık yıl: 4'e bölünen yıl, 100'e "
          "bölünüp 400'e bölünmeyenler hariç. Takvimde olmayan ya da biçimi tutmayan tek bir tarih bütün girdiyi "
          "reddeder.")
KAYNAK = ("Takvim kuralı: Gregoryen takvim, ISO 8601'deki proleptik kullanım (4/100/400 artık yıl kuralı; "
          "0001-01-01 ile 9999-12-31 arası 3 652 059 gün). Beklenen farklar beceri koşusundan önce elle, ay "
          "uzunlukları ve yıl gün sayılarıyla hesaplandı; yalnız aritmetik denetimi için CPython "
          "`datetime.date` sıra numarası (toordinal) farkıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Ay uzunlukları: Oca 31, Şub 28 (artık yılda 29), Mar 31, Nis 30, May 31, Haz 30, Tem 31, Ağu 31,
Eyl 30, Eki 31, Kas 30, Ara 31. Artık yıl: 4'e bölünür; 100'e bölünüyorsa 400'e de bölünmeli. Sonuç ortak tablo
sonucu `{"table": {...}}` biçimindedir; `gun` sütunu en sona eklenir. Kullanılmayan sütunlara yalnız geçerli
tarihler konuldu; bkz. sessiz noktalar.

## both-columns
Sütunlar siparis, teslim, plan; fark = teslim − siparis; plan kullanılmaz.
2026-01-01 → 2026-01-31: 30. 2026-03-15 → 2026-03-10: -5. 2026-12-12 → 2027-01-11: Ara'da 19 gün (31−12) + 11 =
30. 2025-02-28 → 2025-03-01: 1 (2025 artık değil). 2024-02-28 → 2024-03-01: 2 (29 Şubat var).

## constant-start
start sabit 2026-01-01. 2026-12-31: yılın 365. günü → 364. 2026-01-01 → 0. 2025-12-31 → -1. 2027-01-01 → 365.

## constant-end
end sabit 2026-12-12 (yılın 346. günü: 334 + 12). 2026-12-01 → 11. 2026-01-01 → 345. 2025-12-12 → 365 (arada 29
Şubat yok). 2027-12-12 → -365.

## both-constants
start 2024-01-01, end 2025-01-01: 2024 artık yıl → 366, her satırda.

## date-min
0001-01-01 → 0001-01-01: 0. 0001-01-01 → 0001-01-31: 30. 0001-01-02 → 0001-01-01: -1.
Hemen dışı: hücrede ve sabitte 0000-12-31 (yıl 0000 aralık dışı) → INVALID_INPUT.

## date-max
9999-12-31 → 9999-12-31: 0. 9999-12-30 → 9999-12-31: 1. 9999-12-31 → 9999-12-01: -30.
Hemen dışı: 10000-01-01 (5 basamaklı yıl desene uymaz) → INVALID_INPUT.

## full-range
1..9999 yılları: 9999 × 365 = 3 649 635; artık yıl 2499 − 99 + 24 = 2424; toplam 3 652 059 gün.
0001-01-01 → 9999-12-31: 3652058. Tersi: -3652058.

## no-rows
columns [siparis, teslim], rows [] → columns [siparis, teslim, gun], rows []. start sabit 2026-01-01 ile de aynı.
Satırsızken sabit 2025-02-29 ve bilinmeyen sütun `iade` → INVALID_INPUT.

## leap-year
2024-02-28 → 2024-03-01: 2. 2023-02-28 → 2023-03-01: 1. 1900-02-28 → 1900-03-01: 1. 2000-02-28 → 2000-03-01: 2.
2100-02-28 → 2100-03-01: 1. 1600-02-28 → 1600-03-01: 2. 2024-01-01 → 2025-01-01: 366. 2023-01-01 → 2024-01-01:
365. 2024-02-29 → 2028-02-29: 2024-03-01 → 2028-03-01 dört yıl, içinde 2028-02-29 → 4 × 365 + 1 = 1461.
Geçersiz: 2025-02-29, 1900-02-29.

## month-end
2025-01-31 → 2025-02-28: 28. 2025-01-31 → 2025-03-01: 29. 2025-04-30 → 2025-05-31: 31. 2024-01-31 → 2024-02-29:
29. 2025-03-31 → 2025-02-28: -31.
Geçersiz: 2025-04-31, 2025-01-32, 2025-13-01, 2025-00-10, 2025-01-00.

## negative-diff
2026-01-31 → 2026-01-01: -30. 2027-01-01 → 2026-01-01: -365. 2025-01-01 → 2024-01-01: -366.

## same-day
2026-01-01 → 2026-01-01: 0. 2024-02-29 → 2024-02-29: 0.

## same-column
start ve end ikisi de `tarih`: 2026-01-01, 2024-02-29, 0001-01-01 → 0, 0, 0.

## proleptic-gregorian
1582-10-04 → 1582-10-15: 11 (Eki 4'ten 15'e; tarihî geçişte 1 gün olurdu). 1582-10-10 → 1582-10-11: 1
(proleptik takvimde var olan gün). 1752-09-02 → 1752-09-14: 12.

## year-boundary
2025-12-31 → 2026-01-01: 1. 1999-12-31 → 2000-01-01: 1. 2000-01-01 → 2026-12-12: 2000–2025 26 yıl, artık yıllar
2000, 2004, 2008, 2012, 2016, 2020, 2024 = 7 → 26 × 365 + 7 = 9497; + 345 (2026-01-01 → 2026-12-12) = 9842.

## Sessiz noktalar (vektör yazılmadı)
- Başlangıç ve bitiş dışındaki sütunların hücreleri denetlenir mi.
- Desenin düzenli ifade lehçesi (sondaki satır sonu `2026-01-01\\n`).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda tarih: {"constant": tarih}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
ST = ["siparis", "teslim"]


def DD(tablo, bas, son, cikti="gun"):
    return {"table": tablo, "start": bas, "end": son, "output_column": cikti}


def IKI(ciftler, farklar):
    """start = siparis, end = teslim sütunları."""
    satirlar = [list(c) for c in ciftler]
    return DD(T(ST, satirlar), SUT("siparis"), SUT("teslim")), SONUC(ST + ["gun"], EK(satirlar, farklar))


def V(kimlik, durum, kapsam, kehanet, ikili):
    girdi, beklenen = ikili
    return {"id": kimlik, "case": durum, "covers": kapsam, "oracle": kehanet, "input": girdi, "expected": beklenen}


def G(kimlik, girdi, kapsam=()):
    return {"id": kimlik, "case": "invalid", "covers": list(kapsam), "oracle": "sozlesme", "input": girdi}


def TEK(bas, son):
    """Geçersiz vektörler için: geçerli bir satır ve sınanan satır."""
    return IKI([("2026-01-01", "2026-01-02"), (bas, son)], ["1", "0"])[0]


TESLIM = [["2026-01-01", "2026-01-31", "2026-02-01"], ["2026-03-15", "2026-03-10", "2026-03-12"],
          ["2026-12-12", "2027-01-11", "2027-01-05"], ["2025-02-28", "2025-03-01", "2025-03-01"],
          ["2024-02-28", "2024-03-01", "2024-02-29"]]
VEKTORLER = [
    {"id": "both-columns", "case": "typical", "covers": ["both-columns"], "oracle": "both-columns",
     "input": DD(T(["siparis", "teslim", "plan"], TESLIM), SUT("siparis"), SUT("teslim")),
     "expected": SONUC(["siparis", "teslim", "plan", "gun"], EK(TESLIM, ["30", "-5", "30", "1", "2"]))},
    {"id": "constant-start", "case": "typical", "covers": ["constant-start"], "oracle": "constant-start",
     "input": DD(T(["teslim"], [["2026-12-31"], ["2026-01-01"], ["2025-12-31"], ["2027-01-01"]]),
                 SAB("2026-01-01"), SUT("teslim")),
     "expected": SONUC(["teslim", "gun"], [["2026-12-31", "364"], ["2026-01-01", "0"], ["2025-12-31", "-1"],
                                           ["2027-01-01", "365"]])},
    {"id": "constant-end", "case": "typical", "covers": ["constant-end"], "oracle": "constant-end",
     "input": DD(T(["uretim"], [["2026-12-01"], ["2026-01-01"], ["2025-12-12"], ["2027-12-12"]]),
                 SUT("uretim"), SAB("2026-12-12"), "yas"),
     "expected": SONUC(["uretim", "yas"], [["2026-12-01", "11"], ["2026-01-01", "345"], ["2025-12-12", "365"],
                                           ["2027-12-12", "-365"]])},
    {"id": "both-constants", "case": "typical", "covers": ["both-constants"], "oracle": "both-constants",
     "input": DD(T(["tarih"], [["2026-05-05"], ["2026-06-06"]]), SAB("2024-01-01"), SAB("2025-01-01")),
     "expected": SONUC(["tarih", "gun"], [["2026-05-05", "366"], ["2026-06-06", "366"]])},
    # sınırlar
    V("date-min", "boundary", ["date-min"], "date-min",
      IKI([("0001-01-01", "0001-01-01"), ("0001-01-01", "0001-01-31"), ("0001-01-02", "0001-01-01")],
          ["0", "30", "-1"])),
    G("date-year-zero-cell", TEK("0000-12-31", "0001-01-01"), ["date-min"]),
    G("date-year-zero-constant", DD(T(ST, [["2026-01-01", "2026-01-02"]]), SAB("0000-12-31"), SUT("teslim")),
      ["date-min"]),
    V("date-max", "boundary", ["date-max"], "date-max",
      IKI([("9999-12-31", "9999-12-31"), ("9999-12-30", "9999-12-31"), ("9999-12-31", "9999-12-01")],
          ["0", "1", "-30"])),
    G("date-year-five-digits", TEK("9999-12-31", "10000-01-01"), ["date-max"]),
    V("full-range", "boundary", ["full-range"], "full-range",
      IKI([("0001-01-01", "9999-12-31"), ("9999-12-31", "0001-01-01")], ["3652058", "-3652058"])),
    {"id": "no-rows", "case": "boundary", "covers": ["both-columns", "no-rows"], "oracle": "no-rows",
     "input": DD(T(ST, []), SUT("siparis"), SUT("teslim")), "expected": SONUC(ST + ["gun"], [])},
    {"id": "no-rows-constant", "case": "boundary", "covers": ["constant-start", "no-rows"], "oracle": "no-rows",
     "input": DD(T(ST, []), SAB("2026-01-01"), SUT("teslim")), "expected": SONUC(ST + ["gun"], [])},
    G("no-rows-bad-constant", DD(T(ST, []), SUT("siparis"), SAB("2025-02-29")), ["leap-year", "no-rows"]),
    G("no-rows-unknown-column", DD(T(ST, []), SUT("siparis"), SUT("iade")), ["no-rows"]),
    # uçlar
    V("leap-year", "edge", ["leap-year"], "leap-year",
      IKI([("2024-02-28", "2024-03-01"), ("2023-02-28", "2023-03-01"), ("1900-02-28", "1900-03-01"),
           ("2000-02-28", "2000-03-01"), ("2100-02-28", "2100-03-01"), ("1600-02-28", "1600-03-01"),
           ("2024-01-01", "2025-01-01"), ("2023-01-01", "2024-01-01"), ("2024-02-29", "2028-02-29")],
          ["2", "1", "1", "2", "1", "2", "366", "365", "1461"])),
    G("date-feb-29-nonleap", TEK("2025-02-29", "2025-03-01"), ["leap-year"]),
    G("date-feb-29-1900", TEK("1900-02-28", "1900-02-29"), ["leap-year"]),
    V("month-end", "edge", ["month-end"], "month-end",
      IKI([("2025-01-31", "2025-02-28"), ("2025-01-31", "2025-03-01"), ("2025-04-30", "2025-05-31"),
           ("2024-01-31", "2024-02-29"), ("2025-03-31", "2025-02-28")], ["28", "29", "31", "29", "-31"])),
    G("date-april-31", TEK("2025-04-31", "2025-05-01"), ["month-end"]),
    G("date-day-32", TEK("2025-01-01", "2025-01-32"), ["month-end"]),
    G("date-month-13", TEK("2025-13-01", "2026-01-01"), ["month-end"]),
    G("date-month-00", TEK("2025-00-10", "2025-01-10"), ["month-end"]),
    G("date-day-00", TEK("2025-01-00", "2025-01-01"), ["month-end"]),
    V("negative-diff", "edge", ["negative-diff"], "negative-diff",
      IKI([("2026-01-31", "2026-01-01"), ("2027-01-01", "2026-01-01"), ("2025-01-01", "2024-01-01")],
          ["-30", "-365", "-366"])),
    V("same-day", "edge", ["same-day"], "same-day",
      IKI([("2026-01-01", "2026-01-01"), ("2024-02-29", "2024-02-29")], ["0", "0"])),
    {"id": "same-column", "case": "edge", "covers": ["same-column"], "oracle": "same-column",
     "input": DD(T(["tarih"], [["2026-01-01"], ["2024-02-29"], ["0001-01-01"]]), SUT("tarih"), SUT("tarih")),
     "expected": SONUC(["tarih", "gun"], [["2026-01-01", "0"], ["2024-02-29", "0"], ["0001-01-01", "0"]])},
    V("proleptic-gregorian", "edge", ["proleptic-gregorian"], "proleptic-gregorian",
      IKI([("1582-10-04", "1582-10-15"), ("1582-10-10", "1582-10-11"), ("1752-09-02", "1752-09-14")],
          ["11", "1", "12"])),
    V("year-boundary", "edge", ["year-boundary"], "year-boundary",
      IKI([("2025-12-31", "2026-01-01"), ("1999-12-31", "2000-01-01"), ("2000-01-01", "2026-12-12")],
          ["1", "1", "9842"])),
    # önkoşullar ve şema
    G("date-empty-cell", TEK("2026-01-01", "")),
    G("date-with-time", TEK("2026-01-01T00:00:00", "2026-01-02")),
    G("date-slashes", TEK("2026/01/01", "2026-01-02")),
    G("date-no-padding", TEK("2026-1-5", "2026-01-06")),
    G("date-leading-space", TEK(" 2026-01-01", "2026-01-02")),
    G("unknown-start-column", DD(T(ST, [["2026-01-01", "2026-01-02"]]), SUT("iade"), SUT("teslim"))),
    G("output-exists", DD(T(ST, [["2026-01-01", "2026-01-02"]]), SUT("siparis"), SUT("teslim"), "teslim")),
    G("start-both-fields", DD(T(ST, [["2026-01-01", "2026-01-02"]]),
                              {"column": "siparis", "constant": "2026-01-01"}, SUT("teslim"))),
    G("end-empty-object", DD(T(ST, [["2026-01-01", "2026-01-02"]]), SUT("siparis"), {})),
    G("row-width", DD(T(ST, [["2026-01-01", "2026-01-02"], ["2026-01-01"]]), SUT("siparis"), SUT("teslim"))),
    G("missing-end", {"table": T(ST, [["2026-01-01", "2026-01-02"]]), "start": SUT("siparis"),
                      "output_column": "gun"}),
    G("extra-field", {**DD(T(ST, [["2026-01-01", "2026-01-02"]]), SUT("siparis"), SUT("teslim")),
                      "unit": "days"}),
]
