from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "pressure-test-value"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the hydrostatic test pressure per row as max(k1*Pd*St/Sd, k2*Pd) exactly, with the two "
            "coefficients given in the request, and append it with the governing term to the shared table.")
GOVDE = (
    "Her satırda tasarım basıncı P_d, test sıcaklığındaki izin verilen gerilme S_t ve tasarım sıcaklığındaki izin "
    "verilen gerilme S_d ile hidrostatik test basıncını P_t = max(k1·P_d·S_t/S_d, k2·P_d) olarak hesaplar ve "
    "tablonun sonuna sırasıyla `test_pressure` ve `governing` sütunlarını ekler. Katsayılar `k1` ve `k2` istekte "
    "verilir, bütün satırlara aynı uygulanır; hiçbir standart katsayısı gömülü değildir. Birim dönüşümü yoktur: "
    "test basıncı P_d'nin biriminde yazılır; S_t ve S_d aynı birimde olmalıdır.\n\n"
    "Girdi: `table`, `design_pressure_column`, `test_stress_column`, `design_stress_column` (üçü tabloda var ve "
    "birbirinden farklı), `k1`, `k2` (ondalık metin, ≥ 0), `decimals` (0–8 tam sayı); yedisi zorunlu, başka alan "
    "yoktur. Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerlidir). P_d ≥ 0; S_t > 0; S_d > 0.\n\n"
    "Hesap kesin rasyoneldir: A = k1·P_d·S_t/S_d, B = k2·P_d, P_t = max(A, B). `governing`: A > B (kesin) ise "
    "`oran`, aksi halde (eşitlik dahil) `taban`; karşılaştırma yuvarlamadan önce yapılır. P_t kesin değerden "
    "`decimals` kesir basamağına yarımda sıfırdan uzağa yuvarlanır ve tam o kadar basamakla yazılır (`decimals` 0 "
    "ise nokta yok; `-0` yazılmaz). Yuvarlanmış P_t'nin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: `test_pressure` ya da `governing` (birebir ad) tabloda varsa girdi geçersizdir; adı geçmeyen "
    "sütunlar denetlenmez ve aynen taşınır; her satır başlık genişliğindedir. Satırsız tabloda da katsayılar, "
    "`decimals` ve sütun adları denetlenir, yalnız iki sütun adı eklenir. Kurala uymayan tek bir hücre ya da alan "
    "bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "design_pressure_column", "test_stress_column", "design_stress_column", "k1", "k2",
                 "decimals"],
    "description": "Ekipman tablosu, tasarım basıncı ve iki izin verilen gerilme sütununun adları, iki katsayı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "design_pressure_column": SUTUN_ADI, "test_stress_column": SUTUN_ADI,
        "design_stress_column": SUTUN_ADI,
        "k1": {"type": "string", "pattern": ONDALIK}, "k2": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["floor-disabled", "mixed-governing", "ratio-disabled"]
SINIRLAR = ["coefficient-zero", "decimals-range", "design-pressure-zero", "fraction-digits-max",
            "governing-threshold", "integer-digits-max", "no-rows", "stress-positive"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-compare", "half-up-tie", "name-exact-match",
         "negative-zero", "not-a-tie", "precision-near-half", "unchecked-columns"]
KAPSAM = {
    "mixed-governing": "k1 1.25, k2 1.43: aynı çağrıda taban (A < B), oran (A > B), P_d 0 ve tam eşitlik "
                       "satırları (sözleşme örneği 1).",
    "floor-disabled": "k2 `0`: taban kapalı; P_d > 0 iken her satır `oran`, P_d `-0` iken `taban` (sözleşme "
                      "örneği 2).",
    "ratio-disabled": "k1 `0`: oran kapalı; her satır `taban`, P_t = k2·P_d, `decimals` 0.",
    "coefficient-zero": "k1 = k2 = `0` geçerli: A = B = 0, `taban`; k1 `-1.25` ve k2 `-0.00000001` "
                        "INVALID_INPUT; JSON sayısı k1 satırsız tabloda da INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "design-pressure-zero": "P_d `0`, `-0` geçerli (`taban`, sıfır yazılır); en küçük pozitif `0.00000001`; "
                            "`-0.00000001` INVALID_INPUT.",
    "stress-positive": "S_t ve S_d `0.00000001` geçerli; S_t `0`, S_d `-0` ve S_d `-130` INVALID_INPUT.",
    "integer-digits-max": "Yuvarlanmış P_t 32 tam basamak (32 dokuz) geçerli; yuvarlamayla 10^32 ya da küçük S_d "
                          "ile 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı katsayı ve hücreler kesin çarpılır; 9 kesir basamağı k2'de ya da "
                           "S_t hücresinde INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `test_pressure`, `governing` adları eklenir; tabloda `test_pressure` "
               "varsa INVALID_INPUT.",
    "governing-threshold": "A = B tam eşitlikte `taban`; A, B'yi 10^-9 aşınca `oran`; 10^-8 altında kalınca "
                           "`taban`.",
    "exact-compare": "Karşılaştırma kesin değerlerle: yuvarlanmış P_t tabanın yuvarlanmışıyla aynı yazılsa da "
                     "A > B ise `oran`.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.005 → `1.01`; `decimals` 0'da 2.5 → `3`, 0.5 → `1`, 3.5 → `4`.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan 1.00499999 → `1.00`, 1.00500001 → `1.01`; 2/3 → `0.67`.",
    "precision-near-half": "32 basamaklı hücrelerle yarıdan 5·10^-32 uzak bölümler: kesin hesapla 0 ve 1'e "
                           "yuvarlanır; 28 basamaklı ara bölme yarıyı yanlış görürdü.",
    "negative-zero": "P_d `-0`, `-0.000` ve katsayı `-0`, `-0.0`: sonuç `0.000`, `-0` yazılmaz; girdi hücresi "
                     "aynen kalır.",
    "equal-decimal-forms": "`010.50`, `0200`, `130.0`, `01.250`, `1.4300` sayısal değeriyle kullanılır; hücreler "
                           "değişmez; tam kısmı sıfır olan sonuç `0.50`.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `1e5`, `abc` hücreleri denetlenmez, aynen taşınır.",
    "duplicate-rows": "Birebir aynı iki satır ayrı ayrı işlenir; birleştirme yok.",
    "name-exact-match": "`Governing`, `Test_Pressure`, `pd` ve `\" \"` adlı sütunlar geçerli; harf duyarlı eşleme; "
                        "`PD` tabloda yoksa INVALID_INPUT.",
}
ORNEK_GECERLI = "mixed-governing"
ORNEK_GECERSIZ = "test-stress-zero"
OGRETI = ("Test basıncı iki terimin büyüğüdür: oran terimi k1·P_d·S_t/S_d ve taban terimi k2·P_d. Katsayılar "
          "çağıranın verdiği sabitlerdir. Hesap ve karşılaştırma kesin kesirle yapılır; oran terimi ancak tabanı "
          "kesin aşarsa belirleyicidir, eşitlikte `taban` yazılır. Yalnız sonda bir kez yarımda sıfırdan uzağa "
          "yuvarlanır. Tek bir geçersiz hücre ya da alan bütün girdiyi reddeder.")
KAYNAK = ("Formül yapısı sözleşmeden: hidrostatik test basıncı = katsayı × tasarım basıncı × S_t/S_d (ABD 46 CFR "
          "Part 54, §54.10-10, kamu malı) ve iki terimin büyüğü (2014/68/AB Ek-I madde 7.4). Katsayı değerleri "
          "girdidir; vektörlerdeki 1.25 ve 1.43 yalnız örnek sayılardır. Beklenen sonuçlar beceri koşusundan önce "
          "elle kesir ve uzun bölmeyle hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "ayrı bir kesin hesap yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda A = k1·P_d·S_t/S_d (kesin kesir), B = k2·P_d, P_t = max(A, B); `governing` A > B
ise `oran`, A ≤ B ise `taban`. P_t kesin değerden `decimals` basamağına half_up yuvarlanır (kesilen kısım ≥ 1/2
birim ise yukarı) ve tam o kadar kesir basamağıyla yazılır. Çıkış sütunları girdi sütunları + `test_pressure`,
`governing`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- `decimals` `2.0` sözleşmede geçersizdir; ama vectors.json JCS ile yazıldığından JSON `2.0` değeri `2` olur ve
  girdi geçerli hâle gelir. Bu yüzden `2.0` için vektör yazılmadı; tam sayı olmayan `decimals` kuralı yalnız bu
  notla kayıtlıdır.
- Geçersiz vektörlerin her biri tek bir kuralı bozar; birden çok kural bozulduğunda hangisinin önce denetlendiği
  sözleşmede yoktur ve tek hata kodu olduğundan sınanmadı.
- Satır sayısı ya da tablo boyutu için ayrı bir sınır sözleşmede yoktur (yalnız standartın 65536 bayt girdi
  sınırı); sınanmadı.

## mixed-governing
Sözleşme örneği 1; k1 1.25, k2 1.43, d 2.
V1: A = 1.25·10·147/147 = 12.5; B = 14.3 → `14.30` taban. V2: A = 1.25·10·200/130 = 2500/130 = 19.2307… → `19.23`
oran. V3: A = 1.25·16.5·138/118 = 2846.25/118 = 24.1207…; B = 1.43·16.5 = 23.595 → `24.12` oran. V4: P_d 0 → `0.00`
taban. V5: A = 1430/125 = 11.44 = B → `11.44` taban.

## floor-disabled
Sözleşme örneği 2; k1 1.005, k2 0, d 2. a: 1.005 tam yarı → `1.01` oran. b: 1.005·2.4·3/7 = 7.236/7 = 1.03371… →
`1.03` oran. c: P_d `-0` → A = B = 0 → `0.00` taban; hücre `-0` kalır. `not` sütunu (boş, `x`, `?`) denetlenmez.

## ratio-disabled
k1 0, k2 1.5, d 0; A her satırda 0.
12 → B 18 → `18`. 7 → 10.5 → `11`. 0.3 → 0.45 → `0`. 9 → 13.5 → `14`. Hepsi `taban` (A = 0 ≤ B).

## decimals-range
d 0, k1 1.25, k2 1.43: (10,147,147) A 12.5, B 14.3 → `14` taban; (10,200,130) A 19.23… → `19` oran; (2,1,1) A 2.5,
B 2.86 → `3` taban; (2,3,2) A 3.75, B 2.86 → `4` oran (3.75 → 4).
d 8, k1 1, k2 0: 1·1/3 = 0.33333333|3… → `0.33333333`; 2/3 = 0.66666666|6… → `0.66666667`; 1/7 = 0.14285714|28… →
`0.14285714`; 10·2/1 = 20 → `20.00000000`. Hepsi oran (B = 0).
d 9 ve d -1 → INVALID_INPUT.

## coefficient-zero
k1 0, k2 0, d 2: (10,200,130) ve (5.5,1,1) → A = B = 0 → `0.00` taban.
k1 `-1.25` → INVALID_INPUT. k2 `-0.00000001` (sıfırın hemen altı) → INVALID_INPUT. Satırsız tabloda k1 JSON sayısı
1.25 → INVALID_INPUT.

## design-pressure-zero
k1 1.25, k2 1.43, d 8.
(0,100,90) → `0.00000000` taban. (-0,100,90) → `0.00000000` taban; hücre `-0` kalır.
(0.00000001,200,130): A = 1.25·10^-8·200/130 = 2.5·10^-6/130 = 1.923076…·10^-8; B = 1.43·10^-8; A > B → oran;
P_t = 0.00000001|923… → 9. basamak 9 → `0.00000002`.
(0.00000001,1,1): A = 1.25·10^-8 < B = 1.43·10^-8 → taban; 0.00000001|43 → `0.00000001`.
P_d `-0.00000001` → INVALID_INPUT.

## stress-positive
k1 1.25, k2 1.43, d 2.
(10, 0.00000001, 0.00000001): oran 1 → A 12.5 < B 14.3 → `14.30` taban.
(10, 1, 0.00000001): A = 12.5·10^8 = 1250000000 → `1250000000.00` oran.
(10, 0.00000001, 1): A = 1.25·10^-7 → `14.30` taban.
S_t `0` (ikinci satır), S_d `-0`, S_d `-130` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz, M = 32 üç (3·M = N). k1 1, k2 1, d 0.
(N,1,1): A = B = N → `N` taban. (N.49999999,1,1): A = B = N.49999999 → kesir < 1/2 → `N` taban.
(M,3,1): A = 3M = N, B = M → `N` oran.
(N.5,1,1): A = B = N.5 → half_up → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.
İlk satır (10,1,1) geçerli, ikinci (N,1,0.1): A = 10N (33 basamak) → bütün girdi INVALID_INPUT.

## fraction-digits-max
k1 1.00000001, k2 1.00000002, d 8.
(1,1,1): A = 1.00000001 < B = 1.00000002 → `1.00000002` taban.
(1,1.00000002,1): A = 1.00000001·1.00000002 = 1.0000000300000002 > B → oran; 9. basamak ve sonrası 00000002 →
`1.00000003`.
(0.00000001,3,1): A = 3.00000003·10^-8 = 0.0000000300000003; B = 1.00000002·10^-8; oran → `0.00000003`.
k2 `1.000000001` ve S_t hücresi `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örneği 4: columns [Pd, St, Sd], rows [] → columns [Pd, St, Sd, test_pressure, governing], rows [].
Satırsız tabloda `test_pressure` sütunu varsa → INVALID_INPUT.

## governing-threshold
k1 1.1, k2 1.1, d 2; A > B ancak S_t > S_d.
(10,100,100): A = B = 11 → `11.00` taban.
(10,100.00000001,100): A = 11·1.0000000001 = 11.000000001 > 11 → `11.00` oran (yuvarlanmış değerler aynı).
(10,99.99999999,100): A = 10.999999989 < 11 → `11.00` taban.

## half-up-tie
k1 1, k2 0, d 0. 2.5 → `3`; 0.5 → `1`; 7/2 = 3.5 → `4`; 1/4 = 0.25 → `0` (A > 0 = B, yazılan 0 ama `oran`).
Hepsi oran.

## not-a-tie
k1 1, k2 0, d 2. 1.00499999 → `1.00`; 1.00500001 → `1.01`; 201/200 = 1.005 tam yarı → `1.01`; 2/3 → `0.67`;
1/3 → `0.33`. Hepsi oran.

## precision-near-half
k1 1, k2 0, d 0; S_t 1, S_d = 2·10^31 (`2` ve 31 sıfır).
P_d = 10^31 − 1 (31 dokuz): A = 1/2 − 1/(2·10^31) → yarının altında → `0` oran.
P_d = 10^31 + 1: A = 1/2 + 1/(2·10^31) → `1` oran.
P_d = 10^31: A = 1/2 tam → `1` oran.
28 anlamlı basamaklı bir ara bölme ilk satırı 0.5 görüp `1` yazardı; kesin hesapla `0`.

## negative-zero
k1 `-0`, k2 `-0.0`, d 3. (-0,1,1), (-0.000,2,1), (3,1,1) → A = B = 0 → `0.000` taban; `-0.000` yazılmaz.

## equal-decimal-forms
k1 `01.250` = 1.25, k2 `1.4300` = 1.43, d 2.
E1 (010.50, 0200, 130.0): A = 1.25·10.5·200/130 = 2625/130 = 20.1923… → `20.19`; B = 15.015 → oran.
E2 (0010, 147.000, 0147): A = 12.5 < B = 14.3 → `14.30` taban.
E3 (0.35, 1, 1): A = 0.4375 < B = 0.5005 → `0.50` taban (tam kısım `0`).

## unchecked-columns
k1 1.25, k2 1.43, d 2; sütunlar id, Pd, St, Sd, not.
T-1 (10,147,147) → `14.30` taban; aynı satır yine → `14.30` taban; (10,200,130) → `19.23` oran;
(8,143,125) → A = B = 11.44 → `11.44` taban. id ve not hücreleri (boş, `1e5`, `abc`) aynen.

## name-exact-match
Sütunlar `Governing`, `pd`, `Pd`, `" "`, `Sd`, `Test_Pressure`; P_d = `Pd`, S_t = `" "`, S_d = `Sd`.
(10, 200, 130) → `19.23` oran; `pd` sütunundaki `abc` denetlenmez. design_pressure_column `PD` → tabloda yok →
INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, k1, k2, d, pd="Pd", st="St", sd="Sd"):
    return {"table": tablo, "design_pressure_column": pd, "test_stress_column": st, "design_stress_column": sd,
            "k1": k1, "k2": k2, "decimals": d}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
CIK = ["test_pressure", "governing"]
P3 = ["Pd", "St", "Sd"]
K4 = ["kap", "Pd", "St", "Sd"]
O, TB = "oran", "taban"
N = "9" * 32
M = "3" * 32
YARI_SD = "2" + "0" * 31

ORNEK1 = [["V1", "10", "147", "147"], ["V2", "10", "200", "130"], ["V3", "16.5", "138", "118"],
          ["V4", "0", "100", "90"], ["V5", "8", "143", "125"]]
ORNEK2 = [["a", "1", "100", "100", ""], ["b", "2.4", "3", "7", "x"], ["c", "-0", "5", "5", "?"]]
TABAN = [["12", "250", "250"], ["7", "100", "50"], ["0.3", "1", "1"], ["9", "180", "120"]]
D0 = [["D1", "10", "147", "147"], ["D2", "10", "200", "130"], ["D3", "2", "1", "1"], ["D4", "2", "3", "2"]]
D8 = [["1", "1", "3"], ["2", "1", "3"], ["1", "1", "7"], ["10", "2", "1"]]
SIFIRK = [["10", "200", "130"], ["5.5", "1", "1"]]
PSIFIR = [["0", "100", "90"], ["-0", "100", "90"], ["0.00000001", "200", "130"], ["0.00000001", "1", "1"]]
SMIN = [["10", "0.00000001", "0.00000001"], ["10", "1", "0.00000001"], ["10", "0.00000001", "1"]]
TAM = [[N, "1", "1"], [N + ".49999999", "1", "1"], [M, "3", "1"]]
KESIR = [["1", "1", "1"], ["1", "1.00000002", "1"], ["0.00000001", "3", "1"]]
ESIK = [["10", "100", "100"], ["10", "100.00000001", "100"], ["10", "99.99999999", "100"]]
YARI0 = [["2.5", "1", "1"], ["0.5", "1", "1"], ["7", "1", "2"], ["1", "1", "4"]]
YAKIN = [["1.00499999", "1", "1"], ["1.00500001", "1", "1"], ["201", "1", "200"], ["2", "1", "3"], ["1", "1", "3"]]
HASSAS = [["9" * 31, "1", YARI_SD], ["1" + "0" * 30 + "1", "1", YARI_SD], ["1" + "0" * 31, "1", YARI_SD]]
EKSISIFIR = [["-0", "1", "1"], ["-0.000", "2", "1"], ["3", "1", "1"]]
BICIM = [["E1", "010.50", "0200", "130.0"], ["E2", "0010", "147.000", "0147"], ["E3", "0.35", "1", "1"]]
DENETSIZ_S = ["id", "Pd", "St", "Sd", "not"]
DENETSIZ = [["T-1", "10", "147", "147", ""], ["T-1", "10", "147", "147", ""], ["", "10", "200", "130", "1e5"],
            ["x y", "8", "143", "125", "abc"]]
ADLAR = ["Governing", "pd", "Pd", " ", "Sd", "Test_Pressure"]
ADSATIR = [["oran?", "abc", "10", "200", "130", ""]]
TEMEL = [["V1", "10", "147", "147"], ["V2", "10", "200", "130"]]
TEMEL_B = lambda satirlar=TEMEL, k1="1.25", k2="1.43", d=2, **ad: B(T(K4, satirlar), k1, k2, d, **ad)  # noqa: E731

VEKTORLER = [
    # bölümler
    {"id": "mixed-governing", "case": "typical", "covers": ["governing-threshold", "mixed-governing"],
     "oracle": "mixed-governing", "input": B(T(K4, ORNEK1), "1.25", "1.43", 2),
     "expected": SONUC(K4 + CIK, EK(ORNEK1, [("14.30", TB), ("19.23", O), ("24.12", O), ("0.00", TB),
                                             ("11.44", TB)]))},
    {"id": "floor-disabled", "case": "typical", "covers": ["floor-disabled", "half-up-tie", "negative-zero",
                                                          "unchecked-columns"],
     "oracle": "floor-disabled",
     "input": B(T(["id", "p", "st", "sd", "not"], ORNEK2), "1.005", "0", 2, pd="p", st="st", sd="sd"),
     "expected": SONUC(["id", "p", "st", "sd", "not"] + CIK, EK(ORNEK2, [("1.01", O), ("1.03", O), ("0.00", TB)]))},
    {"id": "ratio-disabled", "case": "typical", "covers": ["decimals-range", "ratio-disabled"],
     "oracle": "ratio-disabled", "input": B(T(P3, TABAN), "0", "1.5", 0),
     "expected": SONUC(P3 + CIK, EK(TABAN, [("18", TB), ("11", TB), ("0", TB), ("14", TB)]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(K4, D0), "1.25", "1.43", 0),
     "expected": SONUC(K4 + CIK, EK(D0, [("14", TB), ("19", O), ("3", TB), ("4", O)]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "floor-disabled"],
     "oracle": "decimals-range", "input": B(T(P3, D8), "1", "0", 8),
     "expected": SONUC(P3 + CIK, EK(D8, [("0.33333333", O), ("0.66666667", O), ("0.14285714", O),
                                         ("20.00000000", O)]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEMEL_B(d=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEMEL_B(d=-1)},
    {"id": "coefficient-zero", "case": "boundary", "covers": ["coefficient-zero"], "oracle": "coefficient-zero",
     "input": B(T(P3, SIFIRK), "0", "0", 2),
     "expected": SONUC(P3 + CIK, EK(SIFIRK, [("0.00", TB), ("0.00", TB)]))},
    {"id": "k1-negative", "case": "invalid", "covers": ["coefficient-zero"], "oracle": "sozlesme",
     "input": TEMEL_B(k1="-1.25")},
    {"id": "k2-just-below-zero", "case": "invalid", "covers": ["coefficient-zero"], "oracle": "sozlesme",
     "input": TEMEL_B(k2="-0.00000001")},
    {"id": "k1-number-no-rows", "case": "invalid", "covers": ["coefficient-zero", "no-rows"], "oracle": "sozlesme",
     "input": B(T(P3, []), 1.25, "1.43", 2)},
    {"id": "design-pressure-zero", "case": "boundary", "covers": ["design-pressure-zero", "exact-compare",
                                                                "negative-zero"],
     "oracle": "design-pressure-zero", "input": B(T(P3, PSIFIR), "1.25", "1.43", 8),
     "expected": SONUC(P3 + CIK, EK(PSIFIR, [("0.00000000", TB), ("0.00000000", TB), ("0.00000002", O),
                                             ("0.00000001", TB)]))},
    {"id": "design-pressure-just-below-zero", "case": "invalid", "covers": ["design-pressure-zero"],
     "oracle": "sozlesme", "input": TEMEL_B([["V1", "10", "147", "147"], ["V2", "-0.00000001", "200", "130"]])},
    {"id": "stress-minimum", "case": "boundary", "covers": ["stress-positive"], "oracle": "stress-positive",
     "input": B(T(P3, SMIN), "1.25", "1.43", 2),
     "expected": SONUC(P3 + CIK, EK(SMIN, [("14.30", TB), ("1250000000.00", O), ("14.30", TB)]))},
    {"id": "test-stress-zero", "case": "invalid", "covers": ["stress-positive"], "oracle": "sozlesme",
     "input": TEMEL_B([["V1", "10", "147", "147"], ["V2", "10", "0", "130"]])},
    {"id": "design-stress-negative-zero", "case": "invalid", "covers": ["stress-positive"], "oracle": "sozlesme",
     "input": TEMEL_B([["V1", "10", "147", "-0"]])},
    {"id": "design-stress-negative", "case": "invalid", "covers": ["stress-positive"], "oracle": "sozlesme",
     "input": TEMEL_B([["V1", "10", "200", "-130"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(P3, TAM), "1", "1", 0),
     "expected": SONUC(P3 + CIK, EK(TAM, [(N, TB), (N, TB), (N, O)]))},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(P3, [[N + ".5", "1", "1"]]), "1", "1", 0)},
    {"id": "integer-digits-over-small-sd", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(P3, [["10", "1", "1"], [N, "1", "0.1"]]), "1", "1", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["exact-compare", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(P3, KESIR), "1.00000001", "1.00000002", 8),
     "expected": SONUC(P3 + CIK, EK(KESIR, [("1.00000002", TB), ("1.00000003", O), ("0.00000003", O)]))},
    {"id": "fraction-digits-over-k2", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEMEL_B(k2="1.000000001")},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEMEL_B([["V1", "10", "1.000000001", "1"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(P3, []), "1.25", "1.43", 2), "expected": SONUC(P3 + CIK, [])},
    {"id": "no-rows-output-name-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(P3 + ["test_pressure"], []), "1.25", "1.43", 2)},
    {"id": "governing-threshold", "case": "boundary", "covers": ["exact-compare", "governing-threshold"],
     "oracle": "governing-threshold", "input": B(T(P3, ESIK), "1.1", "1.1", 2),
     "expected": SONUC(P3 + CIK, EK(ESIK, [("11.00", TB), ("11.00", O), ("11.00", TB)]))},
    # uçlar
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie", "input": B(T(P3, YARI0), "1", "0", 0),
     "expected": SONUC(P3 + CIK, EK(YARI0, [("3", O), ("1", O), ("4", O), ("0", O)]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(P3, YAKIN), "1", "0", 2),
     "expected": SONUC(P3 + CIK, EK(YAKIN, [("1.00", O), ("1.01", O), ("1.01", O), ("0.67", O), ("0.33", O)]))},
    {"id": "precision-near-half", "case": "edge", "covers": ["integer-digits-max", "precision-near-half"],
     "oracle": "precision-near-half", "input": B(T(P3, HASSAS), "1", "0", 0),
     "expected": SONUC(P3 + CIK, EK(HASSAS, [("0", O), ("1", O), ("1", O)]))},
    {"id": "negative-zero", "case": "edge", "covers": ["coefficient-zero", "negative-zero"], "oracle": "negative-zero",
     "input": B(T(P3, EKSISIFIR), "-0", "-0.0", 3),
     "expected": SONUC(P3 + CIK, EK(EKSISIFIR, [("0.000", TB), ("0.000", TB), ("0.000", TB)]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(K4, BICIM), "01.250", "1.4300", 2),
     "expected": SONUC(K4 + CIK, EK(BICIM, [("20.19", O), ("14.30", TB), ("0.50", TB)]))},
    {"id": "unchecked-columns", "case": "edge", "covers": ["duplicate-rows", "unchecked-columns"],
     "oracle": "unchecked-columns", "input": B(T(DENETSIZ_S, DENETSIZ), "1.25", "1.43", 2),
     "expected": SONUC(DENETSIZ_S + CIK, EK(DENETSIZ, [("14.30", TB), ("14.30", TB), ("19.23", O),
                                                       ("11.44", TB)]))},
    {"id": "name-exact-match", "case": "edge", "covers": ["name-exact-match"], "oracle": "name-exact-match",
     "input": B(T(ADLAR, ADSATIR), "1.25", "1.43", 2, st=" "),
     "expected": SONUC(ADLAR + CIK, EK(ADSATIR, [("19.23", O)]))},
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["name-exact-match"], "oracle": "sozlesme",
     "input": B(T(ADLAR, ADSATIR), "1.25", "1.43", 2, pd="PD", st=" ")},
    # önkoşullar ve şema
    {"id": "pressure-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": TEMEL_B([["V1", "10", "147", "147"], ["V2", "", "200", "130"]])},
    {"id": "pressure-padded-cell", "case": "invalid", "oracle": "sozlesme",
     "input": TEMEL_B([["V1", " 10", "147", "147"]])},
    {"id": "same-stress-column", "case": "invalid", "oracle": "sozlesme", "input": TEMEL_B(st="St", sd="St")},
    {"id": "governing-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(K4 + ["governing"], [r + ["x"] for r in TEMEL]), "1.25", "1.43", 2)},
    {"id": "missing-k2", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in TEMEL_B().items() if k != "k2"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**TEMEL_B(), "unit": "bar"}},
]
