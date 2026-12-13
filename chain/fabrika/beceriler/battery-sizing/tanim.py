from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "battery-sizing"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Size a battery bank per row exactly from daily energy, autonomy days, depth of discharge, voltage and "
            "optional efficiency, appending capacity in Ah, usable Wh and optional parallel battery count.")
GOVDE = (
    "Her satırda günlük enerji ihtiyacı E, otonomi gün sayısı, deşarj derinliği DoD, sistem gerilimi V ve isteğe "
    "bağlı verim η'dan gerekli akü bankası kapasitesini (Ah) ve kullanılabilir enerjiyi (Wh), tek akü kapasitesi "
    "verilmişse paralel akü sayısını hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: genel tanım, "
    "C = E · gün / (DoD · η · V). Sıcaklık, yaşlanma ve deşarj hızı düzeltmesi yoktur.\n\n"
    "Girdi: `table`, `energy_column`, `days_column`, `dod_column`, `voltage_column`, `decimals` (0–8 JSON tam "
    "sayısı) zorunlu; `efficiency_column` ve `unit_capacity_column` isteğe bağlı ve birbirinden bağımsızdır "
    "(verilirse JSON dizgisi; `null` geçersiz); başka alan yoktur; verilen bütün sütun adları birbirinden "
    "farklıdır.\n\n"
    "- Birimler: E Wh/gün; gün birimsiz (kesirli olabilir); DoD ve η birimsiz oran (yüzde değil); V volt; tek akü "
    "kapasitesi Ah (aynı V'de bir paralel kol). Birim dönüşümü yoktur.\n"
    "- Değer koşulları (her satırda, ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır): "
    "E > 0; gün > 0; 0 < DoD ≤ 1; V > 0; verilmişse 0 < η ≤ 1 ve tek akü kapasitesi > 0. `efficiency_column` "
    "verilmezse η = 1; verilmişse boş hücre geçersizdir.\n"
    "- Hesap (kesin; ara yuvarlama ve kayan nokta yok): `capacity_ah` = C = E · gün / (DoD · η · V); "
    "`usable_wh` = C · V · DoD (= E · gün / η); `battery_count` = ceil(C / tek akü kapasitesi), kesin C'den "
    "(yuvarlanmış hücreden değil); bölüm tam sayıysa o sayı.\n"
    "- Yazım: `capacity_ah` ve `usable_wh` `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `battery_count` "
    "ondalıksız tam sayı metnidir.\n"
    "- Çıkış sütunları bu sırayla en sona eklenir: `capacity_ah`, `usable_wh`, verilmişse `battery_count`. "
    "Satırsız tablo: yalnız yeni sütun adları eklenir.\n\n"
    "Önkoşullar: ortak tablo (`columns` boş olmayan benzersiz adlar, her satır başlık genişliğinde, bütün hücreler "
    "dizgi); adı geçen sütunlar birebir (harf duyarlı, kırpmasız) eşitlikle tabloda vardır; eklenecek yeni sütun "
    "adları tabloda yoktur. Yazılan bir hücre 32 tam basamağı aşarsa (yuvarlama eldesi dahil) girdi geçersizdir. "
    "Yalnız adı geçen sütunların hücreleri denetlenir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "energy_column", "days_column", "dod_column", "voltage_column", "decimals"],
    "description": ("Tablo; enerji (Wh/gün), otonomi gün, deşarj derinliği (oran), gerilim (V) sütunlarının adları; "
                    "isteğe bağlı verim (oran, verilmezse 1) ve tek akü kapasitesi (Ah) sütunları; kesir basamağı "
                    "(half_up)."),
    "properties": {
        "table": TABLO, "energy_column": SUTUN_ADI, "days_column": SUTUN_ADI, "dod_column": SUTUN_ADI,
        "voltage_column": SUTUN_ADI, "efficiency_column": SUTUN_ADI, "unit_capacity_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "efficiency-only", "required-only", "unit-capacity-only"]
SINIRLAR = ["count-exact-integer", "decimals-range", "dod-range", "efficiency-range", "fraction-digits-max",
            "integer-digits-max", "no-rows", "positive-values"]
UCLAR = ["count-from-exact", "duplicate-rows", "equal-decimal-forms", "fractional-days", "half-up-tie",
         "name-exact", "repeating-decimal", "unadded-name-present", "untouched-columns"]
KAPSAM = {
    "all-columns": "Verim ve tek akü kapasitesi sütunu var: üç yeni sütun (sözleşme Örnek 1 ve ek satır).",
    "required-only": "İsteğe bağlı sütun yok: η = 1, iki yeni sütun (sözleşme Örnek 2).",
    "efficiency-only": "Yalnız verim sütunu: `usable_wh` = E · gün / η; `battery_count` yok.",
    "unit-capacity-only": "Yalnız tek akü kapasitesi: η = 1, `battery_count` eklenir.",
    "decimals-range": "`decimals` 0 ve 8 geçerli; 9 ve -1 (satırsız tabloda da) ve metin `\"2\"` INVALID_INPUT.",
    "dod-range": "DoD 1 ve 0.00000001 geçerli; 0 ve 1.00000001 INVALID_INPUT.",
    "efficiency-range": "η 1 ve 0.00000001 geçerli; 0, 1.00000001 ve boş hücre INVALID_INPUT.",
    "positive-values": "E, gün, V ve tek akü kapasitesi 0.00000001 geçerli; `0`, `-0`, `0.0` INVALID_INPUT.",
    "count-exact-integer": "C / birim tam 2 → `2`; 0.00000001 fazlası → `3`; 0.00000001 eksiği → `2`.",
    "integer-digits-max": "32 tam basamaklı kapasite, enerji ve akü sayısı geçerli; çarpım, yuvarlama eldesi ya "
                          "da akü sayısıyla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler geçerli; 9 kesir basamaklı DoD INVALID_INPUT.",
    "no-rows": "Satırsız tablo: 2 ya da 3 sütun adı eklenir; `decimals` yine doğrulanır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 12.5 → 13, 62.5 → 63, 1.25 → 1.3, 0.05 → 0.1, 2.5 → 3.",
    "count-from-exact": "Akü sayısı kesin C'den: C 400.00000001 `400.00` yazılır ama sayı `3`.",
    "fractional-days": "Kesirli gün 0.5, 1.5 ve 2.25 doğrudan çarpılır.",
    "repeating-decimal": "Devirli bölümler (347.22…, 83.33…, 2/3) en yakına yuvarlanır, yarı değildir.",
    "untouched-columns": "Diğer sütunlar (boş, boşluklu) denetlenmez ve aynen kopyalanır; sütun sırası korunur.",
    "duplicate-rows": "Aynı değerli iki satır ayrı ayrı yazılır, birleştirilmez.",
    "unadded-name-present": "Tek akü sütunu yokken tablodaki `battery_count` sütunu sorun değildir; birim sütunu "
                            "verilince INVALID_INPUT.",
    "name-exact": "Yalnız boşluk ad `\" \"` sıradan addır; `Capacity_Ah` `capacity_ah` ile çakışmaz.",
    "equal-decimal-forms": "`0100`, `1.0`, `0.50`, `024.0` sayısal değeriyle hesaplanır; hücreler olduğu gibi kalır.",
}
ORNEK_GECERLI = "all-columns"
ORNEK_GECERSIZ = "dod-zero"
OGRETI = ("Gerekli kapasite, otonomi süresince çekilecek enerjinin (E · gün) izin verilen deşarj derinliği, verim "
          "ve gerilime bölümüdür: C = E · gün / (DoD · η · V). Kullanılabilir enerji C · V · DoD = E · gün / η'dır. "
          "Paralel akü sayısı kesin C'nin tek akü kapasitesine bölümünün tavanıdır. Hesap kesindir ve yalnız yazımda "
          "bir kez `half_up` ile yuvarlanır.")
KAYNAK = ("Genel tanım: otonomi gün sayısı ve izin verilen deşarj derinliğiyle akü bankası boyutlandırma, "
          "C = E · gün / (DoD · η · V); paralel kol sayısı ceil(C / tek akü Ah). Beklenen sonuçlar beceri koşusundan "
          "önce elle (kesir sadeleştirme ve uzun bölme) hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` bölümüyle karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: C = E · gün / (DoD · η · V) kesin kesir olarak; kullanılabilir = C · V · DoD = E · gün / η;
akü sayısı = ceil(kesin C / birim). capacity_ah ve usable_wh `decimals` basamağına half_up (tam yarıda sıfırdan
uzağa) yuvarlanır; battery_count ondalıksız tam sayı metnidir. Sütun sırası: girdi sütunları, capacity_ah,
usable_wh, [battery_count]. Satırlar aşağıda (E, gün, DoD, V[, η][, birim]) ve "C / kullanılabilir [/ sayı]"
biçiminde yazıldı.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız not):
- `-0` sıfırdır (sözleşme); bu yüzden gün `-0` "gün > 0" koşulunu sağlamaz, INVALID_INPUT.
- Akü sayısı da "yazılan hücre"dir; 32 tam basamak sınırı ona da uygulanır.
- Sözleşme "bütün sonuçlar > 0" der, ama çok küçük bir C'nin `decimals` basamağında 0'a yuvarlanması (ör. kesin
  0.004, `decimals` 2) için ne yazılacağını söylemez; bu nokta için vektör yazılmadı.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olarak serileşir ve girdi geçerli hâle gelir; bu nedenle `2.0` için vektör yazılmadı, yalnız burada not edildi.

## all-columns
Sözleşme Örnek 1 ve ek satır, decimals 2.
ev (2400, 2, 0.5, 24, 1, 200): C = 4800 / 12 = 400 → 400.00; 400 · 24 · 0.5 = 4800 → 4800.00; ceil(2) = 2.
kulübe (1000, 3, 0.8, 12, 0.9, 100): C = 3000 / 8.64 = 347.2222… → 347.22; 3000 / 0.9 = 3333.333… → 3333.33;
ceil(3.4722…) = 4.
kabin (500, 1, 0.8, 12, 0.95, 50): C = 500 / 9.12 = 3125/57 = 54.8245614… → 54.82; 500 / 0.95 = 526.315789… →
526.32; ceil(54.8245… / 50 = 1.0964…) = 2.

## required-only
Sözleşme Örnek 2, decimals 0, η = 1.
a (100, 1, 1, 8): C = 12.5 → tam yarı → 13; 12.5 · 8 · 1 = 100 → 100.
b (1200, 1.5, 0.6, 48): C = 1800 / 28.8 = 62.5 → 63; 62.5 · 48 · 0.6 = 1800 → 1800.

## efficiency-only
decimals 1. r1 (3000, 2, 0.5, 48, 0.9): C = 6000 / 21.6 = 277.777… → 277.8; 6000 / 0.9 = 6666.666… → 6666.7.
r2 (1500, 1, 0.8, 24, 0.75): C = 1500 / 14.4 = 104.1666… → 104.2; 1500 / 0.75 = 2000 → 2000.0.

## unit-capacity-only
decimals 2, η = 1. s1 (1200, 3, 0.6, 12, 100): C = 3600 / 7.2 = 500 → 500.00; 3600.00; ceil(5) = 5.
s2 (800, 2, 0.5, 24, 55): C = 1600 / 12 = 133.333… → 133.33; 1600.00; ceil(133.33… / 55 = 2.4242…) = 3.

## dod-range
decimals 0. (10, 1, 1, 4): C = 10 / 4 = 2.5 → tam yarı → 3; 2.5 · 4 · 1 = 10 → 10.
(1, 1, 0.00000001, 1): C = 1 / 0.00000001 = 100000000; kullanılabilir 100000000 · 1 · 0.00000001 = 1.
Dışı: DoD 0 ve 1.00000001 → INVALID_INPUT.

## efficiency-range
decimals 2. (8, 1, 1, 8, 1): C = 1 → 1.00; 8 / 1 = 8.00.
(0.00000001, 1, 1, 1, 0.00000001): C = 0.00000001 / 0.00000001 = 1 → 1.00; 0.00000001 / 0.00000001 = 1 → 1.00.
Dışı: η 0, 1.00000001 ve boş hücre → INVALID_INPUT.

## positive-values
decimals 8, birim sütunu var, η = 1.
(0.00000001, 1, 1, 0.00000001, 0.00000001): C = 1 → 1.00000000; kullanılabilir 0.00000001; ceil(1 / 0.00000001)
= 100000000.
(1, 0.00000001, 1, 1, 1): C = 0.00000001; kullanılabilir 0.00000001; ceil(0.00000001) = 1.
Dışı: E 0, gün -0, V 0.0, birim 0 → INVALID_INPUT.

## count-exact-integer
decimals 2, gün 1, DoD 1, V 1, birim 200 (C = E).
400 → 400.00 / 400.00 / 400 / 200 = 2 → 2.
400.00000001 → 400.00 / 400.00 / ceil(2.00000000005) = 3 (yuvarlanmış 400.00'dan 2 çıkardı).
399.99999999 → 400.00 / 400.00 / ceil(1.99999999995) = 2.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). decimals 0, gün 1, DoD 1, V 1.
(N, birim 1): N / N / N. (N.4, birim N): N.4 → N / N.4 → N / ceil(N.4 / N) = 2.
Dışı: (N, gün 2) → C = 2N (33 basamak); (N.5) → half_up → 10^32 (33 basamak); (N, birim 0.5) → C ve
kullanılabilir N ama sayı 2N (33 basamak) → INVALID_INPUT.

## no-rows
columns [e, g, d, v] → + capacity_ah, usable_wh; columns [e, g, d, v, eta, ah] iki isteğe bağlı sütunla →
+ capacity_ah, usable_wh, battery_count; rows []. Satırsızken decimals 9 → INVALID_INPUT.

## half-up-tie
decimals 1. (1.25, 1, 0.5, 2): C = 1.25 / 1 = 1.25 → 1.3; 1.25 · 2 · 0.5 = 1.25 → 1.3.
(0.05, 1, 1, 1): C = 0.05 → 0.1; 0.05 → 0.1.

## fractional-days
decimals 2. (1000, 0.5, 0.5, 12): C = 500 / 6 = 83.333… → 83.33; 500.00.
(2, 1, 1, 3): C = 2 / 3 = 0.666… → 0.67; 2.00.
(100, 2.25, 0.75, 48): C = 225 / 36 = 6.25 → 6.25; 225.00.

## untouched-columns
columns [ad, e, not, g, d, v]; `not` hücreleri boş ve " y " denetlenmez. decimals 1.
İki aynı satır (500, 1, 0.5, 12): C = 500 / 6 = 83.333… → 83.3; 500.0; iki satır ayrı yazılır.

## unadded-name-present
columns [e, g, d, v, battery_count], birim sütunu yok. decimals 2. (240, 1, 0.8, 12): C = 240 / 9.6 = 25 →
25.00; 240.00. battery_count hücresi "old" aynen kalır. Aynı tabloda birim sütunu verilirse INVALID_INPUT.

## name-exact
columns [" ", Gun, DOD, v, Capacity_Ah]; energy " ". decimals 2. (0100, 1.0, 0.50, 024.0) = (100, 1, 0.5, 24):
C = 100 / 12 = 8.333… → 8.33; 100.00. Capacity_Ah hücresi "x" aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
YENI = ["capacity_ah", "usable_wh"]
YENI3 = YENI + ["battery_count"]
EGDV = ["e", "g", "d", "v"]
N = "9" * 32


def BS(tablo, ondalik, eta=None, birim=None, e="e", g="g", d="d", v="v"):
    girdi = {"table": tablo, "energy_column": e, "days_column": g, "dod_column": d, "voltage_column": v,
             "decimals": ondalik}
    if eta is not None:
        girdi["efficiency_column"] = eta
    if birim is not None:
        girdi["unit_capacity_column"] = birim
    return girdi


def EK(satirlar, sonuclar):
    return [s + r for s, r in zip(satirlar, sonuclar)]


ORNEK1_S = ["sistem", "e", "gun", "dod", "v", "eta", "birim"]
ORNEK1 = [["ev", "2400", "2", "0.5", "24", "1", "200"], ["kulübe", "1000", "3", "0.8", "12", "0.9", "100"],
          ["kabin", "500", "1", "0.8", "12", "0.95", "50"]]
ORNEK2 = [["a", "100", "1", "1", "8"], ["b", "1200", "1.5", "0.6", "48"]]
VERIM = [["r1", "3000", "2", "0.5", "48", "0.9"], ["r2", "1500", "1", "0.8", "24", "0.75"]]
BIRIM = [["s1", "1200", "3", "0.6", "12", "100"], ["s2", "800", "2", "0.5", "24", "55"]]
DOD = [["10", "1", "1", "4"], ["1", "1", "0.00000001", "1"]]
ETA = [["8", "1", "1", "8", "1"], ["0.00000001", "1", "1", "1", "0.00000001"]]
POZ = [["0.00000001", "1", "1", "0.00000001", "0.00000001"], ["1", "0.00000001", "1", "1", "1"]]
TAVAN = [["400", "1", "1", "1", "200"], ["400.00000001", "1", "1", "1", "200"],
         ["399.99999999", "1", "1", "1", "200"]]
BUYUK = [[N, "1", "1", "1", "1"], [N + ".4", "1", "1", "1", N]]
YARI = [["1.25", "1", "0.5", "2"], ["0.05", "1", "1", "1"]]
KESIR = [["1000", "0.5", "0.5", "12"], ["2", "1", "1", "3"], ["100", "2.25", "0.75", "48"]]
AYNEN = [["x", "500", "", "1", "0.5", "12"], ["x", "500", " y ", "1", "0.5", "12"]]
TAM = ["e", "g", "d", "v", "eta", "ah"]
GECERLI = T(TAM, [["1000", "1", "0.5", "12", "0.9", "100"]])


def TEK(e="1000", g="1", d="0.5", v="12", eta="0.9", ah="100"):
    """Tek satırlı, iki isteğe bağlı sütunlu girdi; bir hücre değiştirilerek geçersiz vektör yapılır."""
    return BS(T(TAM, [["1000", "1", "0.5", "12", "0.9", "100"], [e, g, d, v, eta, ah]]), 2, "eta", "ah")


VEKTORLER = [
    # bölümler
    {"id": "all-columns", "case": "typical", "covers": ["all-columns", "repeating-decimal"], "oracle": "all-columns",
     "input": BS(T(ORNEK1_S, ORNEK1), 2, "eta", "birim", g="gun", d="dod"),
     "expected": SONUC(ORNEK1_S + YENI3, EK(ORNEK1, [["400.00", "4800.00", "2"], ["347.22", "3333.33", "4"],
                                                    ["54.82", "526.32", "2"]]))},
    {"id": "required-only", "case": "typical", "covers": ["decimals-range", "fractional-days", "half-up-tie",
                                                          "required-only"],
     "oracle": "required-only", "input": BS(T(["id", "wh", "gun", "dod", "v"], ORNEK2), 0, e="wh", g="gun", d="dod"),
     "expected": SONUC(["id", "wh", "gun", "dod", "v"] + YENI, EK(ORNEK2, [["13", "100"], ["63", "1800"]]))},
    {"id": "efficiency-only", "case": "typical", "covers": ["efficiency-only", "repeating-decimal"],
     "oracle": "efficiency-only", "input": BS(T(["id"] + EGDV + ["eta"], VERIM), 1, eta="eta"),
     "expected": SONUC(["id"] + EGDV + ["eta"] + YENI, EK(VERIM, [["277.8", "6666.7"], ["104.2", "2000.0"]]))},
    {"id": "unit-capacity-only", "case": "typical", "covers": ["unit-capacity-only"], "oracle": "unit-capacity-only",
     "input": BS(T(["id"] + EGDV + ["ah"], BIRIM), 2, birim="ah"),
     "expected": SONUC(["id"] + EGDV + ["ah"] + YENI3, EK(BIRIM, [["500.00", "3600.00", "5"],
                                                                 ["133.33", "1600.00", "3"]]))},
    # sınırlar
    {"id": "dod-range", "case": "boundary", "covers": ["decimals-range", "dod-range", "half-up-tie"],
     "oracle": "dod-range", "input": BS(T(EGDV, DOD), 0),
     "expected": SONUC(EGDV + YENI, EK(DOD, [["3", "10"], ["100000000", "1"]]))},
    {"id": "efficiency-range", "case": "boundary", "covers": ["efficiency-range"], "oracle": "efficiency-range",
     "input": BS(T(EGDV + ["eta"], ETA), 2, eta="eta"),
     "expected": SONUC(EGDV + ["eta"] + YENI, EK(ETA, [["1.00", "8.00"], ["1.00", "1.00"]]))},
    {"id": "positive-values", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max",
                                                             "positive-values"],
     "oracle": "positive-values", "input": BS(T(EGDV + ["ah"], POZ), 8, birim="ah"),
     "expected": SONUC(EGDV + ["ah"] + YENI3, EK(POZ, [["1.00000000", "0.00000001", "100000000"],
                                                      ["0.00000001", "0.00000001", "1"]]))},
    {"id": "count-exact-integer", "case": "boundary", "covers": ["count-exact-integer", "count-from-exact"],
     "oracle": "count-exact-integer", "input": BS(T(EGDV + ["ah"], TAVAN), 2, birim="ah"),
     "expected": SONUC(EGDV + ["ah"] + YENI3, EK(TAVAN, [["400.00", "400.00", "2"], ["400.00", "400.00", "3"],
                                                        ["400.00", "400.00", "2"]]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BS(T(EGDV + ["ah"], BUYUK), 0, birim="ah"),
     "expected": SONUC(EGDV + ["ah"] + YENI3, EK(BUYUK, [[N, N, N], [N, N, "2"]]))},
    {"id": "no-rows-required", "case": "boundary", "covers": ["no-rows", "required-only"], "oracle": "no-rows",
     "input": BS(T(EGDV, []), 0), "expected": SONUC(EGDV + YENI, [])},
    {"id": "no-rows-all", "case": "boundary", "covers": ["all-columns", "no-rows"], "oracle": "no-rows",
     "input": BS(T(TAM, []), 3, "eta", "ah"), "expected": SONUC(TAM + YENI3, [])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": BS(T(EGDV, YARI), 1), "expected": SONUC(EGDV + YENI, EK(YARI, [["1.3", "1.3"], ["0.1", "0.1"]]))},
    {"id": "fractional-days", "case": "edge", "covers": ["fractional-days", "repeating-decimal"],
     "oracle": "fractional-days", "input": BS(T(EGDV, KESIR), 2),
     "expected": SONUC(EGDV + YENI, EK(KESIR, [["83.33", "500.00"], ["0.67", "2.00"], ["6.25", "225.00"]]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["duplicate-rows", "untouched-columns"],
     "oracle": "untouched-columns", "input": BS(T(["ad", "e", "not", "g", "d", "v"], AYNEN), 1),
     "expected": SONUC(["ad", "e", "not", "g", "d", "v"] + YENI, EK(AYNEN, [["83.3", "500.0"], ["83.3", "500.0"]]))},
    {"id": "unadded-name-present", "case": "edge", "covers": ["unadded-name-present"],
     "oracle": "unadded-name-present", "input": BS(T(EGDV + ["battery_count"], [["240", "1", "0.8", "12", "old"]]), 2),
     "expected": SONUC(EGDV + ["battery_count"] + YENI, [["240", "1", "0.8", "12", "old", "25.00", "240.00"]])},
    {"id": "name-exact", "case": "edge", "covers": ["equal-decimal-forms", "name-exact"], "oracle": "name-exact",
     "input": BS(T([" ", "Gun", "DOD", "v", "Capacity_Ah"], [["0100", "1.0", "0.50", "024.0", "x"]]), 2,
                 e=" ", g="Gun", d="DOD"),
     "expected": SONUC([" ", "Gun", "DOD", "v", "Capacity_Ah"] + YENI,
                       [["0100", "1.0", "0.50", "024.0", "x", "8.33", "100.00"]])},
    # geçersiz: değer koşulları
    {"id": "dod-zero", "case": "invalid", "covers": ["dod-range"], "oracle": "sozlesme", "input": TEK(d="0")},
    {"id": "dod-above-one", "case": "invalid", "covers": ["dod-range"], "oracle": "sozlesme",
     "input": TEK(d="1.00000001")},
    {"id": "efficiency-empty-cell", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": TEK(eta="")},
    {"id": "efficiency-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": TEK(eta="0")},
    {"id": "efficiency-above-one", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": TEK(eta="1.00000001")},
    {"id": "energy-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TEK(e="0")},
    {"id": "days-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TEK(g="-0")},
    {"id": "voltage-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TEK(v="0.0")},
    {"id": "unit-capacity-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TEK(ah="0")},
    {"id": "dod-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK(d="0.500000001")},
    {"id": "capacity-over-32-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BS(T(EGDV, [[N, "2", "1", "1"]]), 0)},
    {"id": "capacity-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BS(T(EGDV, [[N + ".5", "1", "1", "1"]]), 0)},
    {"id": "count-over-32-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BS(T(EGDV + ["ah"], [[N, "1", "1", "1", "0.5"]]), 0, birim="ah")},
    # geçersiz: decimals
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BS(GECERLI, 9, "eta", "ah")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BS(GECERLI, -1, "eta", "ah")},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": BS(GECERLI, "2", "eta", "ah")},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": BS(T(EGDV, []), 9)},
    # geçersiz: adlar ve alanlar
    {"id": "days-column-unknown", "case": "invalid", "oracle": "sozlesme",
     "input": BS(GECERLI, 2, "eta", "ah", g="gun")},
    {"id": "efficiency-column-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**BS(GECERLI, 2, birim="ah"), "efficiency_column": None}},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme", "input": BS(GECERLI, 2, "d", "ah")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": BS(T(EGDV + ["capacity_ah"], [["100", "1", "1", "8", "x"]]), 2)},
    {"id": "battery-count-exists-with-unit", "case": "invalid", "covers": ["unadded-name-present"],
     "oracle": "sozlesme",
     "input": BS(T(EGDV + ["battery_count", "ah"], [["240", "1", "0.8", "12", "old", "100"]]), 2, birim="ah")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**BS(T(EGDV, [["100", "1", "1", "8"]]), 2), "temperature_column": "t"}},
    {"id": "missing-voltage-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(EGDV, [["100", "1", "1", "8"]]), "energy_column": "e", "days_column": "g",
               "dod_column": "d", "decimals": 2}},
]
