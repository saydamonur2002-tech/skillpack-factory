from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "spray-tank-mix"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Plan sprayer tank loads per row from area, application rate and spray volume with a fixed tank volume, "
            "exactly, and append total water, tank count and product per full and last tank to the shared table.")
GOVDE = (
    "Her satırda alan (A), uygulama dozu (R, birim alan başına ürün) ve püskürtme hacminden (V, L/da), istekteki "
    "sabit tank hacmiyle (`tank_volume`, T, L) tank planını hesaplar ve tablonun sonuna sırasıyla `total_water`, "
    "`tank_count`, `product_per_full_tank`, `product_last_tank` sütunlarını ekler. Girdi sütunları, diğer "
    "sütunlar ve satır sırası değişmez; hücreler olduğu gibi kalır.\n\n"
    "Girdi: `table`, `area_column`, `rate_column`, `volume_column`, `tank_volume` (ondalık metin) ve `decimals` "
    "(0–8 JSON tam sayısı); altısı zorunlu, başka alan yok; üç sütun adı birbirinden farklı ve tabloda var. "
    "Birim dönüşümü yoktur; alan, doz ve hacim aynı alan birimiyle verilir (dekar ya da hektar, sonuç aynı).\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; baştaki sıfır "
    "geçerli). A ≥ 0 ve R ≥ 0 (sıfır geçerli); V > 0 ve T > 0 (`0`, `-0`, negatif geçersiz). `tank_volume` ve "
    "`decimals` satır olmasa da doğrulanır.\n"
    "- Kesin hesap: W = A × V; n = ⌈W / T⌉ (kesin W ile; W = 0 ise 0; tam katta fazladan tank yok); "
    "Pd = R × T / V (her satırda yazılır); n ≥ 1 ise Ws = W − (n − 1) × T ve Ps = R × Ws / V, n = 0 ise Ps = 0.\n"
    "- W, Pd ve Ps ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o "
    "kadar basamakla yazılır (0 ise nokta yok); `tank_count` ondalıksız tam sayı metnidir. Yuvarlanmış değerler "
    "uzlaştırılmaz. `-0` yazılmaz.\n"
    "- Yazılan dört değerden birinin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32 dahil) girdi geçersizdir.\n\n"
    "Önkoşullar: dört çıkış adından biri tabloda birebir (harf duyarlı) varsa girdi geçersizdir; adlar kırpılmaz "
    "ve normalleştirilmez. Adı geçmeyen sütunlar denetlenmez; yinelenen satırlar ayrı hesaplanır. Satırsız tablo: "
    "yalnız dört sütun adı eklenir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "area_column", "rate_column", "volume_column", "tank_volume", "decimals"],
    "description": "Tablo, alan, doz ve püskürtme hacmi sütunlarının adları, ondalık metin tank hacmi (L) ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "area_column": SUTUN_ADI, "rate_column": SUTUN_ADI, "volume_column": SUTUN_ADI,
        "tank_volume": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["dekar-units", "hectare-units"]
SINIRLAR = ["decimals-range", "exact-multiple", "fraction-digits-max", "integer-digits-max", "no-rows",
            "tank-volume-positive", "volume-positive", "zero-area", "zero-rate"]
UCLAR = ["equal-decimal-forms", "exact-water-count", "half-up-tie", "name-matching", "no-reconciliation",
         "passthrough-columns"]
KAPSAM = {
    "dekar-units": "Sözleşmenin 1. örneği: tank 600 L, alan da, doz ürün/da, hacim L/da; iki tank, tam kat, tek "
                   "tank ve sıfır alan.",
    "hectare-units": "Aynı plan hektar birimleriyle (alan ha, doz ürün/ha, hacim L/ha): sonuçlar dekar ile aynı.",
    "decimals-range": "`decimals` 0 (nokta yok, `2.5` → `3`) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "zero-area": "Alan `0`, `-0`, `0.00000000`, `-0.0`: su 0, tank 0, son tank 0, dolu tank ürünü yine "
                 "hesaplanır; `0.00000001` bir tank; `-0.00000001` INVALID_INPUT.",
    "zero-rate": "Doz `0` ve `-0`: iki ürün sütunu sıfır; `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "volume-positive": "Püskürtme hacmi `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "tank-volume-positive": "Tank hacmi `0.00000001` geçerli; `0`, `-0` ve JSON sayısı `600` INVALID_INPUT.",
    "exact-multiple": "Su tank hacminin tam katıysa fazladan tank yok ve son tank dolu (Ps = Pd); 0.0000003 L "
                      "fazlası bir tank daha.",
    "integer-digits-max": "32 tam basamaklı su ve dolu tank ürünü geçerli; yuvarlamayla 10^32 olan su, 33 basamaklı "
                          "tank sayısı ve sıfır alanda bile 10^32 olan dolu tank ürünü INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı alan, doz, hacim ve tank hacmi kesin hesaplanır; 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız dört sütun adı eklenir; `tank_volume` `\"600 L\"` yine INVALID_INPUT.",
    "half-up-tie": "Su, dolu tank ve son tank ürünü tam yarıda sıfırdan uzağa (`12.345` → `12.35`, `0.125` → "
                   "`0.13`, `0.025` → `0.03`); yarıya çok yakın değerler en yakına.",
    "exact-water-count": "Tank sayısı kesin sudan: yuvarlanmış su `0.00` ya da `1200.00` olsa da kesin su sayılır.",
    "no-reconciliation": "Yuvarlanmış dolu ve son tank ürünleri toplamı yuvarlanmış A × R'ye eşitlenmez.",
    "equal-decimal-forms": "`025`, `25.0`, `0.150`, `030.00000000` ve tank `0600` sayısal değeriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "passthrough-columns": "Adı geçmeyen sütunlar (boş, sayı olmayan) aynen taşınır; yinelenen satırlar ayrı "
                           "hesaplanır.",
    "name-matching": "Adlar birebir: `Tank_Count`, `TOTAL_WATER` taşınır; `\" \"` adlı sütun alan sütunu olabilir; "
                     "`\"alan \"` ile `alan` eşleşmez; çıkış adı tabloda varsa INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "volume-zero"
OGRETI = ("Bir dolu tank T / V birim alan kaplar; dolu tank başına ürün R × T / V'dir. Tank sayısı kesin su "
          "miktarının tank hacmine bölümünün tavanıdır; son tank kalan su kadar alanı kaplar. Bütün değerler kesin "
          "hesaplanır ve yalnız sonda, birbirinden bağımsız olarak `half_up` ile yuvarlanır.")
KAYNAK = ("Pülverizatör kalibrasyonunun genel tanımı (püskürtme hacmi birim alana atılan karışım miktarıdır; dolu "
          "tankın kapladığı alan = tank hacmi / püskürtme hacmi) ve US EPA Label Review Manual'daki uygulama dozunun "
          "birim alan başına ürün miktarı olarak ifadesi (kamu malı; yalnız tanım). Hiçbir etiket değeri "
          "gömülmez. Beklenen sonuçlar beceri koşusundan önce sözleşmeden elle hesaplandı; yalnız aritmetik "
          "denetimi için `fractions.Fraction` ile ayrı kesin çarpım, bölüm ve tavan karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda W = A × V, n = ⌈W / T⌉ (kesin W ile), Pd = R × T / V, Ws = W − (n − 1) × T,
Ps = R × Ws / V (n = 0 ise 0). W, Pd, Ps ayrı ayrı `decimals` basamağına `half_up` ile yuvarlanır. Çıkış sırası
total_water, tank_count, product_per_full_tank, product_last_tank. N = 32 tane 9 (10^32 − 1).

Notlar:
- `decimals` için JSON `2.0` geçersizdir ama vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` sayısı
  `2` olur ve girdi geçerli hâle gelir. Yalnız metin `"2"` sınanır.
- Doz `-0`, alan `-0.0` ve `0.00000000` sözleşmenin "`-0` sıfırdır" genel kuralından ve A ≥ 0, R ≥ 0 koşulundan
  geçerli sayıldı.

## contract-example-1
Sözleşme Örnek 1 (tank 600, d 2). F1: 750, ⌈1.25⌉ = 2, Pd 0.15 × 20 = 3, Ws 150, Ps 0.15 × 5 = 0.75.
F2: 600 tam kat, n 1, Pd 0.2 × 40 = 8, Ps 8. F3: 250, n 1, Pd 0.075 × 30 = 2.25, Ps 0.075 × 12.5 = 0.9375 → 0.94.
F4: alan 0 → 0.00, 0, 3.00, 0.00.

## hectare-units
Tank 600, d 2, hektar: P1 2.5 ha × 300 L/ha = 750, n 2, Pd 1.5 × 600 / 300 = 3, Ps 1.5 × 150 / 300 = 0.75.
P2 4 × 150 = 600, n 1, Pd 2 × 4 = 8, Ps 8. P3 1.25 × 200 = 250, n 1, Pd 0.75 × 3 = 2.25,
Ps 0.75 × 250 / 200 = 0.9375 → 0.94. Dekar örneğinin F1–F3 sonuçlarıyla aynı.

## decimals-range
d 0, tank 600: (25, 0.15, 30) → 750, 2, 3, 0.75 → `1`. (12.5, 0.075, 20) → 250, 1, 2.25 → `2`, 0.9375 → `1`.
(0.5, 1, 5) → W 2.5 → tam yarı → `3`; n 1; Pd 600 / 5 = 120; Ps 2.5 / 5 = 0.5 → `1`. Nokta yazılmaz.
d 8, tank 400: (20, 1, 30) → W 600.00000000, n ⌈1.5⌉ = 2, Pd 400 / 30 = 13.33333333|33 → 13.33333333,
Ws 200, Ps 200 / 30 = 6.66666666|67 → 6.66666667. (12.5, 0.075, 20) → 250.00000000, 1, Pd 0.075 × 20 = 1.5 →
1.50000000, Ps 0.075 × 12.5 = 0.9375 → 0.93750000. (7, 1, 3) → W 21, n 1, Pd 400 / 3 = 133.33333333|3 →
133.33333333, Ps 21 / 3 = 7 → 7.00000000.
d 9, -1 ve "2" → INVALID_INPUT.

## zero-area
Tank 600, d 2. Alan 0, -0 (doz 0.15, hacim 30) → 0.00, 0, 3.00, 0.00. 0.00000000 (0.2, 15) → 0.00, 0, 8.00, 0.00.
-0.0 (0.075, 20) → 0.00, 0, 2.25, 0.00. 0.00000001 (0.15, 30) → W 0.0000003 → 0.00 ama kesin W > 0 → n 1;
Pd 3.00; Ps 0.15 × 0.0000003 / 30 = 0.0000000015 → 0.00. Alan -0.00000001 (2. satırda) → INVALID_INPUT.

## zero-rate
Tank 600, d 8, alan 25, hacim 30: W 750.00000000, n 2. Doz 0 ve -0 → Pd 0.00000000, Ps 0.00000000.
Doz 0.00000001 → Pd 0.00000001 × 20 = 0.00000020; Ps 0.00000001 × 150 / 30 = 0.00000005.
Doz -0.00000001 → INVALID_INPUT.

## volume-positive
Tank 1, d 2. (1, 1, 0.00000001): W 0.00000001 → 0.00, n 1, Pd 1 / 0.00000001 = 100000000 → 100000000.00,
Ps 1 × 0.00000001 / 0.00000001 = 1 → 1.00. (3, 0.5, 0.5): W 1.5, n 2, Pd 0.5 × 1 / 0.5 = 1, Ws 0.5,
Ps 0.5 × 0.5 / 0.5 = 0.5 → 1.50, 2, 1.00, 0.50. Hacim 0 ve -0 → INVALID_INPUT.

## tank-volume-positive
Tank 0.00000001, d 8. (1, 1, 1): W 1, n 1 / 0.00000001 = 100000000 (tam kat), Pd 0.00000001, Ps = Pd.
(0.00000003, 1, 0.5): W 0.000000015 → 8. basamaktan sonra tam yarı → 0.00000002; n ⌈1.5⌉ = 2;
Pd 0.00000001 / 0.5 = 0.00000002; Ws 0.000000005; Ps 0.000000005 / 0.5 = 0.00000001.
Tank 0, -0, JSON sayısı 600 → INVALID_INPUT.

## exact-multiple
Tank 600, d 2, doz 0.15, hacim 30 (Pd = 3.00 her satırda). Alan 20 → W 600 → n 1, Ps 3.00. 40 → 1200 → n 2,
Ps 3.00. 40.00000001 → W 1200.0000003 → yazılan 1200.00 ama n 3; Ws 0.0000003, Ps 0.0000000015 → 0.00.
39.99999999 → W 1199.9999997 → yazılan 1200.00, n 2; Ws 599.9999997, Ps 0.005 × 599.9999997 = 2.9999999985 →
3.00. 60 → 1800 → n 3, Ps 3.00.

## integer-digits-max
Tank N, d 1. (N.5, 0, 1): W N.5 → `N.5` (32 tam basamak); n ⌈(N + 0.5) / N⌉ = 2; Pd 0 → 0.0; Ps 0 → 0.0.
(N, 1, 1): W N → `N.0`; n 1 (tam kat); Pd 1 × N / 1 = N → `N.0`; Ps = Pd.
Dışı: aynı (N.5, 0, 1) satırı d 0 ile → W half_up → 10^32 (33 basamak) → INVALID_INPUT.
(N, 0, 1), tank 0.1 → W N geçerli ama n = 10N (33 basamak) → INVALID_INPUT.
(0, 10^31, 1), tank 10 → W 0, n 0 ama Pd = 10^32 → INVALID_INPUT (Pd sıfır alanda da yazılır).

## fraction-digits-max
Tank 0.00000001, d 8. (0.00000001, 0.00000001, 0.00000001): W 10^-16 → 0.00000000; kesin W > 0 → n ⌈10^-8⌉ = 1;
Pd 10^-8 × 10^-8 / 10^-8 = 0.00000001; Ps 10^-8 × 10^-16 / 10^-8 = 10^-16 → 0.00000000.
(0.5, 2, 0.00000002): W 0.00000001, n 1 (tam kat), Pd 2 × 10^-8 / (2 × 10^-8) = 1 → 1.00000000, Ps = Pd.
Alan 0.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [a, r, v], rows [], tank 400, d 2 → yedi sütun, rows []. Satırsız tabloda tank "600 L" → INVALID_INPUT.

## contract-example-2
Sözleşme Örnek 2 (tank 400, d 1). (7, 0.35, 35): W 245, n 1, Pd 0.35 × 400 / 35 = 4 → 4.0, Ps 0.35 × 7 = 2.45 →
tam yarı → 2.5. (20, 1, 30): W 600, n 2, Pd 13.333… → 13.3, Ws 200, Ps 6.666… → 6.7.

## half-up-tie
Tank 600, d 2. W: 12.345 × 1 = 12.345 → 12.35 (half_even 12.34 verirdi); Pd 0.0025 × 600 = 1.5 → 1.50;
Ps 0.0025 × 12.345 = 0.0308625 → 0.03. Pd: (0.5, 0.125, 600) → W 300, n 1, Pd 0.125 → 0.13, Ps 0.125 × 300 / 600
= 0.0625 → 0.06. Ps: (3, 0.025, 300) → W 900, n 2, Pd 0.025 × 2 = 0.05, Ws 300, Ps 0.025 → 0.03.
Yarıya yakın: 12.34499999 → 12.34; 12.34500001 → 12.35 (doz 0: Pd ve Ps 0.00; n 1).

## no-reconciliation
Tank 200, d 1, doz 1, hacim 30 → Pd 200 / 30 = 6.666… → 6.7. Alan 20: W 600 → n 3 tam kat → Ps 6.7; 2 × 6.7 + 6.7 =
20.1 ≠ A × R = 20.0. Alan 10: W 300, n 2, Ws 100, Ps 3.333… → 3.3. Alan 5: W 150, n 1, Ps 150 / 30 = 5 → 5.0.

## equal-decimal-forms
Tank `0600` = 600, d 2. (025, 0.150, 030) ve (25.0, 00.15, 30.00000000) → 750.00, 2, 3.00, 0.75.
(040, 0.20, 015.0) → 600.00, 1, 8.00, 8.00. Hücreler olduğu gibi kalır.

## passthrough-columns
Tank 600, d 2. Yinelenen iki F1 satırı ayrı ayrı 750.00, 2, 3.00, 0.75; boş parsel kimlikli (12.5, 0.075, 20)
satırı 250.00, 1, 2.25, 0.94; alan 0 satırı 0.00, 0, 3.00, 0.00. `urun` ve `not` sütunları (boş, `-`, `x y`)
denetlenmez.

## name-matching
Tank 600, d 2. Alan sütunu `" "`, doz `Doz`, hacim `hacim`; `Tank_Count` ve `TOTAL_WATER` taşınır.
(25, 0.15, 30) → 750.00, 2, 3.00, 0.75. `"alan "` sütunu olan tabloda `area_column` `alan` → INVALID_INPUT;
tabloda `product_last_tank` → INVALID_INPUT; aynı sütun adı iki girdi alanında → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
OUT = ["total_water", "tank_count", "product_per_full_tank", "product_last_tank"]
ARV = ["a", "r", "v"]


def P(tablo, tank, ondalik, alan="a", doz="r", hacim="v"):
    return {"table": tablo, "area_column": alan, "rate_column": doz, "volume_column": hacim,
            "tank_volume": tank, "decimals": ondalik}


def SONUC(sutunlar, satirlar, sonuclar):
    return {"table": T(sutunlar + OUT, [s + r for s, r in zip(satirlar, sonuclar)])}


N = "9" * 32
ORN1 = [["F1", "25", "0.15", "30"], ["F2", "40", "0.2", "15"], ["F3", "12.5", "0.075", "20"],
        ["F4", "0", "0.15", "30"]]
HA = [["P1", "2.5", "1.5", "300"], ["P2", "4", "2", "150"], ["P3", "1.25", "0.75", "200"]]
D0 = [["25", "0.15", "30"], ["12.5", "0.075", "20"], ["0.5", "1", "5"]]
D8 = [["20", "1", "30"], ["12.5", "0.075", "20"], ["7", "1", "3"]]
ZA = [["0", "0.15", "30"], ["-0", "0.15", "30"], ["0.00000000", "0.2", "15"], ["-0.0", "0.075", "20"],
      ["0.00000001", "0.15", "30"]]
ZR = [["25", "0", "30"], ["25", "-0", "30"], ["25", "0.00000001", "30"]]
VP = [["1", "1", "0.00000001"], ["3", "0.5", "0.5"]]
TP = [["1", "1", "1"], ["0.00000003", "1", "0.5"]]
EM = [["20", "0.15", "30"], ["40", "0.15", "30"], ["40.00000001", "0.15", "30"], ["39.99999999", "0.15", "30"],
      ["60", "0.15", "30"]]
IM = [[N + ".5", "0", "1"], [N, "1", "1"]]
FM = [["0.00000001", "0.00000001", "0.00000001"], ["0.5", "2", "0.00000002"]]
ORN2 = [["7", "0.35", "35"], ["20", "1", "30"]]
HT = [["W", "12.345", "0.0025", "1"], ["Pd", "0.5", "0.125", "600"], ["Ps", "3", "0.025", "300"],
      ["alt", "12.34499999", "0", "1"], ["ust", "12.34500001", "0", "1"]]
NR = [["20", "1", "30"], ["10", "1", "30"], ["5", "1", "30"]]
EF = [["025", "0.150", "030"], ["25.0", "00.15", "30.00000000"], ["040", "0.20", "015.0"]]
PS_SUT = ["parsel", "urun", "alan", "doz", "hacim", "not"]
PS = [["F1", "A", "25", "0.15", "30", ""], ["F1", "A", "25", "0.15", "30", "tekrar"],
      ["", "-", "12.5", "0.075", "20", "x y"], ["F9", "B", "0", "0.15", "30", "abc"]]
NM_SUT = [" ", "Tank_Count", "Doz", "hacim", "TOTAL_WATER"]
NM = [["25", "x", "0.15", "30", "y"]]
TEK = [["25", "0.15", "30"]]
ORN1_SUT = ["parsel", "alan", "doz", "hacim"]
F1_SON = ["750.00", "2", "3.00", "0.75"]

VEKTORLER = [
    # girdi sınıfları
    {"id": "contract-example-1", "case": "typical", "covers": ["dekar-units", "exact-multiple", "zero-area"],
     "oracle": "contract-example-1",
     "input": P(T(ORN1_SUT, ORN1), "600", 2, "alan", "doz", "hacim"),
     "expected": SONUC(ORN1_SUT, ORN1, [F1_SON, ["600.00", "1", "8.00", "8.00"], ["250.00", "1", "2.25", "0.94"],
                                         ["0.00", "0", "3.00", "0.00"]])},
    {"id": "hectare-units", "case": "typical", "covers": ["hectare-units"], "oracle": "hectare-units",
     "input": P(T(["field", "area_ha", "rate_ha", "volume_ha"], HA), "600", 2, "area_ha", "rate_ha", "volume_ha"),
     "expected": SONUC(["field", "area_ha", "rate_ha", "volume_ha"], HA,
                       [F1_SON, ["600.00", "1", "8.00", "8.00"], ["250.00", "1", "2.25", "0.94"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": P(T(ARV, D0), "600", 0),
     "expected": SONUC(ARV, D0, [["750", "2", "3", "1"], ["250", "1", "2", "1"], ["3", "1", "120", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": P(T(ARV, D8), "400", 8),
     "expected": SONUC(ARV, D8, [["600.00000000", "2", "13.33333333", "6.66666667"],
                                 ["250.00000000", "1", "1.50000000", "0.93750000"],
                                 ["21.00000000", "1", "133.33333333", "7.00000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), "600", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), "600", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), "600", "2")},
    {"id": "zero-area", "case": "boundary", "covers": ["exact-water-count", "zero-area"], "oracle": "zero-area",
     "input": P(T(ARV, ZA), "600", 2),
     "expected": SONUC(ARV, ZA, [["0.00", "0", "3.00", "0.00"], ["0.00", "0", "3.00", "0.00"],
                                 ["0.00", "0", "8.00", "0.00"], ["0.00", "0", "2.25", "0.00"],
                                 ["0.00", "1", "3.00", "0.00"]])},
    {"id": "negative-area", "case": "invalid", "covers": ["zero-area"], "oracle": "sozlesme",
     "input": P(T(ARV, [["25", "0.15", "30"], ["-0.00000001", "0.15", "30"]]), "600", 2)},
    {"id": "zero-rate", "case": "boundary", "covers": ["zero-rate"], "oracle": "zero-rate",
     "input": P(T(ARV, ZR), "600", 8),
     "expected": SONUC(ARV, ZR, [["750.00000000", "2", "0.00000000", "0.00000000"],
                                 ["750.00000000", "2", "0.00000000", "0.00000000"],
                                 ["750.00000000", "2", "0.00000020", "0.00000005"]])},
    {"id": "negative-rate", "case": "invalid", "covers": ["zero-rate"], "oracle": "sozlesme",
     "input": P(T(ARV, [["25", "-0.00000001", "30"]]), "600", 8)},
    {"id": "volume-min", "case": "boundary", "covers": ["volume-positive"], "oracle": "volume-positive",
     "input": P(T(ARV, VP), "1", 2),
     "expected": SONUC(ARV, VP, [["0.00", "1", "100000000.00", "1.00"], ["1.50", "2", "1.00", "0.50"]])},
    {"id": "volume-zero", "case": "invalid", "covers": ["volume-positive"], "oracle": "sozlesme",
     "input": P(T(ARV, [["25", "0.15", "30"], ["25", "0.15", "0"]]), "600", 2)},
    {"id": "volume-negative-zero", "case": "invalid", "covers": ["volume-positive"], "oracle": "sozlesme",
     "input": P(T(ARV, [["25", "0.15", "-0"]]), "600", 2)},
    {"id": "tank-min", "case": "boundary", "covers": ["half-up-tie", "tank-volume-positive"],
     "oracle": "tank-volume-positive", "input": P(T(ARV, TP), "0.00000001", 8),
     "expected": SONUC(ARV, TP, [["1.00000000", "100000000", "0.00000001", "0.00000001"],
                                 ["0.00000002", "2", "0.00000002", "0.00000001"]])},
    {"id": "tank-zero", "case": "invalid", "covers": ["tank-volume-positive"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), "0", 2)},
    {"id": "tank-negative-zero", "case": "invalid", "covers": ["tank-volume-positive"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), "-0", 2)},
    {"id": "tank-json-number", "case": "invalid", "covers": ["tank-volume-positive"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), 600, 2)},
    {"id": "exact-multiple", "case": "boundary", "covers": ["exact-multiple", "exact-water-count"],
     "oracle": "exact-multiple", "input": P(T(ARV, EM), "600", 2),
     "expected": SONUC(ARV, EM, [["600.00", "1", "3.00", "3.00"], ["1200.00", "2", "3.00", "3.00"],
                                 ["1200.00", "3", "3.00", "0.00"], ["1200.00", "2", "3.00", "3.00"],
                                 ["1800.00", "3", "3.00", "3.00"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": P(T(ARV, IM), N, 1),
     "expected": SONUC(ARV, IM, [[N + ".5", "2", "0.0", "0.0"], [N + ".0", "1", N + ".0", N + ".0"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": P(T(ARV, [[N + ".5", "0", "1"]]), N, 0)},
    {"id": "integer-digits-over-tank-count", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": P(T(ARV, [[N, "0", "1"]]), "0.1", 2)},
    {"id": "integer-digits-over-full-tank", "case": "invalid", "covers": ["integer-digits-max", "zero-area"],
     "oracle": "sozlesme", "input": P(T(ARV, [["0", "1" + "0" * 31, "1"]]), "10", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["exact-water-count", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": P(T(ARV, FM), "0.00000001", 8),
     "expected": SONUC(ARV, FM, [["0.00000000", "1", "0.00000001", "0.00000000"],
                                 ["0.00000001", "1", "1.00000000", "1.00000000"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": P(T(ARV, [["0.000000001", "0.15", "30"]]), "600", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": P(T(ARV, []), "400", 2), "expected": SONUC(ARV, [], [])},
    {"id": "no-rows-bad-tank", "case": "invalid", "covers": ["no-rows", "tank-volume-positive"],
     "oracle": "sozlesme", "input": P(T(ARV, []), "600 L", 2)},
    # uçlar
    {"id": "contract-example-2", "case": "edge", "covers": ["half-up-tie"], "oracle": "contract-example-2",
     "input": P(T(ARV, ORN2), "400", 1),
     "expected": SONUC(ARV, ORN2, [["245.0", "1", "4.0", "2.5"], ["600.0", "2", "13.3", "6.7"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": P(T(["id", "a", "r", "v"], HT), "600", 2),
     "expected": SONUC(["id", "a", "r", "v"], HT, [["12.35", "1", "1.50", "0.03"], ["300.00", "1", "0.13", "0.06"],
                                                   ["900.00", "2", "0.05", "0.03"], ["12.34", "1", "0.00", "0.00"],
                                                   ["12.35", "1", "0.00", "0.00"]])},
    {"id": "no-reconciliation", "case": "edge", "covers": ["no-reconciliation"], "oracle": "no-reconciliation",
     "input": P(T(ARV, NR), "200", 1),
     "expected": SONUC(ARV, NR, [["600.0", "3", "6.7", "6.7"], ["300.0", "2", "6.7", "3.3"],
                                 ["150.0", "1", "6.7", "5.0"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": P(T(ARV, EF), "0600", 2),
     "expected": SONUC(ARV, EF, [F1_SON, F1_SON, ["600.00", "1", "8.00", "8.00"]])},
    {"id": "passthrough-columns", "case": "edge", "covers": ["passthrough-columns"],
     "oracle": "passthrough-columns", "input": P(T(PS_SUT, PS), "600", 2, "alan", "doz", "hacim"),
     "expected": SONUC(PS_SUT, PS, [F1_SON, F1_SON, ["250.00", "1", "2.25", "0.94"],
                                    ["0.00", "0", "3.00", "0.00"]])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": P(T(NM_SUT, NM), "600", 2, " ", "Doz", "hacim"), "expected": SONUC(NM_SUT, NM, [F1_SON])},
    # önkoşullar ve şema
    {"id": "output-name-exists", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": P(T(ARV + ["product_last_tank"], [["25", "0.15", "30", "1"]]), "600", 2)},
    {"id": "same-input-columns", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": P(T(ARV, TEK), "600", 2, "a", "v", "v")},
    {"id": "unknown-column-trailing-space", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": P(T(["alan ", "doz", "hacim"], TEK), "600", 2, "alan", "doz", "hacim")},
    {"id": "rate-decimal-comma", "case": "invalid", "oracle": "sozlesme",
     "input": P(T(ARV, [["25", "0,15", "30"]]), "600", 2)},
    {"id": "area-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": P(T(ARV, [["25", "0.15", "30"], ["", "0.15", "30"]]), "600", 2)},
    {"id": "missing-tank-volume", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in P(T(ARV, TEK), "600", 2).items() if k != "tank_volume"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**P(T(ARV, TEK), "600", 2), "products": ["r"]}},
]
