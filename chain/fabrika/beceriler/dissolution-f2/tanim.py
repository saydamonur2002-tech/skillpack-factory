from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "dissolution-f2"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the f1 difference factor and f2 similarity factor of reference and test dissolution profiles "
            "per group and decide similarity by the FDA criterion (f1 0-15, f2 50-100). Use it for profile comparison.")
GOVDE = (
    "Referans (R) ve test (T) çözünme profillerinden profil (grup) başına f1 fark faktörünü ve f2 benzerlik "
    "faktörünü hesaplar ve FDA benzerlik ölçütüne göre karar yazar. Kaynak: U.S. FDA, Guidance for Industry, "
    "\"Dissolution Testing of Immediate Release Solid Oral Dosage Forms\" (Ağustos 1997): f1 = {Σ|Rt − Tt| / "
    "ΣRt}·100, f2 = 50·log10{[1 + (1/n)·Σ(Rt − Tt)²]^(−0.5)·100}; benzerlik için f1 0–15 ve f2 50–100.\n\n"
    "Girdi: `table`, `time_column`, `reference_column`, `test_column`, `group_column` (isteğe bağlı; yoksa bütün "
    "tablo tek profildir) ve `decimals` (0–8 JSON tam sayısı; `\"2\"`, `true`, `null` geçersiz; satır olmasa da "
    "doğrulanır); başka alan yoktur. Adı verilen sütunlar birbirinden farklıdır ve tabloda vardır.\n\n"
    "- Bir satır = bir profilin bir zaman noktası: o noktadaki referans ve test ortalama çözünen yüzdesi.\n"
    "- Zaman hücresi ondalık metin ve ≥ 0; yalnız eşleştirme denetimi içindir. Aynı profilde aynı zaman "
    "(sayısal değerce) iki kez geçerse girdi geçersizdir. Satır sırası sonucu değiştirmez.\n"
    "- Rt ve Tt ondalık metin ve ≥ 0 (üst sınır yok). Her profilde ΣRt > 0 olmalıdır.\n"
    "- FDA nokta seçimi koşulları uygulanmaz; verilen bütün satırlar kullanılır; profil başına n ≥ 1 yeterlidir.\n"
    "- f1 kesin kesirdir: 100·Σ|Rt − Tt| / ΣRt.\n"
    "- f2: S = Σ(Rt − Tt)² ve A = 1 + S/n kesin kesir; Decimal bağlamı C = Context(prec=50, ROUND_HALF_EVEN, "
    "Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow]) ile sırasıyla a = "
    "C.divide(A.pay, A.payda), s = C.sqrt(a), q = C.divide(100, s), L = C.log10(q), f2 = C.multiply(50, L). "
    "Başka cebirsel yol, `power`/`**`, `math` ve kayan nokta kullanılmaz. Bütün farklar sıfırsa f2 = 100.\n"
    "- `result`: kesin f1 ≤ 15 ve 50 basamaklı f2 ≥ 50 ise `similar`, değilse `not_similar`; karar yuvarlanmamış "
    "değerlerle verilir.\n"
    "- `f1` ve `f2` `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) tek adımda yuvarlanır, "
    "tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz; f2 negatif "
    "olabilir. `n` ondalıksız tam sayı metnidir. Yuvarlanmış f1 ya da f2 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Çıkış yeni tablodur: `group_column` (verilmişse), `n`, `f1`, `f2`, `result`; profil başına bir satır, "
    "profiller ilk görüldükleri sırayla. Diğer sütunlar çıkışa geçmez ve denetlenmez. `group_column` sabit "
    "adlardan biriyse girdi geçersizdir. Satırsız tablo: yalnız başlık.\n"
    "- Profil anahtarı ve sütun adları birebir dizgi eşitliğidir (harf duyarlı, kırpmasız); boş ve yalnız boşluk "
    "profil adları geçerli ve farklıdır; boş sütun adı geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). Boş, boşluklu, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "time_column", "reference_column", "test_column", "decimals"],
    "description": "Profil tablosu, zaman, referans ve test sütunlarının adları, isteğe bağlı profil sütunu ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "time_column": SUTUN_ADI, "reference_column": SUTUN_ADI, "test_column": SUTUN_ADI,
        "group_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "single-profile"]
SINIRLAR = ["decimals-range", "f1-limit", "f2-limit", "fraction-digits-max", "integer-digits-max",
            "minimum-profile", "no-rows", "non-negative", "reference-sum"]
UCLAR = ["duplicate-time", "exact-keys", "fixed-names", "identical-profiles", "negative-f2", "no-upper-limit",
         "row-order"]
KAPSAM = {
    "grouped": "İki profil tek tabloda, `group_column` ile (sözleşme örneği 1).",
    "single-profile": "`group_column` yok: bütün tablo tek profil, çıkışta grup sütunu yok.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"`, `true` ve satırsız tabloda 9 "
                      "INVALID_INPUT.",
    "f1-limit": "Kesin f1 = 15 `similar`; f1 = 15.00000001 `15.00` yazılır ama `not_similar`.",
    "f2-limit": "f2 tam 50 `similar`; 50'nin 10^−18 kadar altı `50.00` yazılır ama `not_similar`; hemen üstü "
                "`similar`.",
    "minimum-profile": "Tek noktalı profil (n = 1) geçerli.",
    "reference-sum": "ΣR = 0.00000001 geçerli; bir profilde bütün R = 0 INVALID_INPUT.",
    "non-negative": "Zaman `-0`, R `0`, T `0` geçerli; zaman, R ya da T'de en küçük eksi değer ve `-1` "
                    "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı f1 geçerli; 33 tam basamaklı f1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre geçerli; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: grup sütunlu ve grup sütunsuz yalnız başlık.",
    "duplicate-time": "Aynı profilde `30`/`30.0` ve `0`/`-0` zamanları INVALID_INPUT; farklı profillerde aynı zaman "
                      "geçerli.",
    "exact-keys": "`P`, `p`, `\"\"` ve `\" \"` dört ayrı profildir; ilk görülme sırasıyla yazılır.",
    "fixed-names": "Tabloda grup olmayan `f1` sütunu sorun değil; `group_column` `f2` ya da `n` INVALID_INPUT.",
    "identical-profiles": "Bütün farklar sıfır: f1 `0.00`, f2 tam `100.00`, `similar`.",
    "negative-f2": "Çok büyük fark: f2 = −1399.99… → `-1400.00` (eksi değerde half_up).",
    "no-upper-limit": "%100 üstü R ve T değerleri kabul edilir.",
    "row-order": "Satırlar karışık sırada: sonuç sıralı girdiyle aynı.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "duplicate-time-decimal-form"
OGRETI = ("f1 mutlak farkların referans toplamına oranıdır ve kesin kesirle hesaplanır. f2 için ortalama kare fark "
          "A = 1 + S/n kesin bulunur, sonra sözleşmedeki 50 basamaklı Decimal adımları (bölme, karekök, bölme, "
          "log10, çarpma) aynı sırayla uygulanır. Karar yuvarlanmamış değerlerle verilir: f1 ≤ 15 ve f2 ≥ 50. "
          "Yazılan değerler yalnız sonda bir kez `half_up` ile yuvarlanır.")
KAYNAK = ("Formüller ve ölçüt: U.S. FDA, Guidance for Industry, \"Dissolution Testing of Immediate Release Solid "
          "Oral Dosage Forms\" (Ağustos 1997; kamu malı). f1, S ve A beklenenleri elle kesin kesirle hesaplandı; "
          "f2'nin 50 basamaklı değerleri sözleşmedeki Decimal adımlarının ayrı küçük bir aritmetik hesabıyla "
          "bulundu ve sözleşmedeki elle hesaplanmış örneklerle (P2 ve örnek 2) karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Beceri koşusundan önce hesaplandı. f1 = 100·Σ|R − T| / ΣR kesin kesir (elle). S = Σ(R − T)², A = 1 + S/n kesin
kesir (elle). f2 sözleşmedeki 50 basamaklı adımlarla: a = A, s = √a, q = 100/s, L = log10 q, f2 = 50·L; adımlar
ayrı küçük bir aritmetik hesapla izlendi, değerler aşağıda. Karar kesin f1 ve 50 basamaklı f2 ile; yazım half_up.

Varsayımlar (sözleşme açıkça söylemiyor): yok; sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı.

## contract-example-1
Sözleşme örnek 1. P1: farklar 18, 6, 6, 0; f1 = 3000/270 = 11.11…; S = 396, A = 100, f2 = 50 → `50.00`, `similar`.
P2: farklar −2, −3, 1, 4; f1 = 1000/160 = 6.25; S = 30, A = 17/2;
f2 = 76.764526857142681666839225009903899919015562575925 → `76.76`, `similar`.

## contract-example-2
Sözleşme örnek 2. Farklar 10, 15, 17, 15, 5; f1 = 6200/265 = 23.396… → `23.4`; S = 864, A = 869/5;
f2 = 43.998755697183808401030993688855826126056147726157 → `44.0`; f1 > 15 → `not_similar`.

## identical-profiles
R = T = 20, 45, 70, 88: farklar 0; f1 = 0 → `0.00`; S = 0, A = 1, s = 1, q = 100, L = 2, f2 = 100 → `100.00`; `similar`.

## row-order
Örnek 2'nin satırları karışık sırada (20, 5, 30, 10, 15): toplamlar sıradan bağımsız → `5`, `23.4`, `44.0`,
`not_similar`.

## f1-limit
E: R 40, 60; T 32.5, 52.5 → farklar 7.5, 7.5; f1 = 1500/100 = 15 (kesin) → `15.00`. S = 112.5, A = 229/4 = 57.25;
f2 = 56.055612724701859907488698098058179580012163009525 → `56.06`; f1 ≤ 15 ve f2 ≥ 50 → `similar`.
U: T2 = 52.49999999 → fark 7.50000001; f1 = 15.00000001 → `15.00`; f2 = 56.055612710478241504378137593793467155711011870985
→ `56.06`; f1 > 15 → `not_similar`.

## f2-limit
E: P1 verisi → f2 = 50 tam → `similar`.
B: R4 = 90.00000001, T4 = 90 → S = 396 + 10^−16, A = 100 + 2.5·10^−17;
f2 = 49.999999999999999997285659488104676077519736820758 → `50.00` ama f2 < 50 → `not_similar`;
f1 = 100·30.00000001/270.00000001 = 11.11111111440… → `11.11`.
U: T1 = 22.00000001 → fark 17.99999999; S = 395.9999996400000001, A < 100;
f2 = 50.000000009771625844506057239720934024549757793990 → `50.00`, `similar`; f1 = 100·29.99999999/270 = 11.1111… →
`11.11`.

## minimum-profile
N1: tek nokta R 50, T 45 → n 1; f1 = 500/50 = 10 → `10.00`; S = 25, A = 26;
f2 = 64.625666300729550889493898683329463560052023253770 → `64.63`; `similar`.
RM: tek nokta R 0.00000001, T 0 → f1 = 100 → `100.00`; S = 10^−16, A = 1 + 10^−16;
f2 = 99.999999999999998914263795241870485158987940614960 → `100.00`; f1 > 15 → `not_similar`.

## non-negative
decimals 3. Zaman `-0`, 15, 30; R 0, 30, 60; T 0, 25, 61 → farklar 0, 5, −1; f1 = 600/90 = 6.666… → `6.667`;
S = 26, A = 29/3; f2 = 75.368081420517658749054528507146507948645861157590 → `75.368`; `similar`.

## decimals-range
P2 verisi (R 10, 30, 50, 70; T 12, 33, 49, 66). decimals 0: f1 6.25 → `6`; f2 76.7645… → `77`. decimals 8: f1
`6.25000000`; f2 76.76452685|714… → `76.76452686`. Her ikisi `similar`. decimals 9, -1, `"2"`, `true`, satırsız
tabloda 9 → INVALID_INPUT.

## no-rows
Satırsız tablo: grup sütunu `urun` ile → [urun, n, f1, f2, result], rows []; grup sütunu olmadan → [n, f1, f2,
result], rows [].

## integer-digits-max
Tek nokta R 1, T 999999999999999999999999999999 (30 dokuz): |fark| = 999999999999999999999999999998;
f1 = 100·|fark| / 1 = 99999999999999999999999999999800 (32 tam basamak) → `99999999999999999999999999999800.00`.
S = fark², A = S + 1; s = 999999999999999999999999999998.00000000000000000000, q = 1.0000000000000000000000000000020·10^−28,
L = −27.999999999999999999999999999999131411036193496345,
f2 = −1399.9999999999999999999999999999565705518096748172 → `-1400.00`; `not_similar`.
T = 1000000000000000000000000000001 → |fark| = 10^30 → f1 = 10^32 (33 tam basamak) → INVALID_INPUT.

## exact-keys
Profiller ilk görülme sırasıyla `" "`, `p`, `P`, `""`; `f1` adlı (grup olmayan) sütun çıkışa geçmez.
- `" "`: R 80, T 40 → f1 = 50 → `50.00`; S = 1600, A = 1601;
  f2 = 19.890216702017506670171485886073706778659612698237 → `19.89`; `not_similar`.
- `p`: R 20, 50; T 30, 60 → f1 = 2000/70 = 28.571… → `28.57`; S = 200, A = 101;
  f2 = 49.891965655433935643120295544426552169517766119840 → `49.89`; `not_similar`.
- `P`: R 20, 50; T 18, 47 → f1 = 500/70 = 7.142… → `7.14`; S = 13, A = 15/2;
  f2 = 78.123468415207498828311247154846768608406272468340 → `78.12`; `similar`.
- `""`: R = T = 20, 50 → `0.00`, `100.00`, `similar`.

## no-upper-limit
R 50, 95, 105, 110; T 48, 92, 101, 104 → farklar 2, 3, 4, 6; f1 = 1500/360 = 4.1666… → `4.17`; S = 65, A = 69/4;
f2 = 69.080272514767676856616819348567029865968496609935 → `69.08`; `similar`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
G4 = ["urun", "dk", "R", "T"]
U3 = ["dk", "R", "T"]
GO = ["urun", "n", "f1", "f2", "result"]
UO = ["n", "f1", "f2", "result"]


def DF(satirlar, ondalik=2, grup="urun", sutunlar=None, zaman="dk", ref="R", test="T"):
    girdi = {"table": T(sutunlar or (G4 if grup is not None else U3), satirlar), "time_column": zaman,
             "reference_column": ref, "test_column": test, "decimals": ondalik}
    if grup is not None:
        girdi["group_column"] = grup
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def PROFIL(ad, noktalar):
    return [[ad, z, r, t] for z, r, t in noktalar]


P1 = [("10", "40", "22"), ("20", "60", "54"), ("30", "80", "74"), ("45", "90", "90")]
P2 = [("10", "10", "12"), ("20", "30", "33"), ("30", "50", "49"), ("45", "70", "66")]
ORN2 = [["5", "15", "5"], ["10", "35", "20"], ["15", "55", "38"], ["20", "75", "60"], ["30", "85", "80"]]
P2U = [list(n) for n in P2]
N30 = "9" * 30
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["f2-limit", "grouped"],
     "oracle": "contract-example-1", "input": DF(PROFIL("P1", P1) + PROFIL("P2", P2)),
     "expected": SONUC(GO, [["P1", "4", "11.11", "50.00", "similar"], ["P2", "4", "6.25", "76.76", "similar"]])},
    {"id": "contract-example-2", "case": "typical", "covers": ["single-profile"], "oracle": "contract-example-2",
     "input": DF(ORN2, 1, None), "expected": SONUC(UO, [["5", "23.4", "44.0", "not_similar"]])},
    # sınırlar
    {"id": "f1-limit", "case": "boundary", "covers": ["f1-limit"], "oracle": "f1-limit",
     "input": DF(PROFIL("E", [("10", "40", "32.5"), ("20", "60", "52.5")])
                 + PROFIL("U", [("10", "40", "32.5"), ("20", "60", "52.49999999")])),
     "expected": SONUC(GO, [["E", "2", "15.00", "56.06", "similar"], ["U", "2", "15.00", "56.06", "not_similar"]])},
    {"id": "f2-limit", "case": "boundary", "covers": ["f2-limit"], "oracle": "f2-limit",
     "input": DF(PROFIL("E", P1) + PROFIL("B", P1[:3] + [("45", "90.00000001", "90")])
                 + PROFIL("U", [("10", "40", "22.00000001")] + P1[1:])),
     "expected": SONUC(GO, [["E", "4", "11.11", "50.00", "similar"], ["B", "4", "11.11", "50.00", "not_similar"],
                            ["U", "4", "11.11", "50.00", "similar"]])},
    {"id": "minimum-profile", "case": "boundary", "covers": ["minimum-profile", "reference-sum"],
     "oracle": "minimum-profile", "input": DF([["N1", "5", "50", "45"], ["RM", "5", "0.00000001", "0"]]),
     "expected": SONUC(GO, [["N1", "1", "10.00", "64.63", "similar"], ["RM", "1", "100.00", "100.00",
                                                                        "not_similar"]])},
    {"id": "reference-sum-zero", "case": "invalid", "covers": ["reference-sum"], "oracle": "sozlesme",
     "input": DF(PROFIL("P", P2) + PROFIL("Z", [("10", "0", "5"), ("20", "0", "10")]))},
    {"id": "non-negative-zeros", "case": "boundary", "covers": ["non-negative"], "oracle": "non-negative",
     "input": DF([["-0", "0", "0"], ["15", "30", "25"], ["30", "60", "61"]], 3, None),
     "expected": SONUC(UO, [["3", "6.667", "75.368", "similar"]])},
    {"id": "reference-negative-min", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": DF([["10", "40", "30"], ["20", "-0.00000001", "0"]], 2, None)},
    {"id": "test-negative", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": DF([["10", "40", "-1"]], 2, None)},
    {"id": "time-negative-min", "case": "invalid", "covers": ["non-negative"], "oracle": "sozlesme",
     "input": DF([["-0.00000001", "40", "30"], ["20", "60", "50"]], 2, None)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "single-profile"],
     "oracle": "decimals-range", "input": DF(P2U, 0, None), "expected": SONUC(UO, [["4", "6", "77", "similar"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": DF(P2U, 8, None), "expected": SONUC(UO, [["4", "6.25000000", "76.76452686", "similar"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": DF(P2U, 9, None)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": DF(P2U, -1, None)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": DF(P2U, "2", None)},
    {"id": "decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": DF(P2U, True, None)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": DF([], 9)},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["grouped", "no-rows"], "oracle": "no-rows",
     "input": DF([]), "expected": SONUC(GO, [])},
    {"id": "no-rows-single", "case": "boundary", "covers": ["no-rows", "single-profile"], "oracle": "no-rows",
     "input": DF([], 2, None), "expected": SONUC(UO, [])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "negative-f2"],
     "oracle": "integer-digits-max", "input": DF([["0", "1", N30]], 2, None),
     "expected": SONUC(UO, [["1", "99999999999999999999999999999800.00", "-1400.00", "not_similar"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": DF([["0", "1", "1" + "0" * 29 + "1"]], 2, None)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": DF([["10", "40.000000001", "30"]], 2, None)},
    # uçlar
    {"id": "identical-profiles", "case": "edge", "covers": ["identical-profiles"], "oracle": "identical-profiles",
     "input": DF([["10", "20", "20"], ["20", "45", "45"], ["30", "70", "70"], ["45", "88", "88"]], 2, None),
     "expected": SONUC(UO, [["4", "0.00", "100.00", "similar"]])},
    {"id": "row-order", "case": "edge", "covers": ["row-order"], "oracle": "row-order",
     "input": DF([ORN2[3], ORN2[0], ORN2[4], ORN2[1], ORN2[2]], 1, None),
     "expected": SONUC(UO, [["5", "23.4", "44.0", "not_similar"]])},
    {"id": "exact-keys", "case": "edge", "covers": ["exact-keys", "fixed-names", "identical-profiles"],
     "oracle": "exact-keys",
     "input": DF([[" ", "15", "80", "40", "x"], ["p", "30", "50", "60", ""], ["P", "30", "50", "47", "1e3"],
                  ["", "15", "20", "20", "-"], ["P", "15", "20", "18", " "], ["p", "15", "20", "30", "f1"],
                  ["", "30", "50", "50", "0"]], 2, "grup", ["grup", "dk", "R", "T", "f1"]),
     "expected": SONUC(["grup", "n", "f1", "f2", "result"],
                       [[" ", "1", "50.00", "19.89", "not_similar"], ["p", "2", "28.57", "49.89", "not_similar"],
                        ["P", "2", "7.14", "78.12", "similar"], ["", "2", "0.00", "100.00", "similar"]])},
    {"id": "no-upper-limit", "case": "edge", "covers": ["no-upper-limit"], "oracle": "no-upper-limit",
     "input": DF([["10", "50", "48"], ["20", "95", "92"], ["30", "105", "101"], ["45", "110", "104"]], 2, None),
     "expected": SONUC(UO, [["4", "4.17", "69.08", "similar"]])},
    {"id": "duplicate-time-decimal-form", "case": "invalid", "covers": ["duplicate-time"], "oracle": "sozlesme",
     "input": DF(PROFIL("P2", P2) + PROFIL("P1", [("10", "40", "22"), ("30", "80", "74"), ("30.0", "90", "90")]))},
    {"id": "duplicate-time-zero", "case": "invalid", "covers": ["duplicate-time"], "oracle": "sozlesme",
     "input": DF([["0", "0", "0"], ["15", "40", "35"], ["-0", "0", "0"]], 2, None)},
    {"id": "group-fixed-f2", "case": "invalid", "covers": ["fixed-names"], "oracle": "sozlesme",
     "input": DF(PROFIL("P2", P2), 2, "f2", ["f2", "dk", "R", "T"])},
    {"id": "group-fixed-n", "case": "invalid", "covers": ["fixed-names"], "oracle": "sozlesme",
     "input": DF(PROFIL("P2", P2), 2, "n", ["n", "dk", "R", "T"])},
    # önkoşullar ve şema
    {"id": "reference-equals-test", "case": "invalid", "oracle": "sozlesme",
     "input": DF(PROFIL("P2", P2), 2, test="R")},
    {"id": "unknown-group-column", "case": "invalid", "oracle": "sozlesme",
     "input": DF(PROFIL("P2", P2), 2, "Urun")},
    {"id": "reference-empty", "case": "invalid", "oracle": "sozlesme",
     "input": DF([["10", "40", "30"], ["20", "", "50"]], 2, None)},
    {"id": "reference-exponent", "case": "invalid", "oracle": "sozlesme",
     "input": DF([["10", "4e1", "30"]], 2, None)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": DF([["10", "40", "30"], ["20", "60"]], 2, None)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**DF(P2U, 2, None), "min_points": 3}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in DF(P2U, 2, None).items() if k != "test_column"}},
]
