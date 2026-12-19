from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "power-curve-energy"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert wind speed per row to turbine power (kW) by piecewise linear interpolation on a power curve given "
            "in the request, and optionally to energy (kWh), as new columns of the shared table.")
GOVDE = (
    "Her satırda `speed_column` rüzgâr hızını, istekte verilen `curve` güç eğrisinden parçalı doğrusal "
    "aradeğerlemeyle güce (kW) çevirir; `hours` verilmişse enerjiyi (kWh = kW × h) de hesaplar ve sabit adlı "
    "`power_kw` ile (yalnız `hours` verilmişse) `energy_kwh` sütunlarını tablonun sonuna ekler. Girdi sütunları ve "
    "hücreleri, satır sayısı ve sırası değişmez. Kaynak: parçalı doğrusal aradeğerleme ve enerji = güç × süre "
    "(genel tanımlar); gömülü türbin eğrisi yoktur, eğriyi kullanıcı üretici belgesinden verir.\n\n"
    "Girdi: `table`, `speed_column`, `curve` (en az 2 nokta; her nokta tam olarak `speed` ve `power` ondalık "
    "metni), isteğe bağlı `hours` (tam olarak `{\"column\": ad}` ya da `{\"constant\": ondalık metin}`) ve "
    "`decimals` (0–8 JSON tam sayısı); başka alan yoktur. Birimler: hız m/s, güç kW, süre h, enerji kWh; birim "
    "dönüşümü ve birim denetimi yapılmaz.\n\n"
    "- Eğri: `speed` ≥ 0, `power` ≥ 0; noktalar `speed` değerine göre sayısal değerce kesin artan sırada verilir "
    "(`4` ile `4.0` eşittir → geçersiz; sıralama yapılmaz). Güçte artma koşulu yoktur. Eğri satır olmasa da "
    "doğrulanır.\n"
    "- Hız V ≥ 0 (`-0` sıfırdır ve geçerlidir). Süre h > 0 (`0`, `-0` geçersiz); `constant` satır olmasa da, "
    "`column` her satırda ayrı doğrulanır.\n"
    "- Güç P(V): V < v1 ise 0; V > vk ise 0 (son nokta durdurma hızıdır, son değer sürdürülmez); vi ≤ V ≤ v(i+1) "
    "bölütünde P = pi + (p(i+1) − pi) × (V − vi) / (v(i+1) − vi). Uç noktalar eğriye dahildir (V = v1 → p1, "
    "V = vk → pk).\n"
    "- Enerji E = P × h, P'nin yuvarlanmamış kesin değerinden. Bütün adımlar kesin kesirdir; kayan nokta ve ara "
    "yuvarlama yoktur.\n"
    "- Her sonuç kesin değerinden bir kez, bağımsız olarak `decimals` basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. "
    "Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32) girdi geçersizdir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli); "
    "adı geçen sütunlar tabloda vardır ve birbirinden farklıdır; `power_kw` (ve `hours` verilmişse `energy_kwh`) "
    "tabloda yoktur (harf duyarlı); her satır başlık genişliğindedir; adı geçmeyen sütunlar denetlenmez. Kurala "
    "uymayan tek bir hücre, nokta ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun "
    "adları eklenir.")
NOKTA = {"type": "object", "additionalProperties": False, "required": ["speed", "power"],
         "properties": {"speed": {"type": "string", "pattern": ONDALIK},
                        "power": {"type": "string", "pattern": ONDALIK}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "speed_column", "curve", "decimals"],
    "description": "Tablo, hız sütunu, güç eğrisi noktaları, isteğe bağlı aralık süresi (sütun ya da sabit) ve kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "speed_column": SUTUN_ADI,
        "curve": {"type": "array", "minItems": 2, "items": NOKTA},
        "hours": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["hours-column", "hours-constant", "no-hours"]
SINIRLAR = ["curve-nonnegative", "curve-points", "cut-in", "cut-out", "decimals-range", "fraction-digits-max",
            "hours-positive", "integer-digits-max", "no-rows", "speed-nonnegative", "strictly-increasing-speeds"]
UCLAR = ["decimal-forms", "decreasing-power", "energy-from-exact-power", "exact-curve-point", "half-up-tie",
         "name-passthrough", "nonzero-endpoints"]
KAPSAM = {
    "no-hours": "Süre yok: yalnız `power_kw`; devreye girme altı, uç noktalar, bölüt içi ve durdurma üstü.",
    "hours-column": "Süre satırdan satıra farklı sütundan; enerji kesin güçten.",
    "hours-constant": "Süre sabit (10 dakika ≈ `0.16666667` h).",
    "cut-in": "V = v1 eğridedir (p1); v1'in 0.00000001 altı 0, 0.00000001 üstü bölüt içi.",
    "cut-out": "V = vk eğridedir (pk); vk'nin 0.00000001 üstü 0, 0.00000001 altı bölüt içi.",
    "curve-points": "İki noktalı eğri geçerli; tek noktalı eğri INVALID_INPUT.",
    "strictly-increasing-speeds": "0.00000001 farklı komşu hızlar geçerli; sayısal değerce eşit `4` ve `4.0` "
                                  "INVALID_INPUT.",
    "curve-nonnegative": "Eğride `-0` hız ve güç sıfırdır, geçerli; `power` `-5` INVALID_INPUT.",
    "speed-nonnegative": "Hız `-0`, `0`, `-0.0` sıfırdır (V = v1 → p1); `-0.00000001` INVALID_INPUT.",
    "hours-positive": "Süre `0.00000001` geçerli; sabit `0`, sabit `-0` ve sütunda `0` (hız devreye girme altında "
                      "olsa da) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı güç ve enerji geçerli; enerjide ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hız ve süre kesin hesaplanır; 9 kesir basamaklı hız INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları; satırsızken sabit süre `0` INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa (`0.125` → `0.13`, `2.675` → `2.68`); yarıya yakın ama yarı olmayan "
                   "değerler en yakına.",
    "energy-from-exact-power": "Enerji yazılan güçten değil kesin güçten: 0.125 × 2 = `0.25`, 2.675 × 4 = `10.70`.",
    "exact-curve-point": "İç eğri noktasına eşit hız o noktanın gücünü verir.",
    "decreasing-power": "Düşen ve sabit güçlü bölütler geçerlidir ve aradeğerlenir.",
    "nonzero-endpoints": "p1 ve pk sıfır değil: uçlarda süreksizlik, uçların hemen dışı 0.",
    "decimal-forms": "`004.5`, `4.50`, `07`, `13.000` hücreleri ve `03`, `080`, `02000.0` eğri değerleri sayısal "
                     "değeriyle; hücreler olduğu gibi kalır.",
    "name-passthrough": "Süre yokken `energy_kwh` sütunu ve `Power_kW` aynen taşınır; `\" \"` adlı hız sütunu "
                        "eşlenir; adı geçmeyen sütunlar denetlenmez.",
}
ORNEK_GECERLI = "no-hours"
ORNEK_GECERSIZ = "hours-zero-constant"
OGRETI = ("Güç eğrisi hız–güç noktalarından oluşur; aradaki hızlar komşu iki nokta arasında doğrusal aradeğerlenir. "
          "İlk noktanın altında ve son noktanın üstünde güç sıfırdır, uç noktaların kendisi eğriye dahildir. Enerji, "
          "yuvarlanmamış kesin güç ile sürenin çarpımıdır; güç ve enerji ayrı ayrı, bir kez, yarımda sıfırdan uzağa "
          "yuvarlanır.")
KAYNAK = ("Parçalı doğrusal aradeğerleme (matematik, kamu malı) ve enerji = güç × süre (kWh = kW × h) genel "
          "tanımları; güç eğrisi kavramı rüzgâr türbini belgelerinde genel kullanımdadır, telifli bir tablo alınmadı. "
          "Beklenen sonuçlar beceri koşusundan önce, beceri kodunu görmeden elle hesaplandı; yalnız aritmetik "
          "denetimi için her değer `fractions.Fraction` ile ayrıca hesaplanıp yarım farkı karşılaştırıldı (beceri "
          "kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce hızın düştüğü bölüt bulunur, P = pi + (p(i+1) − pi) × (V − vi) / (v(i+1) − vi) kesir
olarak hesaplanır; enerji E = P × h kesin P'den. Her değer bir kez `decimals` basamağına `half_up` (tam yarıda
sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır.

Eğri C (sözleşmedeki): (3, 0), (4, 80), (6, 330), (13, 2000), (25, 2000).
Özdeşlik eğrisi I: (0, 0), (10, 10); bu eğride 0 ≤ V ≤ 10 için P = V.

Notlar:
- Sözleşme açık olduğu için ek varsayım yapılmadı. `curve` değerlerinde `-0` sözleşmenin ortak ondalık metin
  kuralı (`-0` sıfırdır) ve `speed` ≥ 0, `power` ≥ 0 koşuluyla geçerlidir.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` → `2`
  olur ve girdi geçerli hâle gelir. Sözleşmedeki `2.0` geçersizliği bu nedenle vektörle sınanmaz.
- Büyük sayı sınırı N = 32 dokuz (10^32 − 1) ile sınandı.

## no-hours
Sözleşme Örnek 1, C, decimals 2. 2.9 < 3 → 0.00; 3 = v1 → 0.00; 4.5 → 80 + 250 × 0.5 / 2 = 142.5 → 142.50;
7 → 330 + 1670 / 7 = 3980/7 = 568.5714… → 568.57; 12.5 → 330 + 1670 × 6.5 / 7 = 13165/7 = 1880.7142… →
1880.71; 25 = vk → 2000.00; 25.5 > 25 → 0.00.

## hours-column
Sözleşme Örnek 2, C, decimals 0. a: P 142.5 → 143; E 142.5 × 0.5 = 71.25 → 71. b: P 3980/7 = 568.57… → 569,
E aynı → 569. c: 10 → 330 + 1670 × 4 / 7 = 8990/7 = 1284.28… → 1284; E 8990/7 × 0.25 = 4495/14 = 321.07… → 321.
d: 2 < 3 → 0, 0.

## hours-constant
Sözleşme Örnek 3, C, h 0.16666667, decimals 2. 13 → 2000.00; E 333.33334 → 333.33. 12.5 → 13165/7 → 1880.71;
E 13165/7 × 0.16666667 = 313.4523872… → 313.45.

## cut-in
C, decimals 8. 2.99999999 < 3 → 0.00000000; 3 → p1 = 0 → 0.00000000; 3.00000001 → 80 × 0.00000001 / 1 =
0.0000008 → 0.00000080.

## cut-out
C, decimals 8. 24.99999999 (bölüt 13–25, sabit 2000) → 2000.00000000; 25 → 2000.00000000; 25.00000001 > vk →
0.00000000.

## curve-points
Eğri (0, 0), (10, 100), decimals 1. 0 → 0.0; 2.5 → 100 × 2.5 / 10 = 25 → 25.0; 10 → 100.0; 10.5 → 0.0.
Tek noktalı eğri → INVALID_INPUT.

## strictly-increasing-speeds
Eğri (4, 0), (4.00000001, 100), (5, 100), decimals 2. 3.99999999 → 0.00; 4 → 0.00; 4.00000001 → 100.00;
4.5 → 100.00. Hızlar 3, 4, 4.0, 13 (4 = 4.0) → INVALID_INPUT.

## curve-nonnegative
Eğri (-0, -0), (2, 10), decimals 1. 0 = v1 → p1 = 0 → 0.0 (`-0.0` değil); 1 → 10 × 1 / 2 = 5 → 5.0;
2 → 10.0. Eğri noktasında power `-5` → INVALID_INPUT.

## speed-nonnegative
Eğri (0, 5), (10, 105), decimals 2. `-0`, `0`, `-0.0` → V = 0 = v1 → 5.00 (devreye girme altı sayılmaz);
1 → 5 + 100 × 1 / 10 = 15 → 15.00. Hız `-0.00000001` → INVALID_INPUT.

## hours-positive
C, sabit h 0.00000001, decimals 8. 13 → P 2000 → 2000.00000000; E 0.00002 → 0.00002000. 4.5 → P 142.5 →
142.50000000; E 0.000001425 → 8. basamakta tam yarı → 0.00000143.
Sabit `0` ve `-0` → INVALID_INPUT. Sütunda ikinci satır `0` (hız 2, devreye girme altı) → INVALID_INPUT.

## integer-digits-max
Eğri (1, N), (2, N), sabit h 1, decimals 0. 1, 1.5, 2 → P = N, E = N (32 basamak, geçerli).
Aynı, h 1.5 → E = 1.5N ≥ 10^32 → INVALID_INPUT.
Eğri (1, N.5), (2, N.5), decimals 0, hız 1 → P = N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.
Eğri (1, N.4), (2, N.5), decimals 1: 1 → N.4; 1.5 → N.4 + 0.1 × 0.5 = N.45 → tam yarı → N.5; 2 → N.5;
2.5 > 2 → 0.0. Hepsi 32 tam basamak, geçerli.

## fraction-digits-max
C, süre sütunu, decimals 8. 4.00000001, h 0.00000001: P = 80 + 250 × 0.00000001 / 2 = 80.00000125 →
80.00000125; E = 0.0000008000000125 → 0.00000080. 4.5, h 0.12345678: P 142.5 → 142.50000000;
E = 142.5 × 0.12345678 = 17.59259115 → 17.59259115. Hız `4.500000001` (9 kesir) → INVALID_INPUT.

## decimals-range
decimals 0: hours-column vektörü. decimals 8: cut-in vektörü. 9 ve -1 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 4: columns [id, v, h] + power_kw, energy_kwh; rows []. Satırsız, sabit h `0` → INVALID_INPUT.

## half-up-tie
Eğri I, decimals 2. 0.125 → 0.13; 2.675 → 2.68 (kayan noktada 2.67 çıkardı); 0.005 → 0.01; 0.12499999 → 0.12;
0.12500001 → 0.13; 1.004 → 1.00.

## energy-from-exact-power
Eğri I, süre sütunu, decimals 2. (0.125, 2): P 0.13; E 0.25 → 0.25 (0.13 × 2 = 0.26 değil). (1.005, 10): P
1.005 → 1.01; E 10.05 → 10.05 (1.01 × 10 = 10.10 değil). (2.675, 4): P 2.68; E 10.7 → 10.70 (2.68 × 4 = 10.72
değil).

## exact-curve-point
C, decimals 1. 3 → 0.0; 4 → 80.0; 6 → 330.0; 13 → 2000.0 (iki komşu bölüt aynı değeri verir).

## decreasing-power
Eğri (3, 0), (10, 1500), (20, 1500), (25, 1000), decimals 0. 6.5 → 1500 × 3.5 / 7 = 750; 15 → 1500;
22 → 1500 − 500 × 2 / 5 = 1300; 23.5 → 1500 − 500 × 3.5 / 5 = 1150; 24.99 → 1500 − 500 × 4.99 / 5 = 1001;
25 → 1000; 25.1 → 0.

## nonzero-endpoints
Eğri (3, 50), (10, 500), (20, 1000), decimals 1. 2.99999999 → 0.0; 3 → 50.0; 6.5 → 50 + 450 × 3.5 / 7 = 275
→ 275.0; 20 → 1000.0; 20.00000001 → 0.0.

## decimal-forms
C'nin eşdeğer yazımı (03/0.0, 4.0/080, 6.00/330.000, 013/2000, 25/02000.0), süre sütunu, decimals 3.
004.5, h 0.50 → P 142.5 → 142.500, E 71.25 → 71.250. 4.50, h 00.5 → aynı. 07, h 1.0 → 3980/7 = 568.5714… →
568.571, E 568.571. 13.000, h 01 → 2000.000, 2000.000. Hücreler olduğu gibi kalır.

## name-passthrough
C, süre yok, decimals 0, hız sütunu adı `" "`. Tabloda `Power_kW` ve `energy_kwh` var (süre yokken serbest);
`x`, `""`, `abc` hücreleri denetlenmez. 5 → 80 + 250 × 1 / 2 = 205 → 205; 13 → 2000.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
P = lambda *ciftler: [{"speed": s, "power": g} for s, g in ciftler]  # noqa: E731


def B(tablo, hiz, egri, ondalik, saat=None):
    girdi = {"table": tablo, "speed_column": hiz, "curve": egri, "decimals": ondalik}
    if saat is not None:
        girdi["hours"] = saat
    return girdi


SUT = lambda ad="h": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, *sonuclar: [s + list(r) for s, r in zip(satirlar, zip(*sonuclar))]  # noqa: E731
C = P(("3", "0"), ("4", "80"), ("6", "330"), ("13", "2000"), ("25", "2000"))
I = P(("0", "0"), ("10", "10"))  # noqa: E741
N = "9" * 32
TEK = lambda *degerler: [[d] for d in degerler]  # noqa: E731

EX1 = [["00:00", "2.9"], ["00:10", "3"], ["00:20", "4.5"], ["00:30", "7"], ["00:40", "12.5"], ["00:50", "25"],
       ["01:00", "25.5"]]
EX2 = [["a", "4.5", "0.5"], ["b", "7", "1"], ["c", "10", "0.25"], ["d", "2", "1"]]
FORM = [["004.5", "0.50"], ["4.50", "00.5"], ["07", "1.0"], ["13.000", "01"]]
CF = P(("03", "0.0"), ("4.0", "080"), ("6.00", "330.000"), ("013", "2000"), ("25", "02000.0"))
VEKTORLER = [
    {"id": "no-hours", "case": "typical", "covers": ["no-hours"], "oracle": "no-hours",
     "input": B(T(["zaman", "hiz"], EX1), "hiz", C, 2),
     "expected": SONUC(["zaman", "hiz", "power_kw"],
                       EK(EX1, ["0.00", "0.00", "142.50", "568.57", "1880.71", "2000.00", "0.00"]))},
    {"id": "hours-column", "case": "typical", "covers": ["decimals-range", "hours-column"], "oracle": "hours-column",
     "input": B(T(["id", "v", "h"], EX2), "v", C, 0, SUT()),
     "expected": SONUC(["id", "v", "h", "power_kw", "energy_kwh"],
                       EK(EX2, ["143", "569", "1284", "0"], ["71", "569", "321", "0"]))},
    {"id": "hours-constant", "case": "typical", "covers": ["hours-constant"], "oracle": "hours-constant",
     "input": B(T(["v"], TEK("13", "12.5")), "v", C, 2, SAB("0.16666667")),
     "expected": SONUC(["v", "power_kw", "energy_kwh"], [["13", "2000.00", "333.33"], ["12.5", "1880.71", "313.45"]])},
    # sınırlar
    {"id": "cut-in", "case": "boundary", "covers": ["cut-in", "decimals-range"], "oracle": "cut-in",
     "input": B(T(["v"], TEK("2.99999999", "3", "3.00000001")), "v", C, 8),
     "expected": SONUC(["v", "power_kw"], EK(TEK("2.99999999", "3", "3.00000001"),
                                             ["0.00000000", "0.00000000", "0.00000080"]))},
    {"id": "cut-out", "case": "boundary", "covers": ["cut-out"], "oracle": "cut-out",
     "input": B(T(["v"], TEK("24.99999999", "25", "25.00000001")), "v", C, 8),
     "expected": SONUC(["v", "power_kw"], EK(TEK("24.99999999", "25", "25.00000001"),
                                             ["2000.00000000", "2000.00000000", "0.00000000"]))},
    {"id": "two-point-curve", "case": "boundary", "covers": ["curve-points"], "oracle": "curve-points",
     "input": B(T(["v"], TEK("0", "2.5", "10", "10.5")), "v", P(("0", "0"), ("10", "100")), 1),
     "expected": SONUC(["v", "power_kw"], EK(TEK("0", "2.5", "10", "10.5"), ["0.0", "25.0", "100.0", "0.0"]))},
    {"id": "one-point-curve", "case": "invalid", "covers": ["curve-points"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("5")), "v", P(("3", "0")), 2)},
    {"id": "adjacent-speeds", "case": "boundary", "covers": ["strictly-increasing-speeds"],
     "oracle": "strictly-increasing-speeds",
     "input": B(T(["v"], TEK("3.99999999", "4", "4.00000001", "4.5")), "v",
                P(("4", "0"), ("4.00000001", "100"), ("5", "100")), 2),
     "expected": SONUC(["v", "power_kw"], EK(TEK("3.99999999", "4", "4.00000001", "4.5"),
                                             ["0.00", "0.00", "100.00", "100.00"]))},
    {"id": "equal-speeds", "case": "invalid", "covers": ["strictly-increasing-speeds"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("5")), "v", P(("3", "0"), ("4", "80"), ("4.0", "330"), ("13", "2000")), 2)},
    {"id": "curve-negative-zero", "case": "boundary", "covers": ["curve-nonnegative"], "oracle": "curve-nonnegative",
     "input": B(T(["v"], TEK("0", "1", "2")), "v", P(("-0", "-0"), ("2", "10")), 1),
     "expected": SONUC(["v", "power_kw"], EK(TEK("0", "1", "2"), ["0.0", "5.0", "10.0"]))},
    {"id": "curve-negative-power", "case": "invalid", "covers": ["curve-nonnegative"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("5")), "v", P(("3", "0"), ("4", "-5"), ("6", "330")), 2)},
    {"id": "speed-negative-zero", "case": "boundary", "covers": ["speed-nonnegative"], "oracle": "speed-nonnegative",
     "input": B(T(["v"], TEK("-0", "0", "-0.0", "1")), "v", P(("0", "5"), ("10", "105")), 2),
     "expected": SONUC(["v", "power_kw"], EK(TEK("-0", "0", "-0.0", "1"), ["5.00", "5.00", "5.00", "15.00"]))},
    {"id": "speed-negative", "case": "invalid", "covers": ["speed-nonnegative"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("1", "-0.00000001")), "v", P(("0", "5"), ("10", "105")), 2)},
    {"id": "hours-tiny", "case": "boundary", "covers": ["hours-positive"], "oracle": "hours-positive",
     "input": B(T(["v"], TEK("13", "4.5")), "v", C, 8, SAB("0.00000001")),
     "expected": SONUC(["v", "power_kw", "energy_kwh"], [["13", "2000.00000000", "0.00002000"],
                                                         ["4.5", "142.50000000", "0.00000143"]])},
    {"id": "hours-zero-constant", "case": "invalid", "covers": ["hours-positive"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("13")), "v", C, 2, SAB("0"))},
    {"id": "hours-negative-zero-constant", "case": "invalid", "covers": ["hours-positive"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("13")), "v", C, 2, SAB("-0"))},
    {"id": "hours-zero-cell", "case": "invalid", "covers": ["hours-positive"], "oracle": "sozlesme",
     "input": B(T(["v", "h"], [["2", "1"], ["2", "0"]]), "v", C, 2, SUT())},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("5")), "v", C, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("5")), "v", C, -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(["v"], TEK("1", "1.5", "2")), "v", P(("1", N), ("2", N)), 0, SAB("1")),
     "expected": SONUC(["v", "power_kw", "energy_kwh"], [["1", N, N], ["1.5", N, N], ["2", N, N]])},
    {"id": "integer-digits-over-energy", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("1")), "v", P(("1", N), ("2", N)), 0, SAB("1.5"))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(["v"], TEK("1")), "v", P(("1", N + ".5"), ("2", N + ".5")), 0)},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(T(["v"], TEK("1", "1.5", "2", "2.5")), "v", P(("1", N + ".4"), ("2", N + ".5")), 1),
     "expected": SONUC(["v", "power_kw"], EK(TEK("1", "1.5", "2", "2.5"),
                                             [N + ".4", N + ".5", N + ".5", "0.0"]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(["v", "h"], [["4.00000001", "0.00000001"], ["4.5", "0.12345678"]]), "v", C, 8, SUT()),
     "expected": SONUC(["v", "h", "power_kw", "energy_kwh"],
                       [["4.00000001", "0.00000001", "80.00000125", "0.00000080"],
                        ["4.5", "0.12345678", "142.50000000", "17.59259115"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(["v"], TEK("4.5", "4.500000001")), "v", C, 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["id", "v", "h"], []), "v", C, 0, SUT()),
     "expected": SONUC(["id", "v", "h", "power_kw", "energy_kwh"], [])},
    {"id": "no-rows-zero-hours", "case": "invalid", "covers": ["hours-positive", "no-rows"], "oracle": "sozlesme",
     "input": B(T(["v"], []), "v", C, 2, SAB("0"))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(["v"], TEK("0.125", "2.675", "0.005", "0.12499999", "0.12500001", "1.004")), "v", I, 2),
     "expected": SONUC(["v", "power_kw"], EK(TEK("0.125", "2.675", "0.005", "0.12499999", "0.12500001", "1.004"),
                                             ["0.13", "2.68", "0.01", "0.12", "0.13", "1.00"]))},
    {"id": "energy-from-exact-power", "case": "edge", "covers": ["energy-from-exact-power", "half-up-tie"],
     "oracle": "energy-from-exact-power",
     "input": B(T(["v", "h"], [["0.125", "2"], ["1.005", "10"], ["2.675", "4"]]), "v", I, 2, SUT()),
     "expected": SONUC(["v", "h", "power_kw", "energy_kwh"],
                       [["0.125", "2", "0.13", "0.25"], ["1.005", "10", "1.01", "10.05"],
                        ["2.675", "4", "2.68", "10.70"]])},
    {"id": "exact-curve-point", "case": "edge", "covers": ["exact-curve-point"], "oracle": "exact-curve-point",
     "input": B(T(["v"], TEK("3", "4", "6", "13")), "v", C, 1),
     "expected": SONUC(["v", "power_kw"], EK(TEK("3", "4", "6", "13"), ["0.0", "80.0", "330.0", "2000.0"]))},
    {"id": "decreasing-power", "case": "edge", "covers": ["decreasing-power"], "oracle": "decreasing-power",
     "input": B(T(["v"], TEK("6.5", "15", "22", "23.5", "24.99", "25", "25.1")), "v",
                P(("3", "0"), ("10", "1500"), ("20", "1500"), ("25", "1000")), 0),
     "expected": SONUC(["v", "power_kw"], EK(TEK("6.5", "15", "22", "23.5", "24.99", "25", "25.1"),
                                             ["750", "1500", "1300", "1150", "1001", "1000", "0"]))},
    {"id": "nonzero-endpoints", "case": "edge", "covers": ["nonzero-endpoints"], "oracle": "nonzero-endpoints",
     "input": B(T(["v"], TEK("2.99999999", "3", "6.5", "20", "20.00000001")), "v",
                P(("3", "50"), ("10", "500"), ("20", "1000")), 1),
     "expected": SONUC(["v", "power_kw"], EK(TEK("2.99999999", "3", "6.5", "20", "20.00000001"),
                                             ["0.0", "50.0", "275.0", "1000.0", "0.0"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(["v", "h"], FORM), "v", CF, 3, SUT()),
     "expected": SONUC(["v", "h", "power_kw", "energy_kwh"],
                       EK(FORM, ["142.500", "142.500", "568.571", "2000.000"],
                          ["71.250", "71.250", "568.571", "2000.000"]))},
    {"id": "name-passthrough", "case": "edge", "covers": ["name-passthrough"], "oracle": "name-passthrough",
     "input": B(T(["Power_kW", "energy_kwh", " "], [["x", "", "5"], ["", "abc", "13"]]), " ", C, 0),
     "expected": SONUC(["Power_kW", "energy_kwh", " ", "power_kw"], [["x", "", "5", "205"], ["", "abc", "13", "2000"]])},
    # önkoşullar ve şema
    {"id": "speed-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v"], TEK("5", "")), "v", C, 2)},
    {"id": "hours-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v", "h"], [["5", "1"]]), "v", C, 2, {"column": "h", "constant": "1"})},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v", "h"], [["5", "1"]]), "v", C, 2, SUT("v"))},
    {"id": "power-kw-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v", "power_kw"], [["5", ""]]), "v", C, 2)},
    {"id": "energy-kwh-exists-with-hours", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v", "energy_kwh"], [["5", ""]]), "v", C, 2, SAB("1"))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(["v"], TEK("5")), "v", C, 2), "cut_out": "25"}},
]
