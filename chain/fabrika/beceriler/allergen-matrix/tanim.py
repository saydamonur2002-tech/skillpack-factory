from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "allergen-matrix"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Turn product-allergen rows of the shared table into a product by allergen matrix with X marks, "
            "allergens in Unicode code point order. Use it for allergen declarations and label checks.")
GOVDE = (
    "Ürün–alerjen satırlarından ürün × alerjen işaret tablosu çıkarır. Bir satır = bir üründe bulunan bir "
    "alerjen.\n\n"
    "Girdi: `table`, `product_column` ve `allergen_column`; iki ad farklıdır; başka alan yoktur.\n\n"
    "- Alerjen hücresi boş (`\"\"`) ise o satır yalnız ürünü listeye ekler, alerjen eklemez.\n"
    "- Çıkış sütunları: `product_column`, ardından boş olmayan farklı alerjen adları Unicode kod noktası sırasıyla. "
    "Bir alerjen adı `product_column` ile aynıysa girdi geçersizdir.\n"
    "- Çıkış satırları: her farklı ürün bir kez, ilk görüldüğü sırayla. Hücre, ürün o alerjeni içeriyorsa `X`, "
    "içermiyorsa `\"\"`. Ürün ve alerjen eşitliği birebir dizgi eşitliğidir; tekrar eden çiftler bir kez sayılır.\n"
    "- Satırsız tablo: yalnız `product_column` sütunlu satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; yazılacak sütunlar birbirinden "
    "farklıdır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "product_column", "allergen_column"],
    "description": "Ürün–alerjen tablosu, ürün ve alerjen sütunlarının adları.",
    "properties": {"table": TABLO, "product_column": SUTUN_ADI, "allergen_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["product-allergen-rows"]
SINIRLAR = ["no-allergens", "no-rows", "single-row"]
UCLAR = ["codepoint-order", "duplicate-pairs", "empty-allergen-cell", "exact-equality", "first-seen-order"]
KAPSAM = {
    "product-allergen-rows": "Bileşen satırlarından dört ürün, beş alerjen; bileşen sütunu düşer, alerjensiz ürün "
                             "boş hücrelerle listelenir.",
    "no-rows": "Satırsız tablo: yalnız ürün sütunu, `rows` boş.",
    "no-allergens": "Bütün alerjen hücreleri boş: yalnız ürün sütunu, her ürün bir kez.",
    "single-row": "Tek satır: ürün sütunu ve tek alerjen sütunu, tek `X`.",
    "empty-allergen-cell": "Boş alerjen hücresi ürünü ekler, sütun eklemez; aynı ürünün sonraki alerjeni yine "
                           "işaretlenir.",
    "duplicate-pairs": "Aynı ürün–alerjen çifti (aynı ya da farklı bileşenden) bir kez `X` olur.",
    "codepoint-order": "Alerjen sütunları kod noktasıyla: büyük harf, küçük harf, `Ç` (U+00C7), `İ` (U+0130); "
                       "Türkçe alfabe sırası değil.",
    "exact-equality": "`Süt`, `süt`, `Süt ` ve ayrışık `Süt` (u + U+0308) ayrı alerjenlerdir; ürünlerde de aynı.",
    "first-seen-order": "Ürünler ilk görüldükleri sırayla, ada göre sıralanmaz; sütun yerleri çıkışı değiştirmez.",
}
ORNEK_GECERLI = "product-allergen-rows"
ORNEK_GECERSIZ = "allergen-named-like-product"
OGRETI = ("Her farklı ürün bir satır, her farklı boş olmayan alerjen bir sütun olur; ürün alerjeni içeriyorsa hücre "
          "`X`. Alerjen sütunları Unicode kod noktası sırasıyla, ürünler ilk görülme sırasıyla dizilir; karşılaştırma "
          "birebir dizgi eşitliğidir, harf ya da Unicode normalleştirmesi yapılmaz.")
KAYNAK = ("Kod noktası sırası: Unicode Standardı (skaler değerler). Alerjen adları AB 1169/2011 Ek II'deki alerjen "
          "gruplarından örnek verisidir; becerinin işi yalnız işaret tablosudur, mevzuat listesi denetlenmez. "
          "Beklenen tablolar beceri koşusundan önce elle kuruldu; kod noktaları onaltılık yazıldı. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle kuruldu. Kod noktaları onaltılık. Alerjen sütunları kod noktası sırasıyla, ürün satırları ilk görülme
sırasıyla; hücre `X` ya da boş metin.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Ürün ve alerjen dışındaki sütunlar düşer ve denetlenmez.
- Yalnız tam boş metin (`""`) boş sayılır; sonunda boşluk olan ad (`Süt `) ayrı bir alerjendir.
- "Yazılacak sütunlar tabloda yoktur" maddesinin alerjen adlarına uygulanışı (ör. alerjen adı tablodaki başka bir
  sütunun adıyla aynıysa) sınanmadı; geçerli vektörlerde hiçbir alerjen adı tablo sütun adlarıyla çakışmaz. Yalnız
  sözleşmede açık yazılan durum (alerjen adı = `product_column`) geçersiz olarak sınandı.
- Boş ürün adı için kural yoktur; sınanmadı.

## product-allergen-rows
Satırlar (urun, bilesen, alerjen): Kek/un/Gluten, Kek/yumurta/Yumurta, Kurabiye/un/Gluten, Kek/tereyağı/Süt,
Kurabiye/fındık/Fındık, Helva/tahin/Susam, Limonata/su/boş.
Alerjenler: Fındık (46), Gluten (47), Susam (53 75), Süt (53 FC), Yumurta (59) → bu sıra (Susam < Süt: 75 < FC).
Kek: Gluten, Süt, Yumurta. Kurabiye: Fındık, Gluten. Helva: Susam. Limonata: hiçbiri (boş hücreyle listede).
Ürün sırası Kek, Kurabiye, Helva, Limonata (ilk görülme; ada göre değil).

## no-rows
Sütunlar urun, bilesen, alerjen; satır yok → sütunlar [urun], rows [].

## no-allergens
A/x/boş, B/y/boş, A/z/boş → sütunlar [urun]; satırlar [A], [B].

## single-row
Kek/un/Gluten → sütunlar urun, Gluten; [Kek, X].

## empty-allergen-cell
P1/boş, P2/Süt, P3/boş, P1/Gluten → sütunlar urun, Gluten, Süt. P1: X, boş. P2: boş, X. P3: boş, boş.

## duplicate-pairs
Kek/un/Gluten, Kek/irmik/Gluten, Kek/un/Gluten (aynı satır), Kek/süt tozu/Süt → [Kek, X, X]; Gluten tek sütun.

## codepoint-order
Karışık ürününde Yumurta, Çavdar, Süt, Soya, İstiridye, Balık, kabuklu yemiş; Tek ürününde Çavdar.
İlk harfler: B 42, S 53 (Soya 6F < Süt FC), Y 59, k 6B, Ç C7, İ 130.
Sıra: Balık, Soya, Süt, Yumurta, kabuklu yemiş, Çavdar, İstiridye. (Türkçe alfabe sırası Balık, Çavdar,
İstiridye, … olurdu; beklenen o değil.)
Karışık: yedisi X. Tek: yalnız Çavdar X.

## exact-equality
Satırlar: Ayran/`Süt`, ayran/`süt`, `Ayran `/`Süt `, Ayran/`Su` + U+0308 + `t` (ayrışık biçim).
Alerjenler: ayrışık `Süt` (53 75 308 74), `Süt` (53 FC 74), `Süt ` (53 FC 74 20), `süt` (73 FC 74).
Sıra: ayrışık, `Süt`, `Süt `, `süt` (75 < FC; önek kısa olan önce; 53 < 73).
Ürünler: Ayran, ayran, `Ayran ` (üç ayrı ürün, ilk görülme sırası).
Ayran: X, X, boş, boş. ayran: boş, boş, boş, X. `Ayran `: boş, boş, X, boş.

## first-seen-order
Sütunlar not, alerjen, urun (ürün sütunu sonda). Satırlar: Z1/Süt, A1/Gluten, Z1/Gluten, M1/boş, A1/Süt.
Çıkış sütunları urun, Gluten, Süt (`not` düşer). Satırlar Z1 (X, X), A1 (X, X), M1 (boş, boş); ada göre
sıralanmaz.

## Geçersiz
- Alerjen hücresi `urun` (= product_column) → INVALID_INPUT.
- product_column = allergen_column → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["urun", "bilesen", "alerjen"]
S2 = ["urun", "alerjen"]


def ALJ(satirlar, sutunlar=S3, urun="urun", alerjen="alerjen"):
    return {"table": T(sutunlar, satirlar), "product_column": urun, "allergen_column": alerjen}


def SONUC(alerjenler, satirlar, urun="urun"):
    return {"table": T([urun] + alerjenler, satirlar)}


X = "X"
NFD = "Süt"
CP = ["Balık", "Soya", "Süt", "Yumurta", "kabuklu yemiş", "Çavdar", "İstiridye"]
VEKTORLER = [
    {"id": "product-allergen-rows", "case": "typical", "covers": ["first-seen-order", "product-allergen-rows"],
     "oracle": "product-allergen-rows",
     "input": ALJ([["Kek", "un", "Gluten"], ["Kek", "yumurta", "Yumurta"], ["Kurabiye", "un", "Gluten"],
                   ["Kek", "tereyağı", "Süt"], ["Kurabiye", "fındık", "Fındık"], ["Helva", "tahin", "Susam"],
                   ["Limonata", "su", ""]]),
     "expected": SONUC(["Fındık", "Gluten", "Susam", "Süt", "Yumurta"],
                       [["Kek", "", X, "", X, X], ["Kurabiye", X, X, "", "", ""], ["Helva", "", "", X, "", ""],
                        ["Limonata", "", "", "", "", ""]])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ALJ([]), "expected": SONUC([], [])},
    {"id": "no-allergens", "case": "boundary", "covers": ["empty-allergen-cell", "no-allergens"],
     "oracle": "no-allergens",
     "input": ALJ([["A", "x", ""], ["B", "y", ""], ["A", "z", ""]]), "expected": SONUC([], [["A"], ["B"]])},
    {"id": "single-row", "case": "boundary", "covers": ["single-row"], "oracle": "single-row",
     "input": ALJ([["Kek", "un", "Gluten"]]), "expected": SONUC(["Gluten"], [["Kek", X]])},
    # uçlar
    {"id": "empty-allergen-cell", "case": "edge", "covers": ["empty-allergen-cell"], "oracle": "empty-allergen-cell",
     "input": ALJ([["P1", ""], ["P2", "Süt"], ["P3", ""], ["P1", "Gluten"]], S2),
     "expected": SONUC(["Gluten", "Süt"], [["P1", X, ""], ["P2", "", X], ["P3", "", ""]])},
    {"id": "duplicate-pairs", "case": "edge", "covers": ["duplicate-pairs"], "oracle": "duplicate-pairs",
     "input": ALJ([["Kek", "un", "Gluten"], ["Kek", "irmik", "Gluten"], ["Kek", "un", "Gluten"],
                   ["Kek", "süt tozu", "Süt"]]),
     "expected": SONUC(["Gluten", "Süt"], [["Kek", X, X]])},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": ALJ([["Karışık", "Yumurta"], ["Karışık", "Çavdar"], ["Karışık", "Süt"], ["Karışık", "Soya"],
                   ["Karışık", "İstiridye"], ["Karışık", "Balık"], ["Karışık", "kabuklu yemiş"], ["Tek", "Çavdar"]],
                  S2),
     "expected": SONUC(CP, [["Karışık", X, X, X, X, X, X, X], ["Tek", "", "", "", "", "", X, ""]])},
    {"id": "exact-equality", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": ALJ([["Ayran", "Süt"], ["ayran", "süt"], ["Ayran ", "Süt "], ["Ayran", NFD]], S2),
     "expected": SONUC([NFD, "Süt", "Süt ", "süt"],
                       [["Ayran", X, X, "", ""], ["ayran", "", "", "", X], ["Ayran ", "", "", X, ""]])},
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": ALJ([["a", "Süt", "Z1"], ["b", "Gluten", "A1"], ["", "Gluten", "Z1"], ["c", "", "M1"],
                   ["d", "Süt", "A1"]], ["not", "alerjen", "urun"]),
     "expected": SONUC(["Gluten", "Süt"], [["Z1", X, X], ["A1", X, X], ["M1", "", ""]])},
    # geçersiz
    {"id": "allergen-named-like-product", "case": "invalid", "oracle": "sozlesme",
     "input": ALJ([["Kek", "un", "Gluten"], ["Kek", "x", "urun"]])},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": ALJ([["Kek", "un", "Gluten"]], alerjen="urun")},
    {"id": "same-columns-no-rows", "case": "invalid", "oracle": "sozlesme",
     "input": ALJ([], urun="alerjen")},
    {"id": "unknown-product-column", "case": "invalid", "oracle": "sozlesme",
     "input": ALJ([["Kek", "un", "Gluten"]], urun="mamul")},
    {"id": "unknown-allergen-column-no-rows", "case": "invalid", "oracle": "sozlesme",
     "input": ALJ([], alerjen="allergen")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": ALJ([["Kek", "un", "Gluten"], ["Kek", "Süt"]])},
    {"id": "empty-column-name", "case": "invalid", "oracle": "sozlesme", "input": ALJ([], alerjen="")},
    {"id": "column-name-number", "case": "invalid", "oracle": "sozlesme", "input": {**ALJ([]), "product_column": 1}},
    {"id": "missing-allergen-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in ALJ([]).items() if k != "allergen_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**ALJ([]), "mark": "X"}},
]
