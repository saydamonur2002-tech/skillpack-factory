from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "dmft-index"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count decayed, missing and filled teeth per patient from a one-tooth-per-row shared table and write "
            "D, M, F and DMFT = D + M + F as a new table, one row per patient. Use it for DMFT survey counts.")
GOVDE = (
    "Her satırı bir hastanın bir dişi olan ortak tablodan hasta başına çürük (D), eksik (M) ve dolgulu (F) diş "
    "sayılarını ve DMFT = D + M + F toplamını sayar; hasta başına bir satırlık yeni tablo döndürür. Kaynak: Klein, "
    "Palmer ve Knutson (1938) DMF indeksi genel tanımı ve WHO Oral Health Surveys genel yaklaşımı (her diş bir kez "
    "sayılır). Bu beceri bir sayımdır; tanı ya da klinik karar değildir, girdideki durum etiketini sayar.\n\n"
    "Girdi: `table`, `patient_column`, `tooth_column`, `status_column`, `decayed_label`, `missing_label`, "
    "`filled_label`, `d_column`, `m_column`, `f_column`, `dmft_column`; on bir alanın hepsi zorunludur, başka alan "
    "yoktur (`sound_label` yoktur).\n\n"
    "- Bütün karşılaştırmalar birebir dizgi eşitliğidir: harf duyarlı, kırpma ve Unicode normalleştirmesi yok. "
    "Yalnız boşluktan oluşan ad ya da etiket geçerlidir; boş metin geçersizdir.\n"
    "- Üç girdi sütunu tabloda vardır ve birbirinden farklıdır; üç etiket boş değildir ve birbirinden farklıdır "
    "(satır olmasa da). Etiketin bir sütun adına eşit olması sorun değildir.\n"
    "- Beş çıkış adı (`patient_column`, `d_column`, `m_column`, `f_column`, `dmft_column`) birbirinden farklıdır; "
    "çıkış adlarının girdi tablosunda bulunması sorun değildir.\n"
    "- Hasta, diş ve durum hücreleri boş olmayan metindir. Diş kimliği yalnız metin olarak karşılaştırılır (`3` ile "
    "`03` ayrı dişlerdir). Aynı hastada aynı diş kimliği iki satırda geçerse girdi geçersizdir; farklı hastalarda "
    "serbesttir. Hasta başına diş sayısının üst sınırı yoktur.\n"
    "- Durum `decayed_label`'a eşitse D, `missing_label`'a eşitse M, `filled_label`'a eşitse F bir artar; başka her "
    "değer sayılmaz ve hata vermez. Adı geçmeyen sütunlar denetlenmez ve çıktıya taşınmaz.\n"
    "- Sayılar ondalıksız, başında sıfır olmayan tam sayı metnidir. Çıkış sütunları `patient_column`, `d_column`, "
    "`m_column`, `f_column`, `dmft_column` sırasıyla; hasta başına bir satır, hastalar ilk görüldükleri sırayla; "
    "hiçbir dişi sayılmayan hasta `0`, `0`, `0`, `0` ile yazılır. Satırsız tablo: beş sütunlu satırsız sonuç.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve hiçbir satır yazılmaz.")
ETIKET = {"type": "string", "minLength": 1}
ALANLAR = ["table", "patient_column", "tooth_column", "status_column", "decayed_label", "missing_label",
           "filled_label", "d_column", "m_column", "f_column", "dmft_column"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ALANLAR,
    "description": "Diş tablosu, hasta/diş/durum sütun adları, üç durum etiketi ve dört çıkış sütun adı.",
    "properties": {
        "table": TABLO, "patient_column": SUTUN_ADI, "tooth_column": SUTUN_ADI, "status_column": SUTUN_ADI,
        "decayed_label": ETIKET, "missing_label": ETIKET, "filled_label": ETIKET,
        "d_column": SUTUN_ADI, "m_column": SUTUN_ADI, "f_column": SUTUN_ADI, "dmft_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-patient", "word-labels"]
SINIRLAR = ["count-digits", "distinct-input-columns", "distinct-labels", "distinct-output-names", "no-rows",
            "nonempty-cells", "nonempty-labels", "tooth-once"]
UCLAR = ["case-distinct-patients", "exact-match", "first-seen-order", "label-equals-column-name",
         "output-name-in-input", "tooth-id-text", "unchecked-columns", "unlisted-status", "whitespace-names"]
KAPSAM = {
    "multi-patient": "Üç hasta araya karışık, tek harfli `D`/`M`/`F` etiketleri; `not` sütunu denetlenmez.",
    "word-labels": "Türkçe kelime etiketleri (`çürük`, `eksik`, `dolgulu`), sütun sırası farklı, küçük harfli "
                   "çıkış adları.",
    "count-digits": "Bir hastada 32 diş (12/10/10 → `32`) ve 40 diş (üst sınır yok → `40`): sayılar başında sıfır "
                    "olmadan iki basamaklı.",
    "distinct-input-columns": "Üç farklı girdi sütunu geçerli; iki ad aynı ya da biri tabloda yok INVALID_INPUT.",
    "distinct-labels": "Yalnız harf büyüklüğüyle ayrılan `D`/`d` etiketleri farklıdır ve geçerlidir; iki etiket "
                       "aynı INVALID_INPUT.",
    "distinct-output-names": "Yalnız harf büyüklüğüyle ayrılan çıkış adları geçerli; iki çıkış adı aynı ya da "
                             "`dmft_column` = `patient_column` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: beş sütunlu satırsız sonuç; etiket, sütun ve çıkış adı kuralları yine "
               "doğrulanır.",
    "nonempty-cells": "Hasta, diş ve durum hücresinde `\" \"` geçerli ve birebir; `\"\"` (sayılmayan satırda da) "
                      "INVALID_INPUT.",
    "nonempty-labels": "Yalnız boşluktan oluşan etiketler (`\" \"`, `\"  \"`) geçerli ve birebir sayılır; `\"\"` "
                       "etiket INVALID_INPUT.",
    "tooth-once": "Aynı hastada aynı diş iki satırda (durum aynı ya da farklı) INVALID_INPUT; aynı diş farklı "
                  "hastalarda geçerli.",
    "case-distinct-patients": "`H-1`, `h-1` ve `H-1 ` ayrı hastalardır; aynı diş kimliği her birinde geçebilir.",
    "exact-match": "`d`, `D `, ayrışık Unicode `çürük` (NFD) etikete birebir eşit değil, sayılmaz.",
    "first-seen-order": "Hastalar ilk görüldükleri satır sırasıyla (`Z`, `A`, `m`, `B`), ada göre sıralanmaz.",
    "label-equals-column-name": "Etiketler `durum`, `hasta`, `dis` sütun adlarına eşit; hücre değeri olarak "
                                "sayılır.",
    "output-name-in-input": "`d_column` `durum`, `m_column` `dis`, `f_column` `not` girdi sütunlarıyla aynı adlı; "
                            "çıkış yeni tablodur.",
    "tooth-id-text": "`3`, `03`, ` 3`, `99` ayrı ve geçerli diş kimlikleri; numaralama denetlenmez.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş metin ve her metin kabul; çıktıya taşınmaz.",
    "unlisted-status": "Sağlam, örtücü, sürmemiş, yazım hatalı değerler sayılmaz; yalnız bunlara sahip hasta "
                       "`0` satırıyla yazılır.",
    "whitespace-names": "Yalnız boşluktan oluşan sütun ve çıkış adları (`\" \"`, `\"  \"`) geçerli ve birebir.",
}
ORNEK_GECERLI = "multi-patient"
ORNEK_GECERSIZ = "duplicate-tooth-same-status"
OGRETI = ("Her satır bir hastanın bir dişidir. Durum hücresi üç etiketten birine birebir eşitse o sayı bir artar, "
          "değilse diş sayılmaz; DMFT üç sayının toplamıdır. Bir diş bir hastada bir kez geçer; aynı hasta-diş çifti "
          "iki satırda geçerse bütün girdi reddedilir. Hastalar ilk görüldükleri sırayla, hiç sayılmayan hasta da "
          "sıfırlarla yazılır.")
KAYNAK = ("DMF indeksi: Klein, Palmer ve Knutson (1938), Public Health Reports; DMFT = D + M + F ve her dişin bir "
          "kez sayılması WHO Oral Health Surveys genel yaklaşımı (atıflar sözleşmedeki gibi, bellekten). Beklenen "
          "sayımlar beceri koşusundan önce elle, hasta hasta satırlar taranarak bulundu; ayrıca yalnız aritmetik "
          "denetimi için ayrı bir küçük sayım betiğiyle karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her hasta için satırlar ilk görülme sırasıyla tarandı; durum hücresi `decayed_label`'a birebir
eşitse D, `missing_label`'a eşitse M, `filled_label`'a eşitse F bir arttı; DMFT = D + M + F. Aksi belirtilmedikçe
sütunlar hasta, dis, durum; etiketler `D`, `M`, `F`; çıkış adları hasta, D, M, F, DMFT.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız örnekte gösteriyor):
- Çıkış tablosunun ilk sütun başlığı `patient_column` değerinin kendisidir (sözleşme örneklerindeki gibi).
- Girdide tam sayı alanı yoktur; JSON `2.0` gibi tam sayı yazımı sorunu bu beceride doğmaz.
- Ortak tablonun `rows` alanına satır sayısı sınırı konmadı; satırsız tablo geçerlidir.

## multi-patient
P-1: 18 D, 17 M, 16 F, 26 D → D 2, M 1, F 1, DMFT 4. P-2: 18 F, 36 D, 46 S → 1, 0, 1, 2.
P-3: 21 S, 11 M → 0, 1, 0, 1. Diş 18 P-1 ve P-2'de; farklı hasta, yineleme değil. `not` sütunu (`x`, boş) düşer.
Sıra P-1, P-2, P-3.

## word-labels
Sütunlar dis, durum, hasta; etiketler çürük/eksik/dolgulu; çıkış hasta, d, m, f, dmft.
A: 14 çürük, 15 çürük, 35 sağlam, 36 dolgulu, 47 eksik → 2, 1, 1, 4. B: 24 dolgulu, 14 eksik → 0, 1, 1, 2.
Diş 14 iki hastada. Sıra A, B.

## count-digits
R: diş 1–12 D, 13–22 M, 23–32 F → 12, 10, 10, 32. Q: diş 1–40 hepsi D → 40, 0, 0, 40 (üst sınır yok).
Z: diş 1 S → 0, 0, 0, 0. Sayılar `12`, `10`, `32`, `40`; başta sıfır yok.

## distinct-input-columns
Geçerli: üç ayrı sütun (multi-patient). Dış: `tooth_column` = `patient_column` (hasta), `status_column` =
`tooth_column` (dis), `patient_column` `kisi` tabloda yok → INVALID_INPUT.

## distinct-labels
decayed `D`, missing `d`, filled `F`. Satırlar: K 11 D, K 12 d, K 13 F, K 14 f → D 1, M 1, F 1, DMFT 3 (`f`
hiçbir etikete eşit değil). Dış: `filled_label` = `decayed_label` = `D` → INVALID_INPUT.

## distinct-output-names
Çıkış adları hasta, `x`, `X`, `y`, `Y` (yalnız harf büyüklüğüyle farklı) geçerli. Satır K 11 M → 0, 1, 0, 1.
Dış: `m_column` = `f_column` = `M`; `dmft_column` = `hasta` (patient_column) → INVALID_INPUT.

## no-rows
rows [] → columns [hasta, D, M, F, DMFT], rows []. Word-labels adlarıyla → [hasta, d, m, f, dmft], rows [].
Dış: satırsızken iki etiket aynı, iki çıkış adı aynı, `status_column` tabloda yok → INVALID_INPUT.

## nonempty-cells
Hasta ` `: diş ` ` durum `D` → D 1; diş `  ` durum ` ` → sayılmaz. Sonuç [` `, 1, 0, 0, 1].
Dış: hasta `""`, diş `""`, durum `""` (sayılmayacak bir satırda bile) → INVALID_INPUT.

## nonempty-labels
decayed ` `, missing `  `, filled `F`. Hasta N: diş 1 ` ` → D; 2 `  ` → M; 3 `   ` → sayılmaz; 4 `F` → F.
→ 1, 1, 1, 3. Dış: `missing_label` `""` → INVALID_INPUT.

## tooth-once
Geçerli: diş 11 üç hastada (T1 D, T2 M, T3 F) → T1 1,0,0,1; T2 0,1,0,1; T3 0,0,1,1.
Dış: aynı hastada diş 16 iki kez durum aynı (D, D) ya da farklı (D, F) → INVALID_INPUT.

## case-distinct-patients
`H-1` 11 D, `h-1` 11 F, `H-1 ` 11 M, `H-1` 12 D → H-1 2,0,0,2; h-1 0,0,1,1; `H-1 ` 0,1,0,1. Sıra ilk görülme.

## exact-match
decayed `çürük` (NFC: ç U+00E7, ü U+00FC). E: 1 `çürük` → D; 2 `Çürük` sayılmaz; 3 `çürük ` sayılmaz;
4 NFD `çürük` (c + U+0327, u + U+0308) sayılmaz; 5 `eksik` → M; 6 `EKSIK` sayılmaz → 1, 1, 0, 2.

## first-seen-order
Z 1 D, A 1 M, Z 2 F, m 1 S, B 1 D, A 2 D → Z 1,0,1,2; A 1,1,0,2; m 0,0,0,0; B 1,0,0,1. Sıra Z, A, m, B.

## label-equals-column-name
Etiketler decayed `durum`, missing `hasta`, filled `dis`. L: 1 `durum` → D; 2 `hasta` → M; 3 `dis` → F;
4 `D` sayılmaz → 1, 1, 1, 3.

## output-name-in-input
Sütunlar hasta, dis, durum, not; çıkış adları d `durum`, m `dis`, f `not`, dmft `DMFT`. O: 1 D, 2 F → çıkış
columns [hasta, durum, dis, not, DMFT], satır [O, 1, 0, 1, 2].

## tooth-id-text
Hasta U: diş `3` D, `03` F, ` 3` M, `99` D → dört ayrı diş, 2, 1, 1, 4.

## unchecked-columns
Sütunlar not, hasta, ek, dis, durum; not ve ek hücreleri `""`, `null`, `0`, `-` metinleri. V: 1 D, 2 M → 1,1,0,2.
Çıktıda not ve ek yok.

## unlisted-status
W: 1 S, 2 örtücü, 3 sürmemiş, 4 FF → 0, 0, 0, 0. Y: 1 F, 2 sağlam → 0, 0, 1, 1. Sıra W, Y.

## whitespace-names
Sütunlar ` ` (hasta), `  ` (diş), durum; çıkış adları ` `, D, M, F, `   `. Hasta G: 1 D, 2 M → columns
[` `, D, M, F, `   `], satır [G, 1, 1, 0, 2].
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
HDD = ["hasta", "dis", "durum"]
CIK = ["hasta", "D", "M", "F", "DMFT"]


def G(satirlar, sutunlar=HDD, hasta="hasta", dis="dis", durum="durum", etiket=("D", "M", "F"),
      cikis=("D", "M", "F", "DMFT")):
    return {"table": T(sutunlar, satirlar), "patient_column": hasta, "tooth_column": dis, "status_column": durum,
            "decayed_label": etiket[0], "missing_label": etiket[1], "filled_label": etiket[2],
            "d_column": cikis[0], "m_column": cikis[1], "f_column": cikis[2], "dmft_column": cikis[3]}


def SONUC(satirlar, sutunlar=CIK):
    return {"table": T(sutunlar, satirlar)}


COK = [["P-1", "18", "D", "x"], ["P-2", "18", "F", ""], ["P-1", "17", "M", ""], ["P-3", "21", "S", ""],
       ["P-1", "16", "F", ""], ["P-2", "36", "D", ""], ["P-1", "26", "D", ""], ["P-2", "46", "S", ""],
       ["P-3", "11", "M", ""]]
TR_ETIKET = ("çürük", "eksik", "dolgulu")
TR_CIKIS = ("d", "m", "f", "dmft")
KELIME = [["14", "çürük", "A"], ["15", "çürük", "A"], ["24", "dolgulu", "B"], ["14", "eksik", "B"],
          ["35", "sağlam", "A"], ["36", "dolgulu", "A"], ["47", "eksik", "A"]]
R32 = ([["R", str(i), "D"] for i in range(1, 13)] + [["R", str(i), "M"] for i in range(13, 23)]
       + [["R", str(i), "F"] for i in range(23, 33)])
Q40 = [["Q", str(i), "D"] for i in range(1, 41)]
NFD = "c\u0327u\u0308ru\u0308k"
VEKTORLER = [
    {"id": "multi-patient", "case": "typical", "covers": ["multi-patient"], "oracle": "multi-patient",
     "input": G(COK, sutunlar=["hasta", "dis", "durum", "not"]),
     "expected": SONUC([["P-1", "2", "1", "1", "4"], ["P-2", "1", "0", "1", "2"], ["P-3", "0", "1", "0", "1"]])},
    {"id": "word-labels", "case": "typical", "covers": ["word-labels"], "oracle": "word-labels",
     "input": G(KELIME, sutunlar=["dis", "durum", "hasta"], etiket=TR_ETIKET, cikis=TR_CIKIS),
     "expected": SONUC([["A", "2", "1", "1", "4"], ["B", "0", "1", "1", "2"]], ["hasta", "d", "m", "f", "dmft"])},
    # sınırlar
    {"id": "count-digits", "case": "boundary", "covers": ["count-digits"], "oracle": "count-digits",
     "input": G(R32 + Q40 + [["Z", "1", "S"]]),
     "expected": SONUC([["R", "12", "10", "10", "32"], ["Q", "40", "0", "0", "40"], ["Z", "0", "0", "0", "0"]])},
    {"id": "tooth-equals-patient-column", "case": "invalid", "covers": ["distinct-input-columns"],
     "oracle": "sozlesme", "input": G([["P", "11", "D"]], dis="hasta")},
    {"id": "status-equals-tooth-column", "case": "invalid", "covers": ["distinct-input-columns"],
     "oracle": "sozlesme", "input": G([["P", "11", "D"]], durum="dis")},
    {"id": "patient-column-missing", "case": "invalid", "covers": ["distinct-input-columns"], "oracle": "sozlesme",
     "input": G([["P", "11", "D"]], hasta="kisi")},
    {"id": "labels-case-distinct", "case": "boundary", "covers": ["distinct-labels"], "oracle": "distinct-labels",
     "input": G([["K", "11", "D"], ["K", "12", "d"], ["K", "13", "F"], ["K", "14", "f"]], etiket=("D", "d", "F")),
     "expected": SONUC([["K", "1", "1", "1", "3"]])},
    {"id": "labels-equal", "case": "invalid", "covers": ["distinct-labels"], "oracle": "sozlesme",
     "input": G([["K", "11", "D"]], etiket=("D", "M", "D"))},
    {"id": "output-names-case-distinct", "case": "boundary", "covers": ["distinct-output-names"],
     "oracle": "distinct-output-names", "input": G([["K", "11", "M"]], cikis=("x", "X", "y", "Y")),
     "expected": SONUC([["K", "0", "1", "0", "1"]], ["hasta", "x", "X", "y", "Y"])},
    {"id": "output-names-equal", "case": "invalid", "covers": ["distinct-output-names"], "oracle": "sozlesme",
     "input": G([["K", "11", "M"]], cikis=("D", "M", "M", "DMFT"))},
    {"id": "dmft-equals-patient", "case": "invalid", "covers": ["distinct-output-names"], "oracle": "sozlesme",
     "input": G([["K", "11", "M"]], cikis=("D", "M", "F", "hasta"))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G([]), "expected": SONUC([])},
    {"id": "no-rows-word-labels", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": G([], sutunlar=["dis", "durum", "hasta"], etiket=TR_ETIKET, cikis=TR_CIKIS),
     "expected": SONUC([], ["hasta", "d", "m", "f", "dmft"])},
    {"id": "no-rows-labels-equal", "case": "invalid", "covers": ["distinct-labels", "no-rows"],
     "oracle": "sozlesme", "input": G([], etiket=("D", "D", "F"))},
    {"id": "no-rows-output-names-equal", "case": "invalid", "covers": ["distinct-output-names", "no-rows"],
     "oracle": "sozlesme", "input": G([], cikis=("D", "M", "F", "D"))},
    {"id": "no-rows-status-column-missing", "case": "invalid", "covers": ["distinct-input-columns", "no-rows"],
     "oracle": "sozlesme", "input": G([], durum="kod")},
    {"id": "whitespace-cells", "case": "boundary", "covers": ["nonempty-cells"], "oracle": "nonempty-cells",
     "input": G([[" ", " ", "D"], [" ", "  ", " "]]), "expected": SONUC([[" ", "1", "0", "0", "1"]])},
    {"id": "empty-patient-cell", "case": "invalid", "covers": ["nonempty-cells"], "oracle": "sozlesme",
     "input": G([["P", "11", "D"], ["", "12", "D"]])},
    {"id": "empty-tooth-cell", "case": "invalid", "covers": ["nonempty-cells"], "oracle": "sozlesme",
     "input": G([["P", "11", "D"], ["P", "", "M"]])},
    {"id": "empty-status-cell", "case": "invalid", "covers": ["nonempty-cells"], "oracle": "sozlesme",
     "input": G([["P", "11", "D"], ["P", "12", ""]])},
    {"id": "whitespace-labels", "case": "boundary", "covers": ["nonempty-labels"], "oracle": "nonempty-labels",
     "input": G([["N", "1", " "], ["N", "2", "  "], ["N", "3", "   "], ["N", "4", "F"]], etiket=(" ", "  ", "F")),
     "expected": SONUC([["N", "1", "1", "1", "3"]])},
    {"id": "empty-label", "case": "invalid", "covers": ["nonempty-labels"], "oracle": "sozlesme",
     "input": G([["N", "1", "D"]], etiket=("D", "", "F"))},
    {"id": "tooth-across-patients", "case": "boundary", "covers": ["tooth-once"], "oracle": "tooth-once",
     "input": G([["T1", "11", "D"], ["T2", "11", "M"], ["T3", "11", "F"]]),
     "expected": SONUC([["T1", "1", "0", "0", "1"], ["T2", "0", "1", "0", "1"], ["T3", "0", "0", "1", "1"]])},
    {"id": "duplicate-tooth-same-status", "case": "invalid", "covers": ["tooth-once"], "oracle": "sozlesme",
     "input": G([["H", "16", "D"], ["H", "17", "M"], ["H", "16", "D"]])},
    {"id": "duplicate-tooth-other-status", "case": "invalid", "covers": ["tooth-once"], "oracle": "sozlesme",
     "input": G([["H", "16", "D"], ["H", "16", "F"]])},
    # uçlar
    {"id": "case-distinct-patients", "case": "edge", "covers": ["case-distinct-patients"],
     "oracle": "case-distinct-patients",
     "input": G([["H-1", "11", "D"], ["h-1", "11", "F"], ["H-1 ", "11", "M"], ["H-1", "12", "D"]]),
     "expected": SONUC([["H-1", "2", "0", "0", "2"], ["h-1", "0", "0", "1", "1"], ["H-1 ", "0", "1", "0", "1"]])},
    {"id": "exact-match", "case": "edge", "covers": ["exact-match"], "oracle": "exact-match",
     "input": G([["E", "1", "çürük"], ["E", "2", "Çürük"], ["E", "3", "çürük "], ["E", "4", NFD],
                 ["E", "5", "eksik"], ["E", "6", "EKSIK"]], etiket=TR_ETIKET),
     "expected": SONUC([["E", "1", "1", "0", "2"]])},
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": G([["Z", "1", "D"], ["A", "1", "M"], ["Z", "2", "F"], ["m", "1", "S"], ["B", "1", "D"],
                 ["A", "2", "D"]]),
     "expected": SONUC([["Z", "1", "0", "1", "2"], ["A", "1", "1", "0", "2"], ["m", "0", "0", "0", "0"],
                        ["B", "1", "0", "0", "1"]])},
    {"id": "label-equals-column-name", "case": "edge", "covers": ["label-equals-column-name"],
     "oracle": "label-equals-column-name",
     "input": G([["L", "1", "durum"], ["L", "2", "hasta"], ["L", "3", "dis"], ["L", "4", "D"]],
                etiket=("durum", "hasta", "dis")),
     "expected": SONUC([["L", "1", "1", "1", "3"]])},
    {"id": "output-name-in-input", "case": "edge", "covers": ["output-name-in-input"],
     "oracle": "output-name-in-input",
     "input": G([["O", "1", "D", "a"], ["O", "2", "F", "b"]], sutunlar=["hasta", "dis", "durum", "not"],
                cikis=("durum", "dis", "not", "DMFT")),
     "expected": SONUC([["O", "1", "0", "1", "2"]], ["hasta", "durum", "dis", "not", "DMFT"])},
    {"id": "tooth-id-text", "case": "edge", "covers": ["tooth-id-text", "tooth-once"], "oracle": "tooth-id-text",
     "input": G([["U", "3", "D"], ["U", "03", "F"], ["U", " 3", "M"], ["U", "99", "D"]]),
     "expected": SONUC([["U", "2", "1", "1", "4"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": G([["", "V", "null", "1", "D"], ["0", "V", "-", "2", "M"]],
                sutunlar=["not", "hasta", "ek", "dis", "durum"]),
     "expected": SONUC([["V", "1", "1", "0", "2"]])},
    {"id": "unlisted-status", "case": "edge", "covers": ["unlisted-status"], "oracle": "unlisted-status",
     "input": G([["W", "1", "S"], ["W", "2", "örtücü"], ["Y", "1", "F"], ["W", "3", "sürmemiş"],
                 ["W", "4", "FF"], ["Y", "2", "sağlam"]]),
     "expected": SONUC([["W", "0", "0", "0", "0"], ["Y", "0", "0", "1", "1"]])},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": G([["G", "1", "D"], ["G", "2", "M"]], sutunlar=[" ", "  ", "durum"], hasta=" ", dis="  ",
                cikis=("D", "M", "F", "   ")),
     "expected": SONUC([["G", "1", "1", "0", "2"]], [" ", "D", "M", "F", "   "])},
    # şema ve ortak tablo
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in G([["P", "11", "D"]]).items() if k != "dmft_column"}},
    {"id": "extra-sound-label", "case": "invalid", "oracle": "sozlesme",
     "input": {**G([["P", "11", "D"]]), "sound_label": "S"}},
    {"id": "label-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": {**G([["P", "11", "D"]]), "filled_label": 1}},
    {"id": "cell-not-string", "case": "invalid", "oracle": "sozlesme", "input": G([["P", 11, "D"]])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": G([["P", "11", "D"], ["P", "12"]])},
    {"id": "duplicate-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": G([["P", "11", "D", "x"]], sutunlar=["hasta", "dis", "durum", "dis"])},
]
