from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "storage-compatibility-check"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("List item pairs stored in the same zone whose hazard classes the 49 CFR 177.848(d) segregation table "
            "marks X (not together) or O (separate), as a new shared table. Use it as a storage pre-screen.")
GOVDE = (
    "Her depolama bölgesindeki madde çiftlerinin tehlike sınıflarını gömülü ayrıştırma tablosuyla (49 CFR "
    "§177.848(d), Sınıf 1 çıkarılmış) karşılaştırır; `X` (birlikte depolanamaz) ya da `O` (ayrı tutulmalı) "
    "çiftleri listeler. Yerel depolama mevzuatının yerine geçmez; Sınıf 1, yan tehlike, siyanür–asit kuralı, "
    "miktar ve mesafe kapsam dışıdır.\n\n"
    "Girdi: `table`, `zone_column`, `item_column`, `class_column` (üçü birbirinden farklı); başka alan yoktur.\n\n"
    "- Sınıf hücresi tam olarak şu 19 koddan biridir (birebir, harf duyarlı): tabloda satırı olan `2.1`, `2.2`, "
    "`2.3A`, `2.3B`, `3`, `4.1`, `4.2`, `4.3`, `5.1`, `5.2`, `6.1A`, `7`, `8L`; kısıtsız `2.3C`, `2.3D`, `6.1`, "
    "`8S`, `9`, `none`.\n"
    "- `X` çiftleri: 2.1–2.3A, 2.3A ile 3, 4.1, 4.2, 4.3, 5.1, 5.2, 8L; 6.1A ile 3, 4.1, 4.2, 4.3, 5.1, 5.2, 8L; "
    "4.2–8L. `O` çiftleri: 2.1 ile 2.3B, 6.1A, 7; 2.3B ile 3, 4.1, 4.2, 4.3, 5.1, 5.2, 8L; 3–5.1; 8L ile 4.1, 4.3, "
    "5.1, 5.2. Tablo simetriktir; aynı kod ve kısıtsız kodların bütün çiftleri boştur.\n"
    "- Bölge ve madde hücreleri boş olmayan metindir, birebir eşitlik (yalnız boşluklu değer geçerli). Her bölgede "
    "satırlar tablo sırasıyla p1, p2, … ise her i < j çifti aranır; `X`/`O` ise bir çıkış satırı yazılır. Farklı "
    "bölgeler karşılaştırılmaz; satırlar birleştirilmez (aynı madde adı birden çok kez geçebilir).\n"
    "- Çıkış sütunları: `zone_column` (girdideki adıyla), `item_a`, `class_a`, `item_b`, `class_b`, "
    "`segregation`; sıra bölge ilk görülme, sonra i, sonra j. `zone_column` bu beş sabit addan biriyse girdi "
    "geçersizdir. Çift yoksa ya da tablo satırsızsa altı sütunlu satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; adı geçmeyen sütunlar "
    "denetlenmez ve çıkışa taşınmaz. Adı geçen sütunlarda kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "zone_column", "item_column", "class_column"],
    "description": "Stok tablosu (bölge, madde, sınıf) ve üç sütunun adları.",
    "properties": {"table": TABLO, "zone_column": SUTUN_ADI, "item_column": SUTUN_ADI, "class_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-zone", "single-zone"]
SINIRLAR = ["class-code-set", "no-pairs", "no-rows"]
UCLAR = ["duplicate-item", "fixed-names-elsewhere", "full-grid", "interleaved-zones", "symmetry", "zone-exact-equality",
         "zones-not-compared"]
KAPSAM = {
    "multi-zone": "İki bölge, `X` ve `O`, kısıtsız kodlar (sözleşme Örnek 1).",
    "single-zone": "Tek bölgede altı madde: dört `X` (6.1A ile), altı `O` (2.3B, 8L), boş çiftler yazılmaz.",
    "no-rows": "Satırsız tablo: altı sütun, `rows` boş; sabit adlı bölge sütunu ve olmayan sütun yine reddedilir.",
    "no-pairs": "Uyumlu bölge ve tek satırlı bölgeler: altı sütunlu satırsız sonuç.",
    "class-code-set": "19 kodun hepsi geçerli (kısıtsız 6 kod hiçbir çift vermez: 2.3C ≠ 2.3A, 6.1 ≠ 6.1A, 8S ≠ 8L); "
                      "`1.4`, `8`, `3 `, `\"\"`, `6.1a`, `2.3`, `3.0`, `NONE` INVALID_INPUT.",
    "full-grid": "13 satırlı kodun hepsi tek bölgede ızgara sırasıyla: 78 çiftten 16 `X`, 15 `O`.",
    "symmetry": "Aynı 13 kod ters sırayla: aynı 31 çift, `item_a`/`class_a` tabloda önce gelen satır.",
    "interleaved-zones": "Bölge satırları karışık sırada; aynı kod çifti (4.2–4.2) boş (sözleşme Örnek 2).",
    "zones-not-compared": "Farklı bölgelerdeki `X` sınıfları (3 ile 6.1A, 6.1A ile 8L) listelenmez.",
    "zone-exact-equality": "`D1`, `d1`, `D1 ` ayrı bölgeler; yalnız boşluklu bölge ve madde değeri geçerli.",
    "duplicate-item": "Aynı madde adı aynı bölgede üç kez: her satır ayrı kayıt, çiftleri hücresine göre.",
    "fixed-names-elsewhere": "Girdide `item_a`, `segregation` sütunları ve `class_a` adlı sınıf sütunu bulunabilir; "
                             "adı geçmeyen sütunlar denetlenmez, taşınmaz.",
}
ORNEK_GECERLI = "multi-zone"
ORNEK_GECERSIZ = "class-1-4"
OGRETI = ("Aynı bölgede bulunan her madde çifti için iki sınıf kodu ayrıştırma tablosunda aranır: `X` birlikte "
          "depolanamaz, `O` sızıntıda karışmayacak biçimde ayrılmalıdır, boş hücre kısıt yoktur. Tablo simetriktir; "
          "çiftin tabloda önce gelen satırı `item_a`'dır. Farklı bölgeler karşılaştırılmaz. Tanınmayan tek bir sınıf "
          "kodu bütün girdiyi reddeder.")
KAYNAK = ("Ayrıştırma tablosu: 49 CFR §177.848(d) \"Segregation Table for Hazardous Materials\" ve (e) işaret "
          "anlamları (ABD hükümeti metni, kamu malı), sözleşmedeki 13 × 13 ızgara ve denetim listesi. Beklenen "
          "satırlar beceri koşusundan önce elle, sözleşmedeki ızgaradan çift çift okunarak yazıldı; ızgaranın "
          "simetrisi ve denetim listesiyle aynılığı ayrıca sayıldı (16 `X`, 15 `O`). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: her bölgenin satırları tablo sırasıyla p1, p2, … alındı, her i < j çifti için sözleşmedeki ızgaradan
hücre okundu; `X`/`O` ise satır yazıldı. Çıkış satırı: bölge, item_a, class_a, item_b, class_b, segregation.
Sütunlar aksi yazılmadıkça bolge, madde, sinif.

Varsayımlar (sözleşmede açık olanın dışında yok):
- Sonuç `{"table": {...}}` biçimindedir (sözleşmedeki çıktı zarfı).
- `class_column` adının `class_a` olması "sabit adların başka bir sütun olarak bulunması sorun değildir"
  maddesine dayanır; yasak yalnız `zone_column` içindir.

## multi-zone
Sözleşme Örnek 1. D1: M1–M2 (3–5.1) O; M1–M3 (3–8L) boş; M1–M4 (3–4.3) boş; M2–M3 (5.1–8L) O; M2–M4 boş;
M3–M4 (8L–4.3) O. D2: G1–G2 (2.1–2.3A) X; G1–K1 (2.1–6.1), G1–S1 (2.1–8S) boş; G1–R1 (2.1–7) O; G2–R1 boş;
K1, S1 çiftleri boş.

## single-zone
Depo-3 satırları: Aseton 3, Peroksit 5.2, Sodyum 4.3, Asit 8L, Klor 2.3B, Siyanur 6.1A.
Aseton: Peroksit (3–5.2) boş, Sodyum (3–4.3) boş, Asit (3–8L) boş, Klor (3–2.3B) O, Siyanur (3–6.1A) X.
Peroksit: Sodyum boş, Asit (5.2–8L) O, Klor (5.2–2.3B) O, Siyanur (5.2–6.1A) X.
Sodyum: Asit (4.3–8L) O, Klor (4.3–2.3B) O, Siyanur (4.3–6.1A) X.
Asit: Klor (8L–2.3B) O, Siyanur (8L–6.1A) X. Klor: Siyanur (2.3B–6.1A) boş. 10 satır.

## interleaved-zones
Sözleşme Örnek 2. A: P1 4.2, P3 8L, P4 4.2, P6 6.1A. P1–P3 X, P1–P4 boş (aynı kod), P1–P6 X, P3–P4 X, P3–P6 X,
P4–P6 X. B: P2 8L – P5 none boş.

## no-pairs
Sözleşme Örnek 3 (3, 4.1, 9) → rows []. Tek satırlı bölgeler A (3), B (6.1A), C (2.3A) → rows [].

## zones-not-compared
A: a1 3, a2 2.2, a3 8L; B: b1 6.1A, b2 2.2; C: c1 4.2, c2 8L. A içinde 3–2.2, 3–8L, 2.2–8L boş; B içinde
6.1A–2.2 boş; C: 4.2–8L X. Bölgeler arası 3–6.1A, 6.1A–8L, 4.2–6.1A yazılmaz. Tek satır: C c1 c2 X.

## no-rows
Satırsız tablo → altı sütun, rows []. Satırsızken `zone_column` `segregation` ve olmayan sütun → INVALID_INPUT.

## class-code-set
U: u1 2.3C, u2 2.3D, u3 6.1, u4 8S, u5 9, u6 none, u7 2.3A, u8 6.1A, u9 8L. Kısıtsız kodların bütün çiftleri boş
(2.3C–6.1A, 6.1–8L, 8S–2.3A vb.). u7–u8 (2.3A–6.1A) boş; u7–u9 (2.3A–8L) X; u8–u9 (6.1A–8L) X.
Geçersiz kodlar: 1.4, 8, `3 `, `""`, 6.1a, 2.3, 3.0, NONE.

## full-grid
G: i1 2.1, i2 2.2, i3 2.3A, i4 2.3B, i5 3, i6 4.1, i7 4.2, i8 4.3, i9 5.1, i10 5.2, i11 6.1A, i12 7, i13 8L.
2.1: 2.3A X, 2.3B O, 6.1A O, 7 O. 2.2: yok. 2.3A: 3, 4.1, 4.2, 4.3, 5.1, 5.2 X, 8L X (2.3B, 6.1A, 7 boş).
2.3B: 3, 4.1, 4.2, 4.3, 5.1, 5.2, 8L O. 3: 5.1 O, 6.1A X. 4.1: 6.1A X, 8L O. 4.2: 6.1A X, 8L X.
4.3: 6.1A X, 8L O. 5.1: 6.1A X, 8L O. 5.2: 6.1A X, 8L O. 6.1A: 8L X. 7: 8L boş. Toplam 16 X, 15 O.

## symmetry
G: j1 8L, j2 7, j3 6.1A, j4 5.2, j5 5.1, j6 4.3, j7 4.2, j8 4.1, j9 3, j10 2.3B, j11 2.3A, j12 2.2, j13 2.1.
8L: 6.1A X, 5.2 O, 5.1 O, 4.3 O, 4.2 X, 4.1 O, 2.3B O, 2.3A X. 7: 2.1 O. 6.1A: 5.2, 5.1, 4.3, 4.2, 4.1, 3 X,
2.1 O. 5.2: 2.3B O, 2.3A X. 5.1: 3 O, 2.3B O, 2.3A X. 4.3, 4.2, 4.1, 3: 2.3B O, 2.3A X. 2.3B: 2.1 O.
2.3A: 2.1 X. Toplam 31 satır; item_a önce gelen (yüksek) kod.

## zone-exact-equality
D1: a 3, d 6.1A → X. d1: b 6.1A tek. `D1 `: c 6.1A tek. `" "`: `" "` 2.1, f 7 → O. Sıra D1, `" "`.

## duplicate-item
Z: M 4.2, M 8L, M 4.2. (1,2) 4.2–8L X; (1,3) 4.2–4.2 boş; (2,3) 8L–4.2 X.

## fixed-names-elsewhere
Sütunlar item_a, segregation, bolge, madde, class_a; sınıf sütunu `class_a`. H: p 5.1, q 3 → 5.1–3 O.
`item_a`, `segregation` hücreleri (`x`, `y`, boş) denetlenmez ve taşınmaz.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["bolge", "madde", "sinif"]
SO = ["item_a", "class_a", "item_b", "class_b", "segregation"]


def SC(satirlar, sutunlar=S3, bolge="bolge", madde="madde", sinif="sinif"):
    return {"table": T(sutunlar, satirlar), "zone_column": bolge, "item_column": madde, "class_column": sinif}


def SONUC(satirlar, ilk="bolge"):
    return {"table": T([ilk] + SO, satirlar)}


IZGARA = ["2.1", "2.2", "2.3A", "2.3B", "3", "4.1", "4.2", "4.3", "5.1", "5.2", "6.1A", "7", "8L"]
TERS = IZGARA[::-1]


def IZ(ad, kodlar, onek):
    return [[ad, f"{onek}{n}", k] for n, k in enumerate(kodlar, 1)]


def CIFT(onek, kodlar, ciftler):
    """ciftler: (sınıf_a, sınıf_b, işaret), elle yazılmış; madde adları kodun satır numarasından."""
    sira = {k: n for n, k in enumerate(kodlar, 1)}
    return [["G", f"{onek}{sira[a]}", a, f"{onek}{sira[b]}", b, s] for a, b, s in ciftler]


IZGARA_CIFT = [
    ("2.1", "2.3A", "X"), ("2.1", "2.3B", "O"), ("2.1", "6.1A", "O"), ("2.1", "7", "O"),
    ("2.3A", "3", "X"), ("2.3A", "4.1", "X"), ("2.3A", "4.2", "X"), ("2.3A", "4.3", "X"), ("2.3A", "5.1", "X"),
    ("2.3A", "5.2", "X"), ("2.3A", "8L", "X"),
    ("2.3B", "3", "O"), ("2.3B", "4.1", "O"), ("2.3B", "4.2", "O"), ("2.3B", "4.3", "O"), ("2.3B", "5.1", "O"),
    ("2.3B", "5.2", "O"), ("2.3B", "8L", "O"),
    ("3", "5.1", "O"), ("3", "6.1A", "X"),
    ("4.1", "6.1A", "X"), ("4.1", "8L", "O"),
    ("4.2", "6.1A", "X"), ("4.2", "8L", "X"),
    ("4.3", "6.1A", "X"), ("4.3", "8L", "O"),
    ("5.1", "6.1A", "X"), ("5.1", "8L", "O"),
    ("5.2", "6.1A", "X"), ("5.2", "8L", "O"),
    ("6.1A", "8L", "X"),
]
TERS_CIFT = [
    ("8L", "6.1A", "X"), ("8L", "5.2", "O"), ("8L", "5.1", "O"), ("8L", "4.3", "O"), ("8L", "4.2", "X"),
    ("8L", "4.1", "O"), ("8L", "2.3B", "O"), ("8L", "2.3A", "X"),
    ("7", "2.1", "O"),
    ("6.1A", "5.2", "X"), ("6.1A", "5.1", "X"), ("6.1A", "4.3", "X"), ("6.1A", "4.2", "X"), ("6.1A", "4.1", "X"),
    ("6.1A", "3", "X"), ("6.1A", "2.1", "O"),
    ("5.2", "2.3B", "O"), ("5.2", "2.3A", "X"),
    ("5.1", "3", "O"), ("5.1", "2.3B", "O"), ("5.1", "2.3A", "X"),
    ("4.3", "2.3B", "O"), ("4.3", "2.3A", "X"),
    ("4.2", "2.3B", "O"), ("4.2", "2.3A", "X"),
    ("4.1", "2.3B", "O"), ("4.1", "2.3A", "X"),
    ("3", "2.3B", "O"), ("3", "2.3A", "X"),
    ("2.3B", "2.1", "O"),
    ("2.3A", "2.1", "X"),
]
ORNEK1 = [["D1", "M1", "3", "200"], ["D1", "M2", "5.1", "50"], ["D1", "M3", "8L", "40"], ["D1", "M4", "4.3", "25"],
          ["D2", "G1", "2.1", ""], ["D2", "G2", "2.3A", ""], ["D2", "K1", "6.1", ""], ["D2", "S1", "8S", ""],
          ["D2", "R1", "7", ""]]


def KOD(kod):
    return SC([r[:3] for r in ORNEK1[:3]] + [["D1", "M4", kod]])


VEKTORLER = [
    {"id": "multi-zone", "case": "typical", "covers": ["multi-zone"], "oracle": "multi-zone",
     "input": SC(ORNEK1, ["bolge", "madde", "sinif", "miktar_kg"]),
     "expected": SONUC([["D1", "M1", "3", "M2", "5.1", "O"], ["D1", "M2", "5.1", "M3", "8L", "O"],
                        ["D1", "M3", "8L", "M4", "4.3", "O"], ["D2", "G1", "2.1", "G2", "2.3A", "X"],
                        ["D2", "G1", "2.1", "R1", "7", "O"]])},
    {"id": "single-zone", "case": "typical", "covers": ["single-zone"], "oracle": "single-zone",
     "input": SC([["Depo-3", "Aseton", "3"], ["Depo-3", "Peroksit", "5.2"], ["Depo-3", "Sodyum", "4.3"],
                  ["Depo-3", "Asit", "8L"], ["Depo-3", "Klor", "2.3B"], ["Depo-3", "Siyanur", "6.1A"]]),
     "expected": SONUC([["Depo-3", "Aseton", "3", "Klor", "2.3B", "O"],
                        ["Depo-3", "Aseton", "3", "Siyanur", "6.1A", "X"],
                        ["Depo-3", "Peroksit", "5.2", "Asit", "8L", "O"],
                        ["Depo-3", "Peroksit", "5.2", "Klor", "2.3B", "O"],
                        ["Depo-3", "Peroksit", "5.2", "Siyanur", "6.1A", "X"],
                        ["Depo-3", "Sodyum", "4.3", "Asit", "8L", "O"],
                        ["Depo-3", "Sodyum", "4.3", "Klor", "2.3B", "O"],
                        ["Depo-3", "Sodyum", "4.3", "Siyanur", "6.1A", "X"],
                        ["Depo-3", "Asit", "8L", "Klor", "2.3B", "O"],
                        ["Depo-3", "Asit", "8L", "Siyanur", "6.1A", "X"]])},
    # sınırlar
    {"id": "no-pairs", "case": "boundary", "covers": ["no-pairs"], "oracle": "no-pairs",
     "input": SC([["Z", "a", "3"], ["Z", "b", "4.1"], ["Z", "c", "9"]], ["b", "m", "s"], "b", "m", "s"),
     "expected": SONUC([], "b")},
    {"id": "no-pairs-single-row-zones", "case": "boundary", "covers": ["no-pairs", "zones-not-compared"],
     "oracle": "no-pairs", "input": SC([["A", "x", "3"], ["B", "y", "6.1A"], ["C", "z", "2.3A"]]),
     "expected": SONUC([])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": SC([]), "expected": SONUC([])},
    {"id": "no-rows-fixed-zone-name", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SC([], ["segregation", "madde", "sinif"], bolge="segregation")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": SC([], sinif="class")},
    {"id": "class-code-set", "case": "boundary", "covers": ["class-code-set"], "oracle": "class-code-set",
     "input": SC([["U", f"u{n}", k] for n, k in enumerate(
         ["2.3C", "2.3D", "6.1", "8S", "9", "none", "2.3A", "6.1A", "8L"], 1)]),
     "expected": SONUC([["U", "u7", "2.3A", "u9", "8L", "X"], ["U", "u8", "6.1A", "u9", "8L", "X"]])},
    {"id": "class-1-4", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme", "input": KOD("1.4")},
    {"id": "class-8", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme", "input": KOD("8")},
    {"id": "class-trailing-space", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme",
     "input": KOD("3 ")},
    {"id": "class-empty", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme", "input": KOD("")},
    {"id": "class-lowercase-6-1a", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme",
     "input": KOD("6.1a")},
    {"id": "class-2-3", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme", "input": KOD("2.3")},
    {"id": "class-3-0", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme", "input": KOD("3.0")},
    {"id": "class-none-uppercase", "case": "invalid", "covers": ["class-code-set"], "oracle": "sozlesme",
     "input": KOD("NONE")},
    # uçlar
    {"id": "full-grid", "case": "edge", "covers": ["class-code-set", "full-grid"], "oracle": "full-grid",
     "input": SC(IZ("G", IZGARA, "i")), "expected": SONUC(CIFT("i", IZGARA, IZGARA_CIFT))},
    {"id": "symmetry", "case": "edge", "covers": ["symmetry"], "oracle": "symmetry",
     "input": SC(IZ("G", TERS, "j")), "expected": SONUC(CIFT("j", TERS, TERS_CIFT))},
    {"id": "interleaved-zones", "case": "edge", "covers": ["interleaved-zones", "multi-zone"],
     "oracle": "interleaved-zones",
     "input": SC([["A", "P1", "4.2"], ["B", "P2", "8L"], ["A", "P3", "8L"], ["A", "P4", "4.2"], ["B", "P5", "none"],
                  ["A", "P6", "6.1A"]], ["alan", "urun", "dot"], "alan", "urun", "dot"),
     "expected": SONUC([["A", "P1", "4.2", "P3", "8L", "X"], ["A", "P1", "4.2", "P6", "6.1A", "X"],
                        ["A", "P3", "8L", "P4", "4.2", "X"], ["A", "P3", "8L", "P6", "6.1A", "X"],
                        ["A", "P4", "4.2", "P6", "6.1A", "X"]], "alan")},
    {"id": "zones-not-compared", "case": "edge", "covers": ["zones-not-compared"], "oracle": "zones-not-compared",
     "input": SC([["A", "a1", "3"], ["B", "b1", "6.1A"], ["A", "a2", "2.2"], ["B", "b2", "2.2"], ["C", "c1", "4.2"],
                  ["A", "a3", "8L"], ["C", "c2", "8L"]]),
     "expected": SONUC([["C", "c1", "4.2", "c2", "8L", "X"]])},
    {"id": "zone-exact-equality", "case": "edge", "covers": ["zone-exact-equality"], "oracle": "zone-exact-equality",
     "input": SC([["D1", "a", "3"], ["d1", "b", "6.1A"], ["D1 ", "c", "6.1A"], ["D1", "d", "6.1A"], [" ", " ", "2.1"],
                  [" ", "f", "7"]]),
     "expected": SONUC([["D1", "a", "3", "d", "6.1A", "X"], [" ", " ", "2.1", "f", "7", "O"]])},
    {"id": "duplicate-item", "case": "edge", "covers": ["duplicate-item"], "oracle": "duplicate-item",
     "input": SC([["Z", "M", "4.2"], ["Z", "M", "8L"], ["Z", "M", "4.2"]]),
     "expected": SONUC([["Z", "M", "4.2", "M", "8L", "X"], ["Z", "M", "8L", "M", "4.2", "X"]])},
    {"id": "fixed-names-elsewhere", "case": "edge", "covers": ["fixed-names-elsewhere"],
     "oracle": "fixed-names-elsewhere",
     "input": SC([["x", "y", "H", "p", "5.1"], ["", "", "H", "q", "3"]],
                 ["item_a", "segregation", "bolge", "madde", "class_a"], sinif="class_a"),
     "expected": SONUC([["H", "p", "5.1", "q", "3", "O"]])},
    # geçersiz
    {"id": "class-invalid-single-row-zone", "case": "invalid", "oracle": "sozlesme",
     "input": SC([["A", "a", "3"], ["A", "b", "4.1"], ["B", "c", "1.1"]])},
    {"id": "item-empty", "case": "invalid", "oracle": "sozlesme",
     "input": SC([["A", "a", "3"], ["A", "", "6.1A"]])},
    {"id": "zone-empty", "case": "invalid", "oracle": "sozlesme",
     "input": SC([["A", "a", "3"], ["", "b", "9"]])},
    {"id": "zone-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": SC([["A", "a", "3"]], ["item_a", "madde", "sinif"], bolge="item_a")},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": SC([["A", "a", "3"]], madde="bolge")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme", "input": SC([["A", "a", "3"], ["A", "b"]])},
    {"id": "missing-class-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(S3, [["A", "a", "3"]]), "zone_column": "bolge", "item_column": "madde"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**SC([["A", "a", "3"]]), "only_x": True}},
]
