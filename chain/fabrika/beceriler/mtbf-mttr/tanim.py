from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "mtbf-mttr"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute MTBF, MTTR and inherent availability per unit row from total uptime, failure count and total "
            "repair time, exactly, as three new columns. Use it for equipment reliability and maintenance reports.")
GOVDE = (
    "Her satırda (bir birim: makine, ekipman) toplam çalışma süresi U, arıza sayısı n ve toplam onarım süresi R'den "
    "MTBF, MTTR ve içsel kullanılabilirliği (Ai) hesaplar; `mtbf`, `mttr` ve `availability` sütunlarını bu sırayla "
    "tablonun sonuna ekler. Girdi sütunları, hücreleri ve satır sırası değişmez; satırlar bağımsızdır (aynı makine "
    "kimliği iki kez gelirse ikisi ayrı hesaplanır). Kaynak: MIL-HDBK-338B tanımları.\n\n"
    "Girdi: `table`, `uptime_column`, `failures_column`, `repair_column` (üç ad birbirinden farklı), `decimals` ve "
    "`availability_decimals` (JSON tam sayısı 0–8, satır olmasa da doğrulanır); beş alanın hepsi zorunlu, başka "
    "alan yoktur.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). U > 0 (`0`, `-0` "
    "geçersiz); n tam sayı değerli ve ≥ 0 (`3.0` = 3, `3.5` ve `-1` geçersiz); R ≥ 0; n = 0 ise R = 0 olmalıdır.\n"
    "- n ≥ 1: MTBF = U / n, MTTR = R / n, Ai = U / (U + R) (yuvarlanmamış kesin değerlerden). Kesin kesir; kayan "
    "nokta ve ara yuvarlama yok.\n"
    "- n = 0: üç çıkış hücresi boş metin `\"\"`; satır geçersiz sayılmaz.\n"
    "- `mtbf` ve `mttr` `decimals`, `availability` `availability_decimals` kesir basamağına `half_up` (tam yarıda "
    "sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (0 ise nokta yok); üs yok, `-0` yazılmaz. "
    "Ai oran olarak yazılır (yüzde değil).\n"
    "- Yuvarlanmış `mtbf` ya da `mttr`'nin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32 dahil) girdi "
    "geçersizdir.\n"
    "- Süreler aynı birimdedir; birim dönüştürülmez.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; `mtbf`, `mttr` ve "
    "`availability` tabloda yoktur (ad eşleşmesi birebir, harf duyarlı). Adı geçmeyen sütunlar denetlenmez. Adı "
    "geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız üç "
    "sütun adı eklenir.")
ONDALIK_SAYISI = {"type": "integer", "minimum": 0, "maximum": 8}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "uptime_column", "failures_column", "repair_column", "decimals", "availability_decimals"],
    "description": "Birim tablosu, toplam çalışma süresi, arıza sayısı ve toplam onarım süresi sütunlarının adları, "
                   "MTBF/MTTR ve kullanılabilirlik kesir basamakları.",
    "properties": {
        "table": TABLO, "uptime_column": SUTUN_ADI, "failures_column": SUTUN_ADI, "repair_column": SUTUN_ADI,
        "decimals": ONDALIK_SAYISI, "availability_decimals": ONDALIK_SAYISI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["failures-present", "zero-failures"]
SINIRLAR = ["availability-decimals-range", "decimals-range", "failures-integer", "fraction-digits-max",
            "integer-digits-max", "no-rows", "repair-nonnegative", "uptime-positive", "zero-failures-repair"]
UCLAR = ["availability-extremes", "decimal-forms", "exact-names", "from-exact-values", "half-up-tie",
         "independent-rows", "negative-zero", "repair-zero"]
KAPSAM = {
    "failures-present": "Arızalı birimler: MTBF = U/n, MTTR = R/n, Ai = U/(U+R) (sözleşme Örnek 1 ve 2).",
    "zero-failures": "Arızasız birim (n = 0, R = 0): üç çıkış hücresi boş metin; satır geçerli.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "availability-decimals-range": "`availability_decimals` 0 ve 8 geçerli; 9 ve -1 (satırsız tabloda da) "
                                   "INVALID_INPUT.",
    "uptime-positive": "U 0.00000001 geçerli; `0`, `-0` (arızasız satırda da) INVALID_INPUT.",
    "failures-integer": "n `1`, `3.0`, `03`, `3.00000000`, `100000000` geçerli; `2.5`, `1.00000001`, `-1` "
                        "INVALID_INPUT.",
    "repair-nonnegative": "R 0.00000001 geçerli; -0.00000001 INVALID_INPUT.",
    "zero-failures-repair": "n = 0 iken R `0` ya da `-0` geçerli; R 0.00000001 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı MTBF ve MTTR geçerli; yuvarlamayla 10^32 (MTBF ya da MTTR) "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı; `availability_decimals` 9 yine INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: MTBF 0.125 → `0.13`, MTTR 0.005 → `0.01`, Ai 0.125 → `0.13`, "
                   "0.9875 → `0.99`, 0.5 → `1`; yarının hemen altı aşağı.",
    "from-exact-values": "Ai yazılan MTBF ve MTTR'den değil kesin değerlerden: `3`/`0` yazılır ama Ai `0.909`; "
                         "`3`/`2` yazılır ama Ai `0.625`.",
    "availability-extremes": "Ai sıfıra çok yakın → `0.00000000`; bire çok yakın → `1.00000000`.",
    "repair-zero": "R = 0: MTTR `0.00`, Ai tam 1 (`1.000`).",
    "negative-zero": "n `-0` sıfır arıza sayılır (boş hücreler); R `-0`: MTTR `0.00`, `-0.00` değil.",
    "decimal-forms": "`2.0`, `3.0`, `03`, `3.00000000` gibi yazımlar sayısal değeriyle; hücreler olduğu gibi.",
    "independent-rows": "Aynı makine kimliğiyle iki satır ayrı ayrı hesaplanır, birleştirilmez.",
    "exact-names": "Ad eşleşmesi birebir: tablodaki `MTBF` sorun değil; `\" \"` adı geçerli; adı geçmeyen "
                   "sütunlardaki boş ve `1e2` hücreler denetlenmez.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "uptime-zero"
OGRETI = ("MTBF toplam çalışma süresinin arıza sayısına, MTTR toplam onarım süresinin arıza sayısına bölümüdür; "
          "içsel kullanılabilirlik MTBF / (MTBF + MTTR) = U / (U + R)'dir ve yuvarlanmamış değerlerden hesaplanır. "
          "Arızası olmayan birimde üç değer tanımsızdır ve boş yazılır. Her sonuç sonda bir kez yarımda sıfırdan "
          "uzağa yuvarlanır.")
KAYNAK = ("Tanımlar: MIL-HDBK-338B, Electronic Reliability Design Handbook (ABD Savunma Bakanlığı, kamu malı): "
          "MTBF = toplam çalışma süresi / arıza sayısı, MTTR = toplam onarım süresi / onarım sayısı, içsel "
          "kullanılabilirlik Ai = MTBF / (MTBF + MTTR). Ağsız ortamda belge metni yeniden doğrulanamadığından bölüm "
          "numarası verilmedi. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi "
          "için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: n ≥ 1 ise MTBF = U / n, MTTR = R / n, Ai = U / (U + R) kesin kesir; üçü birbirinden bağımsız bir
kez yarımda sıfırdan uzağa yuvarlanır (`mtbf`, `mttr` → `decimals`; `availability` → `availability_decimals`).
n = 0 ise üç hücre `""`. Sonuç `{"table": {...}}`: girdi sütunları aynen, sonda `mtbf`, `mttr`, `availability`.
N = 99999999999999999999999999999999 (32 dokuz).

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- `-0.0`, `-0.00` gibi `-0` dışındaki eksi sıfır yazımları ayrıca anılmıyor; vektörlerde yalnız `-0` var.
- `decimals` ya da `availability_decimals` `2.0`: sözleşmede geçersiz, ama RFC 8785 (JCS) gösteriminde `2`
  yazıldığından vektörde ifade edilemiyor. Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade
  edilemiyor.
- Hata koşulları arasında öncelik yok; her geçersiz vektörde tek bir kural bozuldu.

## contract-example-1
Sözleşme Örnek 1, `decimals` 2, `availability_decimals` 4. M1: 1000 / 4 = 250 → 250.00; 20 / 4 = 5 → 5.00;
1000 / 1020 = 0.980392… → 0.9804. M2: 500 / 3 = 166.666… → 166.67; 7 / 3 = 2.333… → 2.33; 500 / 507 = 0.986193…
→ 0.9862. M3: n 0, R 0 → üç hücre boş.

## contract-example-2
Sözleşme Örnek 2, `decimals` 1, `availability_decimals` 3. P-1: 10.5 / 2 = 5.25 → tam yarı → 5.3; 0.25 / 2 =
0.125 → 0.1; 10.5 / 10.75 = 0.976744… → 0.977. P-2: n `2.0` = 2; 8 / 2 = 4 → 4.0; 0 → 0.0; 8 / 8 = 1 → 1.000.

## zero-failures
`decimals` 2, `availability_decimals` 4. K1 (168, 0, 0), K2 (0.5, `0.0`, 0), K3 (24, `-0`, `-0`): hepsinde n = 0 ve
R = 0 → üç hücre boş. U > 0 her satırda sağlanıyor.

## decimals-range
`decimals` 0, `availability_decimals` 0 (nokta yazılmaz):
A (1000, 4, 20): 250 → 250; 5 → 5; 1000 / 1020 = 0.98 → 1.
B (1, 1, 3): 1; 3; 1 / 4 = 0.25 → 0.
C (7, 2, 1): 3.5 → tam yarı → 4; 0.5 → tam yarı → 1; 7 / 8 = 0.875 → 1.
D (1, 1, 1): 1; 1; 1 / 2 = 0.5 → tam yarı → 1.
`decimals` 8, `availability_decimals` 8:
(1, 3, 1): 1 / 3 → 0.33333333; 1 / 3 → 0.33333333; 1 / 2 → 0.50000000.
(2, 3, 1): 2 / 3 = 0.66666666|66… → 0.66666667; 0.33333333; 2 / 3 → 0.66666667.
(1000, 7, 3): 1000 / 7 = 142.85714285|714… → 142.85714286; 3 / 7 = 0.42857142|857… → 0.42857143;
1000 / 1003 = 0.99700897|308… → 0.99700897.
`decimals` 9 ya da -1 ya da `"2"`, `availability_decimals` 9 ya da -1 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: satırsız tablo → columns makine, U, n, R, mtbf, mttr, availability; rows []. Satırsız tabloda
`availability_decimals` 9 → INVALID_INPUT.

## uptime-positive
`decimals` 8, `availability_decimals` 4. (0.00000001, 1, 0): MTBF 0.00000001; MTTR 0 → 0.00000000; Ai 1 → 1.0000.
(0.00000001, 2, 0.00000001): MTBF 0.000000005 → tam yarı → 0.00000001; MTTR 0.000000005 → 0.00000001;
Ai 0.00000001 / 0.00000002 = 0.5 → 0.5000.
U `0` (arızalı satırda), U `-0`, U `0` arızasız (n 0, R 0) satırda → INVALID_INPUT.

## failures-integer
`decimals` 2, `availability_decimals` 4. (10, 1, 2): 10.00; 2.00; 10 / 12 = 0.83333… → 0.8333.
(9, `3.0`, 1.5), (9, `03`, 1.5), (9, `3.00000000`, 1.5): n = 3; 3.00; 0.50; 9 / 10.5 = 0.857142… → 0.8571.
(1, 100000000, 0): 1 / 10^8 = 0.00000001 → 0.00; 0.00; 1 / 1 → 1.0000.
n `2.5`, `1.00000001`, `-1` → INVALID_INPUT.

## repair-nonnegative
`decimals` 8, `availability_decimals` 8. (100, 1, 0.00000001): 100.00000000; 0.00000001;
100 / 100.00000001 = 0.9999999999… (1'den farkı yaklaşık 10^-10) → 1.00000000.
R -0.00000001 → INVALID_INPUT. n 0 iken R 0.00000001 → INVALID_INPUT.

## integer-digits-max
`decimals` 0, `availability_decimals` 4. (N, 1, N): MTBF N; MTTR N; Ai N / 2N = 0.5 → 0.5000. (N.4, 1, 0): N.4 →
N (0.4 < 0.5); 0; 1 → 1.0000.
`decimals` 8: (N.99999999, 1, 0): N.99999999 (yuvarlama yok); 0.00000000; 1.0000.
(N.5, 1, 0) `decimals` 0: MTBF N.5 → N + 1 = 10^32 (33 basamak) → INVALID_INPUT.
(1, 1, N.99999999) `decimals` 7: MTTR → 10^32 → INVALID_INPUT. U `1.123456789` (9 kesir basamağı) → INVALID_INPUT.

## from-exact-values
`decimals` 0, `availability_decimals` 3. (10, 3, 1): 10 / 3 = 3.33… → 3; 1 / 3 → 0; Ai 10 / 11 = 0.909090… → 0.909
(yazılan değerlerden 3 / 3 = 1.000 çıkardı). (5, 2, 3): 2.5 → 3; 1.5 → 2; Ai 5 / 8 = 0.625 → 0.625 (yazılan
değerlerden 3 / 5 = 0.600 çıkardı).

## half-up-tie
`decimals` 2, `availability_decimals` 2. (0.25, 2, 0.01): 0.125 → 0.13; 0.005 → 0.01; 0.25 / 0.26 = 0.961538… →
0.96. (1, 1, 7): 1.00; 7.00; 1 / 8 = 0.125 → 0.13. (79, 1, 1): 79.00; 1.00; 79 / 80 = 0.9875 → 0.99.
(0.12499999, 1, 0): 0.12 (yarının altı); 0.00; 1.00.

## availability-extremes
`decimals` 0, `availability_decimals` 8. (0.00000001, 1, N): MTBF 0.00000001 → 0; MTTR N; Ai = 10^-8 / (N + 10^-8)
≈ 10^-40 → 0.00000000. (N, 1, 0.00000001): N; 0.00000001 → 0; Ai = N / (N + 10^-8) = 1 − (yaklaşık 10^-40) →
1.00000000.

## negative-zero
`decimals` 2, `availability_decimals` 4. (6, 2, `-0`): 3.00; R = 0 → 0.00 (`-0.00` değil); Ai 1 → 1.0000.
(6, `-0`, `-0`) ve (6, `-0`, 0): n = 0, R = 0 → üç hücre boş.

## exact-names
Sütunlar makine, MTBF, " ", n, R, not; `uptime_column` " ". `decimals` 2, `availability_decimals` 4. Tablodaki
`MTBF` (büyük harf) `mtbf` ile çakışmaz; makine, MTBF ve not hücreleri (boş, `eski`, `x`, `1e2`) denetlenmez.
M1 iki kez (100, 2, 1): 50.00; 0.50; 100 / 101 = 0.990099… → 0.9901, iki satır ayrı ayrı.
Adsız satır (50, 1, 0.5): 50.00; 0.50; 50 / 50.5 = 0.990099… → 0.9901.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def G(tablo, ondalik=2, kullanilabilirlik=4, u="U", n="n", r="R"):
    return {"table": tablo, "uptime_column": u, "failures_column": n, "repair_column": r, "decimals": ondalik,
            "availability_decimals": kullanilabilirlik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["mtbf", "mttr", "availability"]
BOS = ["", "", ""]
N = "9" * 32
UNR = ["U", "n", "R"]
UNR_Y = UNR + YENI
O1_SUT = ["makine", "calisma_saat", "ariza_adet", "onarim_saat"]
O1 = [["M1", "1000", "4", "20"], ["M2", "500", "3", "7"], ["M3", "720", "0", "0"]]
O1G = lambda satirlar=O1, ondalik=2, kullanilabilirlik=4, u="calisma_saat", r="onarim_saat": G(  # noqa: E731
    T(O1_SUT, satirlar), ondalik, kullanilabilirlik, u, "ariza_adet", r)
O2 = [["P-1", "10.5", "2", "0.25"], ["P-2", "8", "2.0", "0"]]
SIFIR = [["K1", "168", "0", "0"], ["K2", "0.5", "0.0", "0"], ["K3", "24", "-0", "-0"]]
ON0 = [["1000", "4", "20"], ["1", "1", "3"], ["7", "2", "1"], ["1", "1", "1"]]
ON8 = [["1", "3", "1"], ["2", "3", "1"], ["1000", "7", "3"]]
TAM = [["10", "1", "2"], ["9", "3.0", "1.5"], ["9", "03", "1.5"], ["9", "3.00000000", "1.5"], ["1", "100000000", "0"]]
YARI = [["0.25", "2", "0.01"], ["1", "1", "7"], ["79", "1", "1"], ["0.12499999", "1", "0"]]
ADLAR_SUT = ["makine", "MTBF", " ", "n", "R", "not"]
ADLAR = [["M1", "eski", "100", "2", "1", ""], ["M1", "eski", "100", "2", "1", "x"], ["", "", "50", "1", "0.5", "1e2"]]
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["failures-present", "zero-failures",
                                                                "zero-failures-repair"],
     "oracle": "contract-example-1", "input": O1G(),
     "expected": SONUC(O1_SUT + YENI, EK(O1, [["250.00", "5.00", "0.9804"], ["166.67", "2.33", "0.9862"], BOS]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["decimal-forms", "failures-present", "half-up-tie",
                                                                "repair-zero"],
     "oracle": "contract-example-2", "input": G(T(["ekipman", "U", "n", "R"], O2), 1, 3),
     "expected": SONUC(["ekipman"] + UNR_Y, EK(O2, [["5.3", "0.1", "0.977"], ["4.0", "0.0", "1.000"]]))},
    {"id": "zero-failures", "case": "typical", "covers": ["negative-zero", "zero-failures", "zero-failures-repair"],
     "oracle": "zero-failures", "input": G(T(["makine"] + UNR, SIFIR)),
     "expected": SONUC(["makine"] + UNR_Y, EK(SIFIR, [BOS, BOS, BOS]))},
    # sınırlar: kesir basamakları
    {"id": "decimals-zero", "case": "boundary", "covers": ["availability-decimals-range", "decimals-range",
                                                            "half-up-tie"],
     "oracle": "decimals-range", "input": G(T(UNR, ON0), 0, 0),
     "expected": SONUC(UNR_Y, EK(ON0, [["250", "5", "1"], ["1", "3", "0"], ["4", "1", "1"], ["1", "1", "1"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["availability-decimals-range", "decimals-range"],
     "oracle": "decimals-range", "input": G(T(UNR, ON8), 8, 8),
     "expected": SONUC(UNR_Y, EK(ON8, [["0.33333333", "0.33333333", "0.50000000"],
                                       ["0.66666667", "0.33333333", "0.66666667"],
                                       ["142.85714286", "0.42857143", "0.99700897"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1G(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1G(ondalik=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1G(ondalik="2")},
    {"id": "availability-decimals-nine", "case": "invalid", "covers": ["availability-decimals-range"],
     "oracle": "sozlesme", "input": O1G(kullanilabilirlik=9)},
    {"id": "availability-decimals-negative", "case": "invalid", "covers": ["availability-decimals-range"],
     "oracle": "sozlesme", "input": O1G(kullanilabilirlik=-1)},
    # sınırlar: satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G(T(["makine"] + UNR, [])), "expected": SONUC(["makine"] + UNR_Y, [])},
    {"id": "no-rows-availability-decimals-nine", "case": "invalid",
     "covers": ["availability-decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": G(T(["makine"] + UNR, []), 2, 9)},
    # sınırlar: çalışma süresi
    {"id": "uptime-smallest", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie", "uptime-positive"],
     "oracle": "uptime-positive",
     "input": G(T(UNR, [["0.00000001", "1", "0"], ["0.00000001", "2", "0.00000001"]]), 8, 4),
     "expected": SONUC(UNR_Y, [["0.00000001", "1", "0", "0.00000001", "0.00000000", "1.0000"],
                               ["0.00000001", "2", "0.00000001", "0.00000001", "0.00000001", "0.5000"]])},
    {"id": "uptime-zero", "case": "invalid", "covers": ["uptime-positive"], "oracle": "sozlesme",
     "input": O1G([["M1", "1000", "4", "20"], ["M2", "0", "3", "7"], ["M3", "720", "0", "0"]])},
    {"id": "uptime-negative-zero", "case": "invalid", "covers": ["uptime-positive"], "oracle": "sozlesme",
     "input": G(T(UNR, [["-0", "1", "0"]]))},
    {"id": "uptime-zero-no-failures", "case": "invalid", "covers": ["uptime-positive"], "oracle": "sozlesme",
     "input": G(T(UNR, [["0", "0", "0"]]))},
    # sınırlar: arıza sayısı
    {"id": "failures-integer", "case": "boundary", "covers": ["decimal-forms", "failures-integer"],
     "oracle": "failures-integer", "input": G(T(UNR, TAM)),
     "expected": SONUC(UNR_Y, EK(TAM, [["10.00", "2.00", "0.8333"]] + [["3.00", "0.50", "0.8571"]] * 3
                                  + [["0.00", "0.00", "1.0000"]]))},
    {"id": "failures-fraction", "case": "invalid", "covers": ["failures-integer"], "oracle": "sozlesme",
     "input": O1G([["M1", "1000", "2.5", "20"], ["M2", "500", "3", "7"]])},
    {"id": "failures-near-integer", "case": "invalid", "covers": ["failures-integer"], "oracle": "sozlesme",
     "input": G(T(UNR, [["10", "1.00000001", "2"]]))},
    {"id": "failures-negative", "case": "invalid", "covers": ["failures-integer"], "oracle": "sozlesme",
     "input": O1G([["M1", "1000", "-1", "20"], ["M2", "500", "3", "7"]])},
    # sınırlar: onarım süresi
    {"id": "repair-smallest", "case": "boundary", "covers": ["fraction-digits-max", "repair-nonnegative"],
     "oracle": "repair-nonnegative", "input": G(T(UNR, [["100", "1", "0.00000001"]]), 8, 8),
     "expected": SONUC(UNR_Y, [["100", "1", "0.00000001", "100.00000000", "0.00000001", "1.00000000"]])},
    {"id": "repair-negative", "case": "invalid", "covers": ["repair-nonnegative"], "oracle": "sozlesme",
     "input": G(T(UNR, [["100", "1", "-0.00000001"]]))},
    {"id": "zero-failures-with-repair", "case": "invalid", "covers": ["zero-failures-repair"], "oracle": "sozlesme",
     "input": O1G([["M1", "1000", "4", "20"], ["M2", "500", "3", "7"], ["M3", "720", "0", "0.00000001"]])},
    # sınırlar: büyüklük ve kesir basamağı
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": G(T(UNR, [[N, "1", N], [N + ".4", "1", "0"]]), 0, 4),
     "expected": SONUC(UNR_Y, [[N, "1", N, N, N, "0.5000"], [N + ".4", "1", "0", N, "0", "1.0000"]])},
    {"id": "integer-digits-max-fraction", "case": "boundary", "covers": ["fraction-digits-max", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": G(T(UNR, [[N + ".99999999", "1", "0"]]), 8, 4),
     "expected": SONUC(UNR_Y, [[N + ".99999999", "1", "0", N + ".99999999", "0.00000000", "1.0000"]])},
    {"id": "mtbf-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(UNR, [[N + ".5", "1", "0"]]), 0, 4)},
    {"id": "mttr-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(UNR, [["1", "1", N + ".99999999"]]), 7, 4)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(T(UNR, [["1.123456789", "1", "0"]]))},
    # uçlar
    {"id": "from-exact-values", "case": "edge", "covers": ["from-exact-values"], "oracle": "from-exact-values",
     "input": G(T(UNR, [["10", "3", "1"], ["5", "2", "3"]]), 0, 3),
     "expected": SONUC(UNR_Y, [["10", "3", "1", "3", "0", "0.909"], ["5", "2", "3", "3", "2", "0.625"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": G(T(UNR, YARI), 2, 2),
     "expected": SONUC(UNR_Y, EK(YARI, [["0.13", "0.01", "0.96"], ["1.00", "7.00", "0.13"], ["79.00", "1.00", "0.99"],
                                        ["0.12", "0.00", "1.00"]]))},
    {"id": "availability-extremes", "case": "edge", "covers": ["availability-extremes"],
     "oracle": "availability-extremes",
     "input": G(T(UNR, [["0.00000001", "1", N], [N, "1", "0.00000001"]]), 0, 8),
     "expected": SONUC(UNR_Y, [["0.00000001", "1", N, "0", N, "0.00000000"],
                               [N, "1", "0.00000001", N, "0", "1.00000000"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero", "repair-zero"], "oracle": "negative-zero",
     "input": G(T(UNR, [["6", "2", "-0"], ["6", "-0", "-0"], ["6", "-0", "0"]])),
     "expected": SONUC(UNR_Y, [["6", "2", "-0", "3.00", "0.00", "1.0000"], ["6", "-0", "-0"] + BOS,
                               ["6", "-0", "0"] + BOS])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "independent-rows"], "oracle": "exact-names",
     "input": G(T(ADLAR_SUT, ADLAR), u=" "),
     "expected": SONUC(ADLAR_SUT + YENI, EK(ADLAR, [["50.00", "0.50", "0.9901"]] * 3))},
    # önkoşullar ve şema
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": G(T(["makine", "mtbf"] + UNR, [["M1", "", "1000", "4", "20"]]))},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme", "input": O1G(r="calisma_saat")},
    {"id": "uptime-empty-cell", "case": "invalid", "covers": ["uptime-positive"], "oracle": "sozlesme",
     "input": O1G([["M1", "", "4", "20"], ["M2", "500", "3", "7"]])},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(UNR, [["10", "1", "2"]])), "failures_column": "ariza"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G(T(UNR, [["10", "1", "2"]])).items() if k != "availability_decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**G(T(UNR, [["10", "1", "2"]])), "unit": "h"}},
]
