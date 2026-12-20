from fabrika.sema import SUTUN_ADI, TABLO

AD = "table-svg-line-chart"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Draw an SVG line chart from a label column and a decimal value column (negatives allowed) of the shared "
            "table, with fixed margins, min-max scaling, exact-fraction coordinates rounded half up to 2 decimals.")
GOVDE = (
    "Ortak tablonun bir etiket ve bir değer sütunundan çizgi grafiği (SVG 1.1: polyline, circle, line, text) "
    "çizer; yerleşim kuralları sabittir.\n\n"
    "Girdi: `table` (ortak tablo, 1–200 satır), `label_column` ve `value_column` (tabloda bulunan, birbirinden "
    "farklı adlar), `title` (0–200 karakter), `width` (200–2000 tam sayı), `height` (150–2000 tam sayı); hepsi "
    "zorunlu, başka alan yok. Değer hücreleri `-?[0-9]{1,15}(\\.[0-9]{1,8})?` ondalık metnidir; eksi olabilir. "
    "Etiket hücreleri herhangi bir metindir.\n\n"
    "Sayı yazımı: her koordinat kesin kesirle hesaplanır, ⌊x·100 + ½⌋ / 100 ile 2 basamağa yuvarlanır, kesirli "
    "kısmın sondaki sıfırları ve gereksiz nokta atılır, `-0` → `0`. Metin kaçışı: `&` → `&amp;`, `<` → `&lt;`, "
    "`>` → `&gt;`, `\"` → `&quot;`.\n\n"
    "Yerleşim: T = 40, PW = width − 80, PH = height − 90. Satırlar LF ile biter, girinti yok: `<svg …>`, beyaz arka "
    "plan `rect`, başlık boş değilse `text` (x = W/2, y = 24, font-size 16), eksen `line` (60, T+PH) → (60+PW, T+PH), "
    "sonra `polyline` (noktalar `X,Y` biçiminde tek boşlukla ayrılır), sonra her satır için `circle` (r 3) ve hemen "
    "ardından etiket `text` (x = X(i), y = H−30, font-size 12), en son `</svg>`. X(i) = (n = 1 ise 60 + PW/2, değilse "
    "60 + i·PW/(n−1)); Y(i) = (en büyük = en küçük ise T + PH/2, değilse T + PH − PH·(v − mn)/(mx − mn)). Çıktı: "
    "`svg` (metin).\n\n"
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
BOLUMLER = ["mixed-sign", "negative-values", "positive-values"]
SINIRLAR = ["equal-values", "row-count", "size-range", "title-empty", "title-length"]
UCLAR = ["empty-label", "escape", "large-decimals", "rounding-carry", "rounding-half-up", "trailing-zeros"]
KAPSAM = {
    "mixed-sign": "Eksi ve artı değerler birlikte (sözleşme örneği): mn eksi, ölçek mx − mn.",
    "positive-values": "Yalnız artı değerler, başka sütunlu tablo; Y kesirli (186,66… → 186.67).",
    "negative-values": "Yalnız eksi değerler (−5, −10, −7.5): en büyük −5 üstte.",
    "row-count": "1 satır (X = 60 + PW/2, Y = T + PH/2, tek noktalı polyline) ve 200 satır geçerli; 0 ve 201 satır "
                 "INVALID_INPUT.",
    "equal-values": "mx = mn (`-3`, `-3.00000000`, `-003`): bütün Y = T + PH/2.",
    "size-range": "Genişlik 200 ve 2000, yükseklik 150 ve 2000 geçerli; 199, 2001, 149, 2001, kesirli ve metin "
                  "INVALID_INPUT.",
    "title-empty": "Boş başlık: başlık satırı yazılmaz (sözleşme örneği dahil).",
    "title-length": "200 karakterlik başlık geçerli, 201 INVALID_INPUT.",
    "rounding-half-up": "Tam yarımlar yukarı: X 75.125 → 75.13, 135.625 → 135.63; Y 78.125 → 78.13, 47.625 → 47.63 "
                        "(çifte yuvarlama ya da ikili kayan nokta farklı verir).",
    "rounding-carry": "Y 67.005 → `67.01`, 66.995 → `67`: yuvarlama tam sayıya taşar, sıfırlar atılır.",
    "trailing-zeros": "Sondaki sıfırlar atılır: 85.750 → `85.75`, 120.50 → `120.5`, 181.00 → `181`.",
    "large-decimals": "15 basamaklı ±999999999999999 ve `000.00000001`: Y 100, 40, 70.",
    "escape": "Başlık ve etiketlerde `&`, `<`, `>`, `\"` kaçırılır; `'` kaçırılmaz; `&amp;` yeniden kaçırılır.",
    "empty-label": "Boş etiket boş `text` öğesi verir.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "value-abc"
OGRETI = ("Noktalar çizim alanının genişliğine eşit aralıklarla dizilir (tek noktada ortaya); dikeyde en küçük "
          "değer eksene, en büyük değer üst kenara oturur, hepsi eşitse noktalar ortada durur. Önce bütün "
          "noktaları birleştiren polyline, sonra her nokta için daire ve etiket yazılır; sayılar kesin kesirden iki "
          "basamağa yarım yukarı yuvarlanır.")
KAYNAK = ("Kaynak: W3C Scalable Vector Graphics (SVG) 1.1 Second Edition (2011), polyline, circle, line ve text "
          "öğeleri; yerleşim özgün kuraldır. Beklenen SVG satırları beceri koşusundan önce elle, sözleşmedeki satır "
          "kalıbıyla birebir yazıldı; koordinatlar kesin kesirle hesaplanıp yarım yukarı 2 basamağa yuvarlandı. "
          "Karalamada sözleşme metninden ayrı yazılmış küçük bir çiziciyle (Fraction) karşı sınandı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. PW = W − 80, PH = H − 90, T + PH = H − 50, eksen x2 = W − 20, etiket y = H − 30, başlık x = W/2.
X(i) = 60 + i·PW/(n − 1) (n = 1: 60 + PW/2); Y = T + PH − PH·(v − mn)/(mx − mn) (mx = mn: T + PH/2).
Yuvarlama: ⌊x·100 + ½⌋ / 100, sondaki sıfırlar atılır. Satırlar sözleşmedeki kalıpla birebir; her biri LF ile biter.

Varsayımlar: yok. (Koordinatlar hep T ile T + PH, 60 ile 60 + PW arasında olduğundan `-0` yazımı oluşmaz.)

## mixed-sign
Sözleşme örneği (200×150; Pzt −2, Sal 4, Çar 1): PW 120, PH 60, X 60, 120, 180; mn −2, mx 4; Y 100, 40,
100 − 60·3/6 = 70. Polyline `60,100 120,40 180,70`; eksen y 100, x2 180; etiket y 120; başlık yok.

## positive-values
380×290, ay/gelir/gider, gelir 100, 250, 180, 400: PW 300, PH 200, n 4, X 60, 160, 260, 360; mn 100, mx 400;
Y = 240 − 200·(v − 100)/300: 240, 140, 240 − 53,33… = 186,66… → 186.67, 40. Başlık `Gelir` x 190, eksen y 240,
x2 360, etiket y 260.

## negative-values
200×150, −5, −10, −7.5: X 60, 120, 180; mn −10, mx −5; Y = 100 − 12·(v + 10): 40, 100, 70. Başlık `Eksi` x 100.

## row-count
1 satır (201×151, `t` 5): PW 121, PH 61; X = 60 + 60,5 = 120.5; mx = mn → Y = 40 + 30,5 = 70.5. Polyline
`120.5,70.5`; başlık `Tek` x 100.5; eksen y 101, x2 181; etiket y 121.
200 satır (279×289): PW 199, PH 199; X(i) = 60 + i; değer i − 100, mn −100, mx 99 → Y = 239 − i; etiket `g{i}`,
y 259; eksen y 239, x2 259; başlık yok.

## equal-values
200×150, `-3`, `-3.00000000`, `-003` (hepsi −3): Y = 40 + 30 = 70; X 60, 120, 180.

## size-range
En küçük: sözleşme örneği (200×150). En büyük: 2000×2000, a 1, b −1: PW 1920, PH 1910; X 60, 1980; Y 40, 1950.
Eksen y 1950, x2 1980, etiket y 1970, başlık x 1000.

## title-empty
Sözleşme örneği ve 200 satırlık, eşit değerli, 6799/6801 ve büyük ondalıklı vektörler: başlık satırı yok.

## title-length
2000×2000 vektöründe başlık 200 × `T`.

## rounding-half-up
201×151, 9 satır `p0`…`p8`, değerler −0.75, 0.75, −0.25, 0.25, −1, 1, −0.5, 0.5, 0 (k = 4·(v + 1): 1, 7, 3, 5, 0,
8, 2, 6, 4). PW 121, PH 61; X(i) = 60 + 15,125·i: 60, 75,125 → 75.13, 90.25, 105,375 → 105.38, 120.5,
135,625 → 135.63, 150.75, 165,875 → 165.88, 181. Y = 101 − 7,625·k: k1 93,375 → 93.38, k7 47,625 → 47.63,
k3 78,125 → 78.13, k5 62,875 → 62.88, k0 101, k8 40, k2 85.75, k6 55.25, k4 70.5. Başlık `Y` x 100.5, eksen y 101,
x2 181, etiket y 121.

## trailing-zeros
Aynı vektör: 85,750 → `85.75`, 120,50 → `120.5`, 181,00 → `181`, 70,50 → `70.5`.

## rounding-carry
200×151, değerler 0, 6799, 6801, 12200: n 4, X 60, 100, 140, 180; mn 0, mx 12200, PH 61.
Y1 = 101 − 61·6799/12200 = 101 − 33,995 = 67,005 → `67.01`; Y2 = 101 − 34,005 = 66,995 → ⌊6699,5 + 0,5⌋ = 6700 →
`67`; Y0 101, Y3 40. Eksen y 101, x2 180, etiket y 121.

## large-decimals
200×150, −999999999999999, 999999999999999, 000.00000001: mn −M, mx M (M = 999999999999999); Y0 100, Y1 40,
Y2 = 100 − 60·(M + 10⁻⁸)/(2M) = 70 − 3·10⁻²³ → `70`. X 60, 120, 180.

## escape
200×150, başlık `A & B <C> "q" 'x'` → `A &amp; B &lt;C&gt; &quot;q&quot; 'x'`; etiketler `<b>` → `&lt;b&gt;`,
`&amp;` → `&amp;amp;`, `` (boş). Değerler 1, 2, 3: X 60, 120, 180; Y 100, 70, 40.

## empty-label
Aynı vektörün üçüncü satırı: `<text x="180" y="120" …></text>`.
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


def CIZGI(noktalar):
    return f'<polyline points="{noktalar}" fill="none" stroke="#4c78a8" stroke-width="2"/>'


def NOKTA(x, y):
    return f'<circle cx="{x}" cy="{y}" r="3" fill="#4c78a8"/>'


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


ORNEK = G(T(["gün", "°C"], [["Pzt", "-2"], ["Sal", "4"], ["Çar", "1"]]), "gün", "°C", "", 200, 150)
IKI = T(["e", "v"], [["a", "1"], ["b", "2"]])
YUV_K = [1, 7, 3, 5, 0, 8, 2, 6, 4]
YUV_X = ["60", "75.13", "90.25", "105.38", "120.5", "135.63", "150.75", "165.88", "181"]
YUV_Y = ["93.38", "47.63", "78.13", "62.88", "101", "40", "85.75", "55.25", "70.5"]
YUV_V = ["-0.75", "0.75", "-0.25", "0.25", "-1", "1", "-0.5", "0.5", "0"]


def V(deger):
    return G(T(["e", "v"], [["a", "1"], ["b", deger]]), "e", "v", "", 200, 150)


VEKTORLER = [
    basari("ornek", "typical", ["mixed-sign", "size-range", "title-empty"], "mixed-sign", ORNEK,
           SVG(AC(200, 150), EKSEN("100", "180"), CIZGI("60,100 120,40 180,70"),
               NOKTA("60", "100"), ETIKET("60", "120", "Pzt"),
               NOKTA("120", "40"), ETIKET("120", "120", "Sal"),
               NOKTA("180", "70"), ETIKET("180", "120", "Çar"))),
    basari("positive-values", "typical", ["positive-values"], "positive-values",
           G(T(["ay", "gelir", "gider"], [["Oca", "100", "x"], ["Şub", "250", "y"], ["Mar", "180", "z"],
                                           ["Nis", "400", "w"]]), "ay", "gelir", "Gelir", 380, 290),
           SVG(AC(380, 290), BASLIK("190", "Gelir"), EKSEN("240", "360"),
               CIZGI("60,240 160,140 260,186.67 360,40"),
               NOKTA("60", "240"), ETIKET("60", "260", "Oca"),
               NOKTA("160", "140"), ETIKET("160", "260", "Şub"),
               NOKTA("260", "186.67"), ETIKET("260", "260", "Mar"),
               NOKTA("360", "40"), ETIKET("360", "260", "Nis"))),
    basari("negative-values", "typical", ["negative-values"], "negative-values",
           G(T(["e", "v"], [["a", "-5"], ["b", "-10"], ["c", "-7.5"]]), "e", "v", "Eksi", 200, 150),
           SVG(AC(200, 150), BASLIK("100", "Eksi"), EKSEN("100", "180"), CIZGI("60,40 120,100 180,70"),
               NOKTA("60", "40"), ETIKET("60", "120", "a"),
               NOKTA("120", "100"), ETIKET("120", "120", "b"),
               NOKTA("180", "70"), ETIKET("180", "120", "c"))),
    # sınırlar
    basari("single-row", "boundary", ["equal-values", "row-count"], "row-count",
           G(T(["e", "v"], [["t", "5"]]), "e", "v", "Tek", 201, 151),
           SVG(AC(201, 151), BASLIK("100.5", "Tek"), EKSEN("101", "181"), CIZGI("120.5,70.5"),
               NOKTA("120.5", "70.5"), ETIKET("120.5", "121", "t"))),
    basari("rows-200", "boundary", ["mixed-sign", "row-count", "title-empty"], "row-count",
           G(T(["e", "v"], [[f"g{i}", str(i - 100)] for i in range(200)]), "e", "v", "", 279, 289),
           SVG(AC(279, 289), EKSEN("239", "259"), CIZGI(" ".join(f"{60 + i},{239 - i}" for i in range(200))),
               *[[NOKTA(str(60 + i), str(239 - i)), ETIKET(str(60 + i), "259", f"g{i}")] for i in range(200)])),
    gecersiz("rows-0", G(T(["e", "v"], []), "e", "v", "", 200, 150), ["row-count"]),
    gecersiz("rows-201", G(T(["e", "v"], [["a", "1"]] * 201), "e", "v", "", 200, 150), ["row-count"]),
    basari("equal-values", "boundary", ["equal-values", "title-empty"], "equal-values",
           G(T(["e", "v"], [["a", "-3"], ["b", "-3.00000000"], ["c", "-003"]]), "e", "v", "", 200, 150),
           SVG(AC(200, 150), EKSEN("100", "180"), CIZGI("60,70 120,70 180,70"),
               NOKTA("60", "70"), ETIKET("60", "120", "a"),
               NOKTA("120", "70"), ETIKET("120", "120", "b"),
               NOKTA("180", "70"), ETIKET("180", "120", "c"))),
    basari("size-max", "boundary", ["size-range", "title-length"], "size-range",
           G(T(["e", "v"], [["a", "1"], ["b", "-1"]]), "e", "v", "T" * 200, 2000, 2000),
           SVG(AC(2000, 2000), BASLIK("1000", "T" * 200), EKSEN("1950", "1980"), CIZGI("60,40 1980,1950"),
               NOKTA("60", "40"), ETIKET("60", "1970", "a"),
               NOKTA("1980", "1950"), ETIKET("1980", "1970", "b"))),
    gecersiz("width-199", G(IKI, "e", "v", "", 199, 150), ["size-range"]),
    gecersiz("width-2001", G(IKI, "e", "v", "", 2001, 150), ["size-range"]),
    gecersiz("height-149", G(IKI, "e", "v", "", 200, 149), ["size-range"]),
    gecersiz("width-fraction", G(IKI, "e", "v", "", 200.5, 150), ["size-range"]),
    gecersiz("height-string", G(IKI, "e", "v", "", 200, "150"), ["size-range"]),
    gecersiz("title-201", G(IKI, "e", "v", "T" * 201, 200, 150), ["title-length"]),
    # uçlar
    basari("rounding-half-up", "edge", ["mixed-sign", "rounding-half-up", "trailing-zeros"], "rounding-half-up",
           G(T(["e", "v"], [[f"p{i}", YUV_V[i]] for i in range(9)]), "e", "v", "Y", 201, 151),
           SVG(AC(201, 151), BASLIK("100.5", "Y"), EKSEN("101", "181"),
               CIZGI(" ".join(f"{x},{y}" for x, y in zip(YUV_X, YUV_Y))),
               *[[NOKTA(YUV_X[i], YUV_Y[i]), ETIKET(YUV_X[i], "121", f"p{i}")] for i in range(9)])),
    basari("rounding-carry", "edge", ["positive-values", "rounding-carry", "title-empty", "trailing-zeros"],
           "rounding-carry",
           G(T(["e", "v"], [["a", "0"], ["b", "6799"], ["c", "6801"], ["d", "12200"]]), "e", "v", "", 200, 151),
           SVG(AC(200, 151), EKSEN("101", "180"), CIZGI("60,101 100,67.01 140,67 180,40"),
               NOKTA("60", "101"), ETIKET("60", "121", "a"),
               NOKTA("100", "67.01"), ETIKET("100", "121", "b"),
               NOKTA("140", "67"), ETIKET("140", "121", "c"),
               NOKTA("180", "40"), ETIKET("180", "121", "d"))),
    basari("large-decimals", "edge", ["large-decimals", "mixed-sign", "title-empty"], "large-decimals",
           G(T(["e", "v"], [["a", "-999999999999999"], ["b", "999999999999999"], ["c", "000.00000001"]]),
             "e", "v", "", 200, 150),
           SVG(AC(200, 150), EKSEN("100", "180"), CIZGI("60,100 120,40 180,70"),
               NOKTA("60", "100"), ETIKET("60", "120", "a"),
               NOKTA("120", "40"), ETIKET("120", "120", "b"),
               NOKTA("180", "70"), ETIKET("180", "120", "c"))),
    basari("escape", "edge", ["empty-label", "escape"], "escape",
           G(T(["e", "v"], [["<b>", "1"], ["&amp;", "2"], ["", "3"]]), "e", "v", "A & B <C> \"q\" 'x'", 200, 150),
           SVG(AC(200, 150), BASLIK("100", "A &amp; B &lt;C&gt; &quot;q&quot; 'x'"), EKSEN("100", "180"),
               CIZGI("60,100 120,70 180,40"),
               NOKTA("60", "100"), ETIKET("60", "120", "&lt;b&gt;"),
               NOKTA("120", "70"), ETIKET("120", "120", "&amp;amp;"),
               NOKTA("180", "40"), ETIKET("180", "120", ""))),
    # sözleşmedeki geçersizler
    gecersiz("value-abc", V("abc")),
    gecersiz("height-2001", G(IKI, "e", "v", "", 200, 2001), ["size-range"]),
    gecersiz("label-column-missing", G(IKI, "x", "v", "", 200, 150)),
    # değer biçimi
    gecersiz("value-comma", V("1,5")),
    gecersiz("value-plus", V("+1")),
    gecersiz("value-exponent", V("1e3")),
    gecersiz("value-empty", V("")),
    gecersiz("value-minus-only", V("-")),
    gecersiz("value-trailing-dot", V("1.")),
    gecersiz("value-leading-dot", V("-.5")),
    gecersiz("value-nine-decimals", V("1.123456789")),
    gecersiz("value-sixteen-digits", V("-1234567890123456")),
    gecersiz("value-space", V("1 ")),
    # sütunlar ve şema
    gecersiz("value-column-missing", G(IKI, "e", "x", "", 200, 150)),
    gecersiz("same-column", G(IKI, "e", "e", "", 200, 150)),
    gecersiz("column-case", G(IKI, "e", "V", "", 200, 150)),
    gecersiz("row-long", G(T(["e", "v"], [["a", "1", "x"]]), "e", "v", "", 200, 150)),
    gecersiz("cell-null", G(T(["e", "v"], [[None, "1"]]), "e", "v", "", 200, 150)),
    gecersiz("duplicate-columns", G(T(["v", "v"], [["a", "1"]]), "e", "v", "", 200, 150)),
    gecersiz("title-number", G(IKI, "e", "v", 1, 200, 150)),
    gecersiz("missing-height", {k: v for k, v in G(IKI, "e", "v", "", 200, 150).items() if k != "height"}),
    gecersiz("missing-table", {k: v for k, v in G(IKI, "e", "v", "", 200, 150).items() if k != "table"}),
    gecersiz("extra-field", {**G(IKI, "e", "v", "", 200, 150), "stroke": "#000000"}),
]
