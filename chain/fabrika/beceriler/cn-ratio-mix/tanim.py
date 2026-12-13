from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cn-ratio-mix"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute total wet mass, moisture and C/N ratio of compost mixes from component rows of the shared "
            "table with exact mass balance and half-up rounding. Use it for compost recipe checks.")
GOVDE = (
    "Bileşen satırlarından (yaş kütle, nem, kuru madde bazında karbon ve azot yüzdesi) karışım başına toplam yaş "
    "kütleyi, karışım nemini ve C/N oranını hesaplar. Kaynak: kompost karışımı kütle dengesi (USDA NRCS, NEH Part "
    "637, Chapter 2); malzeme tabloları gömülmez.\n\n"
    "Girdi: `table`, `mass_column`, `moisture_column`, `carbon_column`, `nitrogen_column`, isteğe bağlı "
    "`mix_column` ve `decimals` (0–8 tam sayı); başka alan yoktur; verilen bütün sütun adları birbirinden "
    "farklıdır.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). Kütle m ≥ 0 "
    "(kg), nem 0 ≤ w < 100 (yaş baz %), karbon 0 ≤ C ≤ 100, azot 0 < N ≤ 100 (kuru baz %). Alanlar arası "
    "tutarlılık denetlenmez.\n"
    "- Kuru kütle d = m · (1 − w/100). Karışım başına `wet_mass_kg` = Σm, `moisture_pct` = Σ(m·w)/Σm, "
    "`cn_ratio` = Σ(d·C)/Σ(d·N). Kesin kesir aritmetiği; ara yuvarlama yok.\n"
    "- Bütün bileşenlerinde m = 0 olan karışım girdiyi geçersiz kılar.\n"
    "- Sonuçlar bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar "
    "kesir basamağıyla yazılır; `-0` yazılmaz. Yuvarlanmış tam kısım 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış yeni tablodur: `mix_column` (verilmişse), `wet_mass_kg`, `moisture_pct`, `cn_ratio`; karışım başına "
    "bir satır, ilk görünüş sırasıyla; kimlik birebir dizgi eşitliğiyle. `mix_column` yoksa tek satır. "
    "`mix_column` sabit adlardan biriyse girdi geçersizdir. Satırsız tablo: satırsız sonuç.\n\n"
    "Önkoşullar: adı geçen sütunlar tabloda var; bütün hücreler metin, her satır başlık genişliğinde. Kurala "
    "uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; diğer sütunlar denetlenmez ve taşınmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "mass_column", "moisture_column", "carbon_column", "nitrogen_column", "decimals"],
    "description": "Bileşen tablosu, kütle, nem, karbon, azot ve isteğe bağlı karışım sütunlarının adları, kesir "
                   "basamağı.",
    "properties": {
        "table": TABLO, "mass_column": SUTUN_ADI, "moisture_column": SUTUN_ADI, "carbon_column": SUTUN_ADI,
        "nitrogen_column": SUTUN_ADI, "mix_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped-mix", "single-mix"]
SINIRLAR = ["carbon-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "mass-range",
            "moisture-range", "nitrogen-range", "no-rows"]
UCLAR = ["cross-field-unchecked", "decimal-forms", "duplicate-component", "first-seen-order",
         "fixed-names-in-table", "half-up-tie", "mix-id-exact", "not-a-tie", "zero-carbon"]
KAPSAM = {
    "single-mix": "`mix_column` yok: bütün tablo tek karışım (sözleşme Örnek 1); bileşen adı sütunu düşer.",
    "grouped-mix": "`mix_column` ile karışımlar (sözleşme Örnek 2): ilk görünüş sırası, sıfır kütleli bileşen, "
                   "`30.25` tam yarısı.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT, satırsız tabloda da.",
    "moisture-range": "Nem 0 ve 99.99999999 geçerli; 100 ve -0.00000001 INVALID_INPUT.",
    "carbon-range": "Karbon 0 ve 100 geçerli; 100.00000001 ve -0.00000001 INVALID_INPUT.",
    "nitrogen-range": "Azot 0.00000001 ve 100 geçerli; 0, -0 ve 100.00000001 INVALID_INPUT.",
    "mass-range": "Kütle `0` ve `-0` bileşen geçerli (katkısız); -0.00000001 ve kütle toplamı sıfır karışım "
                  "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı toplam kütle geçerli; yuvarlamayla 10^32 ya da iki 32 basamaklı "
                          "kütlenin toplamı INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: `mix_column` ile 4, onsuz 3 sütunlu satırsız sonuç; `decimals` yine denetlenir.",
    "half-up-tie": "Üç sonuç da tam yarıda sıfırdan uzağa: 2.5 → 3, 50.5 → 51, 22.5 → 23.",
    "not-a-tie": "Yarıya 10^-8 yakın değerler en yakına: 2.49999999 → 2, 2.50000001 → 3; 1/3 → 0, 2/3 → 1.",
    "zero-carbon": "Bütün C değerleri 0 olan karışımın C/N değeri `0.00`.",
    "cross-field-unchecked": "C < N (C/N 0.20) ve C + N = 200 (C/N 1.00) denetlenmez, geçerli.",
    "first-seen-order": "Karışımlar ilk göründükleri sırayla (`Z` önce), ada göre sıralanmaz; araya karışmış "
                        "satırlar birleşir.",
    "mix-id-exact": "`A`, `a`, `A ` (sondaki boşluk), `\"\"` ve ` ` beş ayrı karışımdır.",
    "duplicate-component": "Birebir aynı bileşen satırı iki kez sayılır (C/N 16.67; tekilleştirme 15.00 verirdi).",
    "decimal-forms": "`05.50`, `020.0`, `0100`, `40.000`, `2.0`, `-0`, `-0.0` sayısal değeriyle kullanılır.",
    "fixed-names-in-table": "Girdi sütunlarının adı `wet_mass_kg`, `moisture_pct`, `cn_ratio` olabilir; `N` ile `n` "
                            "ayrı sütundur, kullanılmayan `N` denetlenmez.",
}
ORNEK_GECERLI = "single-mix"
ORNEK_GECERSIZ = "nitrogen-zero"
OGRETI = ("Her bileşenin kuru kütlesi yaş kütleden nemi düşerek bulunur; C/N kuru kütleyle ağırlıklı karbonun "
          "kuru kütleyle ağırlıklı azota oranıdır, nem ise yaş kütleyle ağırlıklı ortalamadır. Hesap kesin kesirle "
          "yapılır ve yalnız sonda bir kez yarımda yukarı yuvarlanır. Kütlesi sıfır karışım ya da sıfır azot bütün "
          "girdiyi reddeder.")
KAYNAK = ("Formül: USDA NRCS National Engineering Handbook Part 637, Chapter 2 \"Composting\" (ABD hükümeti "
          "belgesi, kamu malı) kütle dengesi; C/N = Σ(Q·(100 − M)·C) / Σ(Q·(100 − M)·N), nem = Σ(Q·M) / ΣQ. "
          "Malzeme değerleri kullanılmadı; vektörlerdeki değerler uydurmadır. Beklenen sonuçlar beceri koşusundan "
          "önce elle hesaplandı ve yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her bileşen için d = m · (100 − w) / 100, d·C, d·N, m·w; karışım başına Σm, Σ(m·w)/Σm,
Σ(d·C)/Σ(d·N) kesin kesir; sonra `decimals` basamağında kalan yarıyla karşılaştırılıp `half_up` yuvarlandı.
Sütun sırası (m, w, C, N) olarak yazıldı.

Varsayımlar ve notlar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: `tests/vectors.json` JCS ile yazıldığından
  `2.0` → `2` olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; bu yalnız burada not edilir.
- Sabit çıkış adlarının, karışım sütunu dışındaki kullanılan girdi sütunlarının adı olması ("başka bir sütun")
  sorun sayılmadı (`fixed-names-in-table`).
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle ifade edilemez; sınanmadı.

## single-mix
Sözleşme Örnek 1, decimals 2. çim: d = 20, dC 900, dN 60, mw 8000. yaprak: d = 30, dC 1500, dN 30, mw 2000.
Σm 150 → 150.00; nem 10000/150 = 66.666… → 66.67; C/N 2400/90 = 26.666… → 26.67. `bilesen` sütunu düşer.

## grouped-mix
Sözleşme Örnek 2, decimals 1. B: Σm 30.25 → tam yarı → 30.3; nem 1602.5/30.25 = 52.975… → 53.0; C/N
615.125/17.1125 = 35.9459… → 35.9. A: Σm 40 → 40.0; nem 2600/40 = 65 → 65.0; C/N 640/14 = 45.714… → 45.7
(kül m = 0 katkısız). C: 5.0; 10.0; 217.8/7.2 = 30.25 → 30.3. Sıra B, A, C.

## decimals-range
Örnek 1 verisi. decimals 0: 150 → `150`; 66.666… → `67`; 26.666… → `27` (nokta yok).
decimals 8: `150.00000000`; 200/3 = 66.66666666|6… → `66.66666667`; 80/3 = 26.66666666|6… → `26.66666667`.
decimals 9, -1, `"2"` → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## range-limits
decimals 8, mix sütunu `k`.
w: (10, 0, 40, 2), (10, 99.99999999, 50, 1). Σm 20 → 20.00000000. Σmw = 999.9999999 → nem 49.999999995 → 8.
basamakta tam yarı → 50.00000000. d1 = 10, d2 = 10 · 0.0000000001 = 0.000000001; ΣdC = 400.00000005,
ΣdN = 20.000000001 → C/N = 20.0000000015… → 20.00000000.
n-min: (1, 0, 0.5, 0.00000001) → 1.00000000; 0.00000000; 0.5/0.00000001 = 50000000 → 50000000.00000000.
n-max: (1, 0, 100, 100) → 1.00000000; 0.00000000; 1.00000000.
Dışı: nem 100, nem -0.00000001, azot 0, azot -0, azot 100.00000001 → INVALID_INPUT.

## carbon-zero
decimals 2, mix sütunu `k`.
sifir: (10, 50, 0, 2), (5, 20, 0, 0.5): Σm 15; nem (500 + 100)/15 = 40; ΣdC = 0, ΣdN = 10 + 2 = 12 → C/N 0 →
`0.00`. ters: (10, 50, 1, 5): d 5 → 5/25 = 0.2 → 10.00, 50.00, 0.20 (C < N). yuz: (10, 50, 100, 100): C = 100 üst
sınır, C + N = 200 denetlenmez → 10.00, 50.00, 1.00.
Dışı: karbon 100.00000001 ve -0.00000001 → INVALID_INPUT.

## mass-zero
decimals 2, mix sütunu yok. (0, 50, 40, 2) ve (-0, 80, 10, 5) katkısız; (4, 25, 30, 1.5): d 3, dC 90, dN 4.5, mw
100. Σm 4 → 4.00; nem 25.00; C/N 20.00.
Dışı: kütle -0.00000001; tek karışımlı tabloda bütün kütleler 0; gruplu tabloda tek bir karışımın kütleleri 0 →
INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz), decimals 0, mix sütunu `k`.
a: (N, 0, 50, 2) → Σm N; nem 0; C/N 25. b: (N.4, 10, 45, 2) → Σm N.4 → N (0.4 < 0.5); nem 10; C/N 22.5 → tam yarı
→ 23.
Dışı: (N.5, 0, 50, 2), decimals 0 → N + 1 = 10^32 (33 basamak) → INVALID_INPUT. Aynı karışımda iki N → 2N =
199999999999999999999999999999998 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
decimals 8, mix sütunu yok. (0.00000002, 12.5, 0.00000003, 0.00000009): d = 0.0000000175, dC = 5.25e-16,
dN = 15.75e-16, mw = 25e-8. (0.00000001, 0, 0.00000001, 0.00000001): d = 1e-8, dC = 1e-16, dN = 1e-16.
Σm 3e-8 → 0.00000003; nem 25e-8/3e-8 = 25/3 = 8.33333333|3… → 8.33333333; C/N 6.25/16.75 = 25/67 =
0.37313432|8… → 0.37313433.
Dışı: kütle 0.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 2 alanları, rows [] → columns [karisim, wet_mass_kg, moisture_pct, cn_ratio], rows []. `mix_column` olmadan
→ [wet_mass_kg, moisture_pct, cn_ratio], rows [].

## half-up-tie
decimals 0, tek bileşen (2.5, 50.5, 45, 2): Σm 2.5 → 3; nem 50.5 → 51; C/N 45/2 = 22.5 → 23. (`half_even`
olsaydı 2, 50, 22.)

## not-a-tie
decimals 0, mix sütunu `k`. a: (2.49999999, 50.49999999, 1, 3) → 2, 50, 1/3 → 0. b: (2.50000001, 50.50000001, 2,
3) → 3, 51, 2/3 → 1.

## mix-identity
decimals 2. Kimlikler satır sırasıyla Z, a, A, `A `, `""`, ` `, Z, a.
Z: (10, 50, 40, 2), (10, 50, 20, 2): d 5, 5; ΣdC 300, ΣdN 20 → 15.00; Σm 20.00; nem 50.00.
a: (10, 0, 30, 1), (10, 0, 30, 2): d 10, 10; 600/30 = 20.00; 20.00; 0.00.
A: (4, 25, 20, 1): 4.00; 25.00; 20.00. `A `: (10, 50, 45, 1.5): 10.00; 50.00; 30.00.
`""`: (1, 10, 10, 1): 1.00; 10.00; 10.00. ` `: (2, 50, 5, 5): 2.00; 50.00; 1.00.
Çıkış sırası Z, a, A, `A `, `""`, ` `.

## duplicate-component
decimals 2, mix sütunu yok. X (10, 50, 40, 2) iki kez, Y (10, 50, 20, 2): d 5 × 3; ΣdC 200 + 200 + 100 = 500; ΣdN
30 → 16.666… → 16.67; Σm 30.00; nem 50.00. (X bir kez sayılsaydı 300/20 = 15.00.)

## decimal-forms
decimals 2. (05.50, 020.0, 045, 02.50): d 4.4, dC 198, dN 11, mw 110. (-0.0, 10, 1, 1): katkısız. (0100, 0,
40.000, 2.0): d 100, dC 4000, dN 200, mw 0. (1, -0, -0, 1): d 1, dC 0, dN 1, mw 0.
Σm 106.5 → 106.50; nem 110/106.5 = 1.0328… → 1.03; C/N 4198/212 = 19.8018… → 19.80.

## fixed-names-in-table
decimals 2; kütle `wet_mass_kg`, nem `moisture_pct`, karbon `cn_ratio`, azot `n`, karışım `karisim`; `N` sütunu
kullanılmaz (`x`, boş). K1: (10, 60, 40, 2): d 4, dC 160, dN 8, mw 600; (10, 20, 50, 2): d 8, dC 400, dN 16, mw 200.
Σm 20.00; nem 800/20 = 40.00; C/N 560/24 = 23.333… → 23.33.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S4 = ["k", "m", "w", "c", "n"]
OUT = ["wet_mass_kg", "moisture_pct", "cn_ratio"]


def CN(tablo, decimals=2, mix="k", m="m", w="w", c="c", n="n"):
    girdi = {"table": tablo, "mass_column": m, "moisture_column": w, "carbon_column": c, "nitrogen_column": n,
             "decimals": decimals}
    if mix is not None:
        girdi["mix_column"] = mix
    return girdi


def G(satirlar, decimals=2):
    return CN(T(S4, satirlar), decimals)


def TEKM(satirlar, decimals=2):
    return CN(T(S4[1:], satirlar), decimals, None)


def SONUC(satirlar, mix="k"):
    return {"table": T(([mix] if mix else []) + OUT, satirlar)}


ORNEK1 = T(["bilesen", "kg", "nem", "c", "n"], [["çim", "100", "80", "45", "3"], ["yaprak", "50", "40", "50", "1"]])
ORNEK2_SATIR = [["B", "gübre", "20", "75", "40", "2.5"], ["A", "talaş", "10", "20", "50", "0.25"],
                ["B", "saman", "10.25", "10", "45", "0.5"], ["A", "mutfak", "30", "80", "40", "2"],
                ["A", "kül", "0", "0", "0", "0.5"], ["C", "karton", "5", "10", "48.4", "1.6"]]
ORNEK2_SUTUN = ["karisim", "bilesen", "kg", "nem", "c", "n"]


def O1(decimals):
    return CN(ORNEK1, decimals, None, "kg", "nem")


def O2(satirlar=ORNEK2_SATIR, decimals=1):
    return CN(T(ORNEK2_SUTUN, satirlar), decimals, "karisim", "kg", "nem")


N32 = "9" * 32
GEC = [["X", "10", "50", "40", "2"]]
VEKTORLER = [
    {"id": "single-mix", "case": "typical", "covers": ["single-mix"], "oracle": "single-mix",
     "input": O1(2), "expected": SONUC([["150.00", "66.67", "26.67"]], None)},
    {"id": "grouped-mix", "case": "typical", "covers": ["first-seen-order", "grouped-mix", "half-up-tie",
                                                        "mass-range"],
     "oracle": "grouped-mix", "input": O2(),
     "expected": SONUC([["B", "30.3", "53.0", "35.9"], ["A", "40.0", "65.0", "45.7"], ["C", "5.0", "10.0", "30.3"]],
                       "karisim")},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(0), "expected": SONUC([["150", "67", "27"]], None)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(8), "expected": SONUC([["150.00000000", "66.66666667", "26.66666667"]], None)},
    {"id": "range-limits", "case": "boundary", "covers": ["moisture-range", "nitrogen-range"],
     "oracle": "range-limits",
     "input": G([["w", "10", "0", "40", "2"], ["w", "10", "99.99999999", "50", "1"],
                 ["n-min", "1", "0", "0.5", "0.00000001"], ["n-max", "1", "0", "100", "100"]], 8),
     "expected": SONUC([["w", "20.00000000", "50.00000000", "20.00000000"],
                        ["n-min", "1.00000000", "0.00000000", "50000000.00000000"],
                        ["n-max", "1.00000000", "0.00000000", "1.00000000"]])},
    {"id": "carbon-zero", "case": "boundary", "covers": ["carbon-range", "cross-field-unchecked", "zero-carbon"],
     "oracle": "carbon-zero",
     "input": G([["sifir", "10", "50", "0", "2"], ["ters", "10", "50", "1", "5"], ["sifir", "5", "20", "0", "0.5"],
                 ["yuz", "10", "50", "100", "100"]]),
     "expected": SONUC([["sifir", "15.00", "40.00", "0.00"], ["ters", "10.00", "50.00", "0.20"],
                        ["yuz", "10.00", "50.00", "1.00"]])},
    {"id": "mass-zero", "case": "boundary", "covers": ["mass-range"], "oracle": "mass-zero",
     "input": TEKM([["0", "50", "40", "2"], ["-0", "80", "10", "5"], ["4", "25", "30", "1.5"]]),
     "expected": SONUC([["4.00", "25.00", "20.00"]], None)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": G([["a", N32, "0", "50", "2"], ["b", N32 + ".4", "10", "45", "2"]], 0),
     "expected": SONUC([["a", N32, "0", "25"], ["b", N32, "10", "23"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": TEKM([["0.00000002", "12.5", "0.00000003", "0.00000009"],
                    ["0.00000001", "0", "0.00000001", "0.00000001"]], 8),
     "expected": SONUC([["0.00000003", "8.33333333", "0.37313433"]], None)},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O2([]), "expected": SONUC([], "karisim")},
    {"id": "no-rows-single", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": CN(T(ORNEK2_SUTUN, []), 1, None, "kg", "nem"), "expected": SONUC([], None)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": TEKM([["2.5", "50.5", "45", "2"]], 0), "expected": SONUC([["3", "51", "23"]], None)},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": G([["a", "2.49999999", "50.49999999", "1", "3"], ["b", "2.50000001", "50.50000001", "2", "3"]], 0),
     "expected": SONUC([["a", "2", "50", "0"], ["b", "3", "51", "1"]])},
    {"id": "mix-identity", "case": "edge", "covers": ["first-seen-order", "mix-id-exact"], "oracle": "mix-identity",
     "input": G([["Z", "10", "50", "40", "2"], ["a", "10", "0", "30", "1"], ["A", "4", "25", "20", "1"],
                 ["A ", "10", "50", "45", "1.5"], ["", "1", "10", "10", "1"], [" ", "2", "50", "5", "5"],
                 ["Z", "10", "50", "20", "2"], ["a", "10", "0", "30", "2"]]),
     "expected": SONUC([["Z", "20.00", "50.00", "15.00"], ["a", "20.00", "0.00", "20.00"],
                        ["A", "4.00", "25.00", "20.00"], ["A ", "10.00", "50.00", "30.00"],
                        ["", "1.00", "10.00", "10.00"], [" ", "2.00", "50.00", "1.00"]])},
    {"id": "duplicate-component", "case": "edge", "covers": ["duplicate-component"], "oracle": "duplicate-component",
     "input": TEKM([["10", "50", "40", "2"], ["10", "50", "40", "2"], ["10", "50", "20", "2"]]),
     "expected": SONUC([["30.00", "50.00", "16.67"]], None)},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": TEKM([["05.50", "020.0", "045", "02.50"], ["-0.0", "10", "1", "1"], ["0100", "0", "40.000", "2.0"],
                    ["1", "-0", "-0", "1"]]),
     "expected": SONUC([["106.50", "1.03", "19.80"]], None)},
    {"id": "fixed-names-in-table", "case": "edge", "covers": ["fixed-names-in-table"],
     "oracle": "fixed-names-in-table",
     "input": CN(T(["karisim", "wet_mass_kg", "moisture_pct", "cn_ratio", "n", "N"],
                   [["K1", "10", "60", "40", "2", "x"], ["K1", "10", "20", "50", "2", ""]]),
                 2, "karisim", "wet_mass_kg", "moisture_pct", "cn_ratio", "n"),
     "expected": SONUC([["K1", "20.00", "40.00", "23.33"]], "karisim")},
    # decimals
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme", "input": O1(9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1("2")},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": O2([], 9)},
    # değer aralıkları
    {"id": "moisture-hundred", "case": "invalid", "covers": ["moisture-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "10", "100", "40", "2"]])},
    {"id": "moisture-negative", "case": "invalid", "covers": ["moisture-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "10", "-0.00000001", "40", "2"]])},
    {"id": "carbon-over", "case": "invalid", "covers": ["carbon-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "10", "50", "100.00000001", "2"]])},
    {"id": "carbon-negative", "case": "invalid", "covers": ["carbon-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "10", "50", "-0.00000001", "2"]])},
    {"id": "nitrogen-zero", "case": "invalid", "covers": ["nitrogen-range"], "oracle": "sozlesme",
     "input": G(GEC + [["Y", "10", "50", "40", "0"]])},
    {"id": "nitrogen-negative-zero", "case": "invalid", "covers": ["nitrogen-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "10", "50", "40", "-0"]])},
    {"id": "nitrogen-over", "case": "invalid", "covers": ["nitrogen-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "10", "50", "40", "100.00000001"]])},
    {"id": "mass-negative", "case": "invalid", "covers": ["mass-range"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "-0.00000001", "50", "40", "2"]])},
    {"id": "zero-mass-mix", "case": "invalid", "covers": ["mass-range"], "oracle": "sozlesme",
     "input": O2(ORNEK2_SATIR[:5] + [["C", "karton", "0", "10", "48.4", "1.6"]])},
    {"id": "zero-mass-single", "case": "invalid", "covers": ["mass-range"], "oracle": "sozlesme",
     "input": TEKM([["0", "50", "40", "2"], ["-0", "10", "30", "1"]])},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": G([["a", N32 + ".5", "0", "50", "2"]], 0)},
    {"id": "integer-digits-over-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G([["a", N32, "0", "50", "2"], ["a", N32, "0", "50", "2"]], 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": G(GEC + [["X", "0.000000001", "50", "40", "2"]], 8)},
    # biçim, adlar, şema
    {"id": "mass-comma", "case": "invalid", "oracle": "sozlesme", "input": G(GEC + [["X", "1,5", "50", "40", "2"]])},
    {"id": "carbon-empty", "case": "invalid", "oracle": "sozlesme", "input": G(GEC + [["X", "10", "50", "", "2"]])},
    {"id": "mix-column-fixed-name", "case": "invalid", "covers": ["fixed-names-in-table"], "oracle": "sozlesme",
     "input": CN(T(["cn_ratio", "m", "w", "c", "n"], GEC), 2, "cn_ratio")},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme", "input": CN(T(S4, GEC), 2, c="n")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**G(GEC), "target_cn": "30"}},
]
