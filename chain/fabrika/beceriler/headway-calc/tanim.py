from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "headway-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Solve cycle time = vehicles x headway per row of the shared table, either for headway and trips per "
            "hour or for the vehicles needed to hold a target headway, exactly, and append two columns.")
GOVDE = (
    "Her satırda (bir hat ya da servis dönemi) tur süresi = araç sayısı × sefer aralığı bağıntısını `mode` ile "
    "istenen yönde çözer ve iki yeni sütunu tablonun sonuna ekler. Girdi sütunları ve satır sırası aynen korunur; "
    "adı geçmeyen sütunlar denetlenmez. Kaynak: toplu taşıma ve demiryolu işletme planlamasında genel bilinen tur "
    "süresi–araç–aralık bağıntısı; kamu malı genel yöntem, kendi sözlerimizle.\n\n"
    "Girdi: `table`, `mode` (`\"headway\"` ya da `\"fleet\"`, harf duyarlı), `cycle_column`, `decimals` (0–8 JSON "
    "tam sayısı, iki modda da zorunlu, satır olmasa da doğrulanır) ve moda özgü alanlar; başka alan yoktur.\n\n"
    "- `\"headway\"`: tam olarak `vehicles_column`, `headway_column`, `trips_per_hour_column`. Aralık h = C / N, "
    "saatte sefer = 60 × N / C (kesin h'den, yuvarlanmış aralıktan değil). Yeni sütun sırası: `headway_column`, "
    "`trips_per_hour_column`.\n"
    "- `\"fleet\"`: tam olarak `target_headway_column`, `fleet_column`, `actual_headway_column`. Gerekli araç "
    "N = tavan(C / H), en küçük tam sayı ≥ C / H; ondalıksız tam sayı metni. Gerçek aralık = C / N. Yeni sütun "
    "sırası: `fleet_column`, `actual_headway_column`.\n"
    "- Moda ait olmayan alan ya da eksik moda ait alan girdiyi geçersiz yapar.\n\n"
    "Hücreler: tur süresi C ve hedef aralık H ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç) ve "
    "> 0 dakika (`-0` sıfırdır); birim dönüşümü yoktur. Araç sayısı `^[1-9][0-9]{0,31}$` desenine uyan pozitif tam "
    "sayı metnidir (`\"06\"`, `\"6.0\"`, `\"+6\"`, `\" 6\"`, `\"0\"`, `\"\"` geçersiz).\n\n"
    "Hesap kesin kesirle yapılır; aralık, saatte sefer ve gerçek aralık `decimals` kesir basamağına `half_up` (tam "
    "yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok). "
    "Yazılacak değerlerden biri 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok; yalnız boşluktan oluşan "
    "ad geçerlidir). İki girdi sütunu tabloda vardır ve farklıdır; iki yeni sütun tabloda yoktur ve farklıdır. Her "
    "satır başlık genişliğindedir, her hücre JSON metnidir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar. Satırsız tablo: yalnız iki sütun adı eklenir. Yedek araç, bakım payı, talep, sinyal blok kapasitesi ve "
    "güvenlik aralığı kapsam dışıdır; beceri işletme ya da güvenlik onayı vermez.")
BASAMAK = {"type": "integer", "minimum": 0, "maximum": 8}
_SUTUNLAR_HEADWAY = ["vehicles_column", "headway_column", "trips_per_hour_column"]
_SUTUNLAR_FLEET = ["target_headway_column", "fleet_column", "actual_headway_column"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "mode", "cycle_column", "decimals"],
    "oneOf": [
        {"properties": {"mode": {"const": "headway"}}, "required": _SUTUNLAR_HEADWAY,
         "not": {"anyOf": [{"required": [a]} for a in _SUTUNLAR_FLEET]}},
        {"properties": {"mode": {"const": "fleet"}}, "required": _SUTUNLAR_FLEET,
         "not": {"anyOf": [{"required": [a]} for a in _SUTUNLAR_HEADWAY]}},
    ],
    "description": "Tablo, mod, tur süresi sütunu, kesir basamağı ve moda özgü üç sütun adı.",
    "properties": {
        "table": TABLO, "mode": {"enum": ["headway", "fleet"]}, "cycle_column": SUTUN_ADI, "decimals": BASAMAK,
        "vehicles_column": SUTUN_ADI, "headway_column": SUTUN_ADI, "trips_per_hour_column": SUTUN_ADI,
        "target_headway_column": SUTUN_ADI, "fleet_column": SUTUN_ADI, "actual_headway_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fleet-mode", "headway-mode"]
SINIRLAR = ["cycle-positive", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "target-positive", "vehicles-pattern"]
UCLAR = ["decimal-forms", "exact-ceiling", "exact-names", "half-up-tie", "independent-trips", "rounds-to-zero",
         "target-above-cycle", "untouched-columns"]
KAPSAM = {
    "headway-mode": "Dört hat, `decimals` 2: aralık C / N ve saatte sefer 60 × N / C; adı geçmeyen `note` sütunu "
                    "denetlenmez.",
    "fleet-mode": "Beş hat, `decimals` 1: araç tavan(C / H) ve gerçek aralık C / N; adı geçmeyen `vehicles` "
                  "sütunundaki `abc`, boş, `0`, `-1` denetlenmez.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9 (satırsız tabloda da) ve -1 INVALID_INPUT.",
    "cycle-positive": "Tur süresi `0.00000001` geçerli; `-0` ve boş hücre INVALID_INPUT.",
    "target-positive": "Hedef aralık `0.00000001` geçerli; `0` INVALID_INPUT.",
    "vehicles-pattern": "Araç `1` ve 32 basamaklı sayı geçerli; `0`, `06`, `6.0` ve 33 basamaklı sayı "
                        "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tur süresi kesin hesaplanır; hedef aralıkta 9 kesir basamağı "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı aralık, saatte sefer ve araç sayısı geçerli; saatte seferde 33 "
                          "basamak, yuvarlamayla 10^32'ye çıkan aralık ve tavanla 10^32'ye çıkan araç sayısı "
                          "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki modda da yalnız iki sütun adı eklenir; adı geçen sütun yine tabloda olmalı.",
    "half-up-tie": "Tam yarıda yukarı: 2.125 → 2.13, 0.125 → 0.13, 0.625 → 0.63, 5.25 → 5.3, 2.5 → 3, "
                   "0.000000015 → 0.00000002.",
    "independent-trips": "Saatte sefer kesin aralıktan: C 7, N 2, `decimals` 0 → aralık 4, sefer 17 (60 / 4 = 15 "
                         "değil); C 11, N 2 → 6 ve 11 (10 değil).",
    "exact-ceiling": "Kayan noktada şaşan bölümler kesin: 2.1 / 0.3 = 7, 2.7 / 0.3 = 9, 0.3 / 0.1 = 3; tam "
                     "sayının hemen üstü "
                     "(90.00000001 / 15) bir üst tam sayıya, hemen altı (89.99999999 / 15) 6'ya.",
    "target-above-cycle": "Hedef aralık tur süresinden büyük ya da eşit: tek araç, gerçek aralık C.",
    "decimal-forms": "`090`, `015.0`, `100.00`, `0061`, `10.000` sayısal değeriyle; hücreler olduğu gibi kalır.",
    "exact-names": "Harf duyarlı adlar (`cycle` ↔ `Cycle` ↔ `CYCLE`), yalnız boşluktan oluşan yeni sütun adı.",
    "rounds-to-zero": "Sıfıra yuvarlanan pozitif aralık `0.00` yazılır; 0.005 → `0.01`.",
    "untouched-columns": "Adı geçmeyen sütunlardaki (fleet modunda `vehicles` dahil) sayı olmayan hücreler "
                         "denetlenmez ve aynen korunur.",
}
ORNEK_GECERLI = "headway-mode"
ORNEK_GECERSIZ = "vehicles-leading-zero"
OGRETI = ("Tur süresi = araç sayısı × aralık. Araç verilince aralık C / N ve saatte sefer 60 × N / C kesin "
          "kesirden bulunur; hedef aralık verilince araç sayısı C / H'nin tavanıdır ve gerçek aralık C / N'dir. "
          "Her değer girdiden ayrı hesaplanır ve yalnız sonda bir kez `half_up` ile yuvarlanır; araç sayısı "
          "yuvarlanmaz. Tek bir kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Tur süresi–araç–aralık bağıntısı: toplu taşıma ve demiryolu işletme planlamasında genel bilinen kamu "
          "malı yöntem (aralık = tur süresi / araç; saatte sefer = 60 / aralık; gerekli araç = tavan(tur süresi / "
          "hedef aralık)), sözleşmeden. Yuvarlama: tam yarıda sıfırdan uzağa (IEEE 754-2008 roundTiesToAway, "
          "ondalık basamağa). Beklenen değerler beceri koşusundan önce elle kesir ve uzun bölmeyle bulundu; yalnız "
          "aritmetik denetimi için `fractions.Fraction` ile ayrı bir kesin hesap karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "9" * 32
E31 = "1" + "0" * 31
BEKLENEN_MD = f"""# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin kesir, sonra `decimals` basamağında kalan kısım yarıyla karşılaştırılarak `half_up`
(tam yarıda yukarı; bütün değerler pozitif) yuvarlanır. `headway`: h = C / N, sefer = 60 N / C (kesin h'den).
`fleet`: N = tavan(C / H), gerçek aralık = C / N. Kısaltmalar: N32 = 32 dokuz, E31 = 10^31 (1 ve 31 sıfır).

Varsayımlar (sözleşme açıkça söylemiyor ama sonuçlar ona dayanır):
- Sonuç ortak tablo sonucu biçimindedir: `{{"table": {{...}}}}`.
- Pozitif bir değer yuvarlanınca sıfır olursa (`0.00`, `0`) yazılır; sözleşme yalnız girdiler için > 0 ister.

Sözleşmenin sessiz kaldığı ya da kendisiyle gerilimde olduğu, vektörle ifade edilemeyen noktalar (vektör yazılmadı):
- "Gerçek aralık her zaman ≤ H'dir" kesin C / N için doğrudur, ama yuvarlanmış yazım H'yi aşabilir: H'nin
  `decimals`'tan fazla kesir basamağı varsa (ör. C = H = 9.99, `decimals` 1 → yazım 10.0 > 9.99). Sözleşme bu
  durumda yazımın kırpılıp kırpılmayacağını söylemiyor; bu yüzden yuvarlanmış gerçek aralığın H'yi aştığı vektör
  yazılmadı (bütün fleet vektörlerinde yazılan gerçek aralık ≤ H).
- `decimals` için `2.0`: sözleşme geçersiz diyor ama RFC 8785 (JCS) gösteriminde `2.0` sayısı `2` yazılır ve
  vectors.json'da girdi geçerli hâle gelir; vektörle ifade edilemiyor.
- Moda ait olmayan bir alanın `null` değerle verilmesi ayrıca anılmıyor (alan verilmiş sayılır mı); vektör yok.
- Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.

## headway-mode
Sütunlar route, period, cycle_min, buses, note; çıkış headway_min, trips_per_hour; `decimals` 2.
R1 (120, 10): h 12 → 12.00; sefer 600 / 120 = 5 → 5.00.
R2 (75, 4): h 18.75 → 18.75; sefer 240 / 75 = 3.2 → 3.20.
R3 (64, 3): h 21.333… → 21.33; sefer 180 / 64 = 2.8125 → 2.81.
R4 (45.5, 2): h 22.75 → 22.75; sefer 120 / 45.5 = 2.637362… → 2.64.
`note` hücreleri (`abc`, boş, `-`, `x`) denetlenmez.

## fleet-mode
Sütunlar route, vehicles, cycle_min, target_min; çıkış fleet, actual_min; `decimals` 1.
R1 (120, 10): 12 tam → 12; 120 / 12 = 10 → 10.0.
R2 (75, 8): 9.375 → 10; 7.5 → 7.5.
R3 (64, 12): 5.333… → 6; 10.666… → 10.7.
R4 (45.5, 20): 2.275 → 3; 15.1666… → 15.2.
R5 (10.5, 6): 1.75 → 2; 5.25 → tam yarı → 5.3.
`vehicles` sütunu fleet modunda adı geçmeyen sütundur: `abc`, boş, `0`, `-1`, `z` denetlenmez.

## decimals-range
headway, `decimals` 0, sütunlar c, n → h, t. (5, 2): h 2.5 → 3; t 24 → 24. (24, 1): h 24; t 60 / 24 = 2.5 → 3.
(90, 6): 15; 4. (10, 3): h 3.333… → 3; t 18 → 18. Nokta yazılmaz.
fleet, `decimals` 8, sütunlar c, H → n, a. (100, 15): 6.666… → 7; 100 / 7 = 14.28571428|57… → 14.28571429.
(1, 3): 0.333… → 1; 1 → 1.00000000. (10, 3): 3.333… → 4; 2.5 → 2.50000000.
(2, 0.3): 6.666… → 7; 2 / 7 = 0.28571428|57… → 0.28571429.
`decimals` 9 (satırsız tablo) ve -1 → INVALID_INPUT.

## cycle-positive
headway, `decimals` 8. (0.00000002, 1): h 0.00000002; t 60 / 0.00000002 = 3000000000 → 3000000000.00000000.
(0.00000003, 2): h 0.000000015 → 8. basamakta tam yarı → 0.00000002; t 120 / 0.00000003 = 4000000000 →
4000000000.00000000. Tur süresi `-0` ya da boş hücre → INVALID_INPUT.

## target-positive
fleet, `decimals` 8. (0.00000003, 0.00000001): 3 → 3; 0.00000001. (1, 0.00000001): 100000000 → 100000000;
0.00000001. (0.00000002, 0.00000003): 0.666… → 1; 0.00000002. Hedef `0` → INVALID_INPUT.

## vehicles-pattern
headway, `decimals` 2. (2·10^31, E31): h 2 → 2.00; t 60 E31 / (2 E31) = 30 → 30.00. (N32, N32): 1.00; 60.00.
(1, 1): 1.00; 60.00. Araç `0`, `06`, `6.0`, 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
headway, `decimals` 8. (0.12345678, 2): h 0.06172839 (tam); t 120 / 0.12345678 = 972.0000797040… →
972.00007970. (1.00000001, 1): h 1.00000001; t 60 / 1.00000001 = 59.99999940|0000006… → 59.99999940.
Hedef aralık `15.000000001` (9 kesir basamağı) → INVALID_INPUT.

## integer-digits-max
headway, `decimals` 0. (N32, 1): h N32; t 60 / N32 ≈ 6·10^-31 → 0. (60, N32): h ≈ 6·10^-31 → 0; t = N32.
(N32.4, 1): h N32.4 → N32 (0.4 < 0.5); t 0.
fleet, `decimals` 2. (N32, 1): N32; 1.00. (N32, N32): 1; N32.00.
headway (6, E31): t = 60 E31 / 6 = 10^32 (33 basamak) → INVALID_INPUT.
headway `decimals` 0 (N32.5, 1): h N32.5 → tam yarı → 10^32 (33 basamak) → INVALID_INPUT.
fleet (N32.5, 1): C / H = N32.5 → tavan 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
columns [c, n], rows []: headway (h, t) → columns [c, n, h, t]; fleet (n hedef sütunu; a, b) → [c, n, a, b];
rows []. Satırsız tabloda araç sütunu `m` tabloda yok → INVALID_INPUT.

## half-up-tie
headway, `decimals` 2. (8.5, 4): h 2.125 → 2.13; t 240 / 8.5 = 28.235294… → 28.24. (480, 1): h 480.00;
t 60 / 480 = 0.125 → 0.13. (2.5, 4): h 0.625 → 0.63; t 96 → 96.00.
Ayrıca fleet-mode R5 (5.25 → 5.3), decimals-range (2.5 → 3) ve cycle-positive (0.000000015 → 0.00000002).

## independent-trips
headway, `decimals` 0. (7, 2): h 3.5 → 4; t 120 / 7 = 17.142857… → 17 (yuvarlanmış h'den 60 / 4 = 15 olurdu).
(11, 2): h 5.5 → 6; t 120 / 11 = 10.909… → 11 (60 / 6 = 10 olurdu).

## exact-ceiling
fleet, `decimals` 2. (2.1, 0.3): 7 tam → 7; 0.3 → 0.30 (ikili kayan noktada 7.000000000000001 → tavan 8 olurdu).
(2.7, 0.3): 9 tam → 9; 0.30 (kayan noktada 9.000000000000002 → 10 olurdu). (0.3, 0.1): 3 tam → 3; 0.10.
(90, 15.0): 6 tam → 6; 15.00. (90.00000001, 15): 6.0000000006… → 7;
90.00000001 / 7 = 12.857142858… → 12.86. (89.99999999, 15): 5.999999999333… → 6; 14.999999998333… → 15.00.

## target-above-cycle
fleet, `decimals` 1. (10, 15): 0.666… → 1; 10.0. (15, 15): 1 tam → 1; 15.0. (0.5, 30): 1; 0.5.

## decimal-forms
fleet, `decimals` 2. (`090`, `015.0`): 90 / 15 = 6 → 6; 15.00. (`100.00`, `15`): 7; 14.285714… → 14.29.
(`0061`, `10.000`): 6.1 → 7; 61 / 7 = 8.714285… → 8.71. Hücreler olduğu gibi kalır.

## exact-names
headway, `decimals` 1; tablo sütunları cycle, Cycle, veh, " " (bir boşluk); `cycle_column` `Cycle`, yeni sütunlar
`CYCLE` ve "  " (iki boşluk). (30, 4): h 7.5 → 7.5; t 240 / 30 = 8 → 8.0. (50, 3): h 16.666… → 16.7;
t 180 / 50 = 3.6 → 3.6. `cycle` sütunundaki `abc` ve boş hücre denetlenmez.

## rounds-to-zero
fleet, `decimals` 2. (0.00000001, 1): 1; 0.00000001 → 0.00. (0.004, 0.001): 4 tam → 4; 0.001 → 0.00.
(0.005, 1): 1; 0.005 → tam yarı → 0.01.

## untouched-columns
fleet-mode vektöründeki `vehicles` sütunu (fleet modunda adı geçmez) ve headway-mode vektöründeki `note`
sütunu denetlenmez; exact-names'teki `cycle` sütunu da.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def HW(tablo, ondalik, c="c", n="n", h="h", t="t"):
    return {"table": tablo, "mode": "headway", "cycle_column": c, "vehicles_column": n, "headway_column": h,
            "trips_per_hour_column": t, "decimals": ondalik}


def FL(tablo, ondalik, c="c", hedef="H", n="n", a="a"):
    return {"table": tablo, "mode": "fleet", "cycle_column": c, "target_headway_column": hedef, "fleet_column": n,
            "actual_headway_column": a, "decimals": ondalik}


CN = ["c", "n"]
CNHT = ["c", "n", "h", "t"]
CH = ["c", "H"]
CHNA = ["c", "H", "n", "a"]
HAT = [["R1", "peak", "120", "10", "abc"], ["R2", "offpeak", "75", "4", ""], ["R3", "peak", "64", "3", "-"],
       ["R4", "night", "45.5", "2", "x"]]
FILO = [["R1", "abc", "120", "10"], ["R2", "", "75", "8"], ["R3", "0", "64", "12"], ["R4", "-1", "45.5", "20"],
        ["R5", "z", "10.5", "6"]]
D0 = [["5", "2"], ["24", "1"], ["90", "6"], ["10", "3"]]
D8 = [["100", "15"], ["1", "3"], ["10", "3"], ["2", "0.3"]]
CPOZ = [["0.00000002", "1"], ["0.00000003", "2"]]
HPOZ = [["0.00000003", "0.00000001"], ["1", "0.00000001"], ["0.00000002", "0.00000003"]]
ARAC = [["2" + "0" * 31, E31], [N32, N32], ["1", "1"]]
KESIR = [["0.12345678", "2"], ["1.00000001", "1"]]
TAM_H = [[N32, "1"], ["60", N32], [N32 + ".4", "1"]]
TAM_F = [[N32, "1"], [N32, N32]]
YARI = [["8.5", "4"], ["480", "1"], ["2.5", "4"]]
BAGIMSIZ = [["7", "2"], ["11", "2"]]
TAVAN = [["2.1", "0.3"], ["2.7", "0.3"], ["0.3", "0.1"], ["90", "15.0"], ["90.00000001", "15"], ["89.99999999", "15"]]
UST = [["10", "15"], ["15", "15"], ["0.5", "30"]]
YAZIM = [["090", "015.0"], ["100.00", "15"], ["0061", "10.000"]]
ADLAR = ["cycle", "Cycle", "veh", " "]
AD_SATIR = [["abc", "30", "4", "x"], ["", "50", "3", ""]]
SIFIR = [["0.00000001", "1"], ["0.004", "0.001"], ["0.005", "1"]]

VEKTORLER = [
    {"id": "headway-mode", "case": "typical", "covers": ["headway-mode", "untouched-columns"],
     "oracle": "headway-mode",
     "input": HW(T(["route", "period", "cycle_min", "buses", "note"], HAT), 2, "cycle_min", "buses", "headway_min",
                 "trips_per_hour"),
     "expected": SONUC(["route", "period", "cycle_min", "buses", "note", "headway_min", "trips_per_hour"],
                       EK(HAT, [("12.00", "5.00"), ("18.75", "3.20"), ("21.33", "2.81"), ("22.75", "2.64")]))},
    {"id": "fleet-mode", "case": "typical", "covers": ["fleet-mode", "half-up-tie", "untouched-columns"],
     "oracle": "fleet-mode",
     "input": FL(T(["route", "vehicles", "cycle_min", "target_min"], FILO), 1, "cycle_min", "target_min", "fleet",
                 "actual_min"),
     "expected": SONUC(["route", "vehicles", "cycle_min", "target_min", "fleet", "actual_min"],
                       EK(FILO, [("12", "10.0"), ("10", "7.5"), ("6", "10.7"), ("3", "15.2"), ("2", "5.3")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": HW(T(CN, D0), 0),
     "expected": SONUC(CNHT, EK(D0, [("3", "24"), ("24", "3"), ("15", "4"), ("3", "18")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": FL(T(CH, D8), 8),
     "expected": SONUC(CHNA, EK(D8, [("7", "14.28571429"), ("1", "1.00000000"), ("4", "2.50000000"),
                                     ("7", "0.28571429")]))},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": HW(T(CN, []), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": FL(T(CH, [["90", "15"]]), -1)},
    {"id": "cycle-min-positive", "case": "boundary", "covers": ["cycle-positive", "half-up-tie"],
     "oracle": "cycle-positive", "input": HW(T(CN, CPOZ), 8),
     "expected": SONUC(CNHT, EK(CPOZ, [("0.00000002", "3000000000.00000000"),
                                       ("0.00000002", "4000000000.00000000")]))},
    {"id": "cycle-negative-zero", "case": "invalid", "covers": ["cycle-positive"], "oracle": "sozlesme",
     "input": HW(T(CN, [["90", "6"], ["-0", "6"]]), 2)},
    {"id": "cycle-empty", "case": "invalid", "covers": ["cycle-positive"], "oracle": "sozlesme",
     "input": FL(T(CH, [["", "15"]]), 2)},
    {"id": "target-min-positive", "case": "boundary", "covers": ["target-positive"], "oracle": "target-positive",
     "input": FL(T(CH, HPOZ), 8),
     "expected": SONUC(CHNA, EK(HPOZ, [("3", "0.00000001"), ("100000000", "0.00000001"),
                                       ("1", "0.00000002")]))},
    {"id": "target-zero", "case": "invalid", "covers": ["target-positive"], "oracle": "sozlesme",
     "input": FL(T(CH, [["90", "15"], ["90", "0"]]), 2)},
    {"id": "vehicles-max-digits", "case": "boundary", "covers": ["vehicles-pattern"], "oracle": "vehicles-pattern",
     "input": HW(T(CN, ARAC), 2),
     "expected": SONUC(CNHT, EK(ARAC, [("2.00", "30.00"), ("1.00", "60.00"), ("1.00", "60.00")]))},
    {"id": "vehicles-zero", "case": "invalid", "covers": ["vehicles-pattern"], "oracle": "sozlesme",
     "input": HW(T(CN, [["90", "0"]]), 2)},
    {"id": "vehicles-leading-zero", "case": "invalid", "covers": ["vehicles-pattern"], "oracle": "sozlesme",
     "input": HW(T(CN, [["90", "6"], ["90", "06"]]), 2)},
    {"id": "vehicles-decimal-form", "case": "invalid", "covers": ["vehicles-pattern"], "oracle": "sozlesme",
     "input": HW(T(CN, [["90", "6.0"]]), 2)},
    {"id": "vehicles-33-digits", "case": "invalid", "covers": ["vehicles-pattern"], "oracle": "sozlesme",
     "input": HW(T(CN, [["90", "1" + "0" * 32]]), 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": HW(T(CN, KESIR), 8),
     "expected": SONUC(CNHT, EK(KESIR, [("0.06172839", "972.00007970"), ("1.00000001", "59.99999940")]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": FL(T(CH, [["90", "15.000000001"]]), 2)},
    {"id": "integer-digits-max-headway", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": HW(T(CN, TAM_H), 0),
     "expected": SONUC(CNHT, EK(TAM_H, [(N32, "0"), ("0", N32), (N32, "0")]))},
    {"id": "integer-digits-max-fleet", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": FL(T(CH, TAM_F), 2),
     "expected": SONUC(CHNA, EK(TAM_F, [(N32, "1.00"), ("1", N32 + ".00")]))},
    {"id": "trips-overflow", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HW(T(CN, [["6", E31]]), 2)},
    {"id": "headway-rounding-overflow", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": HW(T(CN, [[N32 + ".5", "1"]]), 0)},
    {"id": "fleet-ceiling-overflow", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": FL(T(CH, [[N32 + ".5", "1"]]), 2)},
    {"id": "no-rows-headway", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": HW(T(CN, []), 2), "expected": SONUC(CNHT, [])},
    {"id": "no-rows-fleet", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": FL(T(CN, []), 2, hedef="n", n="a", a="b"), "expected": SONUC(["c", "n", "a", "b"], [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": HW(T(CN, []), 2, n="m")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": HW(T(CN, YARI), 2),
     "expected": SONUC(CNHT, EK(YARI, [("2.13", "28.24"), ("480.00", "0.13"), ("0.63", "96.00")]))},
    {"id": "independent-trips", "case": "edge", "covers": ["independent-trips"], "oracle": "independent-trips",
     "input": HW(T(CN, BAGIMSIZ), 0), "expected": SONUC(CNHT, EK(BAGIMSIZ, [("4", "17"), ("6", "11")]))},
    {"id": "exact-ceiling", "case": "edge", "covers": ["exact-ceiling"], "oracle": "exact-ceiling",
     "input": FL(T(CH, TAVAN), 2),
     "expected": SONUC(CHNA, EK(TAVAN, [("7", "0.30"), ("9", "0.30"), ("3", "0.10"), ("6", "15.00"), ("7", "12.86"),
                                        ("6", "15.00")]))},
    {"id": "target-above-cycle", "case": "edge", "covers": ["target-above-cycle"], "oracle": "target-above-cycle",
     "input": FL(T(CH, UST), 1), "expected": SONUC(CHNA, EK(UST, [("1", "10.0"), ("1", "15.0"), ("1", "0.5")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": FL(T(CH, YAZIM), 2),
     "expected": SONUC(CHNA, EK(YAZIM, [("6", "15.00"), ("7", "14.29"), ("7", "8.71")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "untouched-columns"], "oracle": "exact-names",
     "input": HW(T(ADLAR, AD_SATIR), 1, "Cycle", "veh", "CYCLE", "  "),
     "expected": SONUC(ADLAR + ["CYCLE", "  "], EK(AD_SATIR, [("7.5", "8.0"), ("16.7", "3.6")]))},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["rounds-to-zero"], "oracle": "rounds-to-zero",
     "input": FL(T(CH, SIFIR), 2),
     "expected": SONUC(CHNA, EK(SIFIR, [("1", "0.00"), ("4", "0.00"), ("1", "0.01")]))},
    # mod, alan ve tablo kuralları
    {"id": "mode-case", "case": "invalid", "oracle": "sozlesme",
     "input": {**HW(T(CN, [["90", "6"]]), 2), "mode": "Headway"}},
    {"id": "foreign-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**HW(T(CN, [["90", "6"]]), 2), "fleet_column": "f"}},
    {"id": "missing-mode-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in FL(T(CH, [["90", "15"]]), 2).items() if k != "actual_headway_column"}},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": HW(T(["c"], [["6"]]), 2, "c", "c")},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": HW(T(["c", "n", "h"], [["90", "6", "x"]]), 2)},
    {"id": "same-new-columns", "case": "invalid", "oracle": "sozlesme",
     "input": FL(T(CH, [["90", "15"]]), 2, a="n")},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": HW(T(CN, [[90, "6"]]), 2)},
]
