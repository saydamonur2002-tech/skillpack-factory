from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cronbach-alpha"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute Cronbach's alpha internal consistency coefficient exactly from item columns of the shared "
            "table and return a one-row table, rounded half-up. Use it for questionnaire and test reliability reports.")
GOVDE = (
    "Satırları katılımcı, seçilen sütunları madde olan ortak tablodan Cronbach alfa iç tutarlılık katsayısını "
    "hesaplar ve tek satırlık bir tablo döndürür. Bir satır = bir katılımcı.\n\n"
    "Girdi: `table`, `item_columns` (en az 2 öğe, her biri tabloda bulunan sütun adı, tekrarsız; sıra sonucu "
    "değiştirmez), `decimals` (0–8 JSON tam sayısı; `2.0`, `\"2\"`, `true` geçersiz), `output_column`; hepsi "
    "zorunlu, başka alan yoktur.\n\n"
    "- Madde hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; negatif ve "
    "kesirli değer kabul edilir). Boş ve yalnız boşluklu hücre geçersizdir; beceri satır atmaz, doldurma yapmaz.\n"
    "- k = madde sayısı, n = satır sayısı; n < 2 geçersizdir (satırsız tablo dahil).\n"
    "- Kesin kesir hesabı: SS_i = Σ(x − x̄_i)² her madde için; her satırın madde toplamı t için "
    "SS_T = Σ(t − t̄)². α = k/(k − 1)·(1 − ΣSS_i / SS_T). Varyans paydası oranda sadeleşir.\n"
    "- SS_T = 0 geçersizdir (bütün maddelerin sabit olduğu durum dahil). α ≤ 1; bütün maddeler aynıysa α = 1. "
    "α negatif olabilir, alt sınırı yoktur; düzeltme ya da kırpma yapılmaz.\n"
    "- α `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` "
    "basamakla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. Sonuç 32 tam basamağı aşarsa girdi "
    "geçersizdir.\n"
    "- Çıkış tek satırlık yeni tablodur: `items` (k), `respondents` (n), `output_column` (α); `items` ve "
    "`respondents` ondalıksız tam sayı metni. `output_column` boş değil ve `items` ya da `respondents` olamaz; "
    "girdi tablosunda bulunması sorun değildir.\n\n"
    "Önkoşullar: adlar birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli bir addır). "
    "Madde listesinde olmayan sütunlar denetlenmez. Her satır başlık genişliğindedir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: madde silinirse alfa, standartlaştırılmış alfa, güven aralığı ve eksik veri yöntemleri. Sonuç "
    "bilimsel ya da resmî bir sonuç, karar veya tavsiye değildir; bir eşiğin yeterli sayılması kullanıcının "
    "kararıdır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_columns", "decimals", "output_column"],
    "description": "Katılımcı tablosu, madde sütunlarının adları, kesir basamağı ve alfa sütununun adı.",
    "properties": {
        "table": TABLO,
        "item_columns": {"type": "array", "minItems": 2, "uniqueItems": True, "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["decimal-items", "integer-items"]
SINIRLAR = ["alpha-one", "decimals-range", "fraction-digits-max", "integer-digits-max", "item-count-min",
            "respondent-count-min", "total-variance-zero"]
UCLAR = ["constant-item", "equal-decimal-forms", "exact-names", "half-up-tie", "item-order", "negative-alpha",
         "negative-zero", "output-name-in-table", "unchecked-columns"]
KAPSAM = {
    "integer-items": "Likert tipi tam sayı maddeler, k = 3, n = 4 (sözleşme Örnek 1): α = 11/12 → `0.917`.",
    "decimal-items": "Kesirli ve negatif hücreli iki madde, n = 4: α = 36/41 → `0.8780`.",
    "alpha-one": "Aynı maddeler α = 1 (`1.00` ve `decimals` 0 ile `1`); üst sınır.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `true` INVALID_INPUT.",
    "item-count-min": "k = 2 geçerli; tek madde ve aynı adın iki kez verilmesi INVALID_INPUT.",
    "respondent-count-min": "n = 2 geçerli; n = 1 ve satırsız tablo INVALID_INPUT.",
    "total-variance-zero": "SS_T = 0 (eşit satır toplamları, bütün maddeler sabit) INVALID_INPUT; satır "
                           "toplamları 0.00000001 farklıysa geçerli.",
    "integer-digits-max": "32 tam basamaklı negatif α geçerli; 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı ve 33 tam basamaklı "
                           "hücre INVALID_INPUT.",
    "negative-alpha": "Ters yönlü maddeler: α = −48 kırpılmadan `-48.00` (sözleşme Örnek 2).",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 7/8 = 0.875 → `0.88`, −3/8 = −0.375 → `-0.38`.",
    "negative-zero": "Kesin α = −0.0031… `decimals` 2 ile `0.00` yazılır, `-0.00` değil.",
    "item-order": "`item_columns` sırası değişince α ve `items` aynı kalır.",
    "exact-names": "`M1` ile `m1` ayrı adlardır; yalnız boşluktan oluşan `\" \"` geçerli madde adıdır.",
    "unchecked-columns": "Madde listesinde olmayan sütunlardaki boş ve metin hücreleri denetlenmez.",
    "constant-item": "Tek bir maddenin sabit olması (SS_i = 0) SS_T > 0 iken geçerlidir.",
    "equal-decimal-forms": "`01`, `02.0`, `3.00`, `-0`, `0.0`, `003` sayısal değeriyle hesaplanır.",
    "output-name-in-table": "`output_column` bir madde sütununun adı olabilir; `items` ve `respondents` "
                            "INVALID_INPUT.",
}
ORNEK_GECERLI = "likert-example"
ORNEK_GECERSIZ = "total-variance-zero"
OGRETI = ("Alfa, madde kareler toplamlarının toplamını katılımcı toplam puanlarının kareler toplamıyla "
          "karşılaştırır: α = k/(k − 1)·(1 − ΣSS_i / SS_T). Varyansın paydası oranda sadeleştiği için kareler "
          "toplamı yeterlidir. Hesap kesin kesirle yapılır ve yalnız sonda bir kez `half_up` yuvarlanır; negatif "
          "alfa olduğu gibi yazılır. Eşit satır toplamları (SS_T = 0) girdiyi geçersiz kılar.")
KAYNAK = ("Formül: Cronbach, L. J. (1951), \"Coefficient alpha and the internal structure of tests\", "
          "Psychometrika 16 (atıf bellekten, doğrulanmadı). Beklenen sonuçlar beceri koşusundan önce elle, kareler "
          "toplamı Σx² − (Σx)²/n ile hesaplandı; yalnız aritmetik denetimi için ayrı bir kesin kesir hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her madde için SS = Σx² − (Σx)²/n; satır toplamları t için SS_T = Σt² − (Σt)²/n;
α = k/(k − 1)·(1 − ΣSS / SS_T) kesin kesir; sonra `decimals` basamağında `half_up` (tam yarıda sıfırdan uzağa).
Çıkış her vektörde [items, respondents, alfa] (aksi yazılmadıkça), tek satır.

Varsayımlar ve sınanmayan noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- 32 tam basamak sınırı yuvarlanmış yazılan değere mi kesin değere mi uygulanır, sözleşme söylemiyor; burada yalnız
  tam sayı α ile (`decimals` 0, yuvarlama yok) sınandı. Yuvarlamayla 33 basamağa çıkan α sınanmadı.
- Girdi tablosunda `items` ya da `respondents` adlı sütun bulunması (madde olarak ya da başka sütun olarak) için
  sözleşme yalnız `output_column` hakkında konuşuyor; vektör yok.
- `decimals` için `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` değeri `2` olur ve girdi geçerli
  hâle gelir; vektörle sınanmaz.

## integer-items
Sözleşme Örnek 1, `decimals` 3. m1: 2, 4, 3, 5 → Σ 14, Σx² 54, SS = 54 − 196/4 = 5. m2: 3, 4, 2, 4 → Σ 13, Σx² 45,
SS = 45 − 169/4 = 11/4. m3: 3, 4, 3, 5 → Σ 15, Σx² 59, SS = 59 − 225/4 = 11/4. ΣSS = 21/2.
Satır toplamları 8, 12, 8, 14 → Σ 42, Σt² 468, SS_T = 468 − 1764/4 = 27.
α = 3/2·(1 − (21/2)/27) = 3/2·(33/54) = 11/12 = 0.91666… → `0.917`. Sıra [m3, m1, m2] aynı: `0.917`.

## decimal-items
`decimals` 4. p: 1.5, 2.5, 4, 3 → Σ 11, Σx² 2.25 + 6.25 + 16 + 9 = 33.5, SS = 33.5 − 121/4 = 3.25.
q: −0.5, 0, 1, 1.5 → Σ 2, Σx² 0.25 + 0 + 1 + 2.25 = 3.5, SS = 3.5 − 4/4 = 2.5.
Satır toplamları 1, 2.5, 5, 4.5 → Σ 13, Σt² 1 + 6.25 + 25 + 20.25 = 52.5, SS_T = 52.5 − 169/4 = 10.25.
α = 2·(1 − 5.75/10.25) = 2·4.5/10.25 = 36/41 = 0.878048… → beşinci basamak 4 → `0.8780`.

## alpha-one
Sözleşme Örnek 3, `decimals` 2: iki aynı madde 2.5, 4, 3 → SS = 31.25 − 90.25/3 = 7/6 (her biri); toplamlar 5, 8, 6
→ SS_T = 125 − 361/3 = 14/3; α = 2·(1 − (7/3)/(14/3)) = 1 → `1.00`.
Üç aynı madde 1, 2, 4, `decimals` 0: SS = 21 − 49/3 = 14/3 (her biri), toplamlar 3, 6, 12 → SS_T = 189 − 441/3 = 42;
α = 3/2·(1 − 14/42) = 3/2·2/3 = 1 → `1`.

## decimals-range
Örnek 1 verisi (α = 11/12): `decimals` 0 → 0.9166… → `1`; `decimals` 8 → 0.91666666|66… → `0.91666667`.
9 ve −1 aralık dışı, `true` boolean → INVALID_INPUT.

## respondent-count-min
n = 2, `decimals` 2: x: 1, 3 → SS = 10 − 16/2 = 2; y: 2, 5 → SS = 29 − 49/2 = 4.5; toplamlar 3, 8 →
SS_T = 73 − 121/2 = 12.5; α = 2·(1 − 6.5/12.5) = 2·6/12.5 = 0.96 → `0.96`. n = 1 ve n = 0 → INVALID_INPUT.

## total-variance-zero
Satırlar (1, 4), (4, 1): toplamlar 5, 5 → SS_T = 0 → INVALID_INPUT. Sabit maddeler (3, 1), (3, 1), (3, 1) → SS_T = 0
→ INVALID_INPUT.
Hemen üstü, `decimals` 2: (1, 4), (4, 1.00000001). x: SS = (4 − 1)²/2 = 9/2. y: fark e = 3 − 10^−8, SS = e²/2,
e² = 9 − 6·10^−8 + 10^−16. Toplamlar 5 ve 5.00000001 → SS_T = (10^−8)²/2 = 10^−16/2.
ΣSS / SS_T = (9 + e²)·10^16 = 18·10^16 − 6·10^8 + 1.
α = 2·(1 − 18·10^16 + 6·10^8 − 1) = −36·10^16 + 12·10^8 = −359999998800000000 → `-359999998800000000.00`.

## integer-digits-max
n = 2, k = 2, `decimals` 0, A büyük tam sayı, d = 0.01: satırlar (A, −A), (−A, A + d). x: SS = (2A)²/2 = 2A²;
y: SS = (2A + d)²/2; toplamlar 0, d → SS_T = d²/2. ΣSS / SS_T = (4A² + (2A + d)²)/d² = (8A² + 4Ad + d²)/d².
α = 2·(1 − (8A² + 4Ad + d²)/d²) = −16A²/d² − 8A/d.
A = 24000000000000 (2.4·10^13): 16A²/d² = 16·5.76·10^26·10^4 = 9.216·10^31, 8A/d = 1.92·10^16 →
α = −92160000000000019200000000000000 (32 tam basamak) → geçerli.
A = 25000000000000 (2.5·10^13): 16A²/d² = 10^32, α = −(10^32 + 2·10^16) → 33 tam basamak → INVALID_INPUT.

## fraction-digits-max
`decimals` 8. x: 0.00000001, 0.00000003, 0.00000002; y: 0.00000002, 0.00000003, 0.00000001. 10^8 ile ölçeklenince
x: 1, 3, 2 (SS = 14 − 36/3 = 2), y: 2, 3, 1 (SS = 2), toplamlar 3, 6, 3 (SS_T = 54 − 144/3 = 6); ölçek oranda
sadeleşir. α = 2·(1 − 4/6) = 2/3 = 0.66666666|66… → `0.66666667`.
Hücre `0.000000001` (9 kesir basamağı) ve 33 tam basamaklı hücre desene uymaz → INVALID_INPUT.

## negative-alpha
Sözleşme Örnek 2, `decimals` 2. s1: 1, 5, 3 → SS = 35 − 81/3 = 8. s2: 5, 1, 4 → SS = 42 − 100/3 = 26/3. Toplamlar
6, 6, 7 → SS_T = 121 − 361/3 = 2/3. α = 2·(1 − (50/3)/(2/3)) = 2·(1 − 25) = −48 → `-48.00`.

## half-up-tie
`decimals` 2. a: 1, 1, 1, 4 → Σ 7, Σx² 19, SS = 19 − 49/4 = 27/4. b: 1, 1, 3, 4 → Σ 9, Σx² 27, SS = 27 − 81/4 =
27/4. Toplamlar 2, 2, 4, 8 → Σ 16, Σt² 88, SS_T = 88 − 64 = 24. α = 2·(1 − (27/2)/24) = 2·(21/48) = 7/8 = 0.875 →
tam yarı → `0.88`.
Negatif: a: 1, 1, 1, 4 (SS 27/4); b: 1, 3, 3, 2 → Σ 9, Σx² 23, SS = 23 − 81/4 = 11/4. Toplamlar 2, 4, 4, 6 → Σ 16,
Σt² 72, SS_T = 72 − 64 = 8. α = 2·(1 − (38/4)/8) = 2·(1 − 19/16) = −3/8 = −0.375 → sıfırdan uzağa → `-0.38`.

## negative-zero
`decimals` 2. x: 1, 2, 3 → SS = 14 − 36/3 = 2. y: 1, 5, 0.99 → Σ 6.99, Σy² 26.9801, SS = 26.9801 − 48.8601/3 =
26.9801 − 16.2867 = 10.6934. Toplamlar 2, 7, 3.99 → Σ 12.99, Σt² 4 + 49 + 15.9201 = 68.9201,
SS_T = 68.9201 − 168.7401/3 = 68.9201 − 56.2467 = 12.6734. α = 2·(1 − 12.6934/12.6734) = −0.04/12.6734 =
−0.003156… → −0.00 → `0.00` (negatif sıfır yazılmaz).

## exact-names
`decimals` 3. Sütunlar kod, M1, m1, ␠ (tek boşluk), m2; maddeler [m1, ␠]; kod, M1 ve m2 hücreleri boş ya da metin,
denetlenmez. m1: 1, 2, 3 → SS = 2. ␠: 2, 2, 4 → Σ 8, Σx² 24, SS = 24 − 64/3 = 8/3. Toplamlar 3, 4, 7 → Σ 14, Σt² 74,
SS_T = 74 − 196/3 = 26/3. α = 2·(1 − (14/3)/(26/3)) = 2·12/26 = 12/13 = 0.923076… → `0.923`.

## constant-item
`decimals` 2. a: 1, 2, 3 (SS 2); b: 2, 2, 2 (SS 0); c: 2, 3, 4 (SS 2). Toplamlar 5, 7, 9 → Σ 21, Σt² 155,
SS_T = 155 − 147 = 8. α = 3/2·(1 − 4/8) = 3/4 → `0.75`.

## equal-decimal-forms
`decimals` 3. x: `01`, `02.0`, `3.00` = 1, 2, 3 (SS 2). y: `-0`, `0.0`, `003` = 0, 0, 3 → Σ 3, Σy² 9, SS = 9 − 9/3 =
6. Toplamlar 1, 2, 6 → Σ 9, Σt² 41, SS_T = 41 − 27 = 14. α = 2·(1 − 8/14) = 6/7 = 0.857142… → `0.857`.

## output-name-in-table
Örnek 1 verisi, `output_column` = `m1` (bir madde sütunu): çıkış [items, respondents, m1], `3`, `4`, `0.917`.
`output_column` `items` ya da `respondents` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def CA(tablo, maddeler, ondalik, cikis="alfa"):
    return {"table": tablo, "item_columns": maddeler, "decimals": ondalik, "output_column": cikis}


def SONUC(k, n, alfa, cikis="alfa"):
    return {"table": T(["items", "respondents", cikis], [[k, n, alfa]])}


def SUTUNLAR(adlar, *sutunlar):
    return T(list(adlar), [list(r) for r in zip(*sutunlar)])


ORN1 = T(["kod", "m1", "m2", "m3"], [["KT-1", "2", "3", "3"], ["KT-2", "4", "4", "4"], ["KT-3", "3", "2", "3"],
                                    ["KT-4", "5", "4", "5"]])
M3 = ["m1", "m2", "m3"]
ORN2 = T(["kod", "s1", "s2"], [["KT-7", "1", "5"], ["KT-8", "5", "1"], ["KT-9", "3", "4"]])
SIFIR = T(["kod", "s1", "s2"], [["KT-7", "1", "4"], ["KT-8", "4", "1"]])
XY = lambda x, y: SUTUNLAR(["x", "y"], x, y)  # noqa: E731
BUYUK = lambda a: XY([a, "-" + a], ["-" + a, a + ".01"])  # noqa: E731
A24 = "24000000000000"
A25 = "25000000000000"

VEKTORLER = [
    {"id": "likert-example", "case": "typical", "covers": ["integer-items"], "oracle": "integer-items",
     "input": CA(ORN1, M3, 3), "expected": SONUC("3", "4", "0.917")},
    {"id": "decimal-items", "case": "typical", "covers": ["decimal-items"], "oracle": "decimal-items",
     "input": CA(SUTUNLAR(["p", "q"], ["1.5", "2.5", "4", "3"], ["-0.5", "0", "1", "1.5"]), ["p", "q"], 4),
     "expected": SONUC("2", "4", "0.8780")},
    # sınırlar
    {"id": "alpha-one-example", "case": "boundary", "covers": ["alpha-one", "decimal-items"], "oracle": "alpha-one",
     "input": CA(T(["kod", "a", "b"], [["KT-14", "2.5", "2.5"], ["KT-16", "4", "4"], ["KT-17", "3", "3"]]),
                 ["a", "b"], 2),
     "expected": SONUC("2", "3", "1.00")},
    {"id": "alpha-one-three-items", "case": "boundary", "covers": ["alpha-one", "decimals-range"],
     "oracle": "alpha-one",
     "input": CA(SUTUNLAR(["a", "b", "c"], ["1", "2", "4"], ["1", "2", "4"], ["1", "2", "4"]), ["a", "b", "c"], 0),
     "expected": SONUC("3", "3", "1")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": CA(ORN1, M3, 0), "expected": SONUC("3", "4", "1")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": CA(ORN1, M3, 8), "expected": SONUC("3", "4", "0.91666667")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CA(ORN1, M3, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CA(ORN1, M3, -1)},
    {"id": "decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": CA(ORN1, M3, True)},
    {"id": "two-respondents", "case": "boundary", "covers": ["respondent-count-min"],
     "oracle": "respondent-count-min", "input": CA(XY(["1", "3"], ["2", "5"]), ["x", "y"], 2),
     "expected": SONUC("2", "2", "0.96")},
    {"id": "one-respondent", "case": "invalid", "covers": ["respondent-count-min"], "oracle": "sozlesme",
     "input": CA(XY(["1"], ["2"]), ["x", "y"], 2)},
    {"id": "no-rows", "case": "invalid", "covers": ["respondent-count-min"], "oracle": "sozlesme",
     "input": CA(T(["x", "y"], []), ["x", "y"], 2)},
    {"id": "one-item", "case": "invalid", "covers": ["item-count-min"], "oracle": "sozlesme",
     "input": CA(ORN2, ["s1"], 2)},
    {"id": "duplicate-item", "case": "invalid", "covers": ["item-count-min"], "oracle": "sozlesme",
     "input": CA(ORN2, ["s1", "s1"], 2)},
    {"id": "total-variance-zero", "case": "invalid", "covers": ["total-variance-zero"], "oracle": "sozlesme",
     "input": CA(SIFIR, ["s1", "s2"], 2)},
    {"id": "all-items-constant", "case": "invalid", "covers": ["total-variance-zero"], "oracle": "sozlesme",
     "input": CA(XY(["3", "3", "3"], ["1", "1", "1"]), ["x", "y"], 2)},
    {"id": "total-variance-tiny", "case": "boundary", "covers": ["total-variance-zero"],
     "oracle": "total-variance-zero", "input": CA(XY(["1", "4"], ["4", "1.00000001"]), ["x", "y"], 2),
     "expected": SONUC("2", "2", "-359999998800000000.00")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "negative-alpha"],
     "oracle": "integer-digits-max", "input": CA(BUYUK(A24), ["x", "y"], 0),
     "expected": SONUC("2", "2", "-92160000000000019200000000000000")},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": CA(BUYUK(A25), ["x", "y"], 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": CA(XY(["0.00000001", "0.00000003", "0.00000002"], ["0.00000002", "0.00000003", "0.00000001"]),
                 ["x", "y"], 8),
     "expected": SONUC("2", "3", "0.66666667")},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CA(XY(["1", "2", "0.000000001"], ["2", "1", "3"]), ["x", "y"], 2)},
    {"id": "cell-integer-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": CA(XY(["1", "1" + "0" * 32], ["2", "1"]), ["x", "y"], 2)},
    # uçlar
    {"id": "negative-alpha-example", "case": "edge", "covers": ["negative-alpha"], "oracle": "negative-alpha",
     "input": CA(ORN2, ["s1", "s2"], 2), "expected": SONUC("2", "3", "-48.00")},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": CA(SUTUNLAR(["a", "b"], ["1", "1", "1", "4"], ["1", "1", "3", "4"]), ["a", "b"], 2),
     "expected": SONUC("2", "4", "0.88")},
    {"id": "half-up-tie-negative", "case": "edge", "covers": ["half-up-tie", "negative-alpha"],
     "oracle": "half-up-tie",
     "input": CA(SUTUNLAR(["a", "b"], ["1", "1", "1", "4"], ["1", "3", "3", "2"]), ["a", "b"], 2),
     "expected": SONUC("2", "4", "-0.38")},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": CA(XY(["1", "2", "3"], ["1", "5", "0.99"]), ["x", "y"], 2), "expected": SONUC("2", "3", "0.00")},
    {"id": "item-order", "case": "edge", "covers": ["item-order"], "oracle": "integer-items",
     "input": CA(ORN1, ["m3", "m1", "m2"], 3), "expected": SONUC("3", "4", "0.917")},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": CA(T(["kod", "M1", "m1", " ", "m2"], [["", "abc", "1", "2", ""], ["x y", "", "2", "2", "1e3"],
                                                   ["-", "9.9.9", "3", "4", " "]]), ["m1", " "], 3),
     "expected": SONUC("2", "3", "0.923")},
    {"id": "constant-item", "case": "edge", "covers": ["constant-item"], "oracle": "constant-item",
     "input": CA(SUTUNLAR(["a", "b", "c"], ["1", "2", "3"], ["2", "2", "2"], ["2", "3", "4"]), ["a", "b", "c"], 2),
     "expected": SONUC("3", "3", "0.75")},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": CA(XY(["01", "02.0", "3.00"], ["-0", "0.0", "003"]), ["x", "y"], 3),
     "expected": SONUC("2", "3", "0.857")},
    {"id": "output-name-in-table", "case": "edge", "covers": ["output-name-in-table"],
     "oracle": "output-name-in-table", "input": CA(ORN1, M3, 3, "m1"), "expected": SONUC("3", "4", "0.917", "m1")},
    {"id": "output-items", "case": "invalid", "covers": ["output-name-in-table"], "oracle": "sozlesme",
     "input": CA(ORN1, M3, 3, "items")},
    {"id": "output-respondents", "case": "invalid", "covers": ["output-name-in-table"], "oracle": "sozlesme",
     "input": CA(ORN1, M3, 3, "respondents")},
    # önkoşullar ve şema
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": CA(XY(["1", "2", "3"], ["2", "", "4"]), ["x", "y"], 2)},
    {"id": "whitespace-cell", "case": "invalid", "oracle": "sozlesme",
     "input": CA(XY(["1", "2", "3"], ["2", "  ", "4"]), ["x", "y"], 2)},
    {"id": "exponent-cell", "case": "invalid", "oracle": "sozlesme",
     "input": CA(XY(["1", "2", "1e3"], ["2", "1", "4"]), ["x", "y"], 2)},
    {"id": "unknown-item", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": CA(ORN1, ["m1", "M2"], 3)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": CA(T(["x", "y"], [["1", "2"], ["3"], ["4", "5"]]), ["x", "y"], 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": ORN1, "item_columns": M3, "decimals": 3}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**CA(ORN1, M3, 3), "standardized": True}},
]
