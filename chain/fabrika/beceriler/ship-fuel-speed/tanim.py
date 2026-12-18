from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "ship-fuel-speed"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Scale a reference daily fuel consumption by the speed ratio raised to an integer exponent (cube law), "
            "exactly, and append daily consumption and, with a distance, sea days and voyage fuel as new columns.")
GOVDE = (
    "Her satırda (bir gemi ya da bacak) referans günlük tüketimi seyir hızının referans hıza oranının `exponent` "
    "üssüyle ölçekleyerek günlük yakıt tüketimini ve, mesafe verilirse, seyir gününü ve sefer tüketimini hesaplar; "
    "yeni sütunları tablonun sonuna ekler. Kaynak: gemi direnci ve pervane yasasından gelen genel yaklaşım (sevk "
    "gücü, dolayısıyla günlük tüketim, hızın yaklaşık kübüyle değişir: kübik kural).\n\n"
    "Girdi: `table`, `ref_consumption_column`, `ref_speed_column`, `speed_column`, `exponent` (2–4 JSON tam sayısı), "
    "`daily_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; `distance_column`, `days_column`, `voyage_column` "
    "birlikte ya hepsi bulunur ya hiçbiri (`null` verilmez); başka alan yoktur.\n\n"
    "Birimler: referans tüketim ton/gün, hızlar knot, mesafe deniz mili; günlük tüketim ton/gün, seyir günü gün, "
    "sefer tüketimi ton. Yaklaşık kuraldır: hava, akıntı, draft, kirlilik, makine verimi ve yardımcı makine "
    "tüketimi modellenmez; sonucun gerçek tüketime uygunluğu hakkında görüş verilmez.\n\n"
    "Hesap kesindir (kesir), ara yuvarlama yoktur: D = ref_tüketim × (hız / ref_hız)^üs; T = mesafe / (hız × 24); "
    "V = D × T (kesin D ve kesin T ile). D, T ve V `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok).\n\n"
    "Önkoşullar: hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır); "
    "referans tüketim, referans hız ve hız > 0; mesafe ≥ 0 (0 mesafe → 0 gün, 0 sefer tüketimi). Girdi "
    "sütunları tabloda vardır ve birbirinden farklıdır; yeni sütunlar tabloda yoktur ve birbirinden farklıdır. "
    "Yazılacak bir değer 32 tam basamağı aşarsa girdi geçersizdir. Sütun adları birebir dizgi eşitliğiyle "
    "eşleşir. Adı geçmeyen sütunlar denetlenmez ve aynen taşınır. Satırsız tablo: yalnız yeni sütun adları "
    "eklenir; istek alanları yine doğrulanır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "ref_consumption_column", "ref_speed_column", "speed_column", "exponent", "daily_column",
                 "decimals"],
    "description": ("Tablo, referans tüketim, referans hız ve seyir hızı sütunları, üs, günlük tüketim sütunu, "
                    "kesir basamağı; isteğe bağlı olarak birlikte mesafe, seyir günü ve sefer tüketimi sütunları."),
    "properties": {
        "table": TABLO, "ref_consumption_column": SUTUN_ADI, "ref_speed_column": SUTUN_ADI,
        "speed_column": SUTUN_ADI, "distance_column": SUTUN_ADI,
        "exponent": {"type": "integer", "minimum": 2, "maximum": 4},
        "daily_column": SUTUN_ADI, "days_column": SUTUN_ADI, "voyage_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
    "dependentRequired": {"distance_column": ["days_column", "voyage_column"],
                          "days_column": ["distance_column", "voyage_column"],
                          "voyage_column": ["distance_column", "days_column"]},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-distance", "without-distance"]
SINIRLAR = ["decimals-range", "exponent-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "positive-cells", "zero-distance"]
UCLAR = ["column-name-exact", "equal-decimal-forms", "exact-voyage-product", "half-up-tie", "not-a-tie",
         "same-speed", "unchecked-columns"]
KAPSAM = {
    "with-distance": "Mesafeli istek: günlük tüketim, seyir günü ve sefer tüketimi üç yeni sütun (sözleşme Örnek 1).",
    "without-distance": "Mesafesiz istek: yalnız günlük tüketim sütunu (sözleşme Örnek 2 ve iki satır daha).",
    "exponent-range": "Üs 2 ve 4 geçerli; 1, 5 ve metin `\"3\"` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "positive-cells": "Referans tüketim, referans hız ve hız için en küçük pozitif `0.00000001` geçerli; `0`, `-0` "
                      "ve `-0.00000001` INVALID_INPUT.",
    "zero-distance": "Mesafe `0` ve `-0` → 0 gün, 0 sefer; `0.00000001` geçerli; `-0.00000001` ve boş hücre "
                     "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yazım geçerli; üsle, yuvarlamayla ya da sefer çarpımıyla 32 basamağı "
                          "aşan yazılacak değer INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli; 9 kesir basamaklı hız hücresi INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç yeni sütun adı eklenir; geçersiz üs ya da tabloda olmayan sütun yine "
               "INVALID_INPUT.",
    "exact-voyage-product": "Sefer tüketimi kesin D × kesin T'dir; yazılmış D ve T'nin çarpımı değil (262.39 değil "
                            "262.48; 62.6 değil 62.4).",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 39.0625 → 39.063, 50.625 → 50.63, 0.025 → 0.03, 0.125 → 0.13.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (0.12499999, 0.12500001) ve devirli kesirler (1/9, "
                 "80/9) en yakına.",
    "same-speed": "Hız referans hıza eşitse (farklı yazımla da) günlük tüketim referans tüketime eşittir.",
    "equal-decimal-forms": "`040`, `014.0`, `12.00`, `03000`, `-0.0` gibi yazımlar sayısal değeriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "column-name-exact": "Sütun adları harf duyarlı ve kırpmasız: `Kn` ile `kn` ayrı sütun, `\" \"` geçerli ad, "
                         "`Gemi` yeni sütun adı `gemi` varken geçerli.",
    "unchecked-columns": "Adı geçmeyen sütunlarda `abc` ve boş hücre denetlenmez; yinelenen gemi adı serbest, "
                         "satırlar birleştirilmez.",
}
ORNEK_GECERLI = "with-distance"
ORNEK_GECERSIZ = "distance-only"
OGRETI = ("Günlük tüketim referans tüketimin (hız / referans hız)^üs katıdır; seyir günü mesafe / (hız × 24), sefer "
          "tüketimi günlük tüketim × seyir günüdür. Üç değer kesin kesir olarak hesaplanır ve yalnız yazarken bir "
          "kez `half_up` yuvarlanır; sefer tüketimi yuvarlanmış değerlerden çarpılmaz. Pozitif olmayan hız ya da "
          "referans değer, eksi mesafe ya da 32 basamağı aşan sonuç, tek satırda bile, bütün girdiyi geçersiz kılar.")
KAYNAK = ("Kübik kural: sevk gücünün ve günlük yakıt tüketiminin hızın yaklaşık kübüyle değiştiği genel denizcilik "
          "mühendisliği yaklaşımı (gemi direnci ve pervane yasası); ders kitaplarındaki kamu bilgisi, kendi "
          "sözlerimizle. Beklenen değerler beceri koşusundan önce elle (kesir ve uzun bölme) hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. D = ref × (v / v0)^üs, T = mesafe / (v × 24), V = D × T; üçü kesin kesirdir ve yalnız yazarken
`decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır. Mesafeli vektörlerde sütunlar
gemi, ref_tpd, ref_kn, kn, nm → gunluk_t, seyir_gun, sefer_t; mesafesizlerde bacak, r, v0, v → tpd.

Notlar:
- Sözleşme `exponent` için `3.0` ve `decimals` için `2.0` değerini geçersiz sayar. tests/vectors.json JCS ile
  yazıldığından `3.0` → `3`, `2.0` → `2` olur ve girdi geçerli hâle gelir; bu yüzden bu iki durum için vektör
  yazılmadı. `true` ve metin `"3"` sınanabilir; metin `"3"` sınandı.
- "Yazılacak bir değer 32 tam basamağı aşarsa" yuvarlanmış, yazılacak değere uygulanır (sözleşme "yazılacak"
  diyor): N.5 → 10^32 (33 basamak) geçersiz.
- Büyük sınır değerleri kart, telefon ya da IBAN desenine uymayan biçimde seçildi (N = 32 dokuz, 10^k).

## with-distance
Sözleşme Örnek 1, üs 3, decimals 2.
G1: D = 40 × (12/14)³ = 40 × 216/343 = 8640/343; 343 × 25 = 8575, kalan 65 → 25.1895… → 25.19.
T = 3000 / 288 = 125/12 = 10.41666… → 10.42. V = 8640/343 × 125/12 = 90000/343; 343 × 262 = 89866, kalan 134 →
262.3906… → 262.39 (yazılmış değerlerle 25.19 × 10.42 = 262.4798 → 262.48 olurdu).
G2: hız = referans hız → D = 30 → 30.00; mesafe 0 → T = 0.00, V = 0.00.

## without-distance
Üs 3, decimals 3. B1: 20 × (12.5/10)³ = 20 × 1.953125 = 39.0625 → tam yarı → 39.063.
B2: 36 × (10/12)³ = 36 × 125/216 = 4500/216 = 20.8333… → 20.833. B3: hız = referans → 25 → 25.000.

## exponent-range
Üs 2, decimals 2: 40 × (6/7)² = 40 × 36/49 = 1440/49 = 29.3877… → 29.39; 10 × 1.5² = 22.5 → 22.50.
Üs 4, decimals 2, mesafeli: 40 × (6/7)⁴ = 40 × 1296/2401 = 51840/2401; 2401 × 21 = 50421, kalan 1419 → 21.5910… →
21.59. T = 3000/288 = 10.41666… → 10.42. V = 51840/2401 × 125/12 = 540000/2401; 2401 × 224 = 537824, kalan 2176 →
224.906… → 224.91.
İkinci satır: 10 × 1.5⁴ = 10 × 5.0625 = 50.625 → tam yarı → 50.63; T = 720 / 360 = 2 → 2.00; V = 101.25 → 101.25.
Üs 1, 5 ve `"3"` → INVALID_INPUT.

## decimals-range
decimals 0, üs 3, mesafeli: G1 D = 25.1895… → 25, T = 10.4166… → 10, V = 262.39… → 262.
G2: 30 × (10/20)³ = 30/8 = 3.75 → 4; T = 240 / 240 = 1 → 1; V = 3.75 → 4. Nokta yazılmaz.
decimals 8, G1: 65/343 uzun bölme .18950437|3 → D = 25.18950437; T = 10.41666666|66… → 10.41666667;
134/343 uzun bölme .39067055|3 → V = 262.39067055.
decimals 9 ve -1 → INVALID_INPUT.

## positive-cells
decimals 8, üs 3, mesafesiz. (0.00000001, 0.00000001, 0.00000001) → D = 0.00000001 × 1 = 0.00000001.
(1, 1, 0.00000001) → 10^-24 → 0.00000000. (0.00000001, 1, 2) → 8 × 10^-8 → 0.00000008.
Hız `0` (2. satırda, 1. satır geçerli), referans hız `-0`, referans tüketim `-0.00000001` → INVALID_INPUT.

## zero-distance
Üs 3, decimals 2. A (30, 15, 15, `0`) → 30.00, 0.00, 0.00. B (30, 15, 15, `-0`) → 30.00, 0.00, 0.00.
C (30, 0.00000001, 0.00000001, 0.00000001): D = 30 → 30.00; T = 10^-8 / (24 × 10^-8) = 1/24 = 0.041666… → 0.04;
V = 30/24 = 1.25 → 1.25.
Mesafe `-0.00000001` (2. satırda) ve boş hücre `""` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Üs 3, decimals 0, mesafesiz, v0 = v = 7: ref N → D = N → N; ref N.4 → N.4 → N (0.4 < 0.5).
ref N.5 → N.5 → tam yarı → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.
ref 10^29, v0 = 1, v = 10, üs 3 → 10^29 × 1000 = 10^32 (33 basamak) → INVALID_INPUT.
Mesafeli, decimals 0: ref 10^20, v0 = v = 1 → D = 10^20 (21 basamak); mesafe 12 × 10^20 → T = 12 × 10^20 / 24 =
5 × 10^19 (20 basamak); V = 5 × 10^39 (40 basamak) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı hücreler positive-cells ve zero-distance vektörlerinde geçerli. Hız `12.000000001`
(9 kesir basamağı) → INVALID_INPUT.

## no-rows
Mesafeli istek, rows [] → columns gemi, ref_tpd, ref_kn, kn, nm, gunluk_t, seyir_gun, sefer_t; rows [].
Satırsızken üs 5 ve tabloda olmayan `speed_column` (`hiz`) → INVALID_INPUT.

## exact-voyage-product
Üs 3, decimals 1: (30, 15, 13, 1000). D = 30 × 2197/3375 = 4394/225 = 19.5288… → 19.5.
T = 1000/312 = 125/39 = 3.2051… → 3.2. V = 4394/225 × 125/39; 4394 = 2 × 13³, 39 = 3 × 13 → 338/3 × 5/9 = 1690/27 =
62.5925… → 62.6. Yazılmış değerlerle 19.5 × 3.2 = 62.40 → 62.4 olurdu.

## half-up-tie
Üs 3, decimals 2, mesafeli: (1, 10, 10, 6) → D = 1.00; T = 6/240 = 0.025 → tam yarı → 0.03; V = 0.025 → 0.03.
(0.125, 1, 1, 0) → D = 0.125 → 0.13; T = 0.00; V = 0.00. Ayrıca without-distance B1 (39.0625 → 39.063) ve
exponent-four ikinci satır (50.625 → 50.63).

## not-a-tie
Üs 2, decimals 2, mesafesiz: (0.12499999, 1, 1) → 0.12; (0.12500001, 1, 1) → 0.13; (1, 3, 1) → 1/9 = 0.111… → 0.11;
(20, 3, 2) → 20 × 4/9 = 80/9 = 8.888… → 8.89.

## same-speed
with-distance G2 (15 = 15), equal-decimal-forms ikinci satır (`15` ve `015`) ve integer-digits-max (7 = 7): D = ref.

## equal-decimal-forms
Üs 3, decimals 2: (`040`, `014.0`, `12.00`, `03000`) → G1 ile aynı: 25.19, 10.42, 262.39.
(`30.000`, `15`, `015`, `-0.0`) → D = 30 → 30.00; mesafe -0.0 = 0 → 0.00, 0.00. Hücreler olduğu gibi kalır.

## column-name-exact
Sütunlar gemi, " ", Kn, kn; ref_consumption " ", ref_speed Kn, speed kn, daily Gemi; üs 3, decimals 2.
G1 (40, 14, 12) → 25.19; G2 (30, 15, 15) → 30.00. Çıkış sütunları gemi, " ", Kn, kn, Gemi.

## unchecked-columns
Sütunlar gemi, not, ref, ref_hiz, hiz; üs 3, decimals 1, mesafesiz. G1 (`abc`, 40, 14, 12) → 25.1895… → 25.2;
G1 (boş not, 30, 15, 15) → 30.0. `not` sütunu denetlenmez; iki satır da G1, birleştirilmez.

## Geçersiz istekler (sözleşme)
Yalnız `distance_column`; `days_column` + `voyage_column` mesafesiz; `distance_column` null; `speed_column` =
`ref_speed_column`; `voyage_column` = `days_column`; `daily_column` tabloda var (`gemi`); kısa satır; fazla alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
MS = ["gemi", "ref_tpd", "ref_kn", "kn", "nm"]
MS_CIKIS = MS + ["gunluk_t", "seyir_gun", "sefer_t"]
YS = ["bacak", "r", "v0", "v"]
YS_CIKIS = YS + ["tpd"]


def M(satirlar, us, ondalik, **degis):
    istek = {"table": T(MS, satirlar), "ref_consumption_column": "ref_tpd", "ref_speed_column": "ref_kn",
             "speed_column": "kn", "distance_column": "nm", "exponent": us, "daily_column": "gunluk_t",
             "days_column": "seyir_gun", "voyage_column": "sefer_t", "decimals": ondalik}
    istek.update(degis)
    return istek


def Y(satirlar, us, ondalik, **degis):
    istek = {"table": T(YS, satirlar), "ref_consumption_column": "r", "ref_speed_column": "v0",
             "speed_column": "v", "exponent": us, "daily_column": "tpd", "decimals": ondalik}
    istek.update(degis)
    return istek


def CIKAR(istek, *anahtarlar):
    return {k: v for k, v in istek.items() if k not in anahtarlar}


N = "9" * 32
ORNEK1 = [["G1", "40", "14", "12", "3000"], ["G2", "30", "15", "15", "0"]]
ORNEK2 = [["B1", "20", "10", "12.5"]]
YOKSUZ = [["B1", "20", "10", "12.5"], ["B2", "36", "12", "10"], ["B3", "25", "14", "14"]]
US2 = [["B1", "40", "14", "12"], ["B2", "10", "10", "15"]]
US4 = [["G1", "40", "14", "12", "3000"], ["G2", "10", "10", "15", "720"]]
ONDALIK0 = [["G1", "40", "14", "12", "3000"], ["G2", "30", "20", "10", "240"]]
POZITIF = [["B1", "0.00000001", "0.00000001", "0.00000001"], ["B2", "1", "1", "0.00000001"],
           ["B3", "0.00000001", "1", "2"]]
SIFIR_MESAFE = [["A", "30", "15", "15", "0"], ["B", "30", "15", "15", "-0"],
                ["C", "30", "0.00000001", "0.00000001", "0.00000001"]]
TAM_SINIR = [["A", N, "7", "7"], ["B", N + ".4", "7", "7"]]
KESIN_SEFER = [["S1", "30", "15", "13", "1000"]]
YARI = [["Y1", "1", "10", "10", "6"], ["Y2", "0.125", "1", "1", "0"]]
YARI_DEGIL = [["B1", "0.12499999", "1", "1"], ["B2", "0.12500001", "1", "1"], ["B3", "1", "3", "1"],
              ["B4", "20", "3", "2"]]
YAZIM = [["G1", "040", "014.0", "12.00", "03000"], ["G2", "30.000", "15", "015", "-0.0"]]
AD_SUT = ["gemi", " ", "Kn", "kn"]
AD_SATIR = [["G1", "40", "14", "12"], ["G2", "30", "15", "15"]]
DENETSIZ_SUT = ["gemi", "not", "ref", "ref_hiz", "hiz"]
DENETSIZ = [["G1", "abc", "40", "14", "12"], ["G1", "", "30", "15", "15"]]

VEKTORLER = [
    # bölümler
    {"id": "with-distance", "case": "typical", "covers": ["same-speed", "with-distance"], "oracle": "with-distance",
     "input": M(ORNEK1, 3, 2),
     "expected": SONUC(MS_CIKIS, EK(ORNEK1, [("25.19", "10.42", "262.39"), ("30.00", "0.00", "0.00")]))},
    {"id": "without-distance", "case": "typical", "covers": ["half-up-tie", "without-distance"],
     "oracle": "without-distance", "input": Y(YOKSUZ, 3, 3),
     "expected": SONUC(YS_CIKIS, EK(YOKSUZ, [("39.063",), ("20.833",), ("25.000",)]))},
    # üs
    {"id": "exponent-two", "case": "boundary", "covers": ["exponent-range"], "oracle": "exponent-range",
     "input": Y(US2, 2, 2), "expected": SONUC(YS_CIKIS, EK(US2, [("29.39",), ("22.50",)]))},
    {"id": "exponent-four", "case": "boundary", "covers": ["exponent-range", "half-up-tie"],
     "oracle": "exponent-range", "input": M(US4, 4, 2),
     "expected": SONUC(MS_CIKIS, EK(US4, [("21.59", "10.42", "224.91"), ("50.63", "2.00", "101.25")]))},
    {"id": "exponent-one", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": Y(ORNEK2, 1, 3)},
    {"id": "exponent-five", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": Y(ORNEK2, 5, 3)},
    {"id": "exponent-string", "case": "invalid", "covers": ["exponent-range"], "oracle": "sozlesme",
     "input": Y(ORNEK2, "3", 3)},
    # decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": M(ONDALIK0, 3, 0),
     "expected": SONUC(MS_CIKIS, EK(ONDALIK0, [("25", "10", "262"), ("4", "1", "4")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": M(ORNEK1[:1], 3, 8),
     "expected": SONUC(MS_CIKIS, EK(ORNEK1[:1], [("25.18950437", "10.41666667", "262.39067055")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": Y(ORNEK2, 3, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": Y(ORNEK2, 3, -1)},
    # pozitif hücreler
    {"id": "positive-minimum", "case": "boundary", "covers": ["fraction-digits-max", "positive-cells"],
     "oracle": "positive-cells", "input": Y(POZITIF, 3, 8),
     "expected": SONUC(YS_CIKIS, EK(POZITIF, [("0.00000001",), ("0.00000000",), ("0.00000008",)]))},
    {"id": "speed-zero", "case": "invalid", "covers": ["positive-cells"], "oracle": "sozlesme",
     "input": Y([["B1", "20", "10", "12.5"], ["B2", "20", "10", "0"]], 3, 3)},
    {"id": "ref-speed-negative-zero", "case": "invalid", "covers": ["positive-cells"], "oracle": "sozlesme",
     "input": Y([["B1", "20", "-0", "12"]], 3, 3)},
    {"id": "ref-consumption-below-zero", "case": "invalid", "covers": ["positive-cells"], "oracle": "sozlesme",
     "input": Y([["B1", "-0.00000001", "10", "12"]], 3, 3)},
    # mesafe
    {"id": "zero-distance", "case": "boundary", "covers": ["zero-distance"], "oracle": "zero-distance",
     "input": M(SIFIR_MESAFE, 3, 2),
     "expected": SONUC(MS_CIKIS, EK(SIFIR_MESAFE, [("30.00", "0.00", "0.00"), ("30.00", "0.00", "0.00"),
                                                   ("30.00", "0.04", "1.25")]))},
    {"id": "distance-below-zero", "case": "invalid", "covers": ["zero-distance"], "oracle": "sozlesme",
     "input": M([["G1", "40", "14", "12", "3000"], ["G2", "30", "15", "15", "-0.00000001"]], 3, 2)},
    {"id": "distance-empty", "case": "invalid", "covers": ["zero-distance"], "oracle": "sozlesme",
     "input": M([["G1", "40", "14", "12", ""]], 3, 2)},
    # tam basamak
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "same-speed"],
     "oracle": "integer-digits-max", "input": Y(TAM_SINIR, 3, 0),
     "expected": SONUC(YS_CIKIS, EK(TAM_SINIR, [(N,), (N,)]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": Y([["A", N + ".5", "7", "7"]], 3, 0)},
    {"id": "daily-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": Y([["A", "1" + "0" * 29, "1", "10"]], 3, 0)},
    {"id": "voyage-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": M([["A", "1" + "0" * 20, "1", "1", "12" + "0" * 20]], 3, 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": Y([["B1", "20", "10", "12.000000001"]], 3, 3)},
    # satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": M([], 3, 2), "expected": SONUC(MS_CIKIS, [])},
    {"id": "no-rows-bad-exponent", "case": "invalid", "covers": ["exponent-range", "no-rows"], "oracle": "sozlesme",
     "input": Y([], 5, 2)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": M([], 3, 2, speed_column="hiz")},
    # uçlar
    {"id": "exact-voyage-product", "case": "edge", "covers": ["exact-voyage-product"],
     "oracle": "exact-voyage-product", "input": M(KESIN_SEFER, 3, 1),
     "expected": SONUC(MS_CIKIS, EK(KESIN_SEFER, [("19.5", "3.2", "62.6")]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": M(YARI, 3, 2),
     "expected": SONUC(MS_CIKIS, EK(YARI, [("1.00", "0.03", "0.03"), ("0.13", "0.00", "0.00")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": Y(YARI_DEGIL, 2, 2),
     "expected": SONUC(YS_CIKIS, EK(YARI_DEGIL, [("0.12",), ("0.13",), ("0.11",), ("8.89",)]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "same-speed"],
     "oracle": "equal-decimal-forms", "input": M(YAZIM, 3, 2),
     "expected": SONUC(MS_CIKIS, EK(YAZIM, [("25.19", "10.42", "262.39"), ("30.00", "0.00", "0.00")]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": {"table": T(AD_SUT, AD_SATIR), "ref_consumption_column": " ", "ref_speed_column": "Kn",
               "speed_column": "kn", "exponent": 3, "daily_column": "Gemi", "decimals": 2},
     "expected": SONUC(AD_SUT + ["Gemi"], EK(AD_SATIR, [("25.19",), ("30.00",)]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": {"table": T(DENETSIZ_SUT, DENETSIZ), "ref_consumption_column": "ref", "ref_speed_column": "ref_hiz",
               "speed_column": "hiz", "exponent": 3, "daily_column": "tpd", "decimals": 1},
     "expected": SONUC(DENETSIZ_SUT + ["tpd"], EK(DENETSIZ, [("25.2",), ("30.0",)]))},
    # önkoşullar ve şema
    {"id": "distance-only", "case": "invalid", "oracle": "sozlesme",
     "input": CIKAR(M(ORNEK1, 3, 2), "days_column", "voyage_column")},
    {"id": "days-without-distance", "case": "invalid", "oracle": "sozlesme",
     "input": Y(ORNEK2, 3, 3, days_column="gun", voyage_column="sefer")},
    {"id": "distance-null", "case": "invalid", "oracle": "sozlesme",
     "input": M(ORNEK1, 3, 2, distance_column=None)},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": Y(ORNEK2, 3, 3, speed_column="v0")},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme",
     "input": M(ORNEK1, 3, 2, voyage_column="seyir_gun")},
    {"id": "daily-exists", "case": "invalid", "oracle": "sozlesme",
     "input": M(ORNEK1, 3, 2, daily_column="gemi")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": M([["G1", "40", "14", "12", "3000"], ["G2", "30", "15", "15"]], 3, 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**Y(ORNEK2, 3, 3), "fuel_type": "HFO"}},
]
