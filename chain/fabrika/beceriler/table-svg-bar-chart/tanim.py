from fabrika.sema import SUTUN_ADI, TABLO

AD = "table-svg-bar-chart"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Draw an SVG bar chart from a label column and a non-negative decimal value column of the shared table, "
            "with fixed margins, exact-fraction coordinates rounded half up to 2 decimals and escaped text.")
GOVDE = (
    "Ortak tablonun bir etiket ve bir değer sütunundan sütun grafiği (SVG 1.1: rect, line, text) çizer; yerleşim "
    "kuralları sabittir.\n\n"
    "Girdi: `table` (ortak tablo, 1–200 satır), `label_column` ve `value_column` (tabloda bulunan, birbirinden "
    "farklı adlar), `title` (0–200 karakter), `width` (200–2000 tam sayı), `height` (150–2000 tam sayı); hepsi "
    "zorunlu, başka alan yok. Değer hücreleri `-?[0-9]{1,15}(\\.[0-9]{1,8})?` ondalık metnidir ve 0 ya da pozitif "
    "olmalıdır (eksi değer INVALID_INPUT). Etiket hücreleri herhangi bir metindir.\n\n"
    "Sayı yazımı: her koordinat ve uzunluk kesin kesirle hesaplanır, ⌊x·100 + ½⌋ / 100 ile 2 basamağa yuvarlanır, "
    "kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır, `-0` → `0`. Metin kaçışı: `&` → `&amp;`, `<` → "
    "`&lt;`, `>` → `&gt;`, `\"` → `&quot;`.\n\n"
    "Yerleşim: L = 60, T = 40, PW = width − 80, PH = height − 90. Satırlar LF ile biter, girinti yok: `<svg …>`, "
    "beyaz arka plan `rect`, başlık boş değilse `text` (x = W/2, y = 24, font-size 16), eksen `line` (60, T+PH) → "
    "(60+PW, T+PH), sonra her satır için `rect` ve etiket `text` (y = H−30, font-size 12), en son `</svg>`. n satır, "
    "S = PW/n, M = en büyük değer: BW = 0,8·S, x = 60 + i·S + 0,1·S, h = (M = 0 ise 0, değilse PH·v/M), y = T + PH − "
    "h, etiket X = 60 + i·S + S/2. Çıktı: `svg` (metin).\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
TABLO_200 = {**TABLO, "properties": {**TABLO["properties"],
                                     "rows": {**TABLO["properties"]["rows"], "minItems": 1, "maxItems": 200}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "label_column", "value_column", "title", "width", "height"],
    "description": "Ortak tablo (1–200 satır), etiket ve değer sütunu adları, başlık (0–200 karakter), genişlik "
                   "200–2000, yükseklik 150–2000.",
    "properties": {
        "table": TABLO_200,
        "label_column": SUTUN_ADI,
        "value_column": SUTUN_ADI,
        "title": {"type": "string", "maxLength": 200},
        "width": {"type": "integer", "minimum": 200, "maximum": 2000},
        "height": {"type": "integer", "minimum": 150, "maximum": 2000},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["svg"],
                "properties": {"svg": {"type": "string", "description": "SVG metni; her satır LF ile biter."}}}
BOLUMLER = ["decimal-values", "integer-values", "other-columns"]
SINIRLAR = ["row-count", "size-range", "title-empty", "title-length", "zero-max"]
UCLAR = ["empty-label", "escape", "rounding-carry", "rounding-half-up", "tiny-ratio", "trailing-zeros"]
KAPSAM = {
    "integer-values": "Tam sayı değerler (sözleşme örneği dahil): koordinatlar kesin ya da iki basamağa yuvarlı.",
    "decimal-values": "Ondalık değerler (`2.5`, `7.25`, `0.125`): yükseklik PH·v/M kesin kesirle.",
    "other-columns": "Tabloda başka sütunlar da var; değer sütunu etiketten önce: yalnız iki sütun kullanılır.",
    "row-count": "1 satır (S = PW) ve 200 satır geçerli; 0 ve 201 satır INVALID_INPUT.",
    "size-range": "Genişlik 200 ve 2000, yükseklik 150 ve 2000 geçerli; 199, 2001, 149, 2001, kesirli ve metin "
                  "INVALID_INPUT.",
    "title-empty": "Boş başlık: başlık satırı yazılmaz.",
    "title-length": "200 karakterlik başlık geçerli, 201 INVALID_INPUT.",
    "zero-max": "M = 0 (`0`, `000.00000000`): bütün yükseklikler 0, y = T + PH.",
    "rounding-half-up": "Tam yarımlar yukarı: 63.025 → 63.03, 123.525 → 123.53, 75.125 → 75.13, 7.625 → 7.63 "
                        "(çifte yuvarlama ya da ikili kayan nokta farklı verir).",
    "rounding-carry": "33.995 → `34`, 67.005 → `67.01`: yuvarlama tam sayıya taşar, sıfırlar atılır.",
    "trailing-zeros": "Sondaki sıfırlar atılır: 24.20 → `24.2`, 70.50 → `70.5`, 40.00 → `40`.",
    "tiny-ratio": "15 basamaklı en büyük değer, 8 ondalıklı ve baştaki sıfırlı değer: yükseklik `0`, y `100`.",
    "escape": "Başlık ve etiketlerde `&`, `<`, `>`, `\"` kaçırılır; `'` kaçırılmaz; `&amp;` yeniden kaçırılır.",
    "empty-label": "Boş etiket boş `text` öğesi verir.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "value-negative"
OGRETI = ("Çizim alanı solda 60, üstte 40, sağda 20, altta 50 birim boşlukla ayrılır. n sütunun her biri PW/n "
          "genişliğinde bir dilime oturur, dilimin %80'ini kaplar; yükseklik en büyük değere oranla PH'ye ölçeklenir. "
          "Bütün sayılar kesin kesirden iki basamağa yarım yukarı yuvarlanır, sondaki sıfırlar atılır.")
KAYNAK = ("Kaynak: W3C Scalable Vector Graphics (SVG) 1.1 Second Edition (2011), rect, line ve text öğeleri; "
          "yerleşim özgün kuraldır. Beklenen SVG satırları beceri koşusundan önce elle, sözleşmedeki satır kalıbıyla "
          "birebir yazıldı; koordinatlar kesin kesirle hesaplanıp yarım yukarı 2 basamağa yuvarlandı. Karalamada "
          "sözleşme metninden ayrı yazılmış küçük bir çiziciyle (Fraction) karşı sınandı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. PW = W − 80, PH = H − 90, T + PH = H − 50, eksen x2 = W − 20, etiket y = H − 30, başlık x = W/2.
S = PW/n, BW = 0,8·S, x = 60 + i·S + 0,1·S, h = PH·v/M, y = T + PH − h, etiket X = 60 + i·S + S/2.
Yuvarlama: ⌊x·100 + ½⌋ / 100, sondaki sıfırlar atılır. Satırlar sözleşmedeki kalıpla birebir; her biri LF ile biter.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor; vektöre konmadı):
- `-0` ya da `-0.0` değer hücresi: sayıca 0, ama eksi işaretli; "eksi değer geçersiz" kuralına girip girmediği
  yazılı değil.
- Etiket ya da başlıkta satır sonu: kaçırılmaz, çıktı satır yapısını bozar; sınanmadı.

## integer-values
Sözleşme örneği (200×150, Oca 10, Şub 5): PW 120, PH 60, S 60, M 10; Oca x 66, BW 48, h 60, y 40, X 90; Şub x 126,
h 30, y 70, X 150; başlık x 100, eksen y 100, x2 180, etiket y 120.
380×290, kod/adet/ürün, adet 30, 15, 45: PW 300, PH 200, S 100, BW 80, M 45. A: x 70, h 200·30/45 = 133,33…
→ 133.33, y 240 − 133,33… = 106,66… → 106.67, X 110. B: x 170, h 66,66… → 66.67, y 173,33… → 173.33, X 210.
C: x 270, h 200, y 40, X 310. Başlık x 190, eksen y 240, x2 360, etiket y 260.

## other-columns
Yukarıdaki 380×290 vektörü: `kod` sütunu kullanılmaz, değer sütunu (`adet`) etiket sütunundan (`ürün`) önce.

## decimal-values
200×150, değerler 2.5, 10, 7.25: n 3, S 40, BW 32, x 64, 104, 144, X 80, 120, 160; M 10, h = 6v: 15, 60, 43.5;
y = 100 − h: 85, 40, 56.5. Başlık `Ondalık` x 100.

## row-count
1 satır (200×150, `Tek` 7): S 120, BW 96, x 72, h 60, y 40, X 120.
200 satır (280×289): PW 200, PH 199, S 1, BW 0.8, M 199; satır i (etiket `r{i}`, değer i): x = 60,1 + i, h = i,
y = 239 − i, X = 60,5 + i; eksen y 239, x2 260, etiket y 259, başlık `200` x 140.

## size-range
En küçük boyut: sözleşme örneği (200×150). En büyük: 2000×2000, a 3, b 1: PW 1920, PH 1910, S 960, BW 768;
a x 156, h 1910, y 40, X 540; b x 1116, h 1910/3 = 636,66… → 636.67, y 1950 − 636,66… = 1313,33… → 1313.33,
X 1500. Eksen y 1950, x2 1980, etiket y 1970, başlık x 1000.

## title-empty
Boş başlıkta başlık satırı yok (1 satırlık vektör, 33.995 vektörü, 0.0000…1 vektörü).

## title-length
2000×2000 vektöründe başlık 200 × `T`.

## zero-max
200×150, değerler `0` ve `000.00000000`: M = 0 → h 0, y 100; x 66, 126, BW 48, X 90, 150; başlık `Sıfır`.

## rounding-half-up
201×151, değerler 0.125, 0.25, 0.5, 1: PW 121, PH 61, S 30,25, BW 24,2, M 1. x0 = 60 + 3,025 = 63,025 →
⌊6302,5 + 0,5⌋ = 6303 → 63.03; x1 = 93,275 → 93.28; x2 = 123,525 → 123.53; x3 = 153,775 → 153.78.
X = 75,125 → 75.13; 105,375 → 105.38; 135,625 → 135.63; 165,875 → 165.88.
h = 61·v: 7,625 → 7.63 (y 93,375 → 93.38); 15.25 (y 85.75); 30.5 (y 70.5); 61 (y 40).
Başlık `Yuvarlama` x 100.5, eksen y 101, x2 181, etiket y 121.

## trailing-zeros
Aynı vektör: BW 24,20 → `24.2`, h 30,50 → `30.5`, y 40,00 → `40`.

## rounding-carry
200×151, değerler 6799 ve 12200: PW 120, PH 61, S 60, BW 48, x 66, 126, X 90, 150. h0 = 61·6799/12200 =
414739/12200 = 33,995 → ⌊3399,5 + 0,5⌋ = 3400 → `34`; y0 = 101 − 33,995 = 67,005 → `67.01`. h1 61, y1 40.
Başlık boş; eksen y 101, x2 180, etiket y 121.

## tiny-ratio
200×150, değerler 999999999999999, 1, 007.50000000: M = 999999999999999; a h 60, y 40; b h = 60/M ≈ 6·10⁻¹⁴ →
`0`, y = 100 − 6·10⁻¹⁴ → ⌊9999,99… + 0,5⌋ = 10000 → `100`; c h = 450/M → `0`, y `100`. x 64, 104, 144, BW 32,
X 80, 120, 160.

## escape
200×150, başlık `A & B <C> "q" 'x'` → `A &amp; B &lt;C&gt; &quot;q&quot; 'x'`; etiketler `<b>` → `&lt;b&gt;`,
`&amp;` → `&amp;amp;`, `` (boş). Değerler 1, 1, 0: n 3, S 40, BW 32, x 64, 104, 144, h 60, 60, 0,
y 40, 40, 100, X 80, 120, 160.

## empty-label
Aynı vektörün üçüncü satırı: `<text x="160" y="120" …></text>`.
'''

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, etiket, deger, baslik, w, h):
    return {"table": tablo, "label_column": etiket, "value_column": deger, "title": baslik, "width": w, "height": h}


def AC(w, h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>']


def BASLIK(x, metin):
    return f'<text x="{x}" y="24" text-anchor="middle" font-family="sans-serif" font-size="16">{metin}</text>'


def EKSEN(y, x2):
    return f'<line x1="60" y1="{y}" x2="{x2}" y2="{y}" stroke="#333333" stroke-width="1"/>'


def SUTUN(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4c78a8"/>'


def ETIKET(x, y, metin):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="12">{metin}</text>'


def SVG(*satirlar):
    duz = []
    for s in satirlar:
        duz.extend(s if isinstance(s, list) else [s])
    return {"svg": "".join(s + "\n" for s in duz + ["</svg>"])}


def basari(kimlik, case, covers, oracle, girdi, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ORNEK = G(T(["ay", "adet"], [["Oca", "10"], ["Şub", "5"]]), "ay", "adet", "Satış", 200, 150)
IKI = T(["e", "v"], [["a", "1"], ["b", "2"]])


def V(deger):
    return G(T(["e", "v"], [["a", "1"], ["b", deger]]), "e", "v", "", 200, 150)


VEKTORLER = [
    basari("ornek", "typical", ["integer-values", "size-range"], "integer-values", ORNEK,
           SVG(AC(200, 150), BASLIK("100", "Satış"), EKSEN("100", "180"),
               SUTUN("66", "40", "48", "60"), ETIKET("90", "120", "Oca"),
               SUTUN("126", "70", "48", "30"), ETIKET("150", "120", "Şub"))),
    basari("other-columns", "typical", ["integer-values", "other-columns"], "other-columns",
           G(T(["kod", "adet", "ürün"], [["k1", "30", "A"], ["k2", "15", "B"], ["k3", "45", "C"]]),
             "ürün", "adet", "Q1", 380, 290),
           SVG(AC(380, 290), BASLIK("190", "Q1"), EKSEN("240", "360"),
               SUTUN("70", "106.67", "80", "133.33"), ETIKET("110", "260", "A"),
               SUTUN("170", "173.33", "80", "66.67"), ETIKET("210", "260", "B"),
               SUTUN("270", "40", "80", "200"), ETIKET("310", "260", "C"))),
    basari("decimal-values", "typical", ["decimal-values"], "decimal-values",
           G(T(["e", "v"], [["a", "2.5"], ["b", "10"], ["c", "7.25"]]), "e", "v", "Ondalık", 200, 150),
           SVG(AC(200, 150), BASLIK("100", "Ondalık"), EKSEN("100", "180"),
               SUTUN("64", "85", "32", "15"), ETIKET("80", "120", "a"),
               SUTUN("104", "40", "32", "60"), ETIKET("120", "120", "b"),
               SUTUN("144", "56.5", "32", "43.5"), ETIKET("160", "120", "c"))),
    # sınırlar
    basari("single-row", "boundary", ["row-count", "title-empty"], "row-count",
           G(T(["e", "v"], [["Tek", "7"]]), "e", "v", "", 200, 150),
           SVG(AC(200, 150), EKSEN("100", "180"), SUTUN("72", "40", "96", "60"), ETIKET("120", "120", "Tek"))),
    basari("rows-200", "boundary", ["row-count"], "row-count",
           G(T(["e", "v"], [[f"r{i}", str(i)] for i in range(200)]), "e", "v", "200", 280, 289),
           SVG(AC(280, 289), BASLIK("140", "200"), EKSEN("239", "260"),
               *[[SUTUN(f"{60 + i}.1", str(239 - i), "0.8", str(i)), ETIKET(f"{60 + i}.5", "259", f"r{i}")]
                 for i in range(200)])),
    gecersiz("rows-0", G(T(["e", "v"], []), "e", "v", "", 200, 150), ["row-count"]),
    gecersiz("rows-201", G(T(["e", "v"], [["a", "1"]] * 201), "e", "v", "", 200, 150), ["row-count"]),
    basari("size-max", "boundary", ["size-range", "title-length"], "size-range",
           G(T(["e", "v"], [["a", "3"], ["b", "1"]]), "e", "v", "T" * 200, 2000, 2000),
           SVG(AC(2000, 2000), BASLIK("1000", "T" * 200), EKSEN("1950", "1980"),
               SUTUN("156", "40", "768", "1910"), ETIKET("540", "1970", "a"),
               SUTUN("1116", "1313.33", "768", "636.67"), ETIKET("1500", "1970", "b"))),
    gecersiz("width-2001", G(IKI, "e", "v", "", 2001, 150), ["size-range"]),
    gecersiz("height-149", G(IKI, "e", "v", "", 200, 149), ["size-range"]),
    gecersiz("height-2001", G(IKI, "e", "v", "", 200, 2001), ["size-range"]),
    gecersiz("width-fraction", G(IKI, "e", "v", "", 200.5, 150), ["size-range"]),
    gecersiz("width-string", G(IKI, "e", "v", "", "200", 150), ["size-range"]),
    gecersiz("title-201", G(IKI, "e", "v", "T" * 201, 200, 150), ["title-length"]),
    basari("zero-max", "boundary", ["zero-max"], "zero-max",
           G(T(["e", "v"], [["a", "0"], ["b", "000.00000000"]]), "e", "v", "Sıfır", 200, 150),
           SVG(AC(200, 150), BASLIK("100", "Sıfır"), EKSEN("100", "180"),
               SUTUN("66", "100", "48", "0"), ETIKET("90", "120", "a"),
               SUTUN("126", "100", "48", "0"), ETIKET("150", "120", "b"))),
    # uçlar
    basari("rounding-half-up", "edge", ["decimal-values", "rounding-half-up", "trailing-zeros"], "rounding-half-up",
           G(T(["e", "v"], [["a", "0.125"], ["b", "0.25"], ["c", "0.5"], ["d", "1"]]), "e", "v", "Yuvarlama",
             201, 151),
           SVG(AC(201, 151), BASLIK("100.5", "Yuvarlama"), EKSEN("101", "181"),
               SUTUN("63.03", "93.38", "24.2", "7.63"), ETIKET("75.13", "121", "a"),
               SUTUN("93.28", "85.75", "24.2", "15.25"), ETIKET("105.38", "121", "b"),
               SUTUN("123.53", "70.5", "24.2", "30.5"), ETIKET("135.63", "121", "c"),
               SUTUN("153.78", "40", "24.2", "61"), ETIKET("165.88", "121", "d"))),
    basari("rounding-carry", "edge", ["rounding-carry", "title-empty", "trailing-zeros"], "rounding-carry",
           G(T(["e", "v"], [["x", "6799"], ["y", "12200"]]), "e", "v", "", 200, 151),
           SVG(AC(200, 151), EKSEN("101", "180"),
               SUTUN("66", "67.01", "48", "34"), ETIKET("90", "121", "x"),
               SUTUN("126", "40", "48", "61"), ETIKET("150", "121", "y"))),
    basari("tiny-ratio", "edge", ["title-empty", "tiny-ratio"], "tiny-ratio",
           G(T(["e", "v"], [["a", "999999999999999"], ["b", "1"], ["c", "007.50000000"]]), "e", "v", "", 200, 150),
           SVG(AC(200, 150), EKSEN("100", "180"),
               SUTUN("64", "40", "32", "60"), ETIKET("80", "120", "a"),
               SUTUN("104", "100", "32", "0"), ETIKET("120", "120", "b"),
               SUTUN("144", "100", "32", "0"), ETIKET("160", "120", "c"))),
    basari("escape", "edge", ["empty-label", "escape"], "escape",
           G(T(["e", "v"], [["<b>", "1"], ["&amp;", "1"], ["", "0"]]), "e", "v", "A & B <C> \"q\" 'x'", 200, 150),
           SVG(AC(200, 150), BASLIK("100", "A &amp; B &lt;C&gt; &quot;q&quot; 'x'"), EKSEN("100", "180"),
               SUTUN("64", "40", "32", "60"), ETIKET("80", "120", "&lt;b&gt;"),
               SUTUN("104", "40", "32", "60"), ETIKET("120", "120", "&amp;amp;"),
               SUTUN("144", "100", "32", "0"), ETIKET("160", "120", ""))),
    # sözleşmedeki geçersizler
    gecersiz("value-negative", V("-1")),
    gecersiz("value-comma", V("1,5")),
    gecersiz("width-199", G(IKI, "e", "v", "", 199, 150), ["size-range"]),
    gecersiz("same-column", G(IKI, "v", "v", "", 200, 150)),
    # değer biçimi
    gecersiz("value-negative-decimal", V("-0.5")),
    gecersiz("value-plus", V("+1")),
    gecersiz("value-exponent", V("1e3")),
    gecersiz("value-empty", V("")),
    gecersiz("value-trailing-dot", V("1.")),
    gecersiz("value-leading-dot", V(".5")),
    gecersiz("value-nine-decimals", V("1.123456789")),
    gecersiz("value-sixteen-digits", V("1234567890123456")),
    gecersiz("value-space", V(" 1")),
    gecersiz("value-text", V("abc")),
    # sütunlar ve şema
    gecersiz("label-column-missing", G(IKI, "x", "v", "", 200, 150)),
    gecersiz("value-column-missing", G(IKI, "e", "x", "", 200, 150)),
    gecersiz("column-case", G(IKI, "E", "v", "", 200, 150)),
    gecersiz("row-short", G(T(["e", "v"], [["a", "1"], ["b"]]), "e", "v", "", 200, 150)),
    gecersiz("cell-number", G(T(["e", "v"], [["a", 1]]), "e", "v", "", 200, 150)),
    gecersiz("duplicate-columns", G(T(["e", "e"], [["a", "1"]]), "e", "e", "", 200, 150)),
    gecersiz("title-null", G(IKI, "e", "v", None, 200, 150)),
    gecersiz("missing-title", {k: v for k, v in G(IKI, "e", "v", "", 200, 150).items() if k != "title"}),
    gecersiz("missing-width", {k: v for k, v in G(IKI, "e", "v", "", 200, 150).items() if k != "width"}),
    gecersiz("extra-field", {**G(IKI, "e", "v", "", 200, 150), "color": "#000000"}),
]
