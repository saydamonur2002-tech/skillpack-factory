from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "vibration-severity-class"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Classify each vibration velocity RMS reading into evaluation zone A, B, C or D against three zone "
            "limits given in the same row, exactly, and append the zone letter as a new column of the shared table.")
GOVDE = (
    "Her satırda titreşim hız RMS değerini (v) aynı satırda verilen üç bölge sınırıyla (A/B, B/C, C/D) karşılaştırır "
    "ve bölge harfini (`A`, `B`, `C`, `D`) `output_column` adıyla tablonun sonuna ekler. Kaynak: ISO 20816-1 (eski "
    "ISO 10816-1) değerlendirme bölgesi kavramının kamuya açık tanımı; sınır değer tabloları telifli olduğundan "
    "beceride hiçbir sınır değeri yoktur, üç sınır her satırda girdi sütunlarından gelir.\n\n"
    "Doğruluk sınırı: sonuç yalnız verilen sınırlar kadar doğrudur; beceri sınırların doğru makine sınıfına, "
    "ölçüm noktasına ya da birime ait olduğunu denetleyemez; çıktı ISO uygunluk kanıtı değildir. Birim dönüşümü "
    "yoktur; dört değer aynı birimdedir (olağan birim mm/s).\n\n"
    "Girdi: `table`, `velocity_column`, `ab_column`, `bc_column`, `cd_column`, `output_column`; altısı da "
    "zorunludur, başka alan yoktur.\n\n"
    "- Bir satır = bir ölçüm; satırlar bağımsızdır, yinelenen satırlar ayrı ayrı işlenir.\n"
    "- v ≥ 0 (`0` ve `-0` sıfırdır). Sınırlar b1, b2, b3 her satırda kesin artan: 0 < b1 < b2 < b3; eşitlik "
    "sayısal değerle ihlaldir (`2` ile `2.0` eşittir).\n"
    "- Bölge kuralı (sınır değer alttaki bölgeye aittir): `A` v ≤ b1; `B` b1 < v ≤ b2; `C` b2 < v ≤ b3; "
    "`D` v > b3. Bu kural `table-bucketize`'dan farklıdır.\n"
    "- Karşılaştırma kesindir (`1.50` = `1.5`); hesap, yuvarlama ve kayan nokta yoktur; çıktı hücresi tek büyük "
    "harftir.\n"
    "- Sütunlar: girdi sütunları aynen, sonra `output_column`; satır sırası ve girdi hücreleri değişmez.\n"
    "- Beş ad birbirinden farklıdır; dört girdi sütunu tabloda vardır, `output_column` yoktur (satır olmasa da "
    "denetlenir). Satırsız tablo: yalnız `output_column` adı eklenir.\n"
    "- Ad eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpmasız); boş ad geçersiz, `\" \"` geçerli bir "
    "addır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli). Adı geçen "
    "dört sütunda desene uymayan hücre geçersizdir; adı geçmeyen sütunlar denetlenmez ve aynen kopyalanır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlık adları boş değil ve benzersizdir; her hücre JSON "
    "metnidir. Kurala uymayan tek bir hücre ya da tek bir satırdaki sınır sırası ihlali bütün girdiyi "
    "INVALID_INPUT yapar (kısmi sonuç yoktur).")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "velocity_column", "ab_column", "bc_column", "cd_column", "output_column"],
    "description": "Ölçüm tablosu, hız sütunu, üç bölge sınırı sütunu (A/B, B/C, C/D) ve yeni bölge sütununun adı.",
    "properties": {
        "table": TABLO, "velocity_column": SUTUN_ADI, "ab_column": SUTUN_ADI, "bc_column": SUTUN_ADI,
        "cd_column": SUTUN_ADI, "output_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["per-row-limits", "shared-limits"]
SINIRLAR = ["ab-boundary", "bc-boundary", "cd-boundary", "fraction-digits-max", "integer-digits-max",
            "limit-order", "no-rows", "positive-limits", "velocity-zero"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-column-names", "negative-zero",
         "unnamed-columns-unchecked"]
KAPSAM = {
    "shared-limits": "Bütün satırlarda aynı uydurma sınırlar 2 / 5 / 12; dört bölgenin her biri en az bir kez.",
    "per-row-limits": "Satır başına farklı sınır takımları: aynı hız (2.5, 10) farklı sınırlarla farklı bölgeye "
                      "düşer.",
    "ab-boundary": "v = b1 `A`; b1 + 0.00000001 `B`; b1 − 0.00000001 `A`.",
    "bc-boundary": "v = b2 `B`; b2 + 0.00000001 `C`; b2 − 0.00000001 `B`.",
    "cd-boundary": "v = b3 `C`; b3 + 0.00000001 `D`; b3 − 0.00000001 `C`.",
    "velocity-zero": "v `0`, `-0`, `0.00000000`, `-0.0` geçerli ve `A`; `-0.00000001` INVALID_INPUT.",
    "positive-limits": "b1 = 0.00000001 geçerli; b1 `0`, `-0` ya da `-1` INVALID_INPUT.",
    "limit-order": "Ardışık sınırlar 0.00000001 aralıkla geçerli; b1 = b2 (`3`, `3.0`), b2 = b3 (`5.0`, `5`), "
                   "b3 < b2 ve yalnız son satırdaki sıra ihlali INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız çıkış sütun adı eklenir; ad koşulları (çıkış sütunu var, hız sütunu yok) "
               "satırsız da INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin karşılaştırılır; hızda ya da sınırda 9 kesir "
                           "basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sınır ve hız geçerli (3·10^15 de); 33 tam basamaklı hız INVALID_INPUT.",
    "equal-decimal-forms": "`1.50`, `004`, `09.0`, `4.000`, `0009.00000001` sayısal değerleriyle karşılaştırılır; "
                           "hücreler olduğu gibi kopyalanır.",
    "negative-zero": "Hız `-0` ve `-0.0` sıfırdır (`A`) ve `-0` olarak kopyalanır; sınır b1 `-0` sıfırdır, "
                     "INVALID_INPUT.",
    "duplicate-rows": "Aynı satır iki kez geçer; ikisi de ayrı ayrı işlenir ve yazılır.",
    "unnamed-columns-unchecked": "Adı geçmeyen sütundaki `\"\"`, `\" 2.5\"`, `abc`, `1e1`, `-5` denetlenmez, aynen "
                                 "kopyalanır.",
    "exact-column-names": "`V`, `v`, `v ` üç ayrı sütundur; yalnız `v` okunur; çıkış adı `\" \"` geçerlidir.",
}
ORNEK_GECERLI = "shared-limits"
ORNEK_GECERSIZ = "limit-order-equal"
OGRETI = ("Bölge, hızın satırdaki üç sınıra göre konumudur ve sınır değer alttaki bölgeye aittir: v ≤ b1 `A`, "
          "v ≤ b2 `B`, v ≤ b3 `C`, üstü `D`. Karşılaştırma ondalık metnin sayısal değeriyle kesin yapılır. Sınırlar "
          "her satırda kesin artan ve pozitif olmalıdır; tek satırdaki ihlal bütün girdiyi reddeder. Sınır değerleri "
          "beceride yoktur, kullanıcı doğru makine sınıfının sınırlarını vermekle yükümlüdür.")
KAYNAK = ("Bölge kavramı: ISO 20816-1 (eski ISO 10816-1) değerlendirme bölgeleri A–D'nin kamuya açık, yaygın "
          "yayımlanmış tanımı; sınır değer tabloları telifli olduğundan alınmadı, vektörlerdeki sınırlar uydurma "
          "yuvarlak sayılardır (2 / 5 / 12, 1.5 / 4 / 9, 3 / 7 / 16). Beklenen bölgeler beceri koşusundan önce elle, "
          "her satırda üç karşılaştırmayla bulundu (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: her satırda v önce b1 ile, gerekirse b2 ve b3 ile sayısal değerce karşılaştırıldı. Kural:
v ≤ b1 → `A`; b1 < v ≤ b2 → `B`; b2 < v ≤ b3 → `C`; v > b3 → `D` (sınır değer alttaki bölgeye aittir).
Sınır değerleri uydurmadır, hiçbir ISO tablosundan alınmadı. Girdi hücreleri olduğu gibi kopyalanır, bölge harfi
en sona eklenir.

Varsayımlar ve sözleşmenin sessiz olduğu noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Sınır `-0` sayısal değerce sıfırdır; "b1 = 0 geçersiz" kuralına girer (desen maddesindeki "`-0` sıfırdır"
  tanımından).
- Sözleşmenin sessiz olduğu noktalar için vektör yazılmadı (rapora bakınız).

## shared-limits
Sınırlar 2 / 5 / 12. M1 0.8 ≤ 2 → A. M2 2 < 3.1 ≤ 5 → B. M3 5 < 7.4 ≤ 12 → C. M4 15 > 12 → D. M5 1.2 ≤ 2 → A.

## per-row-limits
P-1 (I, 1.5/4/9) v 2.5: 1.5 < 2.5 ≤ 4 → B. P-2 (III, 3/7/16) v 2.5 ≤ 3 → A. P-3 (I) v 10 > 9 → D.
P-4 (III) v 10: 7 < 10 ≤ 16 → C. P-5 (II, 2/5/12) v 4.5: 2 < 4.5 ≤ 5 → B.

## ab-boundary
Sınırlar 2 / 5 / 12. v 2 = b1 → A. v 2.00000001 > 2, ≤ 5 → B. v 1.99999999 < 2 → A.

## bc-boundary
v 5 = b2 → B. v 5.00000001 > 5, ≤ 12 → C. v 4.99999999 → B.

## cd-boundary
v 12 = b3 → C. v 12.00000001 > 12 → D. v 11.99999999 → C.

## velocity-zero
Sınırlar 2 / 5 / 12. v `0`, `-0`, `0.00000000`, `-0.0` hepsi sıfır ≤ 2 → A; `0.00000001` ≤ 2 → A. Hücreler
olduğu gibi (`-0` → `-0`). Geçersiz: v `-0.00000001` < 0.

## positive-limits
Sınırlar 0.00000001 / 0.00000002 / 0.00000003 (en küçük pozitif b1, aralar 0.00000001). v 0 → A;
0.00000001 = b1 → A; 0.00000002 = b2 → B; 0.00000003 = b3 → C; 0.00000004 > b3 → D.
Geçersiz: b1 `0`; b1 `-0` (sıfır); b1 `-1`.

## limit-order
Sınırlar 7 / 7.00000001 / 7.00000002 (kesin artan, en dar aralık). v 7 → A; 7.00000001 → B; 7.00000002 → C;
8 → D. Geçersiz: `3`, `3.0`, `6` (b1 = b2); `2`, `5.0`, `5` (b2 = b3); `2`, `5`, `4` (b3 < b2); üç satırdan
yalnız sonuncusunda `2`, `5`, `5`.

## no-rows
columns [v, b1, b2, b3], rows [] → columns [v, b1, b2, b3, z], rows []. Geçersiz (satırsız): `output_column`
`z` tabloda zaten var (adı geçmeyen sütun); `velocity_column` `hiz` tabloda yok.

## fraction-digits-max
Sınırlar 0.12345678 / 0.12345679 / 0.9. v 0.12345678 = b1 → A; 0.12345679 = b2 → B; 0.12345680 → C;
0.90000001 → D. Geçersiz: v `2.000000001`; b2 `5.000000001`.

## integer-digits-max
N = 32 dokuz (99999999999999999999999999999999). Sınırlar 1 / 2 / N. v N = b3 → C; v N.00000001 > N → D;
v 3000000000000000 (3·10^15) → C; v 1 → A. Geçersiz: v 33 basamaklı 100000000000000000000000000000000 (desen).

## equal-decimal-forms
Sınırlar `1.50` / `004` / `09.0` = 1.5 / 4 / 9. v `1.5` = 1.5 → A; `4.000` = 4 → B; `004.00000001` → C;
`9` = 9 → C; `0009.00000001` → D. Hücreler değişmeden kopyalanır.

## duplicate-rows
Sınırlar 2 / 5 / 12. R1 3 → B; R1 3 (aynı satır) → B; R2 13 → D. Üç satır, sıra aynı.

## unnamed-columns-unchecked
`not` sütunu: `""`, `" 2.5"`, `abc`, `1e1`, `-5` denetlenmez. v 1, 6, 2, 12.5, 4.99999999 ile sınırlar
2 / 5 / 12 → A, C, A, D, B.

## exact-column-names
Sütunlar `V`, `v`, `v `, b1, b2, b3; `velocity_column` `v`. `V` sütununda 100 (okunsaydı D) ve `v ` sütununda
`abc` denetlenmez. v 1 → A; v 6 → C. Çıkış sütunu adı `" "`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
VB = ["v", "b1", "b2", "b3"]


def VS(satirlar, sutunlar=VB, v="v", ab="b1", bc="b2", cd="b3", cikis="z"):
    return {"table": T(sutunlar, satirlar), "velocity_column": v, "ab_column": ab, "bc_column": bc,
            "cd_column": cd, "output_column": cikis}


def SONUC(sutunlar, satirlar, harfler):
    assert len(satirlar) == len(harfler)
    return {"table": T(sutunlar, [list(s) + [h] for s, h in zip(satirlar, harfler)])}


def LIM(hizlar, b=("2", "5", "12")):
    return [[h, *b] for h in hizlar]


N = "9" * 32
VBZ = VB + ["z"]
PAYLASILAN = [["M1", "0.8", "2", "5", "12"], ["M2", "3.1", "2", "5", "12"], ["M3", "7.4", "2", "5", "12"],
              ["M4", "15", "2", "5", "12"], ["M5", "1.2", "2", "5", "12"]]
SATIR_SINIF = [["P-1", "I", "2.5", "1.5", "4", "9"], ["P-2", "III", "2.5", "3", "7", "16"],
               ["P-3", "I", "10", "1.5", "4", "9"], ["P-4", "III", "10", "3", "7", "16"],
               ["P-5", "II", "4.5", "2", "5", "12"]]
AB = LIM(["2", "2.00000001", "1.99999999"])
BC = LIM(["5", "5.00000001", "4.99999999"])
CD = LIM(["12", "12.00000001", "11.99999999"])
SIFIR = LIM(["0", "-0", "0.00000000", "-0.0", "0.00000001"])
POZ = LIM(["0", "0.00000001", "0.00000002", "0.00000003", "0.00000004"], ("0.00000001", "0.00000002", "0.00000003"))
SIRA = LIM(["7", "7.00000001", "7.00000002", "8"], ("7", "7.00000001", "7.00000002"))
KESIR = LIM(["0.12345678", "0.12345679", "0.12345680", "0.90000001"], ("0.12345678", "0.12345679", "0.9"))
TAM = LIM([N, N + ".00000001", "3000000000000000", "1"], ("1", "2", N))
BICIM = LIM(["1.5", "4.000", "004.00000001", "9", "0009.00000001"], ("1.50", "004", "09.0"))
YINELENEN = [["R1", "3", "2", "5", "12"], ["R1", "3", "2", "5", "12"], ["R2", "13", "2", "5", "12"]]
ADSIZ = [["", "1", "2", "5", "12"], [" 2.5", "6", "2", "5", "12"], ["abc", "2", "2", "5", "12"],
         ["1e1", "12.5", "2", "5", "12"], ["-5", "4.99999999", "2", "5", "12"]]
ADLAR = [["100", "1", "abc", "2", "5", "12"], ["100", "6", "abc", "2", "5", "12"]]
NVB = ["nokta", "v", "b1", "b2", "b3"]

VEKTORLER = [
    # tipik
    {"id": "shared-limits", "case": "typical", "covers": ["shared-limits"], "oracle": "shared-limits",
     "input": VS(PAYLASILAN, ["olcum", "hiz", "ab", "bc", "cd"], "hiz", "ab", "bc", "cd", "zone"),
     "expected": SONUC(["olcum", "hiz", "ab", "bc", "cd", "zone"], PAYLASILAN, ["A", "B", "C", "D", "A"])},
    {"id": "per-row-limits", "case": "typical", "covers": ["per-row-limits"], "oracle": "per-row-limits",
     "input": VS(SATIR_SINIF, ["makine", "sinif", "v", "s1", "s2", "s3"], "v", "s1", "s2", "s3", "bolge"),
     "expected": SONUC(["makine", "sinif", "v", "s1", "s2", "s3", "bolge"], SATIR_SINIF, ["B", "A", "D", "C", "B"])},
    # sınırlar
    {"id": "ab-boundary", "case": "boundary", "covers": ["ab-boundary"], "oracle": "ab-boundary",
     "input": VS(AB), "expected": SONUC(VBZ, AB, ["A", "B", "A"])},
    {"id": "bc-boundary", "case": "boundary", "covers": ["bc-boundary"], "oracle": "bc-boundary",
     "input": VS(BC), "expected": SONUC(VBZ, BC, ["B", "C", "B"])},
    {"id": "cd-boundary", "case": "boundary", "covers": ["cd-boundary"], "oracle": "cd-boundary",
     "input": VS(CD), "expected": SONUC(VBZ, CD, ["C", "D", "C"])},
    {"id": "velocity-zero", "case": "boundary", "covers": ["negative-zero", "velocity-zero"],
     "oracle": "velocity-zero", "input": VS(SIFIR), "expected": SONUC(VBZ, SIFIR, ["A"] * 5)},
    {"id": "velocity-negative", "case": "invalid", "covers": ["velocity-zero"], "oracle": "sozlesme",
     "input": VS(LIM(["1", "-0.00000001"]))},
    {"id": "positive-limits", "case": "boundary", "covers": ["limit-order", "positive-limits"],
     "oracle": "positive-limits", "input": VS(POZ), "expected": SONUC(VBZ, POZ, ["A", "A", "B", "C", "D"])},
    {"id": "limit-b1-zero", "case": "invalid", "covers": ["positive-limits"], "oracle": "sozlesme",
     "input": VS(LIM(["1"], ("0", "3", "6")))},
    {"id": "limit-b1-negative-zero", "case": "invalid", "covers": ["negative-zero", "positive-limits"],
     "oracle": "sozlesme", "input": VS(LIM(["1"], ("-0", "3", "6")))},
    {"id": "limit-b1-negative", "case": "invalid", "covers": ["positive-limits"], "oracle": "sozlesme",
     "input": VS(LIM(["1"], ("-1", "3", "6")))},
    {"id": "limit-order-tight", "case": "boundary", "covers": ["limit-order"], "oracle": "limit-order",
     "input": VS(SIRA), "expected": SONUC(VBZ, SIRA, ["A", "B", "C", "D"])},
    {"id": "limit-order-equal", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": VS(LIM(["1"], ("3", "3.0", "6")))},
    {"id": "limit-order-equal-upper", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": VS(LIM(["1"], ("2", "5.0", "5")))},
    {"id": "limit-order-descending", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": VS(LIM(["1"], ("2", "5", "4")))},
    {"id": "limit-order-last-row", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": VS(LIM(["1", "3"]) + LIM(["1"], ("2", "5", "5")))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": VS([]), "expected": {"table": T(VBZ, [])}},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": VS([], VB + ["z"])},
    {"id": "no-rows-velocity-missing", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": VS([], v="hiz")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": VS(KESIR), "expected": SONUC(VBZ, KESIR, ["A", "B", "C", "D"])},
    {"id": "fraction-digits-over-velocity", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": VS(LIM(["2.000000001"]))},
    {"id": "fraction-digits-over-limit", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": VS(LIM(["1"], ("2", "5.000000001", "12")))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": VS(TAM), "expected": SONUC(VBZ, TAM, ["C", "D", "C", "A"])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": VS(LIM(["1" + "0" * 32], ("1", "2", N)))},
    # uçlar
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": VS(BICIM), "expected": SONUC(VBZ, BICIM, ["A", "B", "C", "C", "D"])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": VS(YINELENEN, NVB), "expected": SONUC(NVB + ["z"], YINELENEN, ["B", "B", "D"])},
    {"id": "unnamed-columns-unchecked", "case": "edge", "covers": ["unnamed-columns-unchecked"],
     "oracle": "unnamed-columns-unchecked", "input": VS(ADSIZ, ["not", "v", "b1", "b2", "b3"]),
     "expected": SONUC(["not", "v", "b1", "b2", "b3", "z"], ADSIZ, ["A", "C", "A", "D", "B"])},
    {"id": "exact-column-names", "case": "edge", "covers": ["exact-column-names"], "oracle": "exact-column-names",
     "input": VS(ADLAR, ["V", "v", "v ", "b1", "b2", "b3"], cikis=" "),
     "expected": SONUC(["V", "v", "v ", "b1", "b2", "b3", " "], ADLAR, ["A", "C"])},
    # önkoşullar ve şema
    {"id": "velocity-empty", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM(["1", ""]))},
    {"id": "velocity-leading-space", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM([" 2.5"]))},
    {"id": "velocity-exponent", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM(["1e1"]))},
    {"id": "limit-trailing-dot", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM(["1"], ("2.", "5", "12")))},
    {"id": "output-equals-velocity", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM(["1"]), cikis="v")},
    {"id": "same-limit-columns", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM(["1"]), bc="b1")},
    {"id": "velocity-column-case", "case": "invalid", "oracle": "sozlesme", "input": VS(LIM(["1"]), v="V")},
    {"id": "missing-cd-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: w for k, w in VS(LIM(["1"])).items() if k != "cd_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**VS(LIM(["1"])), "machine_class": "II"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": VS([["1", "2", "5", "12"], ["1", "2", "5"]])},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme", "input": VS([[1, "2", "5", "12"]])},
]
