from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "max-drawdown"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append the running peak and the exact peak-to-valley drawdown fraction of a time-ordered value series "
            "as two new columns of the shared table; the maximum drawdown is the smallest drawdown value.")
GOVDE = (
    "Zaman sırasıyla verilmiş bir değer serisinde her satır için koşan tepeyi (o satıra kadarki en büyük değer) ve "
    "tepeden düşüşü (kesir) hesaplar ve `running_peak_column` ile `drawdown_column` adlı iki yeni sütun olarak "
    "tablonun en sonuna ekler. En büyük düşüş (MDD), düşüş sütununun en küçük değeridir; ayrı özet satırı "
    "üretilmez. Satır sırası zaman sırasıdır; beceri sıralama yapmaz. Bu beceri yatırım tavsiyesi, alım-satım emri "
    "ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen seriyle aritmetik yapar.\n\n"
    "Girdi: `table`, `label_column`, `value_column`, `running_peak_column`, `drawdown_column`, `decimals` "
    "(0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "- x_i i'inci satırın değeri. T_i = max(x_1, …, x_i); tepe yalnız kesin büyük değer görülünce yenilenir "
    "(eşitlikte önceki tepe kalır). D_i = (x_i − T_i) / T_i; D_i 0 ya da −1'den büyük eksi bir kesirdir.\n"
    "- Koşan tepe hücresi, tepe satırının değer hücresinin bayt bayt kopyasıdır (`\"0130\"` aynen yazılır; "
    "sonra gelen `\"130.0\"` tepeyi değiştirmez).\n"
    "- D_i kesin hesaplanır, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "o kadar basamakla yazılır (`decimals` 0 ise nokta yok). `-0` yazılmaz; sıfıra yuvarlanan düşüş `0.00…`.\n"
    "- Etiket sütunu hesaba girmez ve denetlenmez (boş ve yinelenen etiket geçerli); adı geçmeyen sütunlar "
    "denetlenmez; bütün girdi hücreleri ve satır sırası bayt bayt değişmez.\n\n"
    "Önkoşullar: ortak tablo, bütün hücreler JSON metni, her satır başlık genişliğinde. Adlar birebir dizgidir "
    "(harf duyarlı, kırpma yok; `\" \"` geçerli bir addır). `label_column` ve `value_column` tabloda var ve "
    "farklı; `running_peak_column` ve `drawdown_column` tabloda yok ve farklı. Değer hücresi ondalık metin "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) ve > 0. `decimals` satır olmasa da doğrulanır. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir.\n\n"
    "Kapsam dışı: toparlanma ve düşüş süresi, Calmar ve benzeri oranlar, getiri serisinden değer serisi üretme, "
    "birden çok serinin gruplanması.")
_AD = SUTUN_ADI
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "label_column", "value_column", "running_peak_column", "drawdown_column", "decimals"],
    "description": "Değer serisi tablosu, etiket ve değer sütunları, iki yeni sütun adı ve düşüşün kesir basamağı.",
    "properties": {
        "table": TABLO, "label_column": _AD, "value_column": _AD, "running_peak_column": _AD,
        "drawdown_column": _AD, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["extra-columns", "falling-series", "rising-series", "typical-series"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "peak-tie", "single-row",
            "value-positive"]
UCLAR = ["equal-decimal-forms", "exact-comparison", "exact-names", "half-up-tie", "label-not-checked",
         "near-minus-one", "negative-zero", "not-a-tie"]
KAPSAM = {
    "typical-series": "Sözleşme Örnek 1: yeni tepe, eşit değer (`130.0`) ve iki satırda eşit en büyük düşüş.",
    "extra-columns": "Sözleşme Örnek 2: adı geçmeyen sütun aynen taşınır; yinelenen etiket; tam yarı ve negatif "
                     "sıfır.",
    "rising-series": "Her satır yeni tepe: koşan tepe değerin kendisi, bütün düşüşler sıfır.",
    "falling-series": "İlk satır tek tepe: düşüşler giderek büyür (−0.2 … −0.8).",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 (satırsız tabloda da) INVALID_INPUT; `\"4\"` "
                      "INVALID_INPUT.",
    "value-positive": "En küçük pozitif değer `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer kesin bölünür; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı değer geçerli; 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; alan kuralları (decimals, sütun varlığı) yine uygulanır.",
    "single-row": "Tek satır: tepe değerin kendisi, düşüş sıfır.",
    "peak-tie": "Eşit değer (`100.00`) ve 0.00000001 altı tepeyi yenilemez; 0.00000001 üstü yeniler.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: −0.125 → `-0.13`, −0.005 → `-0.01`, −0.075 → `-0.08`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan düşüşler (−0.125 ± 1.25·10^-9) ve 1/3, 2/3 en yakına.",
    "negative-zero": "Sıfıra yuvarlanan küçük düşüş `0.0000` yazılır, `-0.0000` değil.",
    "equal-decimal-forms": "`0100`, `100.0`, `0130`, `065` sayısal değerle karşılaştırılır; tepe hücresi ilk "
                           "ulaşan satırın metniyle aynen yazılır.",
    "exact-names": "Adlar harf duyarlı (`Deger` ≠ `deger`); sondaki boşluk farklı ad; `\" \"` geçerli yeni sütun adı.",
    "label-not-checked": "Boş ve yinelenen etiketler ile adı geçmeyen sütundaki sayı olmayan metinler geçerli, aynen "
                         "kopyalanır.",
    "exact-comparison": "20 basamaklı değerlerde 1 birimlik fark kesin karşılaştırılır (kayan noktada eşit "
                        "görünürdü); kesin −1/2.",
    "near-minus-one": "Düşüş −1'e çok yakın: −0.9999999999, 8 basamakta `-1.00000000` yazılır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "value-zero"
OGRETI = ("Koşan tepe yalnız kesin büyük bir değer görülünce yenilenir; eşit değer tepeyi değiştirmez ve tepe "
          "hücresi o değere ilk ulaşan satırın metniyle aynen yazılır. Düşüş (değer − tepe) / tepe kesin kesirle "
          "hesaplanır ve yalnız sonda bir kez `half_up` ile yuvarlanır; `-0` yazılmaz. En büyük düşüş, düşüş "
          "sütununun en küçük değeridir. Tek bir kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Tepe-dip düşüşünün genel tanımı; aynı kavram ABD emtia havuzu açıklama kuralında 17 CFR 4.10(k) "
          "(\"drawdown\", \"worst peak-to-valley drawdown\"; CFTC düzenlemesi, ABD hükümeti metni, kamu malı) "
          "tanımlıdır; tanımlar kendi sözlerimizledir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve "
          "yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu "
          "değil). Sözleşmenin iki elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
A32 = "3" + "0" * 31
B32 = "15" + "0" * 30
O33 = "1" + "0" * 32
P20 = "3" + "0" * 19
Q20 = "3" + "0" * 18 + "1"
H20 = "15" + "0" * 18 + ".5"

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda T_i = önceki tepe ile x_i'nin büyüğü (yalnız x_i > T_(i−1) ise yenilenir);
D_i = (x_i − T_i) / T_i kesin kesir; `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve
tam o kadar basamakla yazılır, `-0` yazılmaz. Tepe hücresi tepe satırının değer metninin aynısıdır. Yeni
sütunlar en sona: önce `running_peak_column`, sonra `drawdown_column`.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- Sözleşme "beş alanın hepsi zorunludur" der ama altı alan sayar; altı alanın hepsi zorunlu kabul edildi. Tek
  alanın eksikliğine dayanan vektör yazılmadı.
- −1'e çok yakın düşüş, yuvarlamayla `-1.00000000` (ya da `decimals` 0'da `-1`) yazılabilir; bu, yuvarlama
  kuralının doğrudan sonucudur (kesin D_i yine −1'den büyüktür).
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi.
- MDD ve dip satırı çıktıda ayrı yer almaz; onları sınayan vektör yoktur.
- N32 = 32 dokuz; A32 = 3·10^31; B32 = 1.5·10^31 (ikisi de 32 tam basamak); P20 = 3·10^19; Q20 = 3·10^19 + 1;
  H20 = 1.5·10^19 + 0.5.

## typical-series
Sözleşme Örnek 1 aynen, decimals 4. d1 100 → tepe `100`, 0 → `0.0000`. d2 120 > 100 → tepe `120`, `0.0000`.
d3 90 → −30/120 = −0.25 → `-0.2500`. d4 130 > 120 → `130`, `0.0000`. d5 104 → −26/130 = −0.2 → `-0.2000`.
d6 130.0 = 130, kesin büyük değil → tepe `130` (d4 metni), `0.0000`. d7 97.5 → −32.5/130 = −0.25 → `-0.2500`.

## extra-columns
Sözleşme Örnek 2 aynen, decimals 2. 8 → `8`, `0.00`. 7 → −1/8 = −0.125 tam yarı → `-0.13`.
7.9999 → −0.0001/8 = −0.0000125 → sıfır → `0.00`. 9 > 8 → `9`, `0.00`. 7.875 → −1.125/9 = −0.125 → `-0.13`.
Yinelenen etiket `2` ve "not" sütunu aynen.

## rising-series
decimals 3. 10, 10.5, 11, 20: her biri öncekinden büyük → tepe değerin kendi metni, düşüş `0.000`.

## falling-series
decimals 1. Tepe `50`. 50 → `0.0`; 40 → −10/50 = −0.2; 30 → −0.4; 25 → −0.5; 10 → −0.8 (yuvarlama yok).

## decimals-range
decimals 0: tepe `100`. 100 → `0`; 60 → −0.4 → −0 → `0`; 40.1 → −59.9/100 = −0.599 → `-1`; 50 → −0.5 tam yarı →
sıfırdan uzağa `-1`.
decimals 8: 3 → `0.00000000`; 2 → −1/3 = −0.33333333|33 → `-0.33333333`; 1 → −2/3 = −0.66666666|67 →
`-0.66666667`; 7 > 3 → tepe `7`, `0.00000000`; 6 → −1/7 = −0.14285714|2857 → `-0.14285714`; 5 → −2/7 =
−0.28571428|5714 → `-0.28571429`.
decimals 9, -1 (satırlı ve satırsız) ve `"4"` → INVALID_INPUT.

## value-positive
decimals 2. 0.00000002 → tepe, `0.00`; 0.00000001 → −1/2 → `-0.50`; 0.00000003 > 0.00000002 → tepe, `0.00`;
0.00000001 → −2/3 = −0.666… → `-0.67`. Değer `0`, `-0`, `-3`, `""`, `1 000` → INVALID_INPUT.

## fraction-digits-max
decimals 8. 1.12345678 → tepe; 0.56172839 → −0.56172839/1.12345678 = −1/2 (1.12345678 = 2 × 0.56172839) →
`-0.50000000`; 2.5 > 1.12345678 → tepe `2.5`; 1.875 → −0.625/2.5 = −0.25 → `-0.25000000`.
`1.123456789` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
decimals 2. 1 → `0.00`; A32 > 1 → tepe A32, `0.00`; B32 → (1.5 − 3)/3 = −0.5 → `-0.50`; N32 > A32 → tepe N32,
`0.00`. 33 basamaklı 10^32 → INVALID_INPUT.

## no-rows
columns [tarih, deger], rows [] → columns [tarih, deger, tepe, dusus], rows []. Satırsızken decimals 9 ve tabloda
olmayan `value_column` → INVALID_INPUT.

## single-row
decimals 3. Tek satır 42.5 → tepe `42.5`, `0.000`.

## peak-tie
decimals 8. 100 → tepe `100`. 100.00 = 100 → tepe `100` kalır, `0.00000000`. 99.99999999 → −0.00000001/100 =
−10^-10 → sıfıra → `0.00000000`. 100.00000001 > 100 → tepe `100.00000001`, `0.00000000`. 99 → −1.00000001 /
100.00000001 = −0.0100000000|99… → `-0.01000000`.

## half-up-tie
decimals 2, tepe `8`. 7 → −0.125 → `-0.13`; 7.96 → −0.04/8 = −0.005 → `-0.01`; 7.92 → −0.01 → `-0.01`;
7.4 → −0.6/8 = −0.075 → `-0.08`.

## not-a-tie
decimals 2. Tepe 8: 7.00000001 → −0.99999999/8 = −0.125 + 1.25·10^-9 → `-0.12`; 6.99999999 → −1.00000001/8 =
−0.125 − 1.25·10^-9 → `-0.13`. 9 > 8 → tepe `9`; 3 → −6/9 = −2/3 → `-0.67`; 6 → −3/9 = −1/3 → `-0.33`.

## negative-zero
decimals 4, tepe `1000`. 999.99 → −0.00001 → `0.0000`; 999.95 → −0.00005 tam yarı → `-0.0001`; 999.96 →
−0.00004 → `0.0000`; 1000 eşit → `0.0000`.

## equal-decimal-forms
decimals 1. `0100` → tepe `0100`; `100.0` = 100 → tepe `0100`, `0.0`; `0130` → tepe `0130`; `130` eşit → tepe
`0130`; `065` → −65/130 = −0.5 → `-0.5`; `0130.00` eşit → tepe `0130`, `0.0`.

## exact-names
Sütunlar Tarih, tarih, Deger, deger; etiket `tarih`, değer `Deger`; yeni sütunlar `Deger ` (sondaki boşluk,
tabloda yok) ve `" "`. decimals 2. 10 → `10`, `0.00`; 5 → −0.5 → `-0.50`. `deger` sütunundaki `zz`, `-0`
denetlenmez. Tabloda yalnız `deger` varken `value_column` `Deger` → INVALID_INPUT.

## label-not-checked
decimals 2. Etiketler `""`, `""`, `x`, `x`; "bos" sütunu `x`, `""`, `1e9`, `-`. 4 → `0.00`; 3 → −1/4 → `-0.25`;
2 → −2/4 → `-0.50`; 5 > 4 → tepe `5`, `0.00`.

## exact-comparison
decimals 8. P20 → tepe P20; Q20 = P20 + 1 > P20 → tepe Q20 (kayan noktada iki değer eşit görünür), `0.00000000`;
P20 → −1/Q20 ≈ −3.3·10^-20 → `0.00000000`; H20 → (H20 − Q20)/Q20 = −(1.5·10^19 + 0.5)/(3·10^19 + 1) = −1/2 →
`-0.50000000`.

## near-minus-one
decimals 8, tepe `100`. 0.00000001 → (10^-8 − 100)/100 = −0.9999999999 → `-0.99999999|99` → `-1.00000000`;
0.5 → −99.5/100 = −0.995 → `-0.99500000`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + list(e) for s, e in zip(satirlar, ekler)]  # noqa: E731
TD = ["tarih", "deger"]
TDO = ["tarih", "deger", "tepe", "dusus"]


def MD(satirlar, ondalik, sutunlar=TD, etiket="tarih", deger="deger", tepe="tepe", dusus="dusus"):
    return {"table": T(sutunlar, satirlar), "label_column": etiket, "value_column": deger,
            "running_peak_column": tepe, "drawdown_column": dusus, "decimals": ondalik}


def SATIR(*degerler):
    return [[f"d{i}", d] for i, d in enumerate(degerler, 1)]


ORN1 = [["d1", "100"], ["d2", "120"], ["d3", "90"], ["d4", "130"], ["d5", "104"], ["d6", "130.0"], ["d7", "97.5"]]
ORN2 = [["1", "8", ""], ["2", "7", "x"], ["2", "7.9999", ""], ["4", "9", ""], ["5", "7.875", "y"]]
YUKSELEN = [["ocak", "10"], ["subat", "10.5"], ["mart", "11"], ["nisan", "20"]]
DUSEN = SATIR("50", "40", "30", "25", "10")
OND0 = SATIR("100", "60", "40.1", "50")
OND8 = SATIR("3", "2", "1", "7", "6", "5")
POZ = SATIR("0.00000002", "0.00000001", "0.00000003", "0.00000001")
KESIR = SATIR("1.12345678", "0.56172839", "2.5", "1.875")
TAM = SATIR("1", A32, B32, N32)
ESIT = SATIR("100", "100.00", "99.99999999", "100.00000001", "99")
YARI = SATIR("8", "7", "7.96", "7.92", "7.4")
YAKIN = SATIR("8", "7.00000001", "6.99999999", "9", "3", "6")
SIFIR = SATIR("1000", "999.99", "999.95", "999.96", "1000")
BICIM = SATIR("0100", "100.0", "0130", "130", "065", "0130.00")
ADLAR = [["a", "b", "10", "zz"], ["c", "d", "5", "-0"]]
ETIKET = [["", "4", "x"], ["", "3", ""], ["x", "2", "1e9"], ["x", "5", "-"]]
BUYUK = SATIR(P20, Q20, P20, H20)
EKSI1 = SATIR("100", "0.00000001", "0.5")
GECERLI = SATIR("100", "90")

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["peak-tie", "typical-series"],
     "oracle": "typical-series", "input": MD(ORN1, 4),
     "expected": SONUC(TDO, EK(ORN1, [("100", "0.0000"), ("120", "0.0000"), ("120", "-0.2500"), ("130", "0.0000"),
                                      ("130", "-0.2000"), ("130", "0.0000"), ("130", "-0.2500")]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["extra-columns", "half-up-tie", "label-not-checked", "negative-zero"], "oracle": "extra-columns",
     "input": MD(ORN2, 2, ["no", "v", "not"], "no", "v", "rp", "dd"),
     "expected": SONUC(["no", "v", "not", "rp", "dd"],
                       EK(ORN2, [("8", "0.00"), ("8", "-0.13"), ("8", "0.00"), ("9", "0.00"), ("9", "-0.13")]))},
    {"id": "rising-series", "case": "typical", "covers": ["rising-series"], "oracle": "rising-series",
     "input": MD(YUKSELEN, 3, ["ay", "fiyat"], "ay", "fiyat", "zirve", "dd"),
     "expected": SONUC(["ay", "fiyat", "zirve", "dd"],
                       EK(YUKSELEN, [("10", "0.000"), ("10.5", "0.000"), ("11", "0.000"), ("20", "0.000")]))},
    {"id": "falling-series", "case": "typical", "covers": ["falling-series"], "oracle": "falling-series",
     "input": MD(DUSEN, 1),
     "expected": SONUC(TDO, EK(DUSEN, [("50", "0.0"), ("50", "-0.2"), ("50", "-0.4"), ("50", "-0.5"),
                                       ("50", "-0.8")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "negative-zero"],
     "oracle": "decimals-range", "input": MD(OND0, 0),
     "expected": SONUC(TDO, EK(OND0, [("100", "0"), ("100", "0"), ("100", "-1"), ("100", "-1")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": MD(OND8, 8),
     "expected": SONUC(TDO, EK(OND8, [("3", "0.00000000"), ("3", "-0.33333333"), ("3", "-0.66666667"),
                                      ("7", "0.00000000"), ("7", "-0.14285714"), ("7", "-0.28571429")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MD(GECERLI, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MD(GECERLI, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MD(GECERLI, "4")},
    {"id": "value-min-positive", "case": "boundary", "covers": ["value-positive"], "oracle": "value-positive",
     "input": MD(POZ, 2),
     "expected": SONUC(TDO, EK(POZ, [("0.00000002", "0.00"), ("0.00000002", "-0.50"), ("0.00000003", "0.00"),
                                     ("0.00000003", "-0.67")]))},
    {"id": "value-zero", "case": "invalid", "covers": ["value-positive"], "oracle": "sozlesme",
     "input": MD(SATIR("100", "90", "0"), 2)},
    {"id": "value-negative-zero", "case": "invalid", "covers": ["value-positive"], "oracle": "sozlesme",
     "input": MD(SATIR("100", "-0"), 2)},
    {"id": "value-negative", "case": "invalid", "oracle": "sozlesme", "input": MD(SATIR("100", "-3"), 2)},
    {"id": "value-empty", "case": "invalid", "oracle": "sozlesme", "input": MD(SATIR("100", ""), 2)},
    {"id": "value-space", "case": "invalid", "oracle": "sozlesme", "input": MD(SATIR("1 000", "900"), 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": MD(KESIR, 8),
     "expected": SONUC(TDO, EK(KESIR, [("1.12345678", "0.00000000"), ("1.12345678", "-0.50000000"),
                                       ("2.5", "0.00000000"), ("2.5", "-0.25000000")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": MD(SATIR("2", "1.123456789"), 8)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": MD(TAM, 2),
     "expected": SONUC(TDO, EK(TAM, [("1", "0.00"), (A32, "0.00"), (A32, "-0.50"), (N32, "0.00")]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": MD(SATIR("1", O33), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": MD([], 8),
     "expected": SONUC(TDO, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": MD([], 9)},
    {"id": "no-rows-unknown-value-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": MD([], 2, deger="fiyat")},
    {"id": "single-row", "case": "boundary", "covers": ["single-row"], "oracle": "single-row",
     "input": MD([["d1", "42.5"]], 3), "expected": SONUC(TDO, [["d1", "42.5", "42.5", "0.000"]])},
    {"id": "peak-tie", "case": "boundary", "covers": ["negative-zero", "peak-tie"], "oracle": "peak-tie",
     "input": MD(ESIT, 8),
     "expected": SONUC(TDO, EK(ESIT, [("100", "0.00000000"), ("100", "0.00000000"), ("100", "0.00000000"),
                                      ("100.00000001", "0.00000000"), ("100.00000001", "-0.01000000")]))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie", "input": MD(YARI, 2),
     "expected": SONUC(TDO, EK(YARI, [("8", "0.00"), ("8", "-0.13"), ("8", "-0.01"), ("8", "-0.01"),
                                      ("8", "-0.08")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie", "input": MD(YAKIN, 2),
     "expected": SONUC(TDO, EK(YAKIN, [("8", "0.00"), ("8", "-0.12"), ("8", "-0.13"), ("9", "0.00"),
                                       ("9", "-0.67"), ("9", "-0.33")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "negative-zero",
     "input": MD(SIFIR, 4),
     "expected": SONUC(TDO, EK(SIFIR, [("1000", "0.0000"), ("1000", "0.0000"), ("1000", "-0.0001"),
                                       ("1000", "0.0000"), ("1000", "0.0000")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "peak-tie"],
     "oracle": "equal-decimal-forms", "input": MD(BICIM, 1),
     "expected": SONUC(TDO, EK(BICIM, [("0100", "0.0"), ("0100", "0.0"), ("0130", "0.0"), ("0130", "0.0"),
                                       ("0130", "-0.5"), ("0130", "0.0")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": MD(ADLAR, 2, ["Tarih", "tarih", "Deger", "deger"], "tarih", "Deger", "Deger ", " "),
     "expected": SONUC(["Tarih", "tarih", "Deger", "deger", "Deger ", " "],
                       EK(ADLAR, [("10", "0.00"), ("10", "-0.50")]))},
    {"id": "value-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": MD(GECERLI, 2, deger="Deger")},
    {"id": "label-not-checked", "case": "edge", "covers": ["label-not-checked"], "oracle": "label-not-checked",
     "input": MD(ETIKET, 2, ["etiket", "v", "bos"], "etiket", "v"),
     "expected": SONUC(["etiket", "v", "bos", "tepe", "dusus"],
                       EK(ETIKET, [("4", "0.00"), ("4", "-0.25"), ("4", "-0.50"), ("5", "0.00")]))},
    {"id": "exact-comparison", "case": "edge", "covers": ["exact-comparison"], "oracle": "exact-comparison",
     "input": MD(BUYUK, 8),
     "expected": SONUC(TDO, EK(BUYUK, [(P20, "0.00000000"), (Q20, "0.00000000"), (Q20, "0.00000000"),
                                       (Q20, "-0.50000000")]))},
    {"id": "near-minus-one", "case": "edge", "covers": ["near-minus-one"], "oracle": "near-minus-one",
     "input": MD(EKSI1, 8),
     "expected": SONUC(TDO, EK(EKSI1, [("100", "0.00000000"), ("100", "-1.00000000"), ("100", "-0.99500000")]))},
    # önkoşullar ve şema
    {"id": "label-equals-value", "case": "invalid", "oracle": "sozlesme",
     "input": MD(GECERLI, 2, etiket="deger")},
    {"id": "peak-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": MD(GECERLI, 2, tepe="tarih")},
    {"id": "drawdown-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": MD(GECERLI, 2, dusus="deger")},
    {"id": "peak-equals-drawdown", "case": "invalid", "oracle": "sozlesme",
     "input": MD(GECERLI, 2, tepe="x", dusus="x")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": MD([["d1", "100"], ["d2"]], 2)},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": MD([["d1", "100", "a"], ["d2", "90", None]], 2, ["tarih", "deger", "not"])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**MD(GECERLI, 2), "sort": True}},
]
