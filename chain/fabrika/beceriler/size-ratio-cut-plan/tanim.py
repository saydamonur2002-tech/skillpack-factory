from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "size-ratio-cut-plan"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build a cutting plan from order quantity and marker size ratio per size and a maximum ply height: "
            "total plies, lay count, last lay plies, cut and excess pieces per size, with integer arithmetic. "
            "Use it for garment cutting room plans.")
GOVDE = (
    "Beden başına sipariş adedi, tek bir pastalın beden oranı ve azami kat sayısından kesim planını çıkarır ve "
    "beden satırlarına sabit adlı beş yeni sütun olarak ekler. Bir satır = bir beden.\n\n"
    "Girdi: `table`, `size_column`, `quantity_column`, `ratio_column` (üç ad birbirinden farklı) ve `max_plies` "
    "(JSON tam sayısı ≥ 1); başka alan yoktur.\n\n"
    "- Beden adı boş olamaz ve yalnız boşluklardan (`str.isspace()`) oluşamaz; kırpma yok, harf duyarlı birebir "
    "eşitlik (`M`, `m`, ` M` ayrı bedenler); aynı beden iki satırda geçerse girdi geçersizdir.\n"
    "- Sipariş ve oran: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, `-0` sıfırdır), tam sayı değerli, ≥ 0. "
    "Siparişi > 0 olan bedenin oranı 0 olamaz.\n"
    "- Toplam kat P = oranı > 0 bedenlerde ⌈sipariş / oran⌉ en büyüğü (yoksa ya da hepsi 0 ise 0). Pastal sayısı "
    "L = ⌈P / max_plies⌉; ilk L − 1 pastal `max_plies` katlı, son pastal P − (L − 1) × max_plies (L = 0 ise 0).\n"
    "- Kesilen = oran × P; fazla = kesilen − sipariş.\n"
    "- Eklenen sütunlar sırasıyla: `cut_quantity`, `excess_quantity`, `total_plies`, `lay_count`, "
    "`last_lay_plies` (son üçü her satırda aynı). Değerler ondalıksız tam sayı metnidir; bir sonuç 32 tam "
    "basamağı aşarsa girdi geçersizdir.\n"
    "- Oran eniyilemesi, birden çok pastal türü, metraj ve fire kapsam dışıdır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; beş sabit addan biri "
    "tabloda varsa girdi geçersizdir. Adı geçmeyen sütunlar denetlenmez. `max_plies` satır olmasa da doğrulanır. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız beş sütun adı "
    "eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "size_column", "quantity_column", "ratio_column", "max_plies"],
    "description": "Beden tablosu, beden, sipariş ve oran sütunlarının adları ve azami kat sayısı.",
    "properties": {
        "table": TABLO, "size_column": SUTUN_ADI, "quantity_column": SUTUN_ADI, "ratio_column": SUTUN_ADI,
        "max_plies": {"type": "integer", "minimum": 1},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-lay", "single-lay", "zero-order-sizes"]
SINIRLAR = ["all-zero-orders", "integer-digits-max", "integer-valued", "lay-multiple", "max-plies-min", "no-rows",
            "plies-equal-max", "quantity-nonnegative", "ratio-zero-with-order", "size-name-blank"]
UCLAR = ["case-sensitive-sizes", "decimal-forms", "duplicate-size", "reserved-names", "untouched-columns"]
KAPSAM = {
    "multi-lay": "Sözleşme örneği (P 125, 3 pastal, son 5 kat) ve altı bedenli 1:2:3:3:2:1 oranı (P 70, 2 pastal, "
                 "son 30 kat).",
    "single-lay": "P azami kattan küçük: tek pastal, son pastal P katlı.",
    "zero-order-sizes": "Siparişi 0 bedenler (oran 1 ve oran 0) P'yi etkilemez; kesilen tam oran × P.",
    "max-plies-min": "`max_plies` 1: her kat bir pastal (L = P); 0, `true` ve `\"60\"` INVALID_INPUT.",
    "lay-multiple": "P = 2 × max_plies: son pastal tam `max_plies`; P bir fazla: üçüncü pastal 1 kat.",
    "plies-equal-max": "P = max_plies (125/125) tek pastal; max_plies bir eksik (124) iki pastal, son 1 kat.",
    "all-zero-orders": "Bütün siparişler 0 (oran 1 ya da 0): P, L ve son pastal 0; kesilen ve fazla 0.",
    "quantity-nonnegative": "Sipariş `0` ve `-0` geçerli; `-1` INVALID_INPUT.",
    "integer-valued": "Sipariş `120.0` ve oran `2.0` geçerli; sipariş `120.5` ve oran `1.5` INVALID_INPUT.",
    "ratio-zero-with-order": "Siparişi > 0 bedenin oranı `0` ya da `-0`: INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı sipariş: P ve kesilen 32 basamak geçerli; kesilen 33 basamağa çıkarsa "
                          "(oran 2 ile ya da ⌈ ⌉ ile 10^32) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: beş sütun adı eklenir; satırsızken `max_plies` 0 ve sabit addaki sütun "
               "INVALID_INPUT.",
    "size-name-blank": "Beden adı boş ya da yalnız boşluk (` `, sekme) INVALID_INPUT.",
    "case-sensitive-sizes": "`M`, `m` ve ` M` üç ayrı beden.",
    "duplicate-size": "Aynı beden adı iki satırda: INVALID_INPUT (birleştirilmez).",
    "decimal-forms": "`0120`, `01`, `250.00`, `2.0`, `-0` sayısal değerleriyle; çıkışta `-0` yazılmaz.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş ve metin hücreler denetlenmez, aynen taşınır.",
    "reserved-names": "Tabloda `lay_count` adlı (adı geçmeyen) sütun varsa INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example"
ORNEK_GECERSIZ = "duplicate-size"
OGRETI = ("Bir kat pastal oranındaki her bedenden oran kadar parça verir. Toplam kat, siparişini karşılamak için en "
          "çok kat isteyen bedene göre ⌈sipariş / oran⌉ ile seçilir; bu kat sayısı azami serim yüksekliğine göre "
          "pastallara bölünür, son pastal kalan katı alır. Her bedende kesilen oran × toplam kattır ve siparişin "
          "üstü fazladır.")
KAYNAK = ("Konfeksiyon kesim planlamasının temel tanımı (kat başına oran kadar parça, toplam kat en çok kat isteyen "
          "bedene göre, pastal katı serim üst sınırını aşmaz); hesap yalnız tam sayı aritmetiğidir. Beklenen satırlar "
          "beceri koşusundan önce elle bölme ve yukarı yuvarlamayla bulundu; 32 basamaklı durumlar yalnız aritmetik "
          "denetimi için Python tam sayılarıyla ayrıca karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: oranı > 0 her beden için ⌈sipariş / oran⌉, en büyüğü P; L = ⌈P / max_plies⌉; son pastal
P − (L − 1) × max_plies; kesilen = oran × P; fazla = kesilen − sipariş. Eklenen sütunlar cut_quantity,
excess_quantity, total_plies, lay_count, last_lay_plies.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir (ortak tablo sonucu).
- Yalnız sözleşmede açık yazılan kurallar sınandı; sözleşmenin sessiz kaldığı bir davranışa dayanan vektör yok.

## contract-example
max 60. ⌈120/1⌉ 120, ⌈250/2⌉ 125, ⌈230/2⌉ 115, ⌈90/1⌉ 90 → P 125. L ⌈125/60⌉ = 3; son 125 − 120 = 5.
Kesilen 125, 250, 250, 125; fazla 5, 0, 20, 35.

## multi-lay
max 40. XS 45/1 → 45; S 130/2 → 65; M 210/3 → 70; L 205/3 = 68.33 → 69; XL 120/2 → 60; XXL 38/1 → 38 → P 70.
L ⌈70/40⌉ = 2; son 70 − 40 = 30. Kesilen 70, 140, 210, 210, 140, 70; fazla 25, 10, 0, 5, 20, 32.
`renk` sütunu (`lacivert`, `""`, `?`, …) denetlenmez.

## single-lay
max 80. 28: 30/2 → 15; 30: 44/3 = 14.67 → 15; 32: 10/1 → 10 → P 15; L 1; son 15. Kesilen 30, 45, 15; fazla
0, 1, 5.

## zero-order-sizes
max 50. 38: 0/1 → 0; 40: 100/2 → 50; 42: 50/1 → 50; 44 oranı 0 (siparişi 0) hesaba girmez → P 50. L 1, son 50.
Kesilen 50, 100, 50, 0; fazla 50, 0, 0, 0.

## max-plies-min
max 1. S 3/1 → 3; M 4/2 → 2 → P 3. L 3, son 3 − 2 × 1 = 1. Kesilen 3, 6; fazla 0, 2.
`max_plies` 0, `true`, `"60"` → INVALID_INPUT.

## lay-multiple
max 60. M 120/1 → P 120, L 2, son 120 − 60 = 60; kesilen 120, fazla 0.
M 121/1 → P 121, L 3, son 121 − 120 = 1; kesilen 121, fazla 0.

## plies-equal-max
Sözleşme örneğinin tablosu (P 125). max 125 → L 1, son 125. max 124 → L 2, son 125 − 124 = 1.

## all-zero-orders
max 10. S 0/1, M 0/0 → P 0, L 0, son 0; kesilen 0, 0; fazla 0, 0.

## quantity-nonnegative
max 10. S `-0`/1 → 0; M 4/1 → 4 → P 4; L 1, son 4. Kesilen 4, 4; fazla 4, 0. Sipariş `-1` → INVALID_INPUT.

## integer-valued
max 100. S `120.0`/1 → 120; M 250/`2.0` → 125 → P 125. L 2, son 25. Kesilen 125, 250; fazla 5, 0.
Sipariş `120.5`, oran `1.5` → INVALID_INPUT.

## ratio-zero-with-order
Siparişi 5 olan bedenin oranı `0` ya da `-0` → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz), oran 1, max 60: P = N; L = ⌈N / 60⌉ =
1666666666666666666666666666667; son = N − 1666666666666666666666666666666 × 60 = N −
99999999999999999999999999999960 = 39. Kesilen N, fazla 0.
Aynı beden ve ikinci beden sipariş 0 oran 2 → kesilen 2N (33 basamak) → INVALID_INPUT.
Sipariş N oran 2 → P = ⌈N / 2⌉ = 5 × 10^31, kesilen 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
Satırsız tablo, max 60 → beş sütun adı eklenir, rows []. Satırsızken `max_plies` 0 ve tabloda `total_plies`
sütunu → INVALID_INPUT.

## size-name-blank
Beden adı `""`, ` ` ve sekme (`\\t`) → INVALID_INPUT.

## case-sensitive-sizes
max 12. `M` 10/1 → 10; `m` 25/2 → 13; ` M` 31/3 = 10.33 → 11 → P 13. L 2, son 1. Kesilen 13, 26, 39; fazla 3, 1, 8.

## decimal-forms
max 60. S `0120`/`01` → 120; M `250.00`/`2.0` → 125; L `-0`/`0` hesaba girmez → P 125, L 3, son 5.
Kesilen 125, 250, 0; fazla 5, 0, 0 (L için `-0` değil `0`).

## duplicate-size, reserved-names ve diğer geçersizler
`M` iki satırda → INVALID_INPUT. Tabloda `lay_count` → INVALID_INPUT. Ayrıca boşluklu ` 120`, aynı sütun iki
alanda, bilinmeyen sütun, eksik ve fazla alan → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["size", "order", "ratio"]


def K(satirlar, azami, sutunlar=S3, **ad):
    sec = {"size_column": "size", "quantity_column": "order", "ratio_column": "ratio"}
    sec.update(ad)
    return {"table": T(sutunlar, satirlar), **sec, "max_plies": azami}


def SONUC(satirlar, kesilen, fazla, plan, sutunlar=S3):
    ek = ["cut_quantity", "excess_quantity", "total_plies", "lay_count", "last_lay_plies"]
    return {"table": T(sutunlar + ek, [s + [k, f] + plan.split() for s, k, f in zip(satirlar, kesilen, fazla)])}


ORNEK = [["S", "120", "1"], ["M", "250", "2"], ["L", "230", "2"], ["XL", "90", "1"]]
COK = [["XS", "45", "1", "lacivert"], ["S", "130", "2", ""], ["M", "210", "3", "?"], ["L", "205", "3", "0"],
       ["XL", "120", "2", "a b"], ["XXL", "38", "1", "-"]]
TEK = [["28", "30", "2"], ["30", "44", "3"], ["32", "10", "1"]]
SIFIRLI = [["38", "0", "1"], ["40", "100", "2"], ["42", "50", "1"], ["44", "0", "0"]]
N32 = "9" * 32
HARF = [["M", "10", "1"], ["m", "25", "2"], [" M", "31", "3"]]
BICIM = [["S", "0120", "01"], ["M", "250.00", "2.0"], ["L", "-0", "0"]]
IKI = [["S", "120", "1"], ["M", "130", "1"]]

VEKTORLER = [
    # bölümler
    {"id": "contract-example", "case": "typical", "covers": ["multi-lay"], "oracle": "contract-example",
     "input": K(ORNEK, 60),
     "expected": SONUC(ORNEK, ["125", "250", "250", "125"], ["5", "0", "20", "35"], "125 3 5")},
    {"id": "multi-lay", "case": "typical", "covers": ["multi-lay", "untouched-columns"], "oracle": "multi-lay",
     "input": K(COK, 40, S3 + ["renk"]),
     "expected": SONUC(COK, ["70", "140", "210", "210", "140", "70"], ["25", "10", "0", "5", "20", "32"],
                       "70 2 30", S3 + ["renk"])},
    {"id": "single-lay", "case": "typical", "covers": ["single-lay"], "oracle": "single-lay",
     "input": K(TEK, 80), "expected": SONUC(TEK, ["30", "45", "15"], ["0", "1", "5"], "15 1 15")},
    {"id": "zero-order-sizes", "case": "typical", "covers": ["zero-order-sizes"], "oracle": "zero-order-sizes",
     "input": K(SIFIRLI, 50),
     "expected": SONUC(SIFIRLI, ["50", "100", "50", "0"], ["50", "0", "0", "0"], "50 1 50")},
    # sınırlar
    {"id": "max-plies-one", "case": "boundary", "covers": ["max-plies-min"], "oracle": "max-plies-min",
     "input": K([["S", "3", "1"], ["M", "4", "2"]], 1),
     "expected": SONUC([["S", "3", "1"], ["M", "4", "2"]], ["3", "6"], ["0", "2"], "3 3 1")},
    {"id": "max-plies-zero", "case": "invalid", "covers": ["max-plies-min"], "oracle": "sozlesme",
     "input": K(ORNEK, 0)},
    {"id": "max-plies-boolean", "case": "invalid", "covers": ["max-plies-min"], "oracle": "sozlesme",
     "input": K(ORNEK, True)},
    {"id": "max-plies-string", "case": "invalid", "covers": ["max-plies-min"], "oracle": "sozlesme",
     "input": K(ORNEK, "60")},
    {"id": "lay-multiple", "case": "boundary", "covers": ["lay-multiple"], "oracle": "lay-multiple",
     "input": K([["M", "120", "1"]], 60), "expected": SONUC([["M", "120", "1"]], ["120"], ["0"], "120 2 60")},
    {"id": "lay-multiple-plus-one", "case": "boundary", "covers": ["lay-multiple"], "oracle": "lay-multiple",
     "input": K([["M", "121", "1"]], 60), "expected": SONUC([["M", "121", "1"]], ["121"], ["0"], "121 3 1")},
    {"id": "plies-equal-max", "case": "boundary", "covers": ["plies-equal-max"], "oracle": "plies-equal-max",
     "input": K(ORNEK, 125),
     "expected": SONUC(ORNEK, ["125", "250", "250", "125"], ["5", "0", "20", "35"], "125 1 125")},
    {"id": "plies-one-over-max", "case": "boundary", "covers": ["plies-equal-max"], "oracle": "plies-equal-max",
     "input": K(ORNEK, 124),
     "expected": SONUC(ORNEK, ["125", "250", "250", "125"], ["5", "0", "20", "35"], "125 2 1")},
    {"id": "all-zero-orders", "case": "boundary", "covers": ["all-zero-orders"], "oracle": "all-zero-orders",
     "input": K([["S", "0", "1"], ["M", "0", "0"]], 10),
     "expected": SONUC([["S", "0", "1"], ["M", "0", "0"]], ["0", "0"], ["0", "0"], "0 0 0")},
    {"id": "quantity-zero-forms", "case": "boundary", "covers": ["quantity-nonnegative"],
     "oracle": "quantity-nonnegative",
     "input": K([["S", "-0", "1"], ["M", "4", "1"]], 10),
     "expected": SONUC([["S", "-0", "1"], ["M", "4", "1"]], ["4", "4"], ["4", "0"], "4 1 4")},
    {"id": "quantity-negative", "case": "invalid", "covers": ["quantity-nonnegative"], "oracle": "sozlesme",
     "input": K([["S", "120", "1"], ["M", "-1", "1"]], 60)},
    {"id": "integer-valued", "case": "boundary", "covers": ["integer-valued"], "oracle": "integer-valued",
     "input": K([["S", "120.0", "1"], ["M", "250", "2.0"]], 100),
     "expected": SONUC([["S", "120.0", "1"], ["M", "250", "2.0"]], ["125", "250"], ["5", "0"], "125 2 25")},
    {"id": "quantity-fraction", "case": "invalid", "covers": ["integer-valued"], "oracle": "sozlesme",
     "input": K([["S", "120.5", "1"]], 60)},
    {"id": "ratio-fraction", "case": "invalid", "covers": ["integer-valued"], "oracle": "sozlesme",
     "input": K([["S", "120", "1.5"]], 60)},
    {"id": "ratio-zero-with-order", "case": "invalid", "covers": ["ratio-zero-with-order"], "oracle": "sozlesme",
     "input": K([["S", "120", "1"], ["M", "5", "0"]], 60)},
    {"id": "ratio-negative-zero-with-order", "case": "invalid", "covers": ["ratio-zero-with-order"],
     "oracle": "sozlesme", "input": K([["S", "5", "-0"]], 60)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": K([["S", N32, "1"]], 60),
     "expected": SONUC([["S", N32, "1"]], [N32], ["0"], N32 + " 1666666666666666666666666666667 39")},
    {"id": "integer-digits-over-ratio", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": K([["S", N32, "1"], ["M", "0", "2"]], 60)},
    {"id": "integer-digits-over-ceiling", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": K([["S", N32, "2"]], 60)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": K([], 60), "expected": SONUC([], [], [], "")},
    {"id": "no-rows-max-plies-zero", "case": "invalid", "covers": ["no-rows", "max-plies-min"],
     "oracle": "sozlesme", "input": K([], 0)},
    {"id": "no-rows-reserved", "case": "invalid", "covers": ["no-rows", "reserved-names"], "oracle": "sozlesme",
     "input": K([], 60, S3 + ["total_plies"])},
    {"id": "size-empty", "case": "invalid", "covers": ["size-name-blank"], "oracle": "sozlesme",
     "input": K([["S", "120", "1"], ["", "10", "1"]], 60)},
    {"id": "size-space", "case": "invalid", "covers": ["size-name-blank"], "oracle": "sozlesme",
     "input": K([[" ", "10", "1"]], 60)},
    {"id": "size-tab", "case": "invalid", "covers": ["size-name-blank"], "oracle": "sozlesme",
     "input": K([["\t", "10", "1"]], 60)},
    # uçlar
    {"id": "case-sensitive-sizes", "case": "edge", "covers": ["case-sensitive-sizes"],
     "oracle": "case-sensitive-sizes",
     "input": K(HARF, 12), "expected": SONUC(HARF, ["13", "26", "39"], ["3", "1", "8"], "13 2 1")},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": K(BICIM, 60), "expected": SONUC(BICIM, ["125", "250", "0"], ["5", "0", "0"], "125 3 5")},
    {"id": "duplicate-size", "case": "invalid", "covers": ["duplicate-size"], "oracle": "sozlesme",
     "input": K([["S", "120", "1"], ["M", "250", "2"], ["M", "10", "2"]], 60)},
    {"id": "reserved-lay-count", "case": "invalid", "covers": ["reserved-names"], "oracle": "sozlesme",
     "input": K([["S", "120", "1", "x"]], 60, S3 + ["lay_count"])},
    # önkoşullar ve şema
    {"id": "quantity-cell-space", "case": "invalid", "oracle": "sozlesme", "input": K([["S", " 120", "1"]], 60)},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": K(IKI, 60, ratio_column="order")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": K(IKI, 60, ratio_column="oran")},
    {"id": "missing-max-plies", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(S3, IKI), "size_column": "size", "quantity_column": "order", "ratio_column": "ratio"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**K(IKI, 60), "balance_lays": True}},
]
