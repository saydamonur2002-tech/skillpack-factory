from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "row-spacing-shading"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the shadow length, the shade-free gap and the row pitch of tilted panel rows from slant length, "
            "tilt, design sun elevation and optional azimuth offset, and append them to the shared table.")
GOVDE = (
    "Her satırda eğik panel sırasının eğimli boyu L, eğim açısı β ve tasarım güneş yüksekliği h'den (isteğe bağlı "
    "azimut sapması γ ile) gölge boyunu, sıralar arası boşluğu ve sıra adımını hesaplar; `shadow_length`, "
    "`row_gap`, `row_pitch` sütunlarını (bu sırayla) tablonun sonuna ekler. Diğer sütunlar ve satır sırası "
    "değişmez. Kaynak: düzlem geometri ve dik üçgen trigonometrisi. Beceri güneş konumu hesaplamaz.\n\n"
    "Girdi: `table`, `length_column`, `tilt_column`, `sun_elevation_column`, isteğe bağlı "
    "`azimuth_offset_column` ve `decimals` (0–8 JSON tam sayısı); başka alan yoktur; verilen sütun adları "
    "birbirinden farklıdır ve tabloda birebir (harf duyarlı, kırpmasız) bulunur.\n\n"
    "- Adı geçen sütunların hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır); boş ya da boşluklu hücre geçersizdir. Diğer sütunlar denetlenmez, aynen aktarılır.\n"
    "- L > 0 (birim serbest, çıkışlar L'nin biriminde); 0 ≤ β ≤ 90; 0 < h < 90; azimut sütunu verilirse "
    "−90 < γ < 90, verilmezse γ = 0. Açılar derecedir.\n"
    "- Δh = L·sin β; `shadow_length` = Δh / tan h; `row_gap` = Δh·cos γ / tan h; `row_pitch` = L·cos β + "
    "`row_gap` (yuvarlanmamış değerlerle toplanır).\n"
    "- Kayan nokta yoktur. Her değer matematiksel değerin `decimals` basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanmışıdır: Decimal yaklaşığı (mutlak hata < 1e-40) önce 30 kesir basamağına `half_even`, sonra "
    "`decimals` basamağına `half_up` yuvarlanır; tam `decimals` kesir basamağıyla yazılır, `-0` yazılmaz.\n"
    "- `shadow_length`, `row_gap` ya da `row_pitch` adlı sütun tabloda zaten varsa girdi geçersizdir. Yuvarlanmış "
    "bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız üç sütun adı eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "length_column", "tilt_column", "sun_elevation_column", "decimals"],
    "description": "Tablo, eğimli boy, eğim, güneş yüksekliği ve isteğe bağlı azimut sapması sütunlarının adları, "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "length_column": SUTUN_ADI, "tilt_column": SUTUN_ADI, "sun_elevation_column": SUTUN_ADI,
        "azimuth_offset_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["azimuth-column", "no-azimuth-column"]
SINIRLAR = ["azimuth-range", "decimals-range", "elevation-range", "fraction-digits-max", "integer-digits-max",
            "length-positive", "no-rows", "tilt-range"]
UCLAR = ["azimuth-sign", "decimal-forms", "exact-tie", "horizontal-panel", "output-name-case", "passthrough-columns",
         "unrounded-pitch", "vertical-panel"]
KAPSAM = {
    "no-azimuth-column": "Azimut sütunu verilmez, her satırda γ = 0: `row_gap` = `shadow_length`.",
    "azimuth-column": "Azimut sapması sütunlu: `row_gap` = gölge·cos γ; eksi ve artı sapmalar, sıfır sapma.",
    "length-positive": "L = 0.00000001 geçerli; `0` ve `-0.00000001` INVALID_INPUT.",
    "tilt-range": "β = 0, 0.00000001, 89.99999999, 90 geçerli; `-0.00000001` ve `90.00000001` INVALID_INPUT.",
    "elevation-range": "h = 0.00000001 ve 89.99999999 geçerli; `0`, `-0` ve `90` INVALID_INPUT.",
    "azimuth-range": "γ = ±89.99999999 geçerli; `90` ve `-90` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; hesapla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı L, β, h, γ hücreleri geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; sütun varlığı ve çıkış adı kuralı yine uygulanır.",
    "exact-tie": "Tam değerli trigonometri (sin 30° = 0.5, tan 45° = 1, cos 60° = 0.5) tam yarıda yukarı yuvarlanır.",
    "unrounded-pitch": "`row_pitch` yuvarlanmamış `row_gap` ile toplanır; yuvarlanmış boşluğa eklenmez.",
    "horizontal-panel": "β = 0: gölge ve boşluk 0, adım = L.",
    "vertical-panel": "β = 90: cos β = 0, adım = boşluk.",
    "azimuth-sign": "cos(−γ) = cos γ: +20 ve −20, +60 ve −60 aynı sonucu verir.",
    "decimal-forms": "`02.000`, `030`, `45.0`, `045`, `-0`, `-0.0`, `30.00000000` sayısal değeriyle okunur; "
                     "hücreler aynen kalır.",
    "passthrough-columns": "Yalnız boşluktan oluşan sütun adı, denetlenmeyen sütunlar ve yinelenen satırlar.",
    "output-name-case": "`Shadow_Length`, `ROW_GAP`, `row_pitch ` (sondaki boşlukla) çıkış adlarından farklıdır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "elevation-ninety"
OGRETI = ("Ön sıranın üst kenarı Δh = L·sin β yüksektir; h yüksekliğindeki güneşte gölgesi Δh / tan h boyundadır ve "
          "sıra dikine izdüşümü cos γ ile alınır. Adım, sıranın yatay izdüşümü L·cos β ile yuvarlanmamış boşluğun "
          "toplamıdır. Değerler yalnız sonda bir kez, tam yarıda yukarı yuvarlanır.")
KAYNAK = ("Düzlem geometri ve dik üçgen trigonometrisi (genel tanım): Δh = L·sin β, gölge = Δh / tan h, izdüşüm "
          "cos γ. Beklenen değerler beceri koşusundan önce elle, bilinen tam değerlerle (sin 30° = 0.5, tan 45° = 1, "
          "tan 30° = 1/√3, cos 60° = 0.5) ve trigonometrik çarpanlarla hesaplandı; ayrıca yalnız aritmetik denetimi "
          "için π'yi Machin formülüyle, sin ve cos'u Taylor serisiyle 150 basamaklı Decimal ile hesaplayan ayrı bir "
          "küçük betikle karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: Δh = L·sin β, gölge = Δh / tan h, boşluk = gölge·cos γ, adım = L·cos β + boşluk (yuvarlanmamış).
Sonuç `decimals` basamağına half_up yuvarlandı. Trigonometrik çarpanlar (12 basamak): sin 35° = 0.573576436351,
cos 35° = 0.819152044289, sin 12° = 0.207911690818, cos 12° = 0.978147600734, sin 20° = 0.342020143326,
cos 20° = 0.939692620786, sin 28° = 0.469471562786, cos 28° = 0.882947592859, sin 40° = 0.642787609687,
cos 40° = 0.766044443119, tan 22.3° = 0.410129889460, tan 66.5° = 2.299842547236, tan 30° = 0.577350269190,
tan 17.5° = 0.315298788879, tan 25° = 0.466307658155, tan 35° = 0.700207538210, cos 15° = 0.965925826289,
cos 25° = 0.906307787037, √3 = 1.732050807569. Bütün vektörlerde hesap değerinin hedef yarım noktalardan uzaklığı
1e-9'dan büyüktür ya da değer tam (30 basamaklı ızgarada) bir değerdir.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (bunları sınayan vektör yok):
- `azimuth_offset_column` için `null` ya da boş metin değeri: sözleşme yalnız "isteğe bağlı" der; sınanmadı.
- Hata öncelikleri (aynı girdide birden çok kural ihlali) sınanmadı; her geçersiz vektör tek kuralı bozar.
- `decimals` için JSON `2.0`: sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve
  girdi geçerli hâle gelir; bu yüzden vektör olarak yazılmadı, yalnız burada not edildi.
- Sütun varlığı ve çıkış adı kuralları sözleşmede satır sayısına bağlanmamıştır; satırsız tabloda da uygulandı.

## contract-example-1
Sözleşme örneği 1 (azimut sütunu yok, decimals 3).
A: Δh = 2·0.5 = 1; tan 45° = 1 → gölge = boşluk = 1; adım = 2·cos 30° + 1 = √3 + 1 = 2.73205… → 1.000, 1.000, 2.732.
B: Δh = 2; tan 30° = 1/√3 → gölge = boşluk = 2√3 = 3.46410…; adım = 0 + 3.46410… → 3.464 ×3.
C: β = 0 → 0.000, 0.000, adım = 3.5 → 3.500.

## contract-example-2
Sözleşme örneği 2 (decimals 3). Satır 1: Δh = 1; gölge 1; boşluk = cos 60° = 0.5; adım = √3 + 0.5 = 2.23205… →
1.000, 0.500, 2.232. Satır 2: Δh = 2.278·sin 25° = 0.96272440…; tan 18.5° = 0.33459531…; gölge = 2.87727993…;
boşluk = gölge·cos 20° = 2.70375872…; adım = 2.278·cos 25° + boşluk = 2.06456913… + 2.70375872… = 4.76832786… →
2.877, 2.704, 4.768.

## field-layout
decimals 2; `not` sütunu (`abc`, boş, `-`) denetlenmez.
R1: L 4.5, β 35, h 22.3, γ 15. Δh = 4.5·0.573576436351 = 2.581093963580; gölge = 2.581093963580 / 0.410129889460
= 6.29335737… → 6.29; boşluk = 6.29335737·0.965925826289 = 6.07891642… → 6.08; adım = 4.5·0.819152044289 +
6.07891642 = 3.68618419… + 6.07891642… = 9.76510061… → 9.77.
R2: L 1.134, β 12, h 66.5, γ −35. Δh = 1.134·0.207911690818 = 0.235771857…; gölge = 0.235771857 / 2.299842547 =
0.10251652… → 0.10; boşluk = 0.10251652·cos 35° (0.819152044) = 0.08397661… → 0.08; adım = 1.134·0.978147600734 +
0.08397661 = 1.10921937… + 0.08397661… = 1.19319599… → 1.19.
R3: L 2.0, β 20, h 30, γ 0. Δh = 0.684040286652; gölge = boşluk = Δh·√3 = 1.18479253… → 1.18; adım =
2·0.939692620786 + 1.18479253 = 1.87938524… + 1.18479253… = 3.06417777… → 3.06.

## length-positive
L = 0.00000001, β 30, h 45, decimals 8. Δh = 0.000000005 (tam); gölge = boşluk = 0.000000005, tam yarı →
half_up → 0.00000001. Adım = 0.00000001·0.866025… + 0.000000005 = 0.0000000136602… → 0.00000001.
L = `0` ve L = `-0.00000001` → INVALID_INPUT (L > 0).

## tilt-range
L 2, h 45, decimals 8 (tan 45° = 1, gölge = boşluk = Δh).
β 0.00000001: Δh = 2·sin(1.745329252e-10 rad) = 3.4906585e-10 → 0.00000000 ×2; adım = 2·cos + 3.49e-10 =
2.00000000034… → 2.00000000.
β 89.99999999: Δh = 2·cos(1e-8°) = 1.99999999999999999997 → 2.00000000 ×2; adım = 2·sin(1e-8°) + Δh =
3.49e-10 + 1.99999999999999999997 = 2.00000000034… → 2.00000000.
β 0: 0.00000000, 0.00000000, 2.00000000. β 90: Δh = 2 → 2.00000000 ×3 (adım = boşluk).
β `-0.00000001` ve `90.00000001` → INVALID_INPUT.

## elevation-range
decimals 8. Satır 1: L 0.00000001, β 90, h 0.00000001: Δh = 1e-8; tan h = π·1e-8/180 (+ ihmal edilebilir terim) →
gölge = 1e-8·180/(π·1e-8) = 180/π = 57.2957795130823… → 57.29577951 ×3 (β 90: adım = boşluk).
Satır 2: L 2, β 30, h 89.99999999: Δh = 1; tan h ≈ 5.73·10^9 → gölge = 1/tan h = tan(1e-8°) = 1.7453292520e-10 →
0.00000000 ×2; adım = √3 + 1.745e-10 = 1.73205080774… → 1.73205081.
h `0`, `-0` (sıfır) ve `90` → INVALID_INPUT.

## azimuth-range
L 2, β 30, h 45, decimals 8: Δh = 1, gölge = 1.00000000. γ = ±89.99999999: cos γ = sin(1e-8°) = 1.7453292520e-10
→ boşluk 0.00000000; adım = √3 + 1.745e-10 = 1.73205080774… → 1.73205081. İki işaret aynı.
γ `90` (ikinci satırda, ilk satır geçerli) ve `-90` → INVALID_INPUT.

## decimals-range
decimals 8. Satır 1: L 1.7, β 28, h 17.5, γ 0: Δh = 1.7·0.469471562786 = 0.798101656736…; gölge = boşluk =
0.798101656736 / 0.315298788879 = 2.53125506626… → 2.53125507; adım = 1.7·0.882947592859 + 2.53125506626 =
1.50101090786… + 2.53125506626… = 4.03226597412… → 4.03226597.
Satır 2 (8 kesir basamaklı bütün hücreler): L 1.23456789, β 33.33333333, h 21.12345678, γ −12.87654321:
Δh = 1.23456789·0.549508978022 = 0.67840616…; gölge = Δh / 0.386338315201 = 1.75598979661… → 1.75598980;
boşluk = gölge·cos 12.87654321° (0.974852510700) = 1.71183106199… → 1.71183106; adım = 1.23456789·0.835487811445 +
1.71183106199 = 1.03146642449… + 1.71183106199… = 2.74329748648… → 2.74329749.
decimals 0 için contract-example-3 ve tie-azimuth-sixty. decimals 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz), decimals 0. Satır 1: L N, β 90, h 45: Δh = N, tan 45° = 1 →
gölge = boşluk = N; adım = N·0 + N = N (yaklaşık değer 30 basamakta N.000… olur). Satır 2: L N.4, β 0, h 45: 0, 0,
adım N.4 → N. L N, β 90, h 44 → gölge = N / tan 44° = N / 0.965688774807 = 1.0355·10^32 (33 basamak) →
INVALID_INPUT. L N.5, β 0, h 45, decimals 0 → adım N.5 → half_up 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı hücreler decimals-range satır 2'de geçerli. L `1.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
columns [L, b, h, g], rows [], azimut sütunu g → columns [L, b, h, g, shadow_length, row_gap, row_pitch], rows [].
Satırsızken `row_pitch` sütunu varsa ya da `sun_elevation_column` tabloda yoksa → INVALID_INPUT.

## contract-example-3
Sözleşme örneği 3: L 1, β 30, h 45, decimals 0. Δh = 0.5 kesin → gölge = boşluk = 0.5 → half_up 1. Adım =
cos 30° + 0.5 = 1.36602… → 1. (Yuvarlanmış boşlukla toplansaydı 1 + 0.866 = 1.866 → 2 olurdu.)

## tie-azimuth-sixty
L 2, β 30, h 45, γ 60 ve −60, decimals 0. Δh = 1, gölge = 1 → 1; boşluk = 1·0.5 = 0.5 kesin → half_up 1;
adım = √3 + 0.5 = 2.23205… → 2 (yuvarlanmış boşlukla 1 + 1.732 = 2.73 → 3 olurdu). İki satır aynı: 1, 1, 2.

## unrounded-pitch
L 1.5, β 30, h 45, decimals 1. Δh = 0.75 kesin → gölge = boşluk = 0.75 → 0.8. Adım = 1.5·0.866025403784 + 0.75 =
1.29903810568 + 0.75 = 2.04903810568 → 2.0 (yuvarlanmış 0.8 eklenseydi 2.099 → 2.1 olurdu).

## vertical-panel
L 1.2, β 90, h 35, decimals 3. Δh = 1.2; gölge = 1.2 / 0.700207538210 = 1.71377760809… → 1.714.
γ 25: boşluk = 1.71377760809·0.906307787037 = 1.55320999146… → 1.553; adım = 0 + boşluk → 1.553.
γ 0: boşluk = gölge → 1.714 ×3.

## horizontal-panel
contract-example-1 satır C ve tilt-range satır β 0: Δh = 0 → gölge ve boşluk 0, adım = L (3.500; 2.00000000).

## azimuth-sign
L 1.6, β 40, h 25, decimals 4. Δh = 1.6·0.642787609687 = 1.0284601755; gölge = 1.0284601755 / 0.466307658155 =
2.20553996382… → 2.2055; boşluk = 2.20553996382·0.939692620786 = 2.07252962885… → 2.0725; adım =
1.6·0.766044443119 + 2.07252962885 = 1.22567110899 + 2.07252962885 = 3.29820073784… → 3.2982. γ +20 ve −20 aynı.

## decimal-forms
decimals 3, azimut sütunu g. `02.000`, `030`, `45.0`, `-0` → L 2, β 30, h 45, γ 0: 1.000, 1.000, 2.732.
`2`, `-0`, `45`, `0` → β 0: 0.000, 0.000, 2.000. `2.0`, `30.00000000`, `045`, `-0.0` → 1.000, 1.000, 2.732.
Hücreler aynen kalır.

## passthrough-columns
L sütununun adı tek boşluk `" "`; `not` sütunu (`abc`, boş) denetlenmez; iki satır birebir aynı. L 2, β 30,
h 45, decimals 3 → her satırda 1.000, 1.000, 2.732.

## output-name-case
Tabloda `Shadow_Length`, `ROW_GAP` ve `row_pitch ` (sondaki boşlukla) var: çıkış adlarıyla birebir aynı değil →
geçerli; üç sütun en sona eklenir. L 2, β 30, h 45, decimals 3 → 1.000, 1.000, 2.732.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["shadow_length", "row_gap", "row_pitch"]
N = "9" * 32
LBH = ["L", "b", "h"]
LBHG = ["L", "b", "h", "g"]


def R(satirlar, ondalik, sutunlar=None, azimut=True, uzunluk="L", egim="b", gunes="h", sapma="g"):
    if sutunlar is None:
        sutunlar = LBHG if azimut else LBH
    girdi = {"table": T(sutunlar, satirlar), "length_column": uzunluk, "tilt_column": egim,
             "sun_elevation_column": gunes, "decimals": ondalik}
    if azimut:
        girdi["azimuth_offset_column"] = sapma
    return girdi


def OK(satirlar, sonuclar, ondalik, sutunlar=None, azimut=True, **ad):
    if sutunlar is None:
        sutunlar = LBHG if azimut else LBH
    return {"input": R(satirlar, ondalik, sutunlar, azimut, **ad),
            "expected": SONUC(sutunlar + CIK, EK(satirlar, sonuclar))}


def BAD(satirlar, ondalik=3, sutunlar=None, azimut=True, **ad):
    return {"input": R(satirlar, ondalik, sutunlar, azimut, **ad)}


ORN1 = [["A", "2", "30", "45"], ["B", "2", "90", "30"], ["C", "3.5", "0", "20"]]
TIPIK = [["R1", "4.5", "35", "22.3", "15", "abc"], ["R2", "1.134", "12", "66.5", "-35", ""],
         ["R3", "2.0", "20", "30", "0", "-"]]
TIPIK_SUT = ["sira", "L", "egim", "gunes", "sapma", "not"]
STD = ["1.000", "1.000", "2.732"]
VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["horizontal-panel", "no-azimuth-column", "vertical-panel"],
     "input": {"table": T(["sira", "L", "beta", "h"], ORN1), "length_column": "L", "tilt_column": "beta",
               "sun_elevation_column": "h", "decimals": 3},
     "expected": SONUC(["sira", "L", "beta", "h"] + CIK,
                       EK(ORN1, [STD, ["3.464", "3.464", "3.464"], ["0.000", "0.000", "3.500"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["azimuth-column"], "oracle": "contract-example-2",
     **OK([["2", "30", "45", "60"], ["2.278", "25", "18.5", "-20"]],
          [["1.000", "0.500", "2.232"], ["2.877", "2.704", "4.768"]], 3)},
    {"id": "field-layout", "case": "typical", "covers": ["azimuth-column", "passthrough-columns"],
     "oracle": "field-layout",
     **OK(TIPIK, [["6.29", "6.08", "9.77"], ["0.10", "0.08", "1.19"], ["1.18", "1.18", "3.06"]], 2, TIPIK_SUT,
          uzunluk="L", egim="egim", gunes="gunes", sapma="sapma")},
    # sınırlar
    {"id": "length-min", "case": "boundary", "covers": ["exact-tie", "length-positive"], "oracle": "length-positive",
     **OK([["0.00000001", "30", "45"]], [["0.00000001", "0.00000001", "0.00000001"]], 8, azimut=False)},
    {"id": "length-zero", "case": "invalid", "covers": ["length-positive"], "oracle": "sozlesme",
     **BAD([["0", "30", "45"]], azimut=False)},
    {"id": "length-negative", "case": "invalid", "covers": ["length-positive"], "oracle": "sozlesme",
     **BAD([["-0.00000001", "30", "45"]], azimut=False)},
    {"id": "tilt-edges", "case": "boundary", "covers": ["horizontal-panel", "tilt-range", "vertical-panel"],
     "oracle": "tilt-range",
     **OK([["2", "0.00000001", "45"], ["2", "89.99999999", "45"], ["2", "0", "45"], ["2", "90", "45"]],
          [["0.00000000", "0.00000000", "2.00000000"], ["2.00000000", "2.00000000", "2.00000000"],
           ["0.00000000", "0.00000000", "2.00000000"], ["2.00000000", "2.00000000", "2.00000000"]], 8, azimut=False)},
    {"id": "tilt-below-zero", "case": "invalid", "covers": ["tilt-range"], "oracle": "sozlesme",
     **BAD([["2", "-0.00000001", "45"]], azimut=False)},
    {"id": "tilt-above-ninety", "case": "invalid", "covers": ["tilt-range"], "oracle": "sozlesme",
     **BAD([["2", "90.00000001", "45"]], azimut=False)},
    {"id": "elevation-edges", "case": "boundary", "covers": ["elevation-range", "vertical-panel"],
     "oracle": "elevation-range",
     **OK([["0.00000001", "90", "0.00000001"], ["2", "30", "89.99999999"]],
          [["57.29577951", "57.29577951", "57.29577951"], ["0.00000000", "0.00000000", "1.73205081"]], 8,
          azimut=False)},
    {"id": "elevation-zero", "case": "invalid", "covers": ["elevation-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "0"]], azimut=False)},
    {"id": "elevation-negative-zero", "case": "invalid", "covers": ["elevation-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "-0"]], azimut=False)},
    {"id": "elevation-ninety", "case": "invalid", "covers": ["elevation-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "45"], ["2", "30", "90"]], azimut=False)},
    {"id": "azimuth-edges", "case": "boundary", "covers": ["azimuth-range", "azimuth-sign"], "oracle": "azimuth-range",
     **OK([["2", "30", "45", "89.99999999"], ["2", "30", "45", "-89.99999999"]],
          [["1.00000000", "0.00000000", "1.73205081"], ["1.00000000", "0.00000000", "1.73205081"]], 8)},
    {"id": "azimuth-ninety", "case": "invalid", "covers": ["azimuth-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "45", "0"], ["2", "30", "45", "90"]])},
    {"id": "azimuth-minus-ninety", "case": "invalid", "covers": ["azimuth-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "45", "-90"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range",
     **OK([["1.7", "28", "17.5", "0"], ["1.23456789", "33.33333333", "21.12345678", "-12.87654321"]],
          [["2.53125507", "2.53125507", "4.03226597"], ["1.75598980", "1.71183106", "2.74329749"]], 8)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "45"]], 9, azimut=False)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     **BAD([["2", "30", "45"]], -1, azimut=False)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     **OK([[N, "90", "45"], [N + ".4", "0", "45"]], [[N, N, N], ["0", "0", N]], 0, azimut=False)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     **BAD([[N, "90", "44"]], 0, azimut=False)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", **BAD([[N + ".5", "0", "45"]], 0, azimut=False)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     **BAD([["1.000000001", "30", "45"]], azimut=False)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", **OK([], [], 2)},
    {"id": "no-rows-existing-output", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     **BAD([], sutunlar=["L", "b", "h", "g", "row_pitch"])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     **BAD([], sutunlar=["L", "b", "g"])},
    # uçlar
    {"id": "contract-example-3", "case": "edge", "covers": ["decimals-range", "exact-tie", "unrounded-pitch"],
     "oracle": "contract-example-3", **OK([["1", "30", "45"]], [["1", "1", "1"]], 0, azimut=False)},
    {"id": "tie-azimuth-sixty", "case": "edge", "covers": ["azimuth-sign", "decimals-range", "exact-tie",
                                                           "unrounded-pitch"],
     "oracle": "tie-azimuth-sixty",
     **OK([["2", "30", "45", "60"], ["2", "30", "45", "-60"]], [["1", "1", "2"], ["1", "1", "2"]], 0)},
    {"id": "unrounded-pitch", "case": "edge", "covers": ["exact-tie", "unrounded-pitch"], "oracle": "unrounded-pitch",
     **OK([["1.5", "30", "45"]], [["0.8", "0.8", "2.0"]], 1, azimut=False)},
    {"id": "vertical-panel", "case": "edge", "covers": ["vertical-panel"], "oracle": "vertical-panel",
     **OK([["1.2", "90", "35", "25"], ["1.2", "90", "35", "0"]],
          [["1.714", "1.553", "1.553"], ["1.714", "1.714", "1.714"]], 3)},
    {"id": "azimuth-sign", "case": "edge", "covers": ["azimuth-sign"], "oracle": "azimuth-sign",
     **OK([["1.6", "40", "25", "20"], ["1.6", "40", "25", "-20"]],
          [["2.2055", "2.0725", "3.2982"], ["2.2055", "2.0725", "3.2982"]], 4)},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "horizontal-panel"], "oracle": "decimal-forms",
     **OK([["02.000", "030", "45.0", "-0"], ["2", "-0", "45", "0"], ["2.0", "30.00000000", "045", "-0.0"]],
          [STD, ["0.000", "0.000", "2.000"], STD], 3)},
    {"id": "passthrough-columns", "case": "edge", "covers": ["passthrough-columns"], "oracle": "passthrough-columns",
     **OK([["2", "30", "45", "abc"], ["2", "30", "45", "abc"], ["2", "30", "45", ""]], [STD, STD, STD], 3,
          [" ", "beta", "h", "not"], azimut=False, uzunluk=" ", egim="beta")},
    {"id": "output-name-case", "case": "edge", "covers": ["output-name-case"], "oracle": "output-name-case",
     **OK([["2", "30", "45", "x", "y", "z"]], [STD], 3, ["L", "b", "h", "Shadow_Length", "ROW_GAP", "row_pitch "],
          azimut=False)},
    # önkoşullar ve şema
    {"id": "existing-output-column", "case": "invalid", "oracle": "sozlesme",
     **BAD([["2", "30", "45", "1"]], sutunlar=["L", "b", "h", "row_gap"], azimut=False)},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     **BAD([["2", "30", "45", "0"]], gunes="b")},
    {"id": "azimuth-empty-cell", "case": "invalid", "oracle": "sozlesme",
     **BAD([["2", "30", "45", "0"], ["2", "30", "45", ""]])},
    {"id": "padded-cell", "case": "invalid", "oracle": "sozlesme", **BAD([["2", " 30", "45"]], azimut=False)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(LBH, [["2", "30", "45"]]), "length_column": "L", "sun_elevation_column": "h",
               "decimals": 3}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**R([["2", "30", "45"]], 3, azimut=False), "rounding": "half_up"}},
]
