from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cooling-time-estimate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Estimate the cooling time of a plate-like molded part from wall thickness, thermal diffusivity and melt, "
            "mold and ejection temperatures with the first-term Fourier slab formula. Use it for cycle estimates.")
GOVDE = (
    "Her satırda levha biçimli parçanın soğuma süresini (saniye) tek boyutlu iletim formülüyle hesaplar ve "
    "`output_column` adıyla tablonun sonuna ekler: t = s²/(π²·a)·ln((4/π)·(Tm − Tw)/(Te − Tw)). Model: sonsuz "
    "levha, iki yüzey kalıp sıcaklığında, ölçüt orta düzlem sıcaklığının Te'ye inmesi, Fourier serisinin yalnız ilk "
    "terimi. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `thickness` s (tam et kalınlığı, mm, > 0), `diffusivity` a (mm²/s, > 0), `melt_temp` Tm, "
    "`mold_temp` Tw, `eject_temp` Te (°C, eksi olabilir), `output_column`, `decimals` (0–8 JSON tam sayısı). Her "
    "parametre `{\"column\": ad}` ya da `{\"constant\": ondalık metin}` (tam olarak bir alan); hepsi zorunlu, başka "
    "alan yok.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır).\n"
    "- Her satırda kesin olarak Tw < Te < Tm olmalıdır; sıra hesaptan önce denetlenir. Mutlak sıfır denetimi yoktur.\n"
    "- Sabitler satır olmasa da doğrulanır (desen, s > 0, a > 0 ve iki tarafı da sabit olan sıcaklık ilişkileri).\n"
    "- Hesap yolu bağlayıcıdır: kesin Decimal, 50 anlamlı basamaklı π, `prec=50`, ROUND_HALF_EVEN bağlamında "
    "sözleşmedeki 11 adım (d1, d2, 4·d1, π·d2, q, ln q, π², π²·a, s², s²/(π²·a), çarpım); sonuç T50 bir kez "
    "`decimals` kesir basamağına `half_up` ile yuvarlanır ve tam o kadar basamakla yazılır (`decimals` 0 ise nokta "
    "yok). Sıfıra yuvarlanan pozitif süre geçerlidir; `-0` yazılmaz.\n"
    "- Yuvarlanmış süre ≥ 10^32 ise girdi geçersizdir.\n\n"
    "Önkoşullar: `column` adları tabloda var ve birbirinden farklı; `output_column` tabloda yok. Adlar kırpılmaz, "
    "harf duyarlıdır. Adı geçmeyen sütunlar denetlenmez. Her satır başlık genişliğindedir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
P = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "thickness", "diffusivity", "melt_temp", "mold_temp", "eject_temp", "output_column",
                 "decimals"],
    "description": "Tablo, beş parametre (her biri sütun ya da sabit), yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "thickness": P, "diffusivity": P, "melt_temp": P, "mold_temp": P, "eject_temp": P,
        "output_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-constants", "all-columns", "mixed-parameters"]
SINIRLAR = ["decimals-range", "integer-digits-max", "no-rows", "positive-parameters", "temperature-order"]
UCLAR = ["decimal-forms", "exact-names", "negative-temperatures", "thickness-squared"]
KAPSAM = {
    "all-constants": "Beş parametre de sabit (s 3 mm, a 0.09 mm²/s, 250/50/110 °C), iki satır aynı süreyi alır.",
    "all-columns": "Beş parametre de sütundan, satırdan satıra farklı; aynı parça adı iki kez; adı geçmeyen `note` "
                   "sütunu denetlenmez.",
    "mixed-parameters": "Kalınlık ve çıkarma sıcaklığı sütundan, yayınım, eriyik ve kalıp sıcaklığı sabit.",
    "decimals-range": "`decimals` 0 (nokta yok, 9.98… → `10`) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "temperature-order": "Te = Tw + 0.00000001 ve Te = Tm − 0.00000001 geçerli; Te = Tw, Te = Tm, Te > Tm, Te < Tw "
                         "ve sonraki satırdaki sıra bozukluğu INVALID_INPUT.",
    "positive-parameters": "s = 0.00000001 (sonuç `0.00`) ve a = 0.00000001 geçerli; s `0`, a `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı süre geçerli (s 10^13, a 0.00000016); a 0.00000015 ile 33 basamak "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: sütun adı eklenir; bir tarafı sütun olan sıcaklık ilişkisi denetlenmez; sabit s `0`, "
               "sabit Te = Tm ve sabit Tw > Tm satır olmasa da INVALID_INPUT.",
    "negative-temperatures": "Eksi ve mutlak sıfırın altındaki sıcaklıklar (−100/−300/−250 °C) yalnız farklarla "
                             "hesaplanır.",
    "decimal-forms": "`002.0`, `0.10`, `230.00`, `040`, `90.0`, `-0` sayısal değerleriyle; hücreler olduğu gibi kalır.",
    "exact-names": "`s` ile `S`, `Tm` ile `tm` farklı sütun; yalnız boşluk adı `\" \"` birebir aranır; adı geçmeyen "
                   "sütunlardaki `abc` ve boş hücre denetlenmez.",
    "thickness-squared": "Aynı malzemede kalınlık iki katı → süre dört katı (2 mm → 6.4 s, 4 mm → 25.6 s).",
}
ORNEK_GECERLI = "all-constants"
ORNEK_GECERSIZ = "eject-equals-melt"
OGRETI = ("Levhanın orta düzlem sıcaklığı Fourier serisinin ilk terimiyle üstel olarak düşer; t için çözülünce "
          "soğuma süresi kalınlığın karesiyle orantılı, ısıl yayınımla ters orantılıdır ve sıcaklık oranının "
          "logaritmasıyla büyür. Hesap kesin ondalıkla, 50 basamaklı π ile, sözleşmedeki adım sırasıyla yapılır ve "
          "yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Tw < Te < Tm sırası bozuk tek bir satır bütün "
          "girdiyi geçersiz kılar.")
KAYNAK = ("Formül: J. Fourier, \"Théorie analytique de la chaleur\", 1822 (kamu malı); sabit yüzey sıcaklıklı "
          "sonsuz levhada seri çözümünün ilk terimi, orta düzlem ölçütü. Beklenen sonuçlar beceri koşusundan önce, "
          "beceri kodu görülmeden hesaplandı: önce elle kaba hesap (π² ≈ 9.8696, ln tablosu), sonra yalnız aritmetik "
          "denetimi için sözleşmedeki 11 adımı Python `decimal` ile ayrı bir kısa hesapta uygulayarak 50 basamaklı "
          "ara değerler (beceri kodu değil); bu hesap sözleşmenin kendi örneklerini (6.389579…, 3.819045…, "
          "15.276183…, 11.442464…) basamağı basamağına verdi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Hesap yolu sözleşmedeki gibidir: d1 = Tm − Tw, d2 = Te − Tw, q = 4·d1/(π·d2), L = ln q, f = s²/(π²·a),
T50 = f·L (her adım prec=50, ROUND_HALF_EVEN, π 50 basamak); T50 `decimals` basamağına half_up yuvarlanır.
Kaba denetim için π² ≈ 9.8696044, 4/π ≈ 1.2732395. Aşağıdaki T50 değerleri 50 basamaklı adım sonuçlarıdır.
Beceri kodu görülmedi ve çalıştırılmadı.

Varsayımlar (sözleşmenin açık maddelerinden okunan):
- Sözleşme satırsız tabloda ad kurallarının (bilinmeyen `column`, var olan `output_column`) denetlenip
  denetlenmediğini açıkça söylemez; bu nokta için vektör yazılmadı.
- Tam yarıya düşen T50 ve yuvarlamayla 10^32'ye çıkan T pratikte kurulamadığından vektörü yoktur.
- 32 tam basamak sınırı yuvarlanmış T'ye uygulanır (sözleşmede açık).

## all-constants
s 3, a 0.09, Tm 250, Tw 50, Te 110, decimals 2. d1 200, d2 60, q = 800/(60π) = 4.2441318…, L = 1.4455372795…,
f = 9/(0.09π²) = 100/π² = 10.132118364…; T50 = 14.646354816783488… → `14.65` (kaba: 10.132 × 1.4455 ≈ 14.646).

## all-columns
decimals 1. Sütunlar part, s, a, Tm, Tw, Te, note.
D1: 2, 0.1, 230, 40, 90 → q = 760/(50π) = 4.83831…, L = 1.5765655…, f = 4/(0.1π²) = 4.0528473…,
T50 = 6.389579472218… → `6.4`.
D2: 4, 0.1, 230, 40, 90 → f dört katı 16.211389…, T50 = 25.558317888872… → `25.6`.
D3: 1.2, 0.07, 200, 50, 95 → q = 600/(45π) = 4.2441318… (ln 1.4455372…), f = 1.44/(0.07π²) = 2.0843214…,
T50 = 3.0129644194526… → `3.0`.
D1 (yinelenen ad): 2.5, 0.12, 280, 70, 130 → q = 840/(60π) = 14/π = 4.4563384…, L = 1.4943274437…,
f = 6.25/(0.12π²) = 5.2771449…, T50 = 7.885782570395… → `7.9`.

## mixed-parameters
a 0.1, Tm 230, Tw 40 sabit; s ve Te sütundan; decimals 2.
M1: s 1, Te 90 → f = 1/(0.1π²) = 1.0132118…, L 1.5765655…, T50 = 1.597394868054… → `1.60`.
M2: s 1.8, Te 100 → q = 760/(60π) = 4.0319252…, L = 1.3942439852…, f = 3.24/(0.1π²) = 3.2828063…,
T50 = 4.577033008109… → `4.58`.
M3: s 2.2, Te 60 → q = 760/(20π) = 38/π = 12.0957756…, L = 2.4928562738…, f = 4.84/(0.1π²) = 4.9039452…,
T50 = 12.224830778661… → `12.22`.

## decimals-range
a 0.1, 230/40/90 sabit, s sütundan, decimals 0: s 2 → 6.3895… → `6`; s 2.5 → f = 6.25/(0.1π²) = 6.3325739…,
T50 = 9.983717925340… → `10`; s 1 → 1.5973… → `2`.
decimals 8: s 2 → 6.38957947|22… → `6.38957947`; s 3 → f = 9.1189065…, T50 = 14.37655381|249… → `14.37655381`.
decimals 9 ve -1 → INVALID_INPUT.

## temperature-order
s 2, a 0.1, Tm 230, Tw 40 sabit; Te sütundan; decimals 4.
Te 40.00000001: d2 = 10^-8, q = 760/(π·10^-8) = 24191551349.968…, L = 23.909269291383…, T50 = 96.90061858505… →
`96.9006`.
Te 229.99999999: d2 = 189.99999999, q = 1.27323954480217…, L = 0.24156447532312…, T50 = 0.97902394262716… →
`0.9790`.
Te = Tw (40), Te = Tm (90/90/40 örneği), Te > Tm (230.00000001), Te < Tw (30) → INVALID_INPUT; ikinci satırda
Te 240 > Tm 230 olan sütunlu tablo → INVALID_INPUT (ilk satır geçerli olsa da).

## positive-parameters
Tm 230, Tw 40, Te 90 sabit; s ve a sütundan; decimals 2.
s 0.00000001, a 0.1 → f = 1.0132118…·10^-16, T50 = 1.5973948680545…·10^-16 → `0.00`.
s 0.001, a 0.00000001 → f = 10^-6/(π²·10^-8) = 100/π² = 10.132118…, T50 = 15.973948680545… → `15.97`.
s `0`, a `-0` (sıfır) → INVALID_INPUT.

## integer-digits-max
Tm 230, Tw 40, Te 90 sabit (L = 1.5765655…), s 10000000000000 (10^13, s² = 10^26).
a 0.00000016, decimals 8: f = 10^26/(1.6·10^-7·π²) = 63325739776461107152424664506079.774315…,
T50 = 99837179253406609652180496238313.825579950569… → `99837179253406609652180496238313.82557995` (32 tam basamak;
kaba: 6.25·10^32 × 0.159744 ≈ 9.98·10^31).
a 0.00000015 → T50 = 106492991203633716962325862654201.41… (33 tam basamak) → INVALID_INPUT.

## no-rows
Satırsız, bütün parametreler sabit (s 2, a 0.1, 230/40/90) → columns [part, t_cool], rows [].
Satırsız, Tm sütun, Tw 40 ve Te 90 sabit → columns [part, Tm, t], rows [] (Te < Tm ilişkisi satırsızken
denetlenmez).
Satırsız sabit s `0`; sabit Te 230 = Tm 230; sabit Tw 80 > Tm 60 → INVALID_INPUT.

## negative-temperatures
s 2, a 0.1, Tm −100, Tw −300, Te −250, decimals 3: d1 200, d2 50, q = 800/(50π) = 16/π = 5.0929581…,
L = 1.6278588363…, f 4.0528473…, T50 = 6.597463364228… → `6.597`.

## decimal-forms
Bütün parametreler sütundan, decimals 2.
F1: `002.0`, `0.10`, `230.00`, `040`, `90.0` = 2, 0.1, 230, 40, 90 → `6.39` (T50 6.38957947…).
F2: `1`, `0.1`, `200`, `-0`, `50` → d1 200, d2 50, q = 16/π, L = 1.6278588…, f = 1.0132118…,
T50 = 1.649365841057… → `1.65`.

## exact-names
Sütunlar s, S, " ", Tm, tm; thickness " ", diffusivity S, melt_temp Tm, Tw 40 ve Te 90 sabit; s (`abc`) ve
tm (boş) denetlenmez. " " 2, S 0.1, Tm 230 → `6.39`.

## thickness-squared
all-columns içindeki D1 (2 mm → 6.389…) ve D2 (4 mm → 25.558… = 4 × 6.389…).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, s, a, tm, tw, te, ondalik, cikti="t"):
    return {"table": tablo, "thickness": s, "diffusivity": a, "melt_temp": tm, "mold_temp": tw, "eject_temp": te,
            "output_column": cikti, "decimals": ondalik}


def STD(tablo, ondalik=2, s=SAB("2"), a=SAB("0.1"), tm=SAB("230"), tw=SAB("40"), te=SAB("90"), cikti="t"):
    return B(tablo, s, a, tm, tw, te, ondalik, cikti)


HEPSI = ["part", "s", "a", "Tm", "Tw", "Te", "note"]
HEPSI_P = dict(s=SUT("s"), a=SUT("a"), tm=SUT("Tm"), tw=SUT("Tw"), te=SUT("Te"))
SUTUNLU = [["D1", "2", "0.1", "230", "40", "90", "abc"], ["D2", "4", "0.1", "230", "40", "90", ""],
           ["D3", "1.2", "0.07", "200", "50", "95", "x"], ["D1", "2.5", "0.12", "280", "70", "130", "-"]]
KARMA = [["M1", "1", "90"], ["M2", "1.8", "100"], ["M3", "2.2", "60"]]
KALIN = [["K1", "2"], ["K2", "2.5"], ["K3", "1"]]
SIRA = [["O1", "40.00000001"], ["O2", "229.99999999"]]
POZ = [["Z1", "0.00000001", "0.1"], ["Z2", "0.001", "0.00000001"]]
BICIM = [["F1", "002.0", "0.10", "230.00", "040", "90.0"], ["F2", "1", "0.1", "200", "-0", "50"]]
PS = ["part", "s"]
PTE = ["part", "Te"]
PSA = ["part", "s", "a"]
VEKTORLER = [
    {"id": "all-constants", "case": "typical", "covers": ["all-constants"], "oracle": "all-constants",
     "input": B(T(["part"], [["C1"], ["C2"]]), SAB("3"), SAB("0.09"), SAB("250"), SAB("50"), SAB("110"), 2,
                "t_cool"),
     "expected": SONUC(["part", "t_cool"], [["C1", "14.65"], ["C2", "14.65"]])},
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "thickness-squared"], "oracle": "all-columns",
     "input": B(T(HEPSI, SUTUNLU), ondalik=1, **HEPSI_P),
     "expected": SONUC(HEPSI + ["t"], EK(SUTUNLU, ["6.4", "25.6", "3.0", "7.9"]))},
    {"id": "mixed-parameters", "case": "typical", "covers": ["mixed-parameters"], "oracle": "mixed-parameters",
     "input": STD(T(["part", "s", "Te"], KARMA), 2, s=SUT("s"), te=SUT("Te")),
     "expected": SONUC(["part", "s", "Te", "t"], EK(KARMA, ["1.60", "4.58", "12.22"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": STD(T(PS, KALIN), 0, s=SUT("s")),
     "expected": SONUC(PS + ["t"], EK(KALIN, ["6", "10", "2"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": STD(T(PS, [["K1", "2"], ["K4", "3"]]), 8, s=SUT("s")),
     "expected": SONUC(PS + ["t"], [["K1", "2", "6.38957947"], ["K4", "3", "14.37655381"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": STD(T(["part"], [["A1"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": STD(T(["part"], [["A1"]]), -1)},
    {"id": "eject-near-limits", "case": "boundary", "covers": ["temperature-order"], "oracle": "temperature-order",
     "input": STD(T(PTE, SIRA), 4, te=SUT("Te")),
     "expected": SONUC(PTE + ["t"], EK(SIRA, ["96.9006", "0.9790"]))},
    {"id": "eject-equals-mold", "case": "invalid", "covers": ["temperature-order"], "oracle": "sozlesme",
     "input": STD(T(["part"], [["A1"]]), 2, te=SAB("40"))},
    {"id": "eject-equals-melt", "case": "invalid", "covers": ["temperature-order"], "oracle": "sozlesme",
     "input": STD(T(["part"], [["A1"]]), 2, tm=SAB("90"), te=SAB("90"))},
    {"id": "eject-above-melt", "case": "invalid", "covers": ["temperature-order"], "oracle": "sozlesme",
     "input": STD(T(PTE, [["A1", "230.00000001"]]), 2, te=SUT("Te"))},
    {"id": "eject-below-mold", "case": "invalid", "covers": ["temperature-order"], "oracle": "sozlesme",
     "input": STD(T(PTE, [["A1", "30"]]), 2, te=SUT("Te"))},
    {"id": "order-broken-later-row", "case": "invalid", "covers": ["temperature-order"], "oracle": "sozlesme",
     "input": B(T(HEPSI, [["D1", "2", "0.1", "230", "40", "90", ""], ["D2", "2", "0.1", "230", "40", "240", ""]]),
                ondalik=1, **HEPSI_P)},
    {"id": "tiny-parameters", "case": "boundary", "covers": ["positive-parameters"], "oracle": "positive-parameters",
     "input": STD(T(PSA, POZ), 2, s=SUT("s"), a=SUT("a")),
     "expected": SONUC(PSA + ["t"], EK(POZ, ["0.00", "15.97"]))},
    {"id": "thickness-zero-cell", "case": "invalid", "covers": ["positive-parameters"], "oracle": "sozlesme",
     "input": STD(T(PSA, [["Z1", "2", "0.1"], ["Z2", "0", "0.1"]]), 2, s=SUT("s"), a=SUT("a"))},
    {"id": "diffusivity-negative-zero-cell", "case": "invalid", "covers": ["positive-parameters"],
     "oracle": "sozlesme", "input": STD(T(PSA, [["Z1", "2", "-0"]]), 2, s=SUT("s"), a=SUT("a"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": STD(T(["part"], [["X1"]]), 8, s=SAB("10000000000000"), a=SAB("0.00000016")),
     "expected": SONUC(["part", "t"], [["X1", "99837179253406609652180496238313.82557995"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": STD(T(["part"], [["X2"]]), 0, s=SAB("10000000000000"), a=SAB("0.00000015"))},
    {"id": "no-rows-constants", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": STD(T(["part"], []), 2, cikti="t_cool"), "expected": SONUC(["part", "t_cool"], [])},
    {"id": "no-rows-column-side", "case": "boundary", "covers": ["no-rows", "temperature-order"], "oracle": "no-rows",
     "input": STD(T(["part", "Tm"], []), 2, tm=SUT("Tm")), "expected": SONUC(["part", "Tm", "t"], [])},
    {"id": "no-rows-zero-thickness", "case": "invalid", "covers": ["no-rows", "positive-parameters"],
     "oracle": "sozlesme", "input": STD(T(["part"], []), 2, s=SAB("0"))},
    {"id": "no-rows-eject-equals-melt", "case": "invalid", "covers": ["no-rows", "temperature-order"],
     "oracle": "sozlesme", "input": STD(T(["part"], []), 2, te=SAB("230"))},
    {"id": "no-rows-mold-above-melt", "case": "invalid", "covers": ["no-rows", "temperature-order"],
     "oracle": "sozlesme", "input": STD(T(["part", "Te"], []), 2, tm=SAB("60"), tw=SAB("80"), te=SUT("Te"))},
    # uçlar
    {"id": "negative-temperatures", "case": "edge", "covers": ["negative-temperatures"],
     "oracle": "negative-temperatures",
     "input": STD(T(["part"], [["N1"]]), 3, tm=SAB("-100"), tw=SAB("-300"), te=SAB("-250")),
     "expected": SONUC(["part", "t"], [["N1", "6.597"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(HEPSI[:6], BICIM), ondalik=2, **HEPSI_P),
     "expected": SONUC(HEPSI[:6] + ["t"], EK(BICIM, ["6.39", "1.65"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": STD(T(["s", "S", " ", "Tm", "tm"], [["abc", "0.1", "2", "230", ""]]), 2, s=SUT(" "), a=SUT("S"),
                  tm=SUT("Tm")),
     "expected": SONUC(["s", "S", " ", "Tm", "tm", "t"], [["abc", "0.1", "2", "230", "", "6.39"]])},
    # önkoşullar ve şema
    {"id": "parameter-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(PS, [["A1", "2"]]), 2, s={"column": "s", "constant": "2"})},
    {"id": "parameter-no-field", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(["part"], [["A1"]]), 2, a={})},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(["part", "T"], [["A1", "100"]]), 2, tm=SUT("T"), te=SUT("T"))},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(["part"], [["A1"]]), 2, cikti="part")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(PS, [["A1", "2"]]), 2, s=SUT("S"))},
    {"id": "temperature-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(PTE, [["A1", "90"], ["A2", ""]]), 2, te=SUT("Te"))},
    {"id": "thickness-comma", "case": "invalid", "oracle": "sozlesme",
     "input": STD(T(PS, [["A1", "2,5"]]), 2, s=SUT("s"))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**STD(T(["part"], [["A1"]]), 2), "geometry": "slab"}},
]
