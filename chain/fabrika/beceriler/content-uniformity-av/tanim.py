from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "content-uniformity-av"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the content uniformity acceptance value AV = |M - mean| + k*s per batch from unit assay "
            "results (n 10 or 30) and check it against L1 = 15.0 and, for n = 30, L2 = 25 percent of M.")
GOVDE = (
    "Birim içerik sonuçlarından (etiket miktarının yüzdesi) parti (grup) başına kabul değerini AV = |M − X̄| + k·s "
    "hesaplar ve L1 = 15.0 (n = 30'da ayrıca L2 = %25) ölçütüyle karşılaştırır. Kaynak: U.S. FDA, Guidance for "
    "Industry, \"Q4B Evaluation and Recommendation of Pharmacopoeial Texts for Use in the ICH Regions, Annex 6: "
    "Uniformity of Dosage Units General Chapter\" (Ph. Eur. 2.9.40, JP 6.02, USP <905> uyumlaştırılmış bölümü).\n\n"
    "Girdi: `table`, `value_column`, `group_column` (isteğe bağlı; yoksa bütün tablo tek partidir) ve `decimals` "
    "(0–8 JSON tam sayısı; `\"2\"`, `true`, `null` geçersiz; satır olmasa da doğrulanır); başka alan yoktur; "
    "`value_column` ile `group_column` farklıdır ve tabloda vardır.\n\n"
    "- Bir satır = bir dozaj biriminin içerik sonucu; aynı değer birden çok satırda geçebilir, her satır ayrı "
    "birimdir. Değer ondalık metin ve ≥ 0.\n"
    "- Parti başına n yalnız 10 (k = 2.4) ya da 30 (k = 2.0) olabilir; başka n geçersizdir.\n"
    "- X̄ = Σx / n kesin kesir. M: 98.5 ≤ X̄ ≤ 101.5 ise M = X̄; X̄ < 98.5 ise 98.5; X̄ > 101.5 ise 101.5 "
    "(T ≤ 101.5 varsayılır).\n"
    "- V = Σ(x − X̄)² / (n − 1) kesin kesir; s = 0 geçerlidir.\n"
    "- Decimal bağlamı C = Context(prec=50, ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, "
    "DivisionByZero, Overflow]) ile sırasıyla v = C.divide(V.pay, V.payda), s = C.sqrt(v), ks = C.multiply(k, s), "
    "d = C.divide(D.pay, D.payda) (D = |M − X̄|), AV = C.add(d, ks). `math` ve kayan nokta kullanılmaz.\n"
    "- `result` yuvarlanmamış değerlerle: n = 10: AV ≤ 15 ise `pass`; n = 30: AV ≤ 15 ve her x için "
    "0.75·M ≤ x ≤ 1.25·M (kesin, sınırlar dahil) ise `pass`; değilse `fail`. n = 10'da L2 denetlenmez ve `fail` "
    "1. aşama ölçütünün sağlanmadığı anlamındadır.\n"
    "- `mean` kesin X̄'dan, `reference_value` kesin M'den, `stdev` ve `av` 50 basamaklı değerden `decimals` kesir "
    "basamağına `half_up` ile tek adımda yuvarlanır, tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise "
    "nokta yok); negatif sıfır yazılmaz. `n` tam sayı metnidir. Yuvarlanmış bir değer 32 tam basamağı aşarsa "
    "girdi geçersizdir.\n"
    "- Çıkış yeni tablodur: `group_column` (verilmişse), `n`, `mean`, `stdev`, `reference_value`, `av`, "
    "`result`; parti başına bir satır, ilk görülme sırasıyla. Diğer sütunlar çıkışa geçmez ve denetlenmez. "
    "`group_column` sabit adlardan biriyse girdi geçersizdir. Satırsız tablo: yalnız başlık.\n"
    "- Parti anahtarı ve sütun adları birebir dizgi eşitliğidir (harf duyarlı, kırpmasız); boş ve yalnız boşluk "
    "parti adları geçerli ve farklıdır; boş sütun adı geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). Boş, boşluklu, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir. Kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "value_column", "decimals"],
    "description": "Birim sonuç tablosu, değer sütununun adı, isteğe bağlı parti sütunu ve kesir basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "stage-one", "stage-two", "ungrouped"]
SINIRLAR = ["av-limit", "decimals-range", "fraction-digits-max", "integer-digits-max", "l2-limits", "no-rows",
            "reference-band", "unit-count", "zero-value"]
UCLAR = ["decimal-forms", "exact-keys", "fixed-names", "half-up-tie", "unrounded-decision", "zero-stdev"]
KAPSAM = {
    "grouped": "İki parti `group_column` ile (sözleşme örneği 1).",
    "ungrouped": "`group_column` yok: bütün tablo tek parti, çıkışta parti sütunu yok.",
    "stage-one": "n = 10, k = 2.4: geçen (örnek 1) ve L1'i aşan (örnek 3) parti.",
    "stage-two": "n = 30, k = 2.0: geçen parti ve L2 ihlaliyle kalan parti (örnek 2).",
    "unit-count": "n = 10 ve 30 geçerli; 9, 11, 29, 31 INVALID_INPUT.",
    "av-limit": "s = 5, D = 3: AV tam 15 `pass`; bütün değerler 0.00000001 düşük: AV 15.00000001 `fail`.",
    "reference-band": "X̄ = 98.5 ve 101.5 → M = X̄; 98.49999999 → M = 98.5; 101.50000001 → M = 101.5.",
    "l2-limits": "n = 30, M = 100: 75 ve 125 (0.75·M ve 1.25·M) `pass`; 74.99999999 ve 125.00000001 `fail`.",
    "zero-value": "Değer `0` ve `-0` geçerli; -0.00000001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `\"2\"` ve satırsız tabloda 9 INVALID_INPUT.",
    "no-rows": "Satırsız tablo: parti sütunlu ve sütunsuz yalnız başlık.",
    "integer-digits-max": "32 tam basamaklı `mean` ve `av` geçerli; 33 tam basamaklı `av` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değer geçerli; 9 kesir basamağı INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: X̄ = 99.125 → `99.13`; M = 101.5, decimals 0 → `102`.",
    "unrounded-decision": "AV = 15.00000001 `15.00` yazılır ama `fail`; L2 sınırı dışındaki 74.99999999 X̄ `100.0000` "
                          "yazılsa da kesin 0.75·M ile karşılaştırılır.",
    "zero-stdev": "Bütün değerler eşit: s = 0, AV = |M − X̄|.",
    "exact-keys": "`B`, `A`, `b`, `\" \"`, `\"\"` beş ayrı parti; ilk görülme sırasıyla yazılır.",
    "fixed-names": "Tabloda parti olmayan `av` sütunu sorun değil; `group_column` `av` INVALID_INPUT.",
    "decimal-forms": "`099.20`, `0100.4`, `101.00000000` gibi yazımlar sayısal değerleriyle (örnek 1 A ile aynı sonuç).",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "unit-count-nine"
OGRETI = ("Ortalama ve sapma kesin kesirle bulunur. Referans değer M, ortalama 98.5–101.5 aralığındaysa ortalamanın "
          "kendisi, değilse en yakın sınırdır. AV = |M − X̄| + k·s, k n = 10'da 2.4, n = 30'da 2.0; karekök ve "
          "toplam sözleşmedeki 50 basamaklı Decimal adımlarıyla. Parti AV ≤ 15 ise (n = 30'da ayrıca her birim "
          "0.75·M–1.25·M içindeyse) geçer; karar yuvarlanmamış değerlerle verilir.")
KAYNAK = ("Formül, k değerleri, M kuralı ve L1/L2: U.S. FDA, Q4B Annex 6 \"Uniformity of Dosage Units General "
          "Chapter\" (kamu malı; uyumlaştırılmış Ph. Eur. 2.9.40 / JP 6.02 / USP <905> bölümünün yaygın yayımlanmış "
          "tanımı). X̄, M, V ve D beklenenleri elle kesin kesirle hesaplandı; s ve AV'nin 50 basamaklı değerleri "
          "sözleşmedeki Decimal adımlarının ayrı küçük bir aritmetik hesabıyla bulundu ve sözleşmedeki elle "
          "hesaplanmış örneklerle karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Beceri koşusundan önce hesaplandı. X̄ = Σx/n, M (98.5–101.5 bandı), V = Σ(x − X̄)²/(n − 1) ve D = |M − X̄| elle
kesin kesirle. s = √V, ks = k·s ve AV = D + ks sözleşmedeki 50 basamaklı adımlarla; adımlar ayrı küçük bir
aritmetik hesapla izlendi. Karar yuvarlanmamış AV ve kesin L2 sınırlarıyla; yazım half_up.

Varsayımlar (sözleşme açıkça söylemiyor): yok; sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı.

## contract-example-1
Sözleşme örnek 1. A: X̄ = 99.95 = M, V = 713/360, s = 1.4073221221723033639365569165449749012597407550565,
AV = 3.3775730932135280734477365997079397630233778121356 → `99.95`, `1.41`, `99.95`, `3.38`, `pass`.
B: X̄ = 96.5 → M = 98.5, D = 2, V = 593/450, s = 1.1479450238481709528951822514424788390486733327510,
AV = 4.7550680572356102869484374034619492137168159986024 → `96.50`, `1.15`, `98.50`, `4.76`, `pass`.

## contract-example-2
Sözleşme örnek 2. 29 × 100 ve 70: X̄ = 99 = M, V = 30, s = √30 = 5.4772255750516611345696978280080213395274469499798,
AV = 10.954451150103322269139395656016042679054893899960 → `10.95` ≤ 15; 70 < 0.75·99 = 74.25 → `fail`.

## contract-example-3
Sözleşme örnek 3 (decimals 1). X̄ = 100 = M, V = 124, s = 11.135528725660043844238942597837099040952786755141,
AV = 26.725268941584105226173462234809037698286688212338 → `100.0`, `11.1`, `100.0`, `26.7`; AV > 15 → `fail`.

## stage-two-pass
n = 30, decimals 2. Değerler: 99.5, 100.2, 98.8, 101.1, 100.0, 99.4, 100.7, 98.9, 100.3, 99.6, 101.4, 99.0, 100.1,
98.6, 100.9, 99.8, 100.5, 99.2, 101.0, 99.9, 100.4, 98.7, 100.6, 99.3, 100.8, 99.7, 100.0, 99.1, 101.2, 100.3.
Σx = 2999 → X̄ = 2999/30 = 99.9666… → `99.97` = M. Σ(x − X̄)² = 18.6666… → V = 56/87;
s = 0.80229555708575392177929245105107743225231171044789 → `0.80`; ks = 2.0·s,
AV = 1.6045911141715078435585849021021548645046234208958 → `1.60`. L2: 0.75·M = 74.975, 1.25·M = 124.958…, bütün
değerler içinde → `pass`.

## av-limit
n = 10, decimals 2. Değerler 101.5, 89.5, 101.5, 89.5, 101.5, 89.5, 97, 94, 97, 94: Σx = 955, X̄ = 95.5 → M = 98.5,
D = 3. Sapmalar ±6 (6 kez) ve ±1.5 (4 kez): Σ = 216 + 9 = 225, V = 25, s = 5, ks = 12, AV = 15 → `15.00`, `pass`
(sınır dahil). Her değer 0.00000001 düşük: X̄ = 95.49999999, D = 3.00000001, V = 25 değişmez, AV = 15.00000001 →
`15.00` ama `fail`.

## reference-band
decimals 8, her partide 10 eşit değer (s = 0, `stdev` `0.00000000`).
L98: 98.5 → X̄ = M = 98.5, AV 0 → `98.50000000`, `98.50000000`, `0.00000000`, `pass`.
LBA: 98.49999999 → M = 98.5, D = 0.00000001 → AV `0.00000001`, `pass`.
L101: 101.5 → M = 101.5, AV `0.00000000`, `pass`.
LUS: 101.50000001 → M = 101.5, AV `0.00000001`, `pass`.

## l2-limits
n = 30, decimals 4, M = X̄. Tam: 28 × 100, 75 ve 125 → X̄ = 100 = M; 0.75·M = 75 ve 1.25·M = 125 dahil;
V = 1250/29, s = 6.5653216429861278324667336441020025908281944763333 → `6.5653`;
AV = 13.130643285972255664933467288204005181656388952667 → `13.1306`; `pass`.
Alt dışı: 75 yerine 74.99999999 → X̄ = 99.9999999996666… → `100.0000`; 0.75·M = 74.99999999975 > 74.99999999 → `fail`;
s = 6.5653216442991921611865118812399131717245840938479 → `6.5653`, AV 13.1306432885… → `13.1306`.
Üst dışı: 125 yerine 125.00000001 → X̄ = 100.0000000003333…; 1.25·M = 125.00000000041666… < 125.00000001 → `fail`;
s ve AV alt dışıyla aynı (sapmalar simetrik) → `6.5653`, `13.1306`.

## zero-value
n = 10, decimals 2: 9 × `0` ve `-0` → X̄ = 0, M = 98.5, D = 98.5, s = 0 → `0.00`, `0.00`, `98.50`, `98.50`, `fail`.

## decimals-range
n = 10, 5 × 99 ve 5 × 101: X̄ = 100 = M, V = 10/9, s = 1.0540925533894597773329645148109061779065183797751,
AV = 2.5298221281347034655991148355461748269756441114602. decimals 0 → `100`, `1`, `100`, `3`, `pass`.
decimals 8 → `100.00000000`, `1.05409255`, `100.00000000`, `2.52982213`, `pass`.

## no-rows
Satırsız tablo: parti sütunuyla → [parti, n, mean, stdev, reference_value, av, result]; parti sütunu olmadan →
[n, mean, stdev, reference_value, av, result]; rows [].

## integer-digits-max
decimals 0, 10 × 99999999999999999999999999999999 (32 dokuz): X̄ = aynı, s = 0, M = 101.5 → `102` (tam yarı,
yukarı); D = 99999999999999999999999999999897.5 → AV → `99999999999999999999999999999898` (32 basamak); `fail`.
9 × 32 dokuz ve 1 × 0: X̄ = 0.9·N, s = N/√10, AV = 165894663844041103967973445066282.0858… (33 tam basamak) →
INVALID_INPUT.

## half-up-tie
n = 10, decimals 2: 9 × 99 ve 100.25 → X̄ = 991.25/10 = 99.125 → `99.13` = M; V = 5/32,
s = 0.39528470752104741649986169305408981671494439241565 → `0.40`;
AV = 0.94868329805051379959966806332981556011586654179756 → `0.95`; `pass`.

## exact-keys
decimals 1, partiler satırlarda karışık, ilk görülme sırası `B`, `A`, `b`, `" "`, `""`; her biri 10 eşit değer
(s = 0). `av` adlı (parti olmayan) sütun çıkışa geçmez.
B 100 → `100.0`, `0.0`, `100.0`, `0.0`, `pass`. A 97 → M 98.5, AV 1.5 → `97.0`, `0.0`, `98.5`, `1.5`, `pass`.
b 103 → M 101.5, AV 1.5 → `103.0`, `0.0`, `101.5`, `1.5`, `pass`. `" "` 80 → M 98.5, AV 18.5 → `fail`.
`""` 101 → `101.0`, `0.0`, `101.0`, `0.0`, `pass`.

## decimal-forms
Örnek 1 A değerlerinin farklı yazımı (`099.20`, `101.50`, `098.7`, `0100.4`, `97.90`, `102.1`, `99.80`, `100.60`,
`98.3`, `101.00000000`) → A ile aynı: `99.95`, `1.41`, `99.95`, `3.38`, `pass`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
OG = ["n", "mean", "stdev", "reference_value", "av", "result"]


def CU(satirlar, ondalik=2, grup="parti", sutunlar=None, deger="icerik"):
    girdi = {"table": T(sutunlar or (["parti", "icerik"] if grup is not None else ["icerik"]), satirlar),
             "value_column": deger, "decimals": ondalik}
    if grup is not None:
        girdi["group_column"] = grup
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def PARTI(ad, degerler):
    return [[ad, d] for d in degerler]


def TEK(degerler):
    return [[d] for d in degerler]


GO = ["parti"] + OG
A = ["99.2", "101.5", "98.7", "100.4", "97.9", "102.1", "99.8", "100.6", "98.3", "101.0"]
B = ["95.0", "97.5", "96.2", "98.1", "94.8", "96.9", "97.3", "95.6", "96.0", "97.6"]
S2 = ["99.5", "100.2", "98.8", "101.1", "100.0", "99.4", "100.7", "98.9", "100.3", "99.6", "101.4", "99.0", "100.1",
      "98.6", "100.9", "99.8", "100.5", "99.2", "101.0", "99.9", "100.4", "98.7", "100.6", "99.3", "100.8", "99.7",
      "100.0", "99.1", "101.2", "100.3"]
AV15 = ["101.5", "89.5", "101.5", "89.5", "101.5", "89.5", "97", "94", "97", "94"]
AV15U = ["101.49999999", "89.49999999", "101.49999999", "89.49999999", "101.49999999", "89.49999999",
         "96.99999999", "93.99999999", "96.99999999", "93.99999999"]
YUZ = ["100"] * 14
N32 = "9" * 32
D01 = ["99", "101"] * 5
KEYS = [("B", "100"), ("A", "97"), ("b", "103"), (" ", "80"), ("", "101")]
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["grouped", "stage-one"],
     "oracle": "contract-example-1", "input": CU(PARTI("A", A) + PARTI("B", B)),
     "expected": SONUC(GO, [["A", "10", "99.95", "1.41", "99.95", "3.38", "pass"],
                            ["B", "10", "96.50", "1.15", "98.50", "4.76", "pass"]])},
    {"id": "contract-example-2", "case": "typical", "covers": ["l2-limits", "stage-two", "ungrouped"],
     "oracle": "contract-example-2", "input": CU(TEK(["100"] * 29 + ["70"]), 2, None),
     "expected": SONUC(OG, [["30", "99.00", "5.48", "99.00", "10.95", "fail"]])},
    {"id": "contract-example-3", "case": "typical", "covers": ["stage-one", "ungrouped"],
     "oracle": "contract-example-3",
     "input": CU(TEK(["90", "110", "85", "115", "92", "108", "88", "112", "95", "105"]), 1, None),
     "expected": SONUC(OG, [["10", "100.0", "11.1", "100.0", "26.7", "fail"]])},
    {"id": "stage-two-pass", "case": "typical", "covers": ["stage-two", "ungrouped"], "oracle": "stage-two-pass",
     "input": CU(TEK(S2), 2, None), "expected": SONUC(OG, [["30", "99.97", "0.80", "99.97", "1.60", "pass"]])},
    # sınırlar
    {"id": "unit-count-nine", "case": "invalid", "covers": ["unit-count"], "oracle": "sozlesme",
     "input": CU(PARTI("A", A) + PARTI("B", B[:9]))},
    {"id": "unit-count-eleven", "case": "invalid", "covers": ["unit-count"], "oracle": "sozlesme",
     "input": CU(TEK(A + ["100"]), 2, None)},
    {"id": "unit-count-twenty-nine", "case": "invalid", "covers": ["unit-count"], "oracle": "sozlesme",
     "input": CU(TEK(S2[:29]), 2, None)},
    {"id": "unit-count-thirty-one", "case": "invalid", "covers": ["unit-count"], "oracle": "sozlesme",
     "input": CU(TEK(S2 + ["100"]), 2, None)},
    {"id": "av-limit", "case": "boundary", "covers": ["av-limit", "unrounded-decision"], "oracle": "av-limit",
     "input": CU(PARTI("E", AV15) + PARTI("U", AV15U)),
     "expected": SONUC(GO, [["E", "10", "95.50", "5.00", "98.50", "15.00", "pass"],
                            ["U", "10", "95.50", "5.00", "98.50", "15.00", "fail"]])},
    {"id": "reference-band", "case": "boundary", "covers": ["reference-band", "zero-stdev"],
     "oracle": "reference-band",
     "input": CU(PARTI("L98", ["98.5"] * 10) + PARTI("LBA", ["98.49999999"] * 10) + PARTI("L101", ["101.5"] * 10)
                 + PARTI("LUS", ["101.50000001"] * 10), 8),
     "expected": SONUC(GO, [["L98", "10", "98.50000000", "0.00000000", "98.50000000", "0.00000000", "pass"],
                            ["LBA", "10", "98.49999999", "0.00000000", "98.50000000", "0.00000001", "pass"],
                            ["L101", "10", "101.50000000", "0.00000000", "101.50000000", "0.00000000", "pass"],
                            ["LUS", "10", "101.50000001", "0.00000000", "101.50000000", "0.00000001", "pass"]])},
    {"id": "l2-limits", "case": "boundary", "covers": ["l2-limits", "unrounded-decision"], "oracle": "l2-limits",
     "input": CU(PARTI("E", YUZ + ["75"] + YUZ + ["125"]) + PARTI("ALT", YUZ + ["74.99999999"] + YUZ + ["125"])
                 + PARTI("UST", YUZ + ["75"] + YUZ + ["125.00000001"]), 4),
     "expected": SONUC(GO, [["E", "30", "100.0000", "6.5653", "100.0000", "13.1306", "pass"],
                            ["ALT", "30", "100.0000", "6.5653", "100.0000", "13.1306", "fail"],
                            ["UST", "30", "100.0000", "6.5653", "100.0000", "13.1306", "fail"]])},
    {"id": "zero-value", "case": "boundary", "covers": ["zero-stdev", "zero-value"], "oracle": "zero-value",
     "input": CU(TEK(["0"] * 9 + ["-0"]), 2, None),
     "expected": SONUC(OG, [["10", "0.00", "0.00", "98.50", "98.50", "fail"]])},
    {"id": "value-negative-min", "case": "invalid", "covers": ["zero-value"], "oracle": "sozlesme",
     "input": CU(TEK(["0"] * 9 + ["-0.00000001"]), 2, None)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": CU(TEK(D01), 0, None), "expected": SONUC(OG, [["10", "100", "1", "100", "3", "pass"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": CU(TEK(D01), 8, None),
     "expected": SONUC(OG, [["10", "100.00000000", "1.05409255", "100.00000000", "2.52982213", "pass"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CU(TEK(D01), 9, None)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CU(TEK(D01), -1, None)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CU(TEK(D01), "2", None)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": CU([], 9)},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["grouped", "no-rows"], "oracle": "no-rows",
     "input": CU([]), "expected": SONUC(GO, [])},
    {"id": "no-rows-ungrouped", "case": "boundary", "covers": ["no-rows", "ungrouped"], "oracle": "no-rows",
     "input": CU([], 2, None), "expected": SONUC(OG, [])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max", "zero-stdev"],
     "oracle": "integer-digits-max", "input": CU(TEK([N32] * 10), 0, None),
     "expected": SONUC(OG, [["10", N32, "0", "102", "99999999999999999999999999999898", "fail"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CU(TEK([N32] * 9 + ["0"]), 0, None)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CU(TEK(A[:9] + ["100.000000001"]), 2, None)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": CU(TEK(["99"] * 9 + ["100.25"]), 2, None),
     "expected": SONUC(OG, [["10", "99.13", "0.40", "99.13", "0.95", "pass"]])},
    {"id": "exact-keys", "case": "edge", "covers": ["exact-keys", "fixed-names", "zero-stdev"],
     "oracle": "exact-keys",
     "input": CU([[ad, deger, "x" if i % 2 else ""] for i in range(10) for ad, deger in KEYS], 1, "lot",
                 ["lot", "icerik", "av"]),
     "expected": SONUC(["lot"] + OG, [["B", "10", "100.0", "0.0", "100.0", "0.0", "pass"],
                                      ["A", "10", "97.0", "0.0", "98.5", "1.5", "pass"],
                                      ["b", "10", "103.0", "0.0", "101.5", "1.5", "pass"],
                                      [" ", "10", "80.0", "0.0", "98.5", "18.5", "fail"],
                                      ["", "10", "101.0", "0.0", "101.0", "0.0", "pass"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "fraction-digits-max"],
     "oracle": "decimal-forms",
     "input": CU(TEK(["099.20", "101.50", "098.7", "0100.4", "97.90", "102.1", "99.80", "100.60", "98.3",
                      "101.00000000"]), 2, None),
     "expected": SONUC(OG, [["10", "99.95", "1.41", "99.95", "3.38", "pass"]])},
    {"id": "group-fixed-av", "case": "invalid", "covers": ["fixed-names"], "oracle": "sozlesme",
     "input": CU(PARTI("A", A), 2, "av", ["av", "icerik"])},
    # önkoşullar ve şema
    {"id": "value-equals-group", "case": "invalid", "oracle": "sozlesme",
     "input": CU(PARTI("A", A), 2, "icerik")},
    {"id": "unknown-value-column", "case": "invalid", "oracle": "sozlesme",
     "input": CU(PARTI("A", A), 2, "parti", deger="Icerik")},
    {"id": "value-empty", "case": "invalid", "oracle": "sozlesme", "input": CU(TEK(A[:9] + [""]), 2, None)},
    {"id": "value-comma", "case": "invalid", "oracle": "sozlesme", "input": CU(TEK(["99,2"] + A[1:]), 2, None)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": CU(PARTI("A", A[:9]) + [["A"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**CU(PARTI("A", A)), "target": "100"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in CU(PARTI("A", A)).items() if k != "value_column"}},
]
