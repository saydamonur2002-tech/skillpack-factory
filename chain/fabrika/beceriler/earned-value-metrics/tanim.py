from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "earned-value-metrics"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute earned value metrics CV, SV, CPI, SPI, EAC = BAC / CPI and VAC per row from cumulative PV, EV, "
            "AC and BAC, exactly, and append them as six new columns. Use it for project cost and schedule control.")
GOVDE = (
    "Her satırda (kontrol hesabı, iş paketi ya da dönem) planlanan değer PV, kazanılmış değer EV, gerçekleşen "
    "maliyet AC ve tamamlanmadaki bütçe BAC'tan `cv`, `sv`, `cpi`, `spi`, `eac`, `vac` hesaplar ve bu altı sütunu "
    "sırasıyla tablonun sonuna ekler. Kaynak: ABD GAO Cost Estimating and Assessment Guide (GAO-20-195G), "
    "kazanılmış değer tanımları. EAC varyantlarından yalnız EAC = BAC / CPI kullanılır.\n\n"
    "Girdi: `table`, `pv_column`, `ev_column`, `ac_column`, `bac` (`{\"column\": ad}` ya da "
    "`{\"constant\": ondalık metin}`, tam olarak biri), `amount_decimals` ve `index_decimals` (0–8 JSON tam "
    "sayısı); hepsi zorunlu, başka alan yok. Değerler aynı birimde ve kümülatiftir; birim dönüşümü ya da dönem "
    "toplama yapılmaz.\n\n"
    "- Formüller (kesin kesir aritmetiği): `cv` = EV − AC; `sv` = EV − PV; `cpi` = EV / AC; `spi` = EV / PV; "
    "`eac` = BAC × AC / EV (yuvarlanmamış CPI ile); `vac` = BAC − EAC (yuvarlanmamış EAC ile).\n"
    "- Sıfır payda hata değildir: AC = 0 ise `cpi` boş metin; PV = 0 ise `spi` boş metin; AC = 0 ya da EV = 0 "
    "ise `eac` ve `vac` boş metin. `cv`, `sv` her zaman hesaplanır. EV = 0 iken (payda pozitifse) `cpi`, `spi` "
    "sayısal 0'dır.\n"
    "- Yuvarlama: her çıkış değeri kesin değerinden bir kez `half_up` (tam yarıda sıfırdan uzağa) ile; "
    "`cv`, `sv`, `eac`, `vac` `amount_decimals`, `cpi`, `spi` `index_decimals` kesir basamağına. Her zaman tam o "
    "sayıda kesir basamağı yazılır (0 ise nokta yok). `-0` yazılmaz. Yuvarlanmış EAC + VAC, BAC'tan son "
    "basamakta 1 birim farklı olabilir; düzeltme yapılmaz.\n"
    "- Aralıklar: PV ≥ 0, EV ≥ 0, AC ≥ 0, BAC > 0 (sabit BAC satır olmasa da denetlenir). EV ≤ BAC gibi alanlar "
    "arası ilişkiler denetlenmez.\n"
    "- Hücreler ve `constant` ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). "
    "Adı geçen sütunlarda boş, boşluklu, virgüllü, `+` işaretli, `.5`, `5.`, `1e3` hücre geçersizdir; adı "
    "geçmeyen sütunlar denetlenmez ve olduğu gibi kopyalanır.\n"
    "- Yazılacak bir çıkış değerinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.\n\n"
    "Önkoşullar: `pv_column`, `ev_column`, `ac_column` ve sütundan verilmişse BAC sütunu birebir dizgi "
    "eşitliğiyle birbirinden farklıdır ve tabloda bulunur (harf duyarlı, kırpma yok); altı çıkış adı tabloda "
    "bulunmaz; her satır başlık genişliğindedir. Satırlar bağımsızdır; yinelenen satır hata değildir. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: altı sütun adı eklenir, `rows` boş.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "pv_column", "ev_column", "ac_column", "bac", "amount_decimals", "index_decimals"],
    "description": "Tablo, PV, EV ve AC sütun adları, BAC kaynağı (sütun ya da sabit), tutar ve indeks kesir basamakları.",
    "properties": {
        "table": TABLO, "pv_column": SUTUN_ADI, "ev_column": SUTUN_ADI, "ac_column": SUTUN_ADI,
        "bac": {"oneOf": [
            {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
            {"type": "object", "additionalProperties": False, "required": ["constant"],
             "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]},
        "amount_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "index_decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-bac", "constant-bac"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "value-ranges",
            "zero-denominators"]
UCLAR = ["column-names", "equal-decimal-forms", "fixed-fraction-digits", "half-up-tie", "negative-zero",
         "no-cross-field-check", "unchecked-columns", "unrounded-intermediates"]
KAPSAM = {
    "column-bac": "BAC her satırda kendi sütunundan (iş paketleri W1, W2; sözleşme Örnek 1).",
    "constant-bac": "Bütün satırlar için sabit BAC 1000 (dönemler; sözleşme Örnek 2: sıfır paydalar, tam yarı).",
    "decimals-range": "`amount_decimals` ve `index_decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `true`, `\"2\"` "
                      "INVALID_INPUT.",
    "zero-denominators": "AC = 0 → `cpi`, `eac`, `vac` boş; PV = 0 → `spi` boş; EV = 0 → `cpi`, `spi` sayısal 0, "
                         "`eac`, `vac` boş; hemen dışı 0.00000001 paydalar sayısal sonuç verir.",
    "value-ranges": "PV, EV, AC için 0 ve `-0` geçerli, -0.00000001 INVALID_INPUT; BAC için 0.00000001 geçerli, "
                    "sütunda `0` ve sabit `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `cv`, `sv`, `eac` geçerli; 33 basamaklı EAC, yuvarlamayla 10^32 olan EAC "
                          "ve 40 basamaklı CPI INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı hücrede ya da sabitte "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı sütun adı eklenir; satırsızken sabit BAC `0` ve bilinmeyen sütun INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: EAC 1.125 → 1.13, VAC -0.125 → -0.13, SPI 0.125 → 0.13, CV -1.005 → "
                   "-1.01, CPI 0.5 → 1 (0 basamak).",
    "negative-zero": "Sıfıra yuvarlanan eksi `cv`, `sv`, `vac` ve `-0` girdiler `0` yazılır, `-0` değil; -0.5 → -1.",
    "unrounded-intermediates": "EAC kesin CPI ile, VAC kesin EAC ile: `index_decimals` 0 iken CPI 1 yazılsa da EAC "
                               "108571.43; EAC 0.13 + VAC 0.88 = 1.01 ≠ BAC 1, düzeltme yok.",
    "fixed-fraction-digits": "Değerler tam basamakla doldurulur: CPI 4 → `4.0000`, SPI 1 → `1.00000000`, CV 4 → "
                             "`4.00000000`.",
    "equal-decimal-forms": "`0050`, `050.0`, `00.5`, `0100.00` gibi yazımlar sayısal değerleriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "column-names": "Ad eşleşmesi harf duyarlı ve kırpmasız: `PV` ile `pv` ayrı sütun, `\" \"` ve `E V` geçerli ad.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `1e3`, `+5` hücreler denetlenmez, kopyalanır; "
                         "yinelenen satırlar ayrı ayrı hesaplanır.",
    "no-cross-field-check": "EV > BAC, PV > BAC, EV > PV geçerlidir; CPI 4, EAC 25 gibi sonuçlar yazılır.",
}
ORNEK_GECERLI = "column-bac"
ORNEK_GECERSIZ = "bac-constant-zero-no-rows"
OGRETI = ("Altı gösterge kesin kesirle hesaplanır ve her biri yalnız sonda bir kez `half_up` ile yuvarlanır; EAC "
          "yuvarlanmamış CPI'dan, VAC yuvarlanmamış EAC'tan türetilir. Sıfır payda hata değildir, ilgili hücre boş "
          "metin olur; ama sıfır ya da eksi BAC, eksi PV, EV, AC bütün girdiyi geçersiz kılar.")
KAYNAK = ("Tanımlar: ABD GAO Cost Estimating and Assessment Guide (GAO-20-195G, kamu malı), kazanılmış değer "
          "yönetimi bölümü: CV = EV − AC, SV = EV − PV, CPI = EV / AC, SPI = EV / PV, EAC = BAC / CPI, "
          "VAC = BAC − EAC. Beklenen değerler beceri koşusundan önce elle kesir ve uzun bölmeyle hesaplandı; yalnız "
          "aritmetik denetimi için `fractions.Fraction` ile tek tek değer karşılaştırıldı (beceri kodu değil). "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her değer önce kesin kesir olarak bulunur (CV = EV − AC, SV = EV − PV, CPI = EV/AC,
SPI = EV/PV, EAC = BAC × AC / EV, VAC = BAC − EAC), sonra bir kez `half_up` ile yuvarlanır (tam yarıda sıfırdan
uzağa). `cv`, `sv`, `eac`, `vac` `amount_decimals`, `cpi`, `spi` `index_decimals` basamağına; her zaman tam o
kadar kesir basamağı, 0 ise nokta yok. Sıfır payda: AC = 0 → `cpi` ""; PV = 0 → `spi` ""; AC = 0 ya da EV = 0 →
`eac`, `vac` "". Aşağıda değerler satır sırasıyla cv, sv, cpi, spi, eac, vac olarak verilir.

Varsayımlar ve notlar (sözleşmenin yorumu):
- "Yazılacak çıkış değerinin tam kısmı 32 basamağı aşarsa" yuvarlanmış, yazılacak değere uygulanır: kesin EAC
  N.5 (N = 32 dokuz) `amount_decimals` 0 ile 10^32 (33 basamak) olur → INVALID_INPUT; aynı EAC 1 basamakla `N.5`
  yazılır ve geçerlidir.
- Sınır CPI ve SPI için de geçerlidir ("her çıkış değeri").
- `amount_decimals` ya da `index_decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json
  JCS ile yazıldığından `2.0` metne `2` olarak geçer ve girdi geçerli hâle gelir. Bu yüzden `2.0` vektörü
  yazılmadı; tam sayı olmayan değerler `true` ve `"2"` ile sınandı.
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle ifade edilemez; sınanmadı.

## column-bac
Sözleşme Örnek 1, amount 2, index 4, BAC sütundan.
W1: BAC 100000, PV 40000, EV 35000, AC 38000. CV −3000 → -3000.00; SV −5000 → -5000.00;
CPI 35000/38000 = 35/38 = 0.92105|26… → 0.9211; SPI 0.875 → 0.8750; EAC 100000 × 38000/35000 = 760000/7 =
108571.428571… → 108571.43; VAC 100000 − 760000/7 = −60000/7 = −8571.428571… → -8571.43.
W2: BAC 50000, PV 20000, EV 22000, AC 20000. CV 2000 → 2000.00; SV 2000 → 2000.00; CPI 1.1 → 1.1000;
SPI 1.1 → 1.1000; EAC 50000 × 20000/22000 = 500000/11 = 45454.5454… → 45454.55; VAC 50000/11 = 4545.4545… →
4545.45.

## constant-bac
Sözleşme Örnek 2, BAC sabit 1000, amount 0, index 2.
D0 (0, 0, 0): 0, 0, "", "", "", "".
D1 (PV 100, EV 0, AC 50): −50, −100, 0/50 = 0 → 0.00, 0/100 → 0.00, EV = 0 → "", "".
D2 (0, 10, 0): 10, 10, "", "", "", "".
D3 (200, 150, 160): −10, −50, 0.9375 → 0.94, 0.75, 1000 × 160/150 = 1066.66… → 1067, −66.66… → -67.
D4 (200, 25, 20): 5, −175, 1.25, 0.125 tam yarı → 0.13, 1000/1.25 = 800, 200.

## decimals-range
amount 0, index 8, BAC sabit 1000 (pv, ev, ac):
r1 (300, 100, 300): −200, −200, 1/3 = 0.33333333|3 → 0.33333333, aynı, 1000 × 3 = 3000, −2000.
r2 (700, 200, 300): −100, −500, 2/3 = 0.66666666|6 → 0.66666667, 2/7 = 0.28571428|57 → 0.28571429,
1000 × 300/200 = 1500, −500.
r3 (7, 7, 3): 4, 0, 7/3 = 2.33333333|3 → 2.33333333, 1 → 1.00000000, 3000/7 = 428.57… → 429, 4000/7 =
571.42… → 571.
r4 (10, 12.5, 10): 2.5 tam yarı → 3, 2.5 → 3, 1.25 → 1.25000000, 1.25000000, 1000/1.25 = 800, 200.
amount 8, index 0, BAC sütundan (BAC, PV, EV, AC):
r1 (100, 30, 10, 30): −20.00000000, −20.00000000, 1/3 → 0, 1/3 → 0, 100 × 3 = 300.00000000, -200.00000000.
r2 (100, 3, 7, 3): 4.00000000, 4.00000000, 7/3 = 2.33 → 2, 2, 300/7 = 42.85714285|71… → 42.85714286,
400/7 = 57.14285714|28… → 57.14285714.
r3 (1, 2, 5, 2): 3.00000000, 3.00000000, 2.5 tam yarı → 3, 3, 2/5 = 0.40000000, 0.60000000.
r4 (3, 2, 1, 2): −1.00000000, −1.00000000, 0.5 tam yarı → 1, 1, 3 × 2 = 6.00000000, −3.00000000.
`amount_decimals` 9 ve `index_decimals` −1 aralık dışı; `index_decimals` `true` ve `amount_decimals` `"2"`
JSON tam sayısı değil → INVALID_INPUT.

## zero-denominators
amount 2, index 3, BAC sabit 500 (pv, ev, ac):
Z1 (0, 0, 0): 0.00, 0.00, "", "", "", "".
Z2 (100, 40, 0): 40.00, −60.00, AC = 0 → "", 40/100 = 0.400, AC = 0 → "", "".
Z3 (0, 40, 50): −10.00, 40.00, 0.8 → 0.800, PV = 0 → "", 500 × 50/40 = 625.00, −125.00.
Z4 (100, 0, 50): −50.00, −100.00, 0.000, 0.000, EV = 0 → "", "".
Z5 (-0, 0.0, -0.000): hepsi sıfır: 0.00, 0.00, "", "", "", "".
Z6 (0, -0, 25): −25.00, 0 → 0.00, 0/25 → 0.000 (`-0.000` değil), PV = 0 → "", EV = 0 → "", "".
Hemen dışı, amount 2, index 8, BAC sütundan (BAC, PV, EV, AC):
n1 (1, 1, 0.00000001, 1): CV −0.99999999 → |0.99|999999 yukarı → -1.00; SV -1.00; CPI 0.00000001; SPI
0.00000001; EAC 1 × 1/0.00000001 = 100000000 → 100000000.00; VAC 1 − 100000000 = −99999999 → -99999999.00.
n2 (1, 0.00000001, 0.00000001, 0.00000001): 0.00, 0.00, 1.00000000, 1.00000000, 1.00, 0.00.
n3 (2, 0.00000003, 0.00000001, 0.00000003): CV −0.00000002 → -0.00 → 0.00; SV 0.00; CPI 1/3 → 0.33333333;
SPI 0.33333333; EAC 2 × 3 = 6.00; VAC −4.00.

## value-ranges
amount 8, index 2, BAC sütundan (BAC, PV, EV, AC):
r1 (0.00000001, 0, 0, 0): 0.00000000, 0.00000000, "", "", "", "".
r2 (0.00000001, -0, 0.00000001, 0.00000002): CV −0.00000001 → -0.00000001; SV 0.00000001; CPI 0.5 → 0.50;
PV = −0 = 0 → SPI ""; EAC 0.00000001 × 0.00000002/0.00000001 = 0.00000002; VAC −0.00000001.
Hemen dışı: AC `-0.00000001` → INVALID_INPUT; BAC sütununda 2. satır `0` → INVALID_INPUT; sabit BAC `-0` (sıfır)
→ INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). amount 1, index 2, BAC sütundan (BAC, PV, EV, AC):
r1 (1, 0, 0, N): CV −N → -N.0; SV 0.0; CPI 0/N → 0.00; SPI ""; EAC, VAC "".
r2 (N.5, 1, 1, 1): 0.0, 0.0, 1.00, 1.00, EAC N.5 × 1/1 = N.5 → N.5 (32 tam basamak); VAC 0.0.
r3 (N, N, N, 0): CV N → N.0; SV 0.0; CPI ""; SPI 1.00; EAC, VAC "".
Hemen dışı (INVALID_INPUT): BAC N, PV 1, EV 1, AC 10 → EAC 10N (33 basamak); BAC N.5, PV 1, EV 1, AC 1,
amount 0 → EAC N.5 yarıda yukarı 10^32 (33 basamak); BAC 1, PV 1, EV N, AC 0.00000001 → CPI N × 10^8
(40 basamak).

## fraction-digits-max
8 kesir basamaklı hücreler (0.00000001, 0.00000002, 0.00000003) zero-denominators ve value-ranges
bölümlerinde kesin hesaplandı. AC hücresi `0.000000001` (9 kesir) ve sabit BAC `1000.000000001` →
INVALID_INPUT.

## no-rows
columns [BAC, PV, EV, AC, not], rows [] → columns sonuna cv, sv, cpi, spi, eac, vac; rows []. Satırsızken sabit
BAC `0` ve tabloda olmayan `EV2` sütunu → INVALID_INPUT.

## half-up-tie
amount 2, index 2, BAC sütundan (BAC, PV, EV, AC):
r1 (1, 8, 8, 9): −1.00, 0.00, 8/9 = 0.888… → 0.89, 1.00, EAC 9/8 = 1.125 → 1.13, VAC −0.125 → -0.13.
r2 (100, 8, 1, 1): 0.00, −7.00, 1.00, 1/8 = 0.125 → 0.13, 100.00, 0.00.
r3 (1000, 1.005, 2.01, 1.005): CV 1.005 → 1.01; SV 1.005 → 1.01; 2.00; 2.00; 1000 × 1.005/2.01 = 500.00;
500.00.
r4 (1000, 2.01, 1.005, 2.01): CV −1.005 → -1.01; SV -1.01; 0.50; 0.50; 1000 × 2 = 2000.00; −1000.00.
r5 (27, 200, 27, 200): CV −173.00; SV −173.00; 27/200 = 0.135 → 0.14; 0.14; EAC 27 × 200/27 = 200.00;
VAC −173.00.

## negative-zero
amount 0, index 1, BAC sabit 10 (pv, ev, ac):
r1 (10.4, 10, 10.4): CV −0.4 → 0; SV −0.4 → 0; CPI 10/10.4 = 0.9615… → 1.0; SPI 1.0; EAC 10 × 10.4/10 = 10.4
→ 10; VAC −0.4 → 0.
r2 (10.5, 10, 10.5): CV −0.5 tam yarı → -1; SV -1; CPI 0.952… → 1.0; SPI 1.0; EAC 10.5 → 11; VAC −0.5 → -1.
r3 (-0, -0, -0): 0, 0, "", "", "", "".
r4 (1, 0, 0.3): CV −0.3 → 0; SV −1; CPI 0 → 0.0; SPI 0 → 0.0; "", "".

## unrounded-intermediates
amount 2, index 0, BAC sütundan (BAC, PV, EV, AC):
r1 (100000, 40000, 35000, 38000): -3000.00, -5000.00, CPI 0.921… → 1, SPI 0.875 → 1, EAC kesin CPI ile
108571.43 (yuvarlanmış CPI 1 ile 100000 çıkardı), VAC -8571.43.
r2 (1, 8, 8, 1): 7.00, 0.00, 8, 1, EAC 1 × 1/8 = 0.125 → 0.13, VAC 0.875 → 0.88 (yuvarlanmış EAC ile 0.87
çıkardı); 0.13 + 0.88 = 1.01 ≠ 1, düzeltme yok.
r3 (10, 3, 3, 4): −1.00, 0.00, 0.75 → 1, 1, 40/3 = 13.33… → 13.33, −10/3 → -3.33.

## fixed-fraction-digits
Tam basamakla doldurma decimals-range (1.00000000, 4.00000000, 0.40000000) ve no-cross-field-check (4.0000,
0.5000) vektörlerinde görülür.

## equal-decimal-forms
amount 2, index 2, BAC sabit `0100.00` = 100 (pv, ev, ac):
r1 (`0050`, `050.0`, `40.000`): 10.00, 0.00, 50/40 = 1.25, 1.00, 100/1.25 = 80.00, 20.00.
r2 (`00.5`, `0.50`, `000.25`): 0.25, 0.00, 2.00, 1.00, 100 × 0.25/0.5 = 50.00, 50.00.
Hücreler yazıldığı gibi kalır.

## column-names
columns [PV, pv, " ", E V, bac]; pv_column `pv`, ev_column `E V`, ac_column `" "`, BAC sütunu `bac`; `PV`
sütunu adı geçmez (hücresi `x`, denetlenmez). amount 1, index 2.
r1 (pv 200, " " 150, E V 120, bac 400): CV 120 − 150 = −30.0; SV 120 − 200 = −80.0; CPI 0.8 → 0.80;
SPI 0.6 → 0.60; EAC 400 × 150/120 = 500.0; VAC −100.0.

## unchecked-columns
columns [note, pv, ev, ac, x], BAC sabit 200, amount 0, index 3. note ve x denetlenmez.
r1 (`""`, 100, 50, 40, `1e3`): 10, −50, 1.25 → 1.250, 0.5 → 0.500, 200/1.25 = 160, 40.
r2: r1'in aynısı → aynı sonuç (yinelenen satır hata değil).
r3 (`abc`, 80, 60, 90, `+5`): −30, −20, 60/90 = 0.666… → 0.667, 0.75 → 0.750, 200 × 90/60 = 300, −100.

## no-cross-field-check
BAC sabit 100, amount 2, index 4 (pv, ev, ac):
r1 (150, 200, 50): EV > BAC, PV > BAC; 150.00, 50.00, 4 → 4.0000, 200/150 = 1.3333|33 → 1.3333,
100/4 = 25.00, 75.00.
r2 (300, 120, 240): −120.00, −180.00, 0.5 → 0.5000, 0.4 → 0.4000, 100 × 240/120 = 200.00, −100.00.
"""

N = "9" * 32
CIKIS = ["cv", "sv", "cpi", "spi", "eac", "vac"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, bac, amt, idx, pv="pv", ev="ev", ac="ac": {  # noqa: E731
    "table": tablo, "pv_column": pv, "ev_column": ev, "ac_column": ac, "bac": bac,
    "amount_decimals": amt, "index_decimals": idx}
SUT = lambda ad="BAC": {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
SONUC = lambda sutunlar, satirlar, sonuclar: {"table": T(sutunlar + CIKIS, EK(satirlar, sonuclar))}  # noqa: E731
BS = ["BAC", "PV", "EV", "AC"]
BSB = lambda tablo, amt, idx: B(tablo, SUT(), amt, idx, "PV", "EV", "AC")  # noqa: E731
KS = ["k", "pv", "ev", "ac"]
BOS4 = ["", "", "", ""]

ORN1_S = ["wbs", "BAC", "PV", "EV", "AC"]
ORN1 = [["W1", "100000", "40000", "35000", "38000"], ["W2", "50000", "20000", "22000", "20000"]]
ORN2_S = ["donem", "pv", "ev", "ac"]
ORN2 = [["D0", "0", "0", "0"], ["D1", "100", "0", "50"], ["D2", "0", "10", "0"], ["D3", "200", "150", "160"],
        ["D4", "200", "25", "20"]]
DL = [["r1", "300", "100", "300"], ["r2", "700", "200", "300"], ["r3", "7", "7", "3"], ["r4", "10", "12.5", "10"]]
DH = [["100", "30", "10", "30"], ["100", "3", "7", "3"], ["1", "2", "5", "2"], ["3", "2", "1", "2"]]
ZD = [["Z1", "0", "0", "0"], ["Z2", "100", "40", "0"], ["Z3", "0", "40", "50"], ["Z4", "100", "0", "50"],
      ["Z5", "-0", "0.0", "-0.000"], ["Z6", "0", "-0", "25"]]
NZ = [["1", "1", "0.00000001", "1"], ["1", "0.00000001", "0.00000001", "0.00000001"],
      ["2", "0.00000003", "0.00000001", "0.00000003"]]
VR = [["0.00000001", "0", "0", "0"], ["0.00000001", "-0", "0.00000001", "0.00000002"]]
ID = [["1", "0", "0", N], [N + ".5", "1", "1", "1"], [N, N, N, "0"]]
HU = [["1", "8", "8", "9"], ["100", "8", "1", "1"], ["1000", "1.005", "2.01", "1.005"],
      ["1000", "2.01", "1.005", "2.01"], ["27", "200", "27", "200"]]
NG = [["r1", "10.4", "10", "10.4"], ["r2", "10.5", "10", "10.5"], ["r3", "-0", "-0", "-0"], ["r4", "1", "0", "0.3"]]
UI = [["100000", "40000", "35000", "38000"], ["1", "8", "8", "1"], ["10", "3", "3", "4"]]
EF = [["r1", "0050", "050.0", "40.000"], ["r2", "00.5", "0.50", "000.25"]]
CN_S = ["PV", "pv", " ", "E V", "bac"]
CN = [["x", "200", "150", "120", "400"]]
UC_S = ["note", "pv", "ev", "ac", "x"]
UC = [["", "100", "50", "40", "1e3"], ["", "100", "50", "40", "1e3"], ["abc", "80", "60", "90", "+5"]]
CF = [["r1", "150", "200", "50"], ["r2", "300", "120", "240"]]
GEC = lambda satirlar=None: B(T(KS, satirlar or [["r1", "100", "50", "40"]]), SAB("1000"), 2, 2)  # noqa: E731

VEKTORLER = [
    {"id": "column-bac", "case": "typical", "covers": ["column-bac"], "oracle": "column-bac",
     "input": B(T(ORN1_S, ORN1), SUT(), 2, 4, "PV", "EV", "AC"),
     "expected": SONUC(ORN1_S, ORN1, [["-3000.00", "-5000.00", "0.9211", "0.8750", "108571.43", "-8571.43"],
                                      ["2000.00", "2000.00", "1.1000", "1.1000", "45454.55", "4545.45"]])},
    {"id": "constant-bac", "case": "typical", "covers": ["constant-bac", "half-up-tie", "zero-denominators"],
     "oracle": "constant-bac", "input": B(T(ORN2_S, ORN2), SAB("1000"), 0, 2),
     "expected": SONUC(ORN2_S, ORN2, [["0", "0"] + BOS4, ["-50", "-100", "0.00", "0.00", "", ""],
                                      ["10", "10"] + BOS4, ["-10", "-50", "0.94", "0.75", "1067", "-67"],
                                      ["5", "-175", "1.25", "0.13", "800", "200"]])},
    # sınırlar
    {"id": "decimals-amount-0-index-8", "case": "boundary", "covers": ["decimals-range", "fixed-fraction-digits"],
     "oracle": "decimals-range", "input": B(T(KS, DL), SAB("1000"), 0, 8),
     "expected": SONUC(KS, DL, [["-200", "-200", "0.33333333", "0.33333333", "3000", "-2000"],
                                ["-100", "-500", "0.66666667", "0.28571429", "1500", "-500"],
                                ["4", "0", "2.33333333", "1.00000000", "429", "571"],
                                ["3", "3", "1.25000000", "1.25000000", "800", "200"]])},
    {"id": "decimals-amount-8-index-0", "case": "boundary",
     "covers": ["decimals-range", "fixed-fraction-digits", "half-up-tie"],
     "oracle": "decimals-range", "input": BSB(T(BS, DH), 8, 0),
     "expected": SONUC(BS, DH, [["-20.00000000", "-20.00000000", "0", "0", "300.00000000", "-200.00000000"],
                                ["4.00000000", "4.00000000", "2", "2", "42.85714286", "57.14285714"],
                                ["3.00000000", "3.00000000", "3", "3", "0.40000000", "0.60000000"],
                                ["-1.00000000", "-1.00000000", "1", "1", "6.00000000", "-3.00000000"]])},
    {"id": "amount-decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {**GEC(), "amount_decimals": 9}},
    {"id": "index-decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {**GEC(), "index_decimals": -1}},
    {"id": "index-decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {**GEC(), "index_decimals": True}},
    {"id": "amount-decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {**GEC(), "amount_decimals": "2"}},
    {"id": "zero-denominators", "case": "boundary", "covers": ["negative-zero", "zero-denominators"],
     "oracle": "zero-denominators", "input": B(T(KS, ZD), SAB("500"), 2, 3),
     "expected": SONUC(KS, ZD, [["0.00", "0.00"] + BOS4, ["40.00", "-60.00", "", "0.400", "", ""],
                                ["-10.00", "40.00", "0.800", "", "625.00", "-125.00"],
                                ["-50.00", "-100.00", "0.000", "0.000", "", ""], ["0.00", "0.00"] + BOS4,
                                ["-25.00", "0.00", "0.000", "", "", ""]])},
    {"id": "near-zero-denominators", "case": "boundary",
     "covers": ["fraction-digits-max", "negative-zero", "zero-denominators"],
     "oracle": "zero-denominators", "input": BSB(T(BS, NZ), 2, 8),
     "expected": SONUC(BS, NZ, [["-1.00", "-1.00", "0.00000001", "0.00000001", "100000000.00", "-99999999.00"],
                                ["0.00", "0.00", "1.00000000", "1.00000000", "1.00", "0.00"],
                                ["0.00", "0.00", "0.33333333", "0.33333333", "6.00", "-4.00"]])},
    {"id": "value-ranges", "case": "boundary", "covers": ["fraction-digits-max", "value-ranges"],
     "oracle": "value-ranges", "input": BSB(T(BS, VR), 8, 2),
     "expected": SONUC(BS, VR, [["0.00000000", "0.00000000"] + BOS4,
                                ["-0.00000001", "0.00000001", "0.50", "", "0.00000002", "-0.00000001"]])},
    {"id": "negative-ac-cell", "case": "invalid", "covers": ["value-ranges"], "oracle": "sozlesme",
     "input": GEC([["r1", "100", "50", "40"], ["r2", "100", "50", "-0.00000001"]])},
    {"id": "bac-column-zero", "case": "invalid", "covers": ["value-ranges"], "oracle": "sozlesme",
     "input": BSB(T(BS, [["100", "10", "10", "10"], ["0", "10", "10", "10"]]), 2, 2)},
    {"id": "bac-constant-negative-zero", "case": "invalid", "covers": ["value-ranges"], "oracle": "sozlesme",
     "input": {**GEC(), "bac": SAB("-0")}},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": BSB(T(BS, ID), 1, 2),
     "expected": SONUC(BS, ID, [["-" + N + ".0", "0.0", "0.00", "", "", ""],
                                ["0.0", "0.0", "1.00", "1.00", N + ".5", "0.0"],
                                [N + ".0", "0.0", "", "1.00", "", ""]])},
    {"id": "eac-integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BSB(T(BS, [[N, "1", "1", "10"]]), 0, 2)},
    {"id": "eac-integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": BSB(T(BS, [[N + ".5", "1", "1", "1"]]), 0, 2)},
    {"id": "cpi-integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BSB(T(BS, [["1", "1", N, "0.00000001"]]), 2, 2)},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": GEC([["r1", "100", "50", "0.000000001"]])},
    {"id": "fraction-digits-over-constant", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": {**GEC(), "bac": SAB("1000.000000001")}},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": BSB(T(BS + ["not"], []), 2, 2), "expected": {"table": T(BS + ["not"] + CIKIS, [])}},
    {"id": "bac-constant-zero-no-rows", "case": "invalid", "covers": ["no-rows", "value-ranges"],
     "oracle": "sozlesme", "input": B(T(KS, []), SAB("0"), 2, 2)},
    {"id": "unknown-column-no-rows", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(BS, []), SUT(), 2, 2, "PV", "EV2", "AC")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": BSB(T(BS, HU), 2, 2),
     "expected": SONUC(BS, HU, [["-1.00", "0.00", "0.89", "1.00", "1.13", "-0.13"],
                                ["0.00", "-7.00", "1.00", "0.13", "100.00", "0.00"],
                                ["1.01", "1.01", "2.00", "2.00", "500.00", "500.00"],
                                ["-1.01", "-1.01", "0.50", "0.50", "2000.00", "-1000.00"],
                                ["-173.00", "-173.00", "0.14", "0.14", "200.00", "-173.00"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "negative-zero",
     "input": B(T(KS, NG), SAB("10"), 0, 1),
     "expected": SONUC(KS, NG, [["0", "0", "1.0", "1.0", "10", "0"], ["-1", "-1", "1.0", "1.0", "11", "-1"],
                                ["0", "0"] + BOS4, ["0", "-1", "0.0", "0.0", "", ""]])},
    {"id": "unrounded-intermediates", "case": "edge", "covers": ["half-up-tie", "unrounded-intermediates"],
     "oracle": "unrounded-intermediates", "input": BSB(T(BS, UI), 2, 0),
     "expected": SONUC(BS, UI, [["-3000.00", "-5000.00", "1", "1", "108571.43", "-8571.43"],
                                ["7.00", "0.00", "8", "1", "0.13", "0.88"],
                                ["-1.00", "0.00", "1", "1", "13.33", "-3.33"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(KS, EF), SAB("0100.00"), 2, 2),
     "expected": SONUC(KS, EF, [["10.00", "0.00", "1.25", "1.00", "80.00", "20.00"],
                                ["0.25", "0.00", "2.00", "1.00", "50.00", "50.00"]])},
    {"id": "column-names", "case": "edge", "covers": ["column-names"], "oracle": "column-names",
     "input": B(T(CN_S, CN), SUT("bac"), 1, 2, "pv", "E V", " "),
     "expected": SONUC(CN_S, CN, [["-30.0", "-80.0", "0.80", "0.60", "500.0", "-100.0"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": B(T(UC_S, UC), SAB("200"), 0, 3),
     "expected": SONUC(UC_S, UC, [["10", "-50", "1.250", "0.500", "160", "40"],
                                  ["10", "-50", "1.250", "0.500", "160", "40"],
                                  ["-30", "-20", "0.667", "0.750", "300", "-100"]])},
    {"id": "no-cross-field-check", "case": "edge", "covers": ["fixed-fraction-digits", "no-cross-field-check"],
     "oracle": "no-cross-field-check", "input": B(T(KS, CF), SAB("100"), 2, 4),
     "expected": SONUC(KS, CF, [["150.00", "50.00", "4.0000", "1.3333", "25.00", "75.00"],
                                ["-120.00", "-180.00", "0.5000", "0.4000", "200.00", "-100.00"]])},
    # önkoşullar ve şema
    {"id": "bac-both-keys", "case": "invalid", "oracle": "sozlesme",
     "input": {**GEC(), "bac": {"column": "pv", "constant": "1000"}}},
    {"id": "bac-constant-number", "case": "invalid", "oracle": "sozlesme", "input": {**GEC(), "bac": {"constant": 1000}}},
    {"id": "same-column-two-fields", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KS, [["r1", "100", "50", "40"]]), SAB("1000"), 2, 2, "pv", "ev", "ev")},
    {"id": "bac-column-equals-pv", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(BS, [["100", "10", "10", "10"]]), SUT("PV"), 2, 2, "PV", "EV", "AC")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KS + ["vac"], [["r1", "100", "50", "40", ""]]), SAB("1000"), 2, 2)},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": GEC([["r1", "100", "", "40"]])},
    {"id": "plus-sign-cell", "case": "invalid", "oracle": "sozlesme", "input": GEC([["r1", "+100", "50", "40"]])},
    {"id": "leading-dot-cell", "case": "invalid", "oracle": "sozlesme", "input": GEC([["r1", "100", "50", ".5"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in GEC().items() if k != "index_decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**GEC(), "eac_method": "cpi"}},
]
