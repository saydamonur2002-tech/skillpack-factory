from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO_SONUC

AD = "monthly-totals-table"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Turn the monthly_totals list of sales-monthly-total into the shared table with month, total and "
            "currency columns, copying every value unchanged. Use it before writing the monthly report to Excel.")
GOVDE = (
    "sales-monthly-total 0.1.1 çıktısındaki aylık toplam listesini (`monthly_totals`) değerleri değiştirmeden "
    "fabrikanın ortak tablosuna çevirir. Bu bir biçim dönüşümüdür; hesap, birim ya da iş kuralı yoktur.\n\n"
    "Girdi: `monthly_totals` (zorunlu dizi) ve isteğe bağlı `month_header`, `total_header`, `currency_header`; "
    "başka alan yoktur. Bütün sales-monthly-total yanıtı (`{\"ok\":true,\"result\":{...}}`) girdi değildir.\n\n"
    "- Her öğe kapalı nesnedir: tam olarak `month`, `total`, `currency`, üçü de metin. `month` "
    "`^[0-9]{4}-(0[1-9]|1[0-2])$` (yıl dört ASCII rakam, `0000` dahil), `total` "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, `currency` `^[A-Z]{3}$`. Desenler metnin tamamına uygulanır; sondaki "
    "satır sonu ve ASCII dışı rakamlar geçersizdir.\n"
    "- Başlıklar verilmezse sırasıyla `month`, `total`, `currency`. Verilirse en az 1 karakterlik metin; `\"\"` ve "
    "`null` geçersiz. Boşluk, büyük/küçük harf ve Unicode biçimi aynen korunur; kırpma ve normalleştirme yoktur. "
    "Varsayılanlar uygulandıktan sonra üç başlık birebir dizgi eşitliğiyle benzersiz olmalıdır. Excel'e özgü "
    "kurallar burada denetlenmez. Başlıklar liste boş olsa da doğrulanır.\n"
    "- Sütunlar `[month_header, total_header, currency_header]`; her öğe girdi sırasıyla bir satır "
    "`[month, total, currency]`. Değerler aynen kopyalanır (`007.10`, `-0`, `5.00` olduğu gibi); sıralama, "
    "birleştirme, teklik denetimi ve para birimi denetimi yoktur. Boş liste: üç başlıklı satırsız tablo.\n\n"
    "Becerinin kendi öğe sınırı yoktur. Kurala uymayan tek bir öğe ya da alan bütün girdiyi INVALID_INPUT yapar; "
    "kısmi tablo yazılmaz.")
OGE = {
    "type": "object", "additionalProperties": False, "required": ["month", "total", "currency"],
    "properties": {
        "month": {"type": "string", "pattern": "^[0-9]{4}-(0[1-9]|1[0-2])$"},
        "total": {"type": "string", "pattern": ONDALIK},
        "currency": {"type": "string", "pattern": "^[A-Z]{3}$"},
    },
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["monthly_totals"],
    "description": "sales-monthly-total 0.1.1 result.monthly_totals listesi ve isteğe bağlı üç sütun başlığı.",
    "properties": {
        "monthly_totals": {"type": "array", "items": OGE},
        "month_header": SUTUN_ADI, "total_header": SUTUN_ADI, "currency_header": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["custom-headers", "default-headers", "partial-headers"]
SINIRLAR = ["currency-length", "empty-list", "header-min-length", "month-range", "total-fraction-digits",
            "total-integer-digits", "year-digits"]
UCLAR = ["byte-preserved-totals", "case-sensitive-headers", "control-char-headers", "duplicate-items",
         "full-match", "header-collision", "many-items", "mixed-currency", "unicode-no-normalization",
         "unsorted-months", "whitespace-headers"]
KAPSAM = {
    "custom-headers": "038-01 başlıkları Ay, Toplam, Para birimi; sıralı aylar, eksi ve sıfır toplam.",
    "default-headers": "Başlık verilmez: month, total, currency; sales-monthly-total `sum` vektörünün çıktısı.",
    "partial-headers": "Yalnız `total_header` verilir; diğer iki sütun varsayılan adla.",
    "empty-list": "Boş liste üç başlıklı satırsız tablo verir (bir öğeli liste tipik vektörlerde); boş listede "
                  "başlık çakışması yine INVALID_INPUT.",
    "month-range": "Ay 01, 09, 10, 12 geçerli; 00 ve 13 INVALID_INPUT.",
    "year-digits": "Yıl `0000` ve `9999` geçerli; üç basamaklı yıl INVALID_INPUT.",
    "total-integer-digits": "32 tam basamaklı toplam (eksi de) geçerli; 33 basamak INVALID_INPUT.",
    "total-fraction-digits": "8 kesir basamağı geçerli; 9 kesir basamağı ve noktadan sonra basamaksız `1.` "
                             "INVALID_INPUT.",
    "currency-length": "Üç büyük harf `AAA`, `ZZZ` geçerli; `TL`, `TRYY` ve küçük harf `try` INVALID_INPUT.",
    "header-min-length": "Bir karakterlik başlıklar (`A`, `B`, `€`) geçerli; `\"\"` INVALID_INPUT.",
    "byte-preserved-totals": "`-0.00`, `5`, `5.00`, `00`, `-007.10000000`, `0.10` karakteri karakterine kopyalanır.",
    "unsorted-months": "Sırasız aylar girdi sırasıyla kalır.",
    "duplicate-items": "Yinelenen ay ve birebir aynı öğeler ayrı satırlardır; birleştirme yok.",
    "mixed-currency": "Farklı para birimleri aynı tabloda, her satır kendi değeriyle.",
    "case-sensitive-headers": "`TOTAL`, `total`, `Total` üç ayrı başlıktır; `Total` ile varsayılan `total` "
                              "birlikte geçerli.",
    "whitespace-headers": "Yalnız boşluk (` `) ve başında/sonunda boşluklu başlık kırpılmadan yazılır.",
    "unicode-no-normalization": "`é` (U+00E9) ile `e` + U+0301 ayrı başlıktır; normalleştirme yok.",
    "control-char-headers": "Satır sonu, sekme ve U+0000 içeren başlıklar bu adımda denetlenmez, aynen yazılır.",
    "header-collision": "Varsayılanlar sonrası eşit iki başlık INVALID_INPUT; `currency_header` `month` ve "
                        "`month_header` `Ay` ise çakışma yok.",
    "full-match": "Sondaki satır sonu (`2026-01\\n`) ve tam genişlikli rakamlar (`２０２６-01`) INVALID_INPUT.",
    "many-items": "300 öğe (2001-01 … 2025-12): öğe sınırı yok, sıra korunur.",
}
ORNEK_GECERLI = "custom-headers"
ORNEK_GECERSIZ = "header-collision-default"
OGRETI = ("Liste tabloya çevrilirken hiçbir değer yorumlanmaz: her öğe girdi sırasıyla bir satır olur ve üç metin "
          "karakteri karakterine kopyalanır. Denetlenen yalnız biçimdir: öğe alanlarının desenleri ve varsayılanlar "
          "uygulandıktan sonra üç başlığın boş olmaması ve birbirinden farklı olması. Tek bir kural ihlali bütün "
          "girdiyi reddeder.")
KAYNAK = ("Biçim dönüşümü; dış standart yoktur. Bağlayıcı belgeler: fabrika ortak tablo kuralı `fabrika/tablo.py` "
          "0.1.0 ve sales-monthly-total 0.1.1 `schema/output.schema.json` içindeki `result.monthly_totals` öğe "
          "şeması. Beklenen tablolar beceri koşusundan önce sözleşmeden elle yazıldı: her öğe "
          "`[month, total, currency]` satırına aynen kopyalandı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: sütunlar `[month_header, total_header, currency_header]` (verilmeyen başlık yerine `month`, `total`,
`currency`); her öğe girdi sırasıyla `[month, total, currency]` satırı. Değerlerde tek karakter değişmez.
Geçersizlik yalnız sözleşmedeki desen, tip, alan ve başlık kurallarından çıkarıldı.

Notlar:
- tests/vectors.json JCS (RFC 8785) ile yazılır: nesne anahtarları sıralanır, JSON boşlukları silinir. Bu yüzden
  "öğe içinde anahtar sırası önemsizdir" ve "JSON boşlukları sonucu değiştirmez" kuralları vektör dosyasıyla
  sınanamaz (her vektörün girdisi sıralı anahtarla verilir); örnek 2'nin farklı anahtar sırası dosyada kaybolur.
- JCS `2.0` sayısını `2` yazar. Bu becerinin tam sayı alanı yoktur; sayı verilen her alan (`total` 1.5 gibi) metin
  olmadığı için geçersizdir, JCS bunu değiştirmez.
- 65.536 bayt girdi sınırı ve `INPUT_TOO_LARGE` Runner/giriş katmanının kuralıdır; vektörler yalnız
  `INVALID_INPUT` hata zarfı taşıdığı için burada sınanmaz. Yinelenen anahtar, BOM, bozuk UTF-8 ve eşsiz vekil
  (`INVALID_JSON`) de JSON nesnesiyle ifade edilemez.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {"columns": [...], "rows": [...]}}`.

## custom-headers
Örnek 1. Başlıklar Ay, Toplam, Para birimi.
2026-01 1250.50 TRY → ["2026-01","1250.50","TRY"]; 2026-02 -35.5 → ["2026-02","-35.5","TRY"];
2026-03 0 → ["2026-03","0","TRY"].

## default-headers
Örnek 4: {"currency":"TRY","month":"2026-01","total":"0.3"} → columns [month, total, currency],
rows [["2026-01","0.3","TRY"]].

## partial-headers
Yalnız total_header "Tutar": columns [month, Tutar, currency].
2025-11 1500.75 TRY → ["2025-11","1500.75","TRY"]; 2025-12 -20 TRY → ["2025-12","-20","TRY"].

## empty-list
`[]`, başlık yok → columns [month, total, currency], rows [].
Örnek 3: `[]`, month_header " ", total_header "Total" → columns [" ", "Total", "currency"], rows [].
Boş listede currency_header "month": başlıklar month, total, month → çakışma → INVALID_INPUT.

## date-bounds
Ay ve yıl sınırları, üç harf para birimi sınırları. Başlıklar varsayılan.
0000-01 1 AAA; 9999-12 2 ZZZ; 2026-09 3 TRY; 2026-10 4 EUR → aynı sırayla dört satır, değerler aynen.
Hemen dışı (ayrı geçersiz vektörler): 2026-00, 2026-13, 202-01; para birimi TL (2 harf), TRYY (4 harf).

## total-digit-bounds
N = 32 tane 9. Toplamlar: N; -N.99999999 (32 tam + 8 kesir); 0.00000001; -0.10000000. Hepsi aynen kopyalanır.
Hemen dışı: 1 ve 32 sıfır (33 basamak), 1.123456789 (9 kesir), 1. (kesir basamağı 0) → INVALID_INPUT.

## header-min-length
month_header A, total_header B, currency_header € (tek kod noktası, U+20AC) → columns [A, B, €].
2026-04 12 TRY → ["2026-04","12","TRY"]. Hemen dışı: month_header "" → INVALID_INPUT.

## unsorted-duplicate-mixed
Örnek 2 (varsayılan başlıklar). Sıra girdideki gibi: 2026-03 007.10 USD; 2026-01 -0 TRY;
2026-03 99999999999999999999999999999999.12345678 TRY. Yinelenen 2026-03 iki ayrı satır, USD ve TRY yan yana.

## byte-preserved-totals
Varsayılan başlıklar. Satırlar girdi sırasıyla:
2026-01 -0.00 TRY; 2026-02 5 TRY; 2026-03 5.00 TRY; 2026-04 00 TRY; 2026-05 -007.10000000 EUR;
2026-06 0.10 USD; 2026-05 5 TRY; 2026-05 5 TRY (son iki öğe birebir aynı, iki satır).
Hiçbir toplam sayıya çevrilip yeniden yazılmaz: `-0.00` `0` olmaz, `5.00` `5` olmaz, `00` `0` olmaz.

## case-sensitive-headers
month_header TOTAL, total_header verilmez (total), currency_header Total → columns [TOTAL, total, Total];
üçü birebir dizgi olarak farklı. 2026-07 1 TRY → ["2026-07","1","TRY"].

## unicode-no-normalization
month_header é (U+00E9), total_header e + U+0301 (iki kod noktası), currency_header " Para birimi " (başta ve
sonda boşluk). Kod noktası dizileri farklı olduğu için benzersiz; hiçbiri değişmeden yazılır.
2026-08 3.5 TRY → ["2026-08","3.5","TRY"].

## control-char-headers
month_header "Ay" + LF, total_header TAB + "Toplam", currency_header "Para" + U+0000 + "birimi". Sözleşme: Excel'e
özgü kurallar (denetim karakterleri) bu adımda denetlenmez; üçü boş değil ve farklı → geçerli, aynen yazılır.
2026-01 1 TRY → ["2026-01","1","TRY"].

## header-shifted-default
month_header Ay, currency_header month (total varsayılan): başlıklar Ay, total, month → çakışma yok.
2026-02 2 TRY → ["2026-02","2","TRY"]. Karşıt: month_header total → total, total, currency → INVALID_INPUT;
total_header ve currency_header ikisi Tutar → INVALID_INPUT.

## many-items
300 öğe: yıl 2001…2025, her yılda ay 01…12, sırayla. i = 0…299 öğe sırası; total = i (ondalıksız metin),
currency = TRY, USD, EUR (i mod 3 sırasıyla). Beklenen satır i = [yıl-ay, str(i), para birimi]; 300 satır, aynı sıra.
İlk satır ["2001-01","0","TRY"], 13. satır (i = 12) ["2002-01","12","TRY"], son satır (i = 299)
["2025-12","299","EUR"] (299 mod 3 = 2).
"""

M = ["month", "total", "currency"]
O = lambda ay, toplam, para: {"month": ay, "total": toplam, "currency": para}  # noqa: E731
G = lambda liste, **b: {"monthly_totals": liste, **b}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": {"columns": sutunlar, "rows": satirlar}}  # noqa: E731
N = "9" * 32
COK = [O(f"{2001 + i // 12:04d}-{i % 12 + 1:02d}", str(i), ["TRY", "USD", "EUR"][i % 3]) for i in range(300)]
TEK = [O("2026-01", "1", "TRY")]
VEKTORLER = [
    # girdi sınıfları
    {"id": "custom-headers", "case": "typical", "covers": ["custom-headers"], "oracle": "custom-headers",
     "input": G([O("2026-01", "1250.50", "TRY"), O("2026-02", "-35.5", "TRY"), O("2026-03", "0", "TRY")],
                month_header="Ay", total_header="Toplam", currency_header="Para birimi"),
     "expected": SONUC(["Ay", "Toplam", "Para birimi"],
                       [["2026-01", "1250.50", "TRY"], ["2026-02", "-35.5", "TRY"], ["2026-03", "0", "TRY"]])},
    {"id": "default-headers", "case": "typical", "covers": ["default-headers"], "oracle": "default-headers",
     "input": G([O("2026-01", "0.3", "TRY")]),
     "expected": SONUC(M, [["2026-01", "0.3", "TRY"]])},
    {"id": "partial-headers", "case": "typical", "covers": ["partial-headers"], "oracle": "partial-headers",
     "input": G([O("2025-11", "1500.75", "TRY"), O("2025-12", "-20", "TRY")], total_header="Tutar"),
     "expected": SONUC(["month", "Tutar", "currency"], [["2025-11", "1500.75", "TRY"], ["2025-12", "-20", "TRY"]])},
    # sınırlar
    {"id": "empty-list", "case": "boundary", "covers": ["empty-list"], "oracle": "empty-list",
     "input": G([]), "expected": SONUC(M, [])},
    {"id": "empty-list-partial-headers", "case": "boundary", "covers": ["case-sensitive-headers", "empty-list",
                                                                        "whitespace-headers"],
     "oracle": "empty-list", "input": G([], month_header=" ", total_header="Total"),
     "expected": SONUC([" ", "Total", "currency"], [])},
    {"id": "empty-list-header-collision", "case": "invalid", "covers": ["empty-list", "header-collision"],
     "oracle": "sozlesme", "input": G([], currency_header="month")},
    {"id": "date-bounds", "case": "boundary", "covers": ["currency-length", "month-range", "year-digits"],
     "oracle": "date-bounds",
     "input": G([O("0000-01", "1", "AAA"), O("9999-12", "2", "ZZZ"), O("2026-09", "3", "TRY"),
                 O("2026-10", "4", "EUR")]),
     "expected": SONUC(M, [["0000-01", "1", "AAA"], ["9999-12", "2", "ZZZ"], ["2026-09", "3", "TRY"],
                           ["2026-10", "4", "EUR"]])},
    {"id": "month-zero", "case": "invalid", "covers": ["month-range"], "oracle": "sozlesme",
     "input": G([O("2026-00", "1", "TRY")])},
    {"id": "month-thirteen", "case": "invalid", "covers": ["month-range"], "oracle": "sozlesme",
     "input": G([O("2026-13", "1", "TRY")])},
    {"id": "year-three-digits", "case": "invalid", "covers": ["year-digits"], "oracle": "sozlesme",
     "input": G([O("202-01", "1", "TRY")])},
    {"id": "currency-two-letters", "case": "invalid", "covers": ["currency-length"], "oracle": "sozlesme",
     "input": G([O("2026-01", "1", "TL")])},
    {"id": "currency-four-letters", "case": "invalid", "covers": ["currency-length"], "oracle": "sozlesme",
     "input": G([O("2026-01", "1", "TRYY")])},
    {"id": "currency-lowercase", "case": "invalid", "covers": ["currency-length"], "oracle": "sozlesme",
     "input": G([O("2026-01", "1", "try")])},
    {"id": "total-digit-bounds", "case": "boundary", "covers": ["total-fraction-digits", "total-integer-digits"],
     "oracle": "total-digit-bounds",
     "input": G([O("2026-01", N, "TRY"), O("2026-02", "-" + N + ".99999999", "TRY"),
                 O("2026-03", "0.00000001", "TRY"), O("2026-04", "-0.10000000", "TRY")]),
     "expected": SONUC(M, [["2026-01", N, "TRY"], ["2026-02", "-" + N + ".99999999", "TRY"],
                           ["2026-03", "0.00000001", "TRY"], ["2026-04", "-0.10000000", "TRY"]])},
    {"id": "total-33-digits", "case": "invalid", "covers": ["total-integer-digits"], "oracle": "sozlesme",
     "input": G([O("2026-01", "1" + "0" * 32, "TRY")])},
    {"id": "total-9-fraction-digits", "case": "invalid", "covers": ["total-fraction-digits"], "oracle": "sozlesme",
     "input": G([O("2026-01", "1.123456789", "TRY")])},
    {"id": "total-empty-fraction", "case": "invalid", "covers": ["total-fraction-digits"], "oracle": "sozlesme",
     "input": G([O("2026-01", "1.", "TRY")])},
    {"id": "header-min-length", "case": "boundary", "covers": ["header-min-length"], "oracle": "header-min-length",
     "input": G([O("2026-04", "12", "TRY")], month_header="A", total_header="B", currency_header="€"),
     "expected": SONUC(["A", "B", "€"], [["2026-04", "12", "TRY"]])},
    {"id": "header-empty", "case": "invalid", "covers": ["header-min-length"], "oracle": "sozlesme",
     "input": G(TEK, month_header="")},
    # uçlar
    {"id": "unsorted-duplicate-mixed", "case": "edge",
     "covers": ["byte-preserved-totals", "duplicate-items", "mixed-currency", "unsorted-months"],
     "oracle": "unsorted-duplicate-mixed",
     "input": G([O("2026-03", "007.10", "USD"), O("2026-01", "-0", "TRY"),
                 O("2026-03", "99999999999999999999999999999999.12345678", "TRY")]),
     "expected": SONUC(M, [["2026-03", "007.10", "USD"], ["2026-01", "-0", "TRY"],
                           ["2026-03", "99999999999999999999999999999999.12345678", "TRY"]])},
    {"id": "byte-preserved-totals", "case": "edge", "covers": ["byte-preserved-totals", "duplicate-items",
                                                                "mixed-currency"],
     "oracle": "byte-preserved-totals",
     "input": G([O("2026-01", "-0.00", "TRY"), O("2026-02", "5", "TRY"), O("2026-03", "5.00", "TRY"),
                 O("2026-04", "00", "TRY"), O("2026-05", "-007.10000000", "EUR"), O("2026-06", "0.10", "USD"),
                 O("2026-05", "5", "TRY"), O("2026-05", "5", "TRY")]),
     "expected": SONUC(M, [["2026-01", "-0.00", "TRY"], ["2026-02", "5", "TRY"], ["2026-03", "5.00", "TRY"],
                           ["2026-04", "00", "TRY"], ["2026-05", "-007.10000000", "EUR"],
                           ["2026-06", "0.10", "USD"], ["2026-05", "5", "TRY"], ["2026-05", "5", "TRY"]])},
    {"id": "case-sensitive-headers", "case": "edge", "covers": ["case-sensitive-headers"],
     "oracle": "case-sensitive-headers",
     "input": G([O("2026-07", "1", "TRY")], month_header="TOTAL", currency_header="Total"),
     "expected": SONUC(["TOTAL", "total", "Total"], [["2026-07", "1", "TRY"]])},
    {"id": "unicode-no-normalization", "case": "edge", "covers": ["unicode-no-normalization", "whitespace-headers"],
     "oracle": "unicode-no-normalization",
     "input": G([O("2026-08", "3.5", "TRY")], month_header="\u00e9", total_header="e\u0301",
                currency_header=" Para birimi "),
     "expected": SONUC(["\u00e9", "e\u0301", " Para birimi "], [["2026-08", "3.5", "TRY"]])},
    {"id": "control-char-headers", "case": "edge", "covers": ["control-char-headers"],
     "oracle": "control-char-headers",
     "input": G(TEK, month_header="Ay\n", total_header="\tToplam", currency_header="Para\u0000birimi"),
     "expected": SONUC(["Ay\n", "\tToplam", "Para\u0000birimi"], [["2026-01", "1", "TRY"]])},
    {"id": "header-shifted-default", "case": "edge", "covers": ["header-collision"],
     "oracle": "header-shifted-default",
     "input": G([O("2026-02", "2", "TRY")], month_header="Ay", currency_header="month"),
     "expected": SONUC(["Ay", "total", "month"], [["2026-02", "2", "TRY"]])},
    {"id": "header-collision-default", "case": "invalid", "covers": ["header-collision"], "oracle": "sozlesme",
     "input": G(TEK, month_header="total")},
    {"id": "headers-equal-explicit", "case": "invalid", "covers": ["header-collision"], "oracle": "sozlesme",
     "input": G(TEK, total_header="Tutar", currency_header="Tutar")},
    {"id": "month-trailing-newline", "case": "invalid", "covers": ["full-match"], "oracle": "sozlesme",
     "input": G([O("2026-01\n", "1", "TRY")])},
    {"id": "month-fullwidth-digits", "case": "invalid", "covers": ["full-match"], "oracle": "sozlesme",
     "input": G([O("\uff12\uff10\uff12\uff16-01", "1", "TRY")])},
    {"id": "many-items", "case": "edge", "covers": ["many-items"], "oracle": "many-items",
     "input": G(COK), "expected": SONUC(M, [[o["month"], o["total"], o["currency"]] for o in COK])},
    # genel geçersizler
    {"id": "missing-monthly-totals", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "monthly-totals-null", "case": "invalid", "oracle": "sozlesme", "input": {"monthly_totals": None}},
    {"id": "item-null", "case": "invalid", "oracle": "sozlesme", "input": G([None])},
    {"id": "item-missing-currency", "case": "invalid", "oracle": "sozlesme",
     "input": G([{"month": "2026-01", "total": "1"}])},
    {"id": "item-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": G([{"month": "2026-01", "total": "1", "currency": "TRY", "note": "x"}])},
    {"id": "total-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": G([{"month": "2026-01", "total": 1.5, "currency": "TRY"}])},
    {"id": "one-bad-item", "case": "invalid", "oracle": "sozlesme",
     "input": G([O("2026-01", "10", "TRY"), O("2026-02", "1,5", "TRY"), O("2026-03", "30", "TRY")])},
    {"id": "header-null", "case": "invalid", "oracle": "sozlesme", "input": G(TEK, month_header=None)},
    {"id": "extra-root-field", "case": "invalid", "oracle": "sozlesme", "input": G(TEK, sheet_name="Rapor")},
    {"id": "whole-upstream-response", "case": "invalid", "oracle": "sozlesme",
     "input": {"ok": True, "result": {"monthly_totals": []}}},
]
