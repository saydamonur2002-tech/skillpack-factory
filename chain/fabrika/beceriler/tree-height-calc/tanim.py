from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tree-height-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute tree height per row by the clinometer tangent method H = D x (tan top angle - tan base angle) "
            "in fixed 50-digit decimal arithmetic and append it as height_m to the shared table.")
GOVDE = (
    "Her satırda ağaca yatay mesafe D (m), tepeye eğim açısı α_top ve dibe eğim açısı α_base'den (ondalık derece) "
    "tanjant yöntemiyle ağaç boyunu H = D × (tan α_top − tan α_base) (m) hesaplar ve sabit adlı `height_m` sütunu "
    "olarak tablonun sonuna ekler. Kaynak: klinometreyle boy ölçümünün tanjant yöntemi (USDA Forest Service ölçme ve "
    "envanter yönergelerinde anlatılan dik üçgen trigonometrisi); sin ve cos Maclaurin serileriyle.\n\n"
    "Girdi: `table`, `distance_column`, `top_angle_column`, `base_angle_column` (üçü tabloda var ve birbirinden "
    "farklı) ve `decimals` (0–8 JSON tam sayısı); beş alan zorunlu, başka alan yok.\n\n"
    "- Açı işareti: yatayın üstü artı, altı eksi; dip eksi (düz arazi), artı (ağaç yamaç yukarıda) ya da tepe de "
    "eksi (gözlemci tepeden yukarıda) olabilir; formül aynıdır. Birim dönüşümü yapılmaz.\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). D > 0; "
    "−80 ≤ α ≤ 80 (uçlar dahil); her satırda α_top > α_base (sayısal değerce kesin büyük).\n"
    "- Hesap yolu bağlayıcıdır: kayan nokta ve `math` yasak; Decimal bağlamı prec=50, ROUND_HALF_EVEN; sabit π "
    "literali; derece → radyan x = α × π / 180; sin ve cos Maclaurin serisi, yeni terimin mutlak değeri 1E-60'tan "
    "küçükse durur ve o terim eklenmez; tan = sin / cos; dT = tan α_top − tan α_base; H50 = D × dT.\n"
    "- H50, `decimals` kesir basamağına `half_up` ile yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok); sıfıra yuvarlanan sonuç `0.000` gibi yazılır; `-0` ve üslü biçim yazılmaz.\n"
    "- Yuvarlanmış H'nin tam kısmı 32 basamağı aşarsa (≥ 10^32, yuvarlamayla ulaşma dahil) girdi geçersizdir.\n"
    "- Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `height_m`; satır sayısı ve sırası değişmez; "
    "satırlar bağımsızdır. Satırsız tablo: yalnız `height_m` adı eklenir.\n\n"
    "Önkoşullar: `height_m` tabloda yoktur (birebir dizgi); ad eşleşmesi birebir dizgi eşitliğidir; her satır "
    "başlık genişliğindedir; adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün "
    "girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "distance_column", "top_angle_column", "base_angle_column", "decimals"],
    "description": "Ölçüm tablosu, yatay mesafe, tepe açısı ve dip açısı sütunlarının adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "distance_column": SUTUN_ADI, "top_angle_column": SUTUN_ADI,
        "base_angle_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["base-above-eye", "base-below-eye", "top-below-eye"]
SINIRLAR = ["angle-order", "angle-range", "decimals-range", "distance-positive", "integer-digits-max", "no-rows"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-name-match", "half-up-tie", "negative-zero", "rounds-to-zero",
         "zero-angle"]
KAPSAM = {
    "base-below-eye": "Düz arazi: tepe artı, dip eksi açı (30/−15, 22.5/−45, 35/−5).",
    "base-above-eye": "Ağaç yamaç yukarıda: iki açı da artı (60/15, 75/30, 60/10).",
    "top-below-eye": "Gözlemci tepeden yukarıda: iki açı da eksi (−15/−60, −10/−40, −22.5/−67.5).",
    "angle-range": "80 ve −80 geçerli (uçlar dahil); `80.00000001` ve `-80.00000001` INVALID_INPUT.",
    "angle-order": "α_top − α_base = 0.00000001° geçerli; `5` ile `5.0`, `-0` ile `0` eşit ve α_top < α_base "
                   "INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, −1 ve `\"2\"` INVALID_INPUT.",
    "distance-positive": "D = 0.00000001 geçerli; `0`, `-0`, `-20` ve 9 kesir basamaklı D INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı H geçerli (10^31 × tan 80°, 32 dokuz, 32 dokuz.99999999); 2×10^31 ve "
                          "yuvarlamayla 10^32'ye ulaşan H INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `height_m` eklenir; `decimals` 9, olmayan sütun ve var olan `height_m` yine "
               "INVALID_INPUT.",
    "half-up-tie": "45° ile matematiksel tam yarı boylar (0.125, 1.125, 2.5, 4.5) 0.13, 1.13, 3, 5 yazılır; "
                   "sözleşmenin H50 değeri yarının biraz üstündedir.",
    "zero-angle": "Tepe ya da dip 0°: tan 0 = 0, boy D × tan(diğer açı).",
    "negative-zero": "`-0` açı 0 gibi hesaplanır; hücre `-0` olarak taşınır.",
    "rounds-to-zero": "Çok küçük boy (0.00000001° fark) `0`, `0.00000000` yazılır.",
    "equal-decimal-forms": "`020.0`, `035.00`, `-05`, `-5.0`, `0020` sayısal değeriyle hesaplanır; hücreler aynen "
                           "kalır.",
    "exact-name-match": "`D` ile `d`, `Tepe`, yalnız boşluk adı ` ` ayrı sütunlardır; `Height_m` sütunu engel değildir; "
                        "adı geçmeyen sütun denetlenmez.",
    "duplicate-rows": "Birebir aynı satırlar ayrı ayrı hesaplanır.",
}
ORNEK_GECERLI = "base-below-eye"
ORNEK_GECERSIZ = "angles-equal"
OGRETI = ("Boy, iki eğim açısının tanjantları farkının yatay mesafeyle çarpımıdır: H = D × (tan α_top − tan α_base). "
          "Açılar yatayın üstünde artı, altında eksidir; bu yüzden aynı formül düz arazide, yamaç yukarıdaki ağaçta ve "
          "gözlemci tepeden yukarıdayken çalışır. Tanjantlar sabit 50 basamaklı Decimal serileriyle hesaplanır ve "
          "yalnız sonda bir kez `half_up` ile yuvarlanır.")
KAYNAK = ("Yöntem: klinometreyle boy ölçümünün tanjant yöntemi, USDA Forest Service ölçme ve envanter yönergelerindeki "
          "dik üçgen trigonometrisi (genel bilgi); sin ve cos Maclaurin serileri. Beklenen boylar beceri koşusundan önce "
          "elle hesaplandı: tanjantlar kapalı biçimli değerlerden (tan 15° = 2 − √3, tan 22.5° = √2 − 1, tan 30° = "
          "√3/3, tan 45° = 1, tan 60° = √3, tan 67.5° = √2 + 1, tan 75° = 2 + √3) ya da sözleşmenin verdiği 50 "
          "basamaklı tan 5°, 10°, 35°, 40°, 80° ve tan 0.00000001° değerlerinden alındı; her sonucun yuvarlama "
          "basamağında yarıya uzaklığı ayrıca bir kesin Decimal karekök hesabıyla denetlendi (beceri kodu ve seri "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. H = D × (tan α_top − tan α_base), sonra `decimals` basamağına `half_up`. Tanjantlar:
- Kapalı biçim: tan 15° = 2 − √3 = 0.26794919243112270647…, tan 22.5° = √2 − 1 = 0.41421356237309504880…,
  tan 30° = √3/3 = 0.57735026918962576450…, tan 45° = 1, tan 60° = √3 = 1.73205080756887729352…,
  tan 67.5° = √2 + 1 = 2.41421356237309504880…, tan 75° = 2 + √3 = 3.73205080756887729352…; tan(−α) = −tan α.
- Sözleşmenin 50 basamaklı değerleri: tan 5° = 0.087488663525924005222…, tan 10° = 0.17632698070846497347…,
  tan 35° = 0.70020753820970977945…, tan 40° = 0.83909963117728001176…, tan 80° = 5.67128181961770953099…,
  tan 0.00000001° = 1.74532925199432957694…E-10.
- tan(5.00000001°) toplama formülüyle: (tan 5° + tan 0.00000001°) / (1 − tan 5° × tan 0.00000001°).

Sözleşmedeki K hesabı (50 anlamlı basamak) matematiksel değerden yalnız 50. basamakta ayrılır. Yarıya uzaklığı
yuvarlama biriminin %2'sinden küçük olan sonuç seçilmedi (en küçük uzaklık 21.962 satırında 0.024 birim); bu yüzden
beklenen değerler 50. basamaktaki farktan etkilenmez. Tam yarı vektörlerinde (yalnız 45° ve 0°) sözleşme
tan 45° = 1.0000000000000000000000000000000000000000000000001 ve tan(−45°) = −tan 45° verdiğinden H50 yarının biraz
üstündedir; matematiksel kesin değer tam yarıdır ve `half_up` onu da yukarı yuvarlar: ikisi aynı sonucu verir.

Varsayımlar ve notlar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ancak vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- Girdide yinelenen anahtar standart §5.2 gereği INVALID_JSON'dur; nesne vektörü olarak yazılamadığından vektör yok.

## base-below-eye
decimals 2. A1: 25 × (√3/3 + 2 − √3) = 50 − 50√3/3 = 21.13248654… → 21.13.
A2: 18.4 × (√2 − 1 + 1) = 18.4√2 = 26.02152954… → 26.02. A3: 30 × (0.70020753820970977945 + 0.08748866352592400522)
= 30 × 0.78769620173563378468 = 23.63088605… → 23.63. `not` sütunu (``, `kuru`, `x`) denetlenmez, taşınır.

## base-above-eye
decimals 1. Y1: 40 × (√3 − 2 + √3) = 40 × 1.46410161513775458705 = 58.5640646… → 58.6.
Y2: 12 × (2 + √3 − √3/3) = 12 × 3.15470053837925152902 = 37.8564064… → 37.9.
Y3: 20 × (1.73205080756887729353 − 0.17632698070846497347) = 20 × 1.55572382686041232006 = 31.1144765… → 31.1.

## top-below-eye
decimals 3. U1: 15 × (−(2 − √3) + √3) = 15 × 1.46410161513775458705 = 21.96152422… → 21.962 (yarıya uzaklık
0.024 birim). U2: 12.5 × (−0.17632698070846497347 + 0.83909963117728001176) = 12.5 × 0.66277265046881503829
= 8.28465813… → 8.285. U3: 50 × (−(√2 − 1) + (√2 + 1)) = 50 × 2 = 100 → 100.000.

## angle-range
decimals 3. 1 × (tan 80° + tan 80°) = 11.34256363… → 11.343; 3 × tan 80° = 17.01384545… → 17.014;
2 × (0 + tan 80°) = 11.34256363… → 11.343. `80.00000001` ya da `-80.00000001` → INVALID_INPUT.

## angle-order
decimals 8. 1000 × (tan 5.00000001° − tan 5°) = 1000 × 1.75868846680…E-10 = 1.7586884…E-7 → 0.00000018.
1000 × tan 0.00000001° = 1.7453292…E-7 → 0.00000017. 8 × tan 0.00000001° = 1.3962634…E-9 → 0.00000000.
Eşit açılar (`5` ile `5.0`, `-0` ile `0`) ve tepe `-5`, dip `35` → INVALID_INPUT.

## decimals-range
decimals 0: 21.1324… → 21; 20 × 0.78769620173563378468 = 15.7539240… → 16; 8 × tan 0.00000001° = 1.39…E-9 → 0;
2.5 × tan 45° → 3 (kesin değer tam yarı, H50 biraz üstünde); 4.5 × tan 45° → 5 (aynı). Nokta yazılmaz.
decimals 8: 50 − 50√3/3 = 21.132486540518711774… → 21.13248654; 10 × 1 = 10 → 10.00000000.
decimals 9, −1 ve `"2"` → INVALID_INPUT.

## distance-positive
decimals 8. 0.00000001 × (1 + 1) = 0.00000002 → 0.00000002; 0.00000001 × 2 tan 80° = 1.1342563…E-7 → 0.00000011.
D `0`, `-0`, `-20` ve `20.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). decimals 2: 10^31 × tan 80° =
56712818196177095309944184398639.644216… → 56712818196177095309944184398639.64 (32 tam basamak);
N × tan 45° = N (+ ≈1E-17) → N.00. decimals 8: N.99999999 × tan 45° → N.99999999.
2×10^31 × tan 80° ≈ 1.134×10^32 (33 basamak) → INVALID_INPUT. N.99999999 × tan 45°, decimals 0 → yuvarlamayla
10^32 → INVALID_INPUT.

## no-rows
columns [agac, D, tepe, dip], rows [] → columns [agac, D, tepe, dip, height_m], rows []. Satırsızken decimals 9,
tabloda olmayan `base_angle_column` ve tabloda var olan `height_m` → INVALID_INPUT.

## half-up-tie
decimals 2. 0.125 × tan 45° = 0.125 → 0.13; 0.0625 × (tan 45° + tan 45°) = 0.125 → 0.13; 1.125 × 1 = 1.125 → 1.13.
H50 yarının 1E-49 mertebesinde üstündedir (tan 45° = 1.0…01), bu yüzden H50'ye `half_up` da
`half_even` de 0.13 ve 1.13 verir; vektör, kesin değere `half_even` (0.12, 1.12) ya da kesme uygulayan yolu yakalar.
Sözleşme yolunda H50'nin tam yarı olduğu bir girdi elle bulunamadı; H50'ye uygulanan kuralın kendisi bu yüzden sınanamadı.

## zero-angle
decimals 4. 10 × (0 + √3/3) = 5.77350269… → 5.7735; 10 × (√3/3 − 0) → 5.7735; 10 × (1 − 0) → 10.0000.

## negative-zero
Aynı vektörde `-0` tepe ve `-0` dip açısı 0 gibi: 10 × √3/3 → 5.7735. Hücreler `-0` olarak kalır.

## rounds-to-zero
Sıfıra yuvarlanan pozitif boylar: decimals 8'de 1.39…E-9 → 0.00000000, decimals 0'da → 0.

## equal-decimal-forms
decimals 2. `020.0`/`035.00`/`-05`, `20`/`35`/`-5.0`, `0020`/`35`/`-5` → 20 × 0.78769620… = 15.7539… → 15.75.

## exact-name-match
Sütunlar `d`, `D`, ` `, `Tepe`, `Height_m`; distance `D`, top ` `, base `Tepe`. decimals 2.
10 × (1 − 0) = 10 → 10.00; 15 × (√3 − 0.17632698070846497347) = 23.33585740… → 23.34. `d` (`x`, ``) ve `Height_m`
(`?`, ``) denetlenmez; `Height_m` varken `height_m` eklenir. distance_column `d` seçilirse `x` → INVALID_INPUT.

## duplicate-rows
decimals 2. A1 (20, 35, −5) iki kez → 15.75, 15.75; A3 (10, 45, 0) → 10.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C4 = ["agac", "D", "tepe", "dip"]
C5 = C4 + ["height_m"]
N = "9" * 32
E31 = "1" + "0" * 31


def G(satirlar, ondalik, sutunlar=C4, d="D", t="tepe", b="dip"):
    return {"table": T(sutunlar, satirlar), "distance_column": d, "top_angle_column": t, "base_angle_column": b,
            "decimals": ondalik}


def S(satirlar, sonuclar, sutunlar=C4):
    return {"table": T(sutunlar + ["height_m"], [s + [r] for s, r in zip(satirlar, sonuclar)])}


def R(*hucreler):
    return [[f"T{i + 1}", *h] for i, h in enumerate(hucreler)]


TIP1 = [["A1", "25", "30", "-15", ""], ["A2", "18.4", "22.5", "-45", "kuru"], ["A3", "30", "35", "-5", "x"]]
CN = C4 + ["not"]
TIP2 = R(["40", "60", "15"], ["12", "75", "30"], ["20", "60", "10"])
TIP3 = R(["15", "-15", "-60"], ["12.5", "-10", "-40"], ["50", "-22.5", "-67.5"])
ACI = R(["1", "80", "-80"], ["3", "80", "0"], ["2", "0", "-80"])
SIRA = R(["1000", "5.00000001", "5"], ["1000", "0.00000001", "0"], ["8", "0.00000001", "0"])
OND0 = R(["25", "30", "-15"], ["20", "35", "-5"], ["8", "0.00000001", "0"], ["2.5", "45", "0"], ["4.5", "45", "0"])
OND8 = R(["25", "30", "-15"], ["10", "45", "0"])
MES = R(["0.00000001", "45", "-45"], ["0.00000001", "80", "-80"])
TAM2 = R([E31, "80", "0"], [N, "45", "0"])
YARI = R(["0.125", "45", "0"], ["0.0625", "45", "-45"], ["1.125", "45", "0"])
SIFIR = R(["10", "0", "-30"], ["10", "-0", "-30"], ["10", "30", "0"], ["10", "30", "-0"], ["10", "45", "0"])
ESIT = R(["020.0", "035.00", "-05"], ["20", "35", "-5.0"], ["0020", "35", "-5"])
CAD = ["d", "D", " ", "Tepe", "Height_m"]
AD_SAT = [["x", "10", "45", "0", "?"], ["", "15", "60", "10", ""]]
YIN = [["A1", "20", "35", "-5"], ["A1", "20", "35", "-5"], ["A3", "10", "45", "0"]]


def BOZ(hucre_d="20", hucre_t="35", hucre_b="-5", ondalik=2):
    return G([["A1", "10", "30", "-15"], ["A2", hucre_d, hucre_t, hucre_b]], ondalik)


VEKTORLER = [
    {"id": "base-below-eye", "case": "typical", "covers": ["base-below-eye"], "oracle": "base-below-eye",
     "input": G(TIP1, 2, CN), "expected": S(TIP1, ["21.13", "26.02", "23.63"], CN)},
    {"id": "base-above-eye", "case": "typical", "covers": ["base-above-eye"], "oracle": "base-above-eye",
     "input": G(TIP2, 1), "expected": S(TIP2, ["58.6", "37.9", "31.1"])},
    {"id": "top-below-eye", "case": "typical", "covers": ["top-below-eye"], "oracle": "top-below-eye",
     "input": G(TIP3, 3), "expected": S(TIP3, ["21.962", "8.285", "100.000"])},
    # sınırlar
    {"id": "angle-limits", "case": "boundary", "covers": ["angle-range"], "oracle": "angle-range",
     "input": G(ACI, 3), "expected": S(ACI, ["11.343", "17.014", "11.343"])},
    {"id": "top-angle-over", "case": "invalid", "covers": ["angle-range"], "oracle": "sozlesme",
     "input": BOZ(hucre_t="80.00000001", hucre_b="0")},
    {"id": "base-angle-under", "case": "invalid", "covers": ["angle-range"], "oracle": "sozlesme",
     "input": BOZ(hucre_t="0", hucre_b="-80.00000001")},
    {"id": "angle-order-min-gap", "case": "boundary", "covers": ["angle-order", "rounds-to-zero"],
     "oracle": "angle-order", "input": G(SIRA, 8), "expected": S(SIRA, ["0.00000018", "0.00000017", "0.00000000"])},
    {"id": "angles-equal", "case": "invalid", "covers": ["angle-order", "equal-decimal-forms"], "oracle": "sozlesme",
     "input": BOZ(hucre_t="5", hucre_b="5.0")},
    {"id": "angles-equal-negative-zero", "case": "invalid", "covers": ["angle-order", "negative-zero"],
     "oracle": "sozlesme", "input": BOZ(hucre_t="-0", hucre_b="0")},
    {"id": "top-below-base", "case": "invalid", "covers": ["angle-order"], "oracle": "sozlesme",
     "input": BOZ(hucre_t="-5", hucre_b="35")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "rounds-to-zero"],
     "oracle": "decimals-range", "input": G(OND0, 0), "expected": S(OND0, ["21", "16", "0", "3", "5"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": G(OND8, 8), "expected": S(OND8, ["21.13248654", "10.00000000"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(OND8, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(OND8, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": G(OND8, "2")},
    {"id": "distance-min", "case": "boundary", "covers": ["distance-positive"], "oracle": "distance-positive",
     "input": G(MES, 8), "expected": S(MES, ["0.00000002", "0.00000011"])},
    {"id": "distance-zero", "case": "invalid", "covers": ["distance-positive"], "oracle": "sozlesme",
     "input": BOZ(hucre_d="0")},
    {"id": "distance-negative-zero", "case": "invalid", "covers": ["distance-positive"], "oracle": "sozlesme",
     "input": BOZ(hucre_d="-0")},
    {"id": "distance-negative", "case": "invalid", "covers": ["distance-positive"], "oracle": "sozlesme",
     "input": BOZ(hucre_d="-20")},
    {"id": "distance-nine-fraction-digits", "case": "invalid", "covers": ["distance-positive"], "oracle": "sozlesme",
     "input": BOZ(hucre_d="20.000000001")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(TAM2, 2), "expected": S(TAM2, ["56712818196177095309944184398639.64", N + ".00"])},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(R([N + ".99999999", "45", "0"]), 8),
     "expected": S(R([N + ".99999999", "45", "0"]), [N + ".99999999"])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(R(["2" + "0" * 31, "80", "0"]), 2)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G(R([N + ".99999999", "45", "0"]), 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G([], 2), "expected": {"table": T(C5, [])}},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G([], 9)},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], 2, b="alt")},
    {"id": "no-rows-height-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": G([], 2, C5)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(YARI, 2), "expected": S(YARI, ["0.13", "0.13", "1.13"])},
    {"id": "zero-and-negative-zero-angles", "case": "edge", "covers": ["negative-zero", "zero-angle"],
     "oracle": "zero-angle", "input": G(SIFIR, 4),
     "expected": S(SIFIR, ["5.7735", "5.7735", "5.7735", "5.7735", "10.0000"])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": G(ESIT, 2), "expected": S(ESIT, ["15.75", "15.75", "15.75"])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match"], "oracle": "exact-name-match",
     "input": G(AD_SAT, 2, CAD, "D", " ", "Tepe"), "expected": S(AD_SAT, ["10.00", "23.34"], CAD)},
    {"id": "exact-name-lowercase-distance", "case": "invalid", "covers": ["exact-name-match"], "oracle": "sozlesme",
     "input": G(AD_SAT, 2, CAD, "d", " ", "Tepe")},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": G(YIN, 2), "expected": S(YIN, ["15.75", "15.75", "10.00"])},
    # önkoşullar ve şema
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": BOZ(hucre_t=" 35")},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": BOZ(hucre_b="")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": G([], 2, t="tepe", b="tepe")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G(OND8, 2), "eye_height": "1.6"}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G(OND8, 2).items() if k != "decimals"}},
]
