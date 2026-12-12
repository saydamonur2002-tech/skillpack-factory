from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "mrp-net-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Run the classic MRP record per item over item-period rows: carry on-hand stock forward and append net "
            "requirement, lot-multiple planned order receipt and ending on-hand, exactly. Use it for MRP grids.")
GOVDE = (
    "Parça–dönem satırlarından, eldeki stoku dönemden döneme taşıyarak her dönemin net ihtiyacını, planlı sipariş "
    "(teslim alma) miktarını ve dönem sonu stokunu hesaplar. Kaynak: klasik MRP kayıt hesabı (Orlicky), parti katı "
    "kuralıyla.\n\n"
    "Girdi: `table`, `item_column`, `period_column`, `gross_column`, `receipts_column`, `on_hand_column`, "
    "`safety_stock_column`, `lot_size_column`; başka alan yoktur; yedi ad birbirinden farklıdır.\n\n"
    "- Bir satır = bir parçanın bir dönemi: brüt ihtiyaç ve o dönem gelecek açık sipariş. Eldeki (başlangıç) stok, "
    "emniyet stoku ve parti büyüklüğü parça parametresidir; parçanın bütün satırlarında sayısal değerce aynı "
    "olmalıdır. Parça eşitliği birebir dizgi eşitliğidir.\n"
    "- Dönem tam sayı değerli (`3.0` = 3, `3.5` geçersiz) ve ≥ 0. Bir parçanın satırları tablodaki sırayla dönemce "
    "kesin artan olmalıdır; parçalar araya karışabilir; atlanan dönem sayılmaz (hesap satırdan satıra ilerler).\n"
    "- Brüt, açık sipariş, eldeki, emniyet ≥ 0; parti büyüklüğü > 0 (kesirli olabilir; lot-for-lot için `1` ya da "
    "en küçük birim verilir).\n"
    "- Hesap (parça başına satır sırasıyla, S0 = eldeki): P = S(önceki) + açık sipariş − brüt; net = max(0, "
    "emniyet − P); planlı = net 0 ise 0, değilse ⌈net / parti⌉ × parti; S = P + planlı. Tedarik süresi ötelemesi "
    "kapsam dışıdır: planlı sipariş, ihtiyacın doğduğu dönemde teslim alınacak miktardır.\n"
    "- Çıkış: girdi sütunları ve satır sırası aynen; sona sabit adlı `net_requirement`, `planned_order`, "
    "`ending_on_hand` eklenir. Değerler kesindir, en kısa biçimde yazılır (`12.50` → `12.5`, `5.0` → `5`); "
    "negatif sıfır yazılmaz. Bir sonuç 32 tam basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız üç sütun "
    "adı eklenir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır; üç sabit çıkış adı tabloda "
    "yoktur. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_column", "period_column", "gross_column", "receipts_column", "on_hand_column",
                 "safety_stock_column", "lot_size_column"],
    "description": "Parça–dönem tablosu ve parça, dönem, brüt ihtiyaç, açık sipariş, eldeki stok, emniyet stoku, "
                   "parti büyüklüğü sütunlarının adları.",
    "properties": {
        "table": TABLO, "item_column": SUTUN_ADI, "period_column": SUTUN_ADI, "gross_column": SUTUN_ADI,
        "receipts_column": SUTUN_ADI, "on_hand_column": SUTUN_ADI, "safety_stock_column": SUTUN_ADI,
        "lot_size_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fixed-lot", "interleaved-items", "lot-for-lot"]
SINIRLAR = ["integer-digits-max", "lot-multiple-ceiling", "lot-size-positive", "no-rows", "non-negative-quantities",
            "parameter-consistency", "period-integer", "period-strictly-increasing", "safety-stock-threshold"]
UCLAR = ["exact-item-equality", "fractional-lot", "negative-zero", "numeric-period-order", "shortest-form",
         "skipped-periods"]
KAPSAM = {
    "fixed-lot": "Tek parça, parti 40, emniyet 10: stok taşınır, açık sipariş eklenir, açık parti katına yuvarlanır.",
    "interleaved-items": "İki parçanın satırları araya karışık; her parça kendi stokunu ayrı taşır.",
    "lot-for-lot": "Parti `1` (adet) ve `0.01` (kg): planlı sipariş net ihtiyaca eşit.",
    "lot-multiple-ceiling": "Net tam parti katıysa aynen, `0.00000001` fazlası bir üst kat; P = 0 iken net 0 ve "
                            "sipariş yok.",
    "safety-stock-threshold": "P emniyete eşitse net 0; `0.00000001` altındaysa net `0.00000001`; pozitif P "
                              "emniyetin altındaysa da net doğar.",
    "lot-size-positive": "Parti `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "non-negative-quantities": "Sıfır miktarlar geçerli; eksi brüt, açık sipariş, eldeki, emniyet INVALID_INPUT.",
    "period-integer": "Dönem `0` ve `3.0` geçerli; `3.5` ve `-1` INVALID_INPUT.",
    "period-strictly-increasing": "Aynı parçada eşit dönem (`2`, `2` ya da `2`, `2.0`) ve araya karışık satırlarda "
                                  "azalan dönem INVALID_INPUT.",
    "parameter-consistency": "Parça parametreleri `50`/`050.00`/`50.0` gibi sayısal değerce aynı yazımlarla "
                             "geçerli; eldeki, emniyet ya da parti farklıysa INVALID_INPUT.",
    "integer-digits-max": "32 basamaklı net, planlı ve stok geçerli; net, parti katı ya da dönem sonu stoku 33 "
                          "basamağa çıkarsa INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç sütun adı eklenir; bilinmeyen sütun ya da tabloda var olan sabit çıkış "
               "adı yine INVALID_INPUT.",
    "exact-item-equality": "`A`, `a` ve `A ` ayrı parçalardır: ayrı parametre, ayrı dönem dizisi.",
    "numeric-period-order": "Dönemler 9, 10, 12 sayısal artandır (metin sırası değil).",
    "skipped-periods": "Atlanan dönem (11) ara satır sayılmaz; hesap satırdan satıra ilerler.",
    "shortest-form": "`12.50`, `5.0`, `10.00` gibi girdilerden sonuçlar en kısa biçimde: `2.5`, `5`, `3`.",
    "fractional-lot": "Kesirli parti 2.5 ve 0.5: ⌈6 / 2.5⌉ × 2.5 = 7.5, ⌈1.2 / 0.5⌉ × 0.5 = 1.5.",
    "negative-zero": "`-0` eldeki, emniyet, brüt ve açık sipariş sıfırdır; sonuçlar `0`, `-0` değil.",
}
ORNEK_GECERLI = "fixed-lot"
ORNEK_GECERSIZ = "on-hand-mismatch"
OGRETI = ("MRP kaydı her parça için ayrı tutulur: dönem başı stoka o dönemin açık siparişi eklenir, brüt ihtiyaç "
          "düşülür (P). P emniyet stokunun altına inerse aradaki fark net ihtiyaçtır ve parti büyüklüğünün net "
          "ihtiyaçtan küçük olmayan en küçük katı kadar planlı sipariş aynı dönemde teslim alınır; dönem sonu stok "
          "P artı planlı siparişdir ve bir sonraki satırın başlangıcıdır. Tedarik süresi ötelemesi yapılmaz.")
KAYNAK = ("MRP kayıt hesabı: J. Orlicky, Material Requirements Planning (1975); brüt ihtiyaç, planlı teslim alma "
          "(açık sipariş), eldeki stok, net ihtiyaç ve planlı sipariş teslimi satırları; parti katı (fixed order "
          "quantity multiple) kuralı. Beklenen satırlar beceri koşusundan önce elle, satır satır P, net, planlı ve "
          "S yazılarak bulundu; yalnız aritmetik denetimi için birkaç toplam `decimal` ile ayrıca karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, parça başına satır sırasıyla: S0 = eldeki; P = S(önceki) + açık − brüt; net = max(0, emniyet − P);
planlı = net 0 ise 0, değilse ⌈net / parti⌉ × parti; S = P + planlı. Her satırda (net, planlı, S) yazıldı.
Sütunlar her vektörde parca, donem, brut, acik, eldeki, emniyet, parti; sonra net_requirement, planned_order,
ending_on_hand.

Biçim (fabrika ortak kuralı): sonuç `{"table": {...}}`; girdi hücreleri aynen kalır.

Sözleşmenin sessiz kaldığı noktalar (bu noktaları sınayan vektör yazılmadı):
- Parça hücresi için kural yok (boş parça hücresi geçerli mi yazılmamış).
- Dönem hücresinin ondalık desenin bütün yazımlarını (ör. `-0`, `007`) alıp almadığı açık değil; yalnız
  `3.0` = 3 açıkça yazılmış. Vektörlerde dönem yalnız `0`, `3.0` ve yalın tam sayılarla verildi.
- Adı geçmeyen sütunlardaki hücreler için kural yok; vektörlerde böyle sütun yok.

## fixed-lot
A: eldeki 50, emniyet 10, parti 40.
1: brüt 20, açık 0 → P 30, net 0 → (0, 0, 30). 2: brüt 30, açık 20 → P 20 → (0, 0, 20).
3: brüt 0 → P 20 → (0, 0, 20). 4: brüt 45 → P −25, net 10 + 25 = 35, ⌈35/40⌉ = 1 → (35, 40, 15).
5: brüt 10 → P 5, net 5 → (5, 40, 45). 6: brüt 60 → P −15, net 25 → (25, 40, 25).

## interleaved-items
Sıra A1, A2, B2, A3, B3, A4, A5, B5, A6. A yukarıdaki gibi. B: eldeki 0, emniyet 0, parti 1.
B2: brüt 7 → P −7 → (7, 7, 0). B3: açık 3 → P 3 → (0, 0, 3). B5: brüt 12 → P −9 → (9, 9, 0).
Araya karışma hesabı değiştirmez; B'nin dönemleri 2, 3, 5.

## lot-for-lot
B yukarıdaki gibi (parti 1). C: eldeki 2.5, emniyet 0, parti 0.01.
C1: brüt 4.37 → P −1.87, net 1.87, ⌈187⌉ × 0.01 = 1.87 → (1.87, 1.87, 0). C2: brüt 1.2, açık 3 → P 1.8 →
(0, 0, 1.8).

## lot-multiple-ceiling
K: eldeki 0, emniyet 0, parti 40.
1: brüt 40 → P −40, net 40, ⌈1⌉ → (40, 40, 0). 2: brüt 40.00000001 → net 40.00000001, ⌈1.00000000025⌉ = 2 →
(40.00000001, 80, 39.99999999). 3: brüt 39.99999999 → P 0, net 0 → (0, 0, 0). 4: brüt 0.00000001 → P −0.00000001,
net 0.00000001 → (0.00000001, 40, 39.99999999).

## safety-stock-threshold
E: eldeki 30, emniyet 20, parti 1. 1: brüt 10 → P 20 = emniyet → (0, 0, 20). 2: brüt 0.00000001 → P 19.99999999,
net 0.00000001, ⌈0.00000001⌉ = 1 → (0.00000001, 1, 20.99999999). 3: brüt 0 → P 20.99999999 → (0, 0, 20.99999999).
G: eldeki 5, emniyet 8, parti 2. 1: brüt 0 → P 5 (pozitif ama emniyetin altında), net 3, ⌈1.5⌉ = 2 → (3, 4, 9).

## lot-size-positive
T: eldeki 0, emniyet 0, parti 0.00000001. 1: brüt 0.00000003 → (0.00000003, 0.00000003, 0). 2: brüt 2 → (2, 2, 0).
Parti `0` ve `-0` → INVALID_INPUT (> 0 değil).

## non-negative-quantities
Sıfır miktarlar negative-zero vektöründe geçerli. Brüt `-0.00000001`, açık `-1`, eldeki `-5`, emniyet `-1` →
INVALID_INPUT.

## period-integer
Q: eldeki 10, emniyet 0, parti 1, dönemler `0`, `3.0`, `4`, brüt 4 her biri.
0: P 6 → (0, 0, 6). 3.0: P 2 → (0, 0, 2). 4: P −2 → (2, 2, 0).
Dönem `3.5` ve `-1` → INVALID_INPUT.

## period-strictly-increasing
Geçersiz: A dönemleri `2`, `2`; A dönemleri `2`, `2.0` (2 = 2, kesin artan değil); A1, B5, A2, B3 (B 5'ten 3'e
iniyor, araya karışık satırlarda da) → INVALID_INPUT.

## parameter-consistency
A: eldeki `50`, `050.00`, `50.0`; emniyet `10`, `10.0`, `010`; parti `40`, `40.00000000`, `040` (değerce aynı).
1: brüt 20 → P 30 → (0, 0, 30). 2: brüt 30 → P 0, net 10 → (10, 40, 40). 3: brüt 45 → P −5, net 15 →
(15, 40, 35).
Geçersiz: eldeki `50` / `51`; emniyet `10` / `10.00000001`; parti `40` / `20`.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz).
X: eldeki 0, emniyet 0, parti 1, brüt N → P −N → (N, N, 0). Y: eldeki N, brüt 0, açık 0 → P N → (0, 0, N).
Geçersiz: emniyet 1, brüt N → net N + 1 = 10^32 (33 basamak). Parti 6×10^31, brüt 7×10^31 → net 7×10^31 (32
basamak) ama ⌈7/6⌉ = 2 → planlı 1.2×10^32 (33 basamak). Eldeki N, açık 1 → P = S = 10^32 (33 basamak).

## no-rows
Yedi sütun, rows [] → on sütun, rows []. Satırsızken bilinmeyen parti sütunu `lot` → INVALID_INPUT; tabloda
`planned_order` adlı sütun → INVALID_INPUT.

## exact-item-equality
`A`: eldeki 10, emniyet 0, parti 1, brüt 5 → P 5 → (0, 0, 5). `a`: eldeki 0, parti 1, brüt 5 → (5, 5, 0).
`A `: eldeki 2, parti 10, brüt 5 → P −3, net 3 → (3, 10, 7). Üçü de dönem 1; aynı parça sayılsaydı parametre
farkı ve eşit dönem girdiyi geçersiz kılardı.

## numeric-period-order
P: eldeki 0, emniyet 0, parti 1, dönemler 9, 10, 12; brüt 1, 2, 3 → (1, 1, 0), (2, 2, 0), (3, 3, 0).
Metin sırasıyla `10` < `12` < `9` olurdu; sayısal 9 < 10 < 12 kesin artan, geçerli. Dönem 11 atlanmış.

## shortest-form
F: eldeki `12.50`, emniyet `2.50`, parti `5.0`.
1: brüt `10.00`, açık `0.0` → P 2.5, net 0 → (0, 0, 2.5). 2: brüt `3.25`, açık `0` → P −0.75, net 3.25,
⌈0.65⌉ = 1 → (3.25, 5, 4.25). 3: brüt `1.75`, açık `0.50` → P 3, net 0 → (0, 0, 3).

## fractional-lot
L: eldeki 0, emniyet 0, parti 2.5. 1: brüt 6 → ⌈2.4⌉ = 3 → (6, 7.5, 1.5). 2: brüt 1.5 → P 0 → (0, 0, 0).
3: brüt 5 → ⌈2⌉ = 2 → (5, 5, 0). M: parti 0.5, brüt 1.2 → ⌈2.4⌉ = 3 → (1.2, 1.5, 0.3).

## negative-zero
Z: eldeki `-0`, emniyet `-0`, parti 1. Dönem 0: brüt `-0`, açık `-0` → P 0, net 0 → (0, 0, 0). Dönem 1: brüt
`0.0`, açık `0` → (0, 0, 0).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S7 = ["parca", "donem", "brut", "acik", "eldeki", "emniyet", "parti"]
CIKIS = ["net_requirement", "planned_order", "ending_on_hand"]
N = "9" * 32
ALANLAR = ["item_column", "period_column", "gross_column", "receipts_column", "on_hand_column",
           "safety_stock_column", "lot_size_column"]


def MRP(satirlar, sutunlar=S7, **degisik):
    istek = {"table": T(sutunlar, satirlar), **dict(zip(ALANLAR, S7))}
    istek.update(degisik)
    return istek


def SONUC(satirlar, sonuclar):
    return {"table": T(S7 + CIKIS, [s + list(r) for s, r in zip(satirlar, sonuclar)])}


def GEC(vid, case, covers, satirlar, sonuclar, oracle=None):
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or covers[0], "input": MRP(satirlar),
            "expected": SONUC(satirlar, sonuclar)}


def RED(vid, girdi, covers=()):
    return {"id": vid, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def R(parca, donem, brut, acik, eldeki, emniyet, parti):
    return [parca, donem, brut, acik, eldeki, emniyet, parti]


def A(d, b, a="0"):
    return R("A", d, b, a, "50", "10", "40")


def B(d, b, a="0"):
    return R("B", d, b, a, "0", "0", "1")


AS = [A("1", "20"), A("2", "30", "20"), A("3", "0"), A("4", "45"), A("5", "10"), A("6", "60")]
AO = [("0", "0", "30"), ("0", "0", "20"), ("0", "0", "20"), ("35", "40", "15"), ("5", "40", "45"),
      ("25", "40", "25")]
BS = [B("2", "7"), B("3", "0", "3"), B("5", "12")]
BO = [("7", "7", "0"), ("0", "0", "3"), ("9", "9", "0")]
KARISIK = [AS[0], AS[1], BS[0], AS[2], BS[1], AS[3], AS[4], BS[2], AS[5]]
KARISIK_O = [AO[0], AO[1], BO[0], AO[2], BO[1], AO[3], AO[4], BO[2], AO[5]]
CS = [R("C", "1", "4.37", "0", "2.5", "0", "0.01"), R("C", "2", "1.2", "3", "2.5", "0", "0.01")]
CO = [("1.87", "1.87", "0"), ("0", "0", "1.8")]
VEKTORLER = [
    GEC("fixed-lot", "typical", ["fixed-lot"], AS, AO),
    GEC("interleaved-items", "typical", ["fixed-lot", "interleaved-items"], KARISIK, KARISIK_O, "interleaved-items"),
    GEC("lot-for-lot", "typical", ["lot-for-lot"], BS + CS, BO + CO),
    # sınırlar
    GEC("lot-multiple-ceiling", "boundary", ["lot-multiple-ceiling"],
        [R("K", "1", "40", "0", "0", "0", "40"), R("K", "2", "40.00000001", "0", "0", "0", "40"),
         R("K", "3", "39.99999999", "0", "0", "0", "40"), R("K", "4", "0.00000001", "0", "0", "0", "40")],
        [("40", "40", "0"), ("40.00000001", "80", "39.99999999"), ("0", "0", "0"),
         ("0.00000001", "40", "39.99999999")]),
    GEC("safety-stock-threshold", "boundary", ["safety-stock-threshold"],
        [R("E", "1", "10", "0", "30", "20", "1"), R("E", "2", "0.00000001", "0", "30", "20", "1"),
         R("E", "3", "0", "0", "30", "20", "1"), R("G", "1", "0", "0", "5", "8", "2")],
        [("0", "0", "20"), ("0.00000001", "1", "20.99999999"), ("0", "0", "20.99999999"), ("3", "4", "9")]),
    GEC("lot-size-smallest", "boundary", ["lot-size-positive"],
        [R("T", "1", "0.00000003", "0", "0", "0", "0.00000001"), R("T", "2", "2", "0", "0", "0", "0.00000001")],
        [("0.00000003", "0.00000003", "0"), ("2", "2", "0")]),
    RED("lot-size-zero", MRP([R("T", "1", "5", "0", "0", "0", "0")]), ["lot-size-positive"]),
    RED("lot-size-negative-zero", MRP([R("T", "1", "5", "0", "0", "0", "-0")]), ["lot-size-positive"]),
    RED("gross-negative", MRP([B("1", "1"), B("2", "-0.00000001")]), ["non-negative-quantities"]),
    RED("receipts-negative", MRP([B("1", "1", "-1")]), ["non-negative-quantities"]),
    RED("on-hand-negative", MRP([R("H", "1", "1", "0", "-5", "0", "1")]), ["non-negative-quantities"]),
    RED("safety-negative", MRP([R("H", "1", "1", "0", "5", "-1", "1")]), ["non-negative-quantities"]),
    GEC("period-integer", "boundary", ["period-integer"],
        [R("Q", "0", "4", "0", "10", "0", "1"), R("Q", "3.0", "4", "0", "10", "0", "1"),
         R("Q", "4", "4", "0", "10", "0", "1")],
        [("0", "0", "6"), ("0", "0", "2"), ("2", "2", "0")]),
    RED("period-fractional", MRP([A("1", "20"), A("3.5", "30")]), ["period-integer"]),
    RED("period-negative", MRP([A("-1", "20")]), ["period-integer"]),
    RED("period-equal", MRP([A("2", "20"), A("2", "30")]), ["period-strictly-increasing"]),
    RED("period-equal-forms", MRP([A("2", "20"), A("2.0", "30")]), ["period-strictly-increasing"]),
    RED("period-decreasing-interleaved", MRP([A("1", "20"), B("5", "7"), A("2", "30"), B("3", "1")]),
        ["period-strictly-increasing"]),
    GEC("parameter-consistency", "boundary", ["parameter-consistency"],
        [R("A", "1", "20", "0", "50", "10", "40"), R("A", "2", "30", "0", "050.00", "10.0", "40.00000000"),
         R("A", "3", "45", "0", "50.0", "010", "040")],
        [("0", "0", "30"), ("10", "40", "40"), ("15", "40", "35")]),
    RED("on-hand-mismatch", MRP([R("A", "1", "20", "0", "50", "10", "40"), R("A", "2", "30", "0", "51", "10", "40")]),
        ["parameter-consistency"]),
    RED("safety-mismatch", MRP([R("A", "1", "20", "0", "50", "10", "40"),
                                R("A", "2", "30", "0", "50", "10.00000001", "40")]), ["parameter-consistency"]),
    RED("lot-size-mismatch", MRP([R("A", "1", "20", "0", "50", "10", "40"), R("A", "2", "30", "0", "50", "10", "20")]),
        ["parameter-consistency"]),
    GEC("integer-digits-max", "boundary", ["integer-digits-max"],
        [R("X", "1", N, "0", "0", "0", "1"), R("Y", "1", "0", "0", N, "0", "1")],
        [(N, N, "0"), ("0", "0", N)]),
    RED("net-over-digits", MRP([R("X", "1", N, "0", "0", "1", "1")]), ["integer-digits-max"]),
    RED("planned-over-digits", MRP([R("X", "1", "7" + "0" * 31, "0", "0", "0", "6" + "0" * 31)]),
        ["integer-digits-max"]),
    RED("ending-over-digits", MRP([R("Y", "1", "0", "1", N, "0", "1")]), ["integer-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": MRP([]), "expected": {"table": T(S7 + CIKIS, [])}},
    RED("no-rows-unknown-column", MRP([], lot_size_column="lot"), ["no-rows"]),
    RED("no-rows-output-name-exists", MRP([], S7 + ["planned_order"]), ["no-rows"]),
    # uçlar
    GEC("exact-item-equality", "edge", ["exact-item-equality"],
        [R("A", "1", "5", "0", "10", "0", "1"), R("a", "1", "5", "0", "0", "0", "1"),
         R("A ", "1", "5", "0", "2", "0", "10")],
        [("0", "0", "5"), ("5", "5", "0"), ("3", "10", "7")]),
    GEC("numeric-period-order", "edge", ["numeric-period-order", "skipped-periods"],
        [R("P", "9", "1", "0", "0", "0", "1"), R("P", "10", "2", "0", "0", "0", "1"),
         R("P", "12", "3", "0", "0", "0", "1")],
        [("1", "1", "0"), ("2", "2", "0"), ("3", "3", "0")]),
    GEC("shortest-form", "edge", ["shortest-form"],
        [R("F", "1", "10.00", "0.0", "12.50", "2.50", "5.0"), R("F", "2", "3.25", "0", "12.50", "2.50", "5.0"),
         R("F", "3", "1.75", "0.50", "12.50", "2.50", "5.0")],
        [("0", "0", "2.5"), ("3.25", "5", "4.25"), ("0", "0", "3")]),
    GEC("fractional-lot", "edge", ["fractional-lot"],
        [R("L", "1", "6", "0", "0", "0", "2.5"), R("L", "2", "1.5", "0", "0", "0", "2.5"),
         R("L", "3", "5", "0", "0", "0", "2.5"), R("M", "1", "1.2", "0", "0", "0", "0.5")],
        [("6", "7.5", "1.5"), ("0", "0", "0"), ("5", "5", "0"), ("1.2", "1.5", "0.3")]),
    GEC("negative-zero", "edge", ["negative-zero", "non-negative-quantities"],
        [R("Z", "0", "-0", "-0", "-0", "-0", "1"), R("Z", "1", "0.0", "0", "-0", "-0", "1")],
        [("0", "0", "0"), ("0", "0", "0")]),
    # önkoşullar ve şema
    RED("names-not-distinct", MRP([A("1", "20")], receipts_column="brut")),
    RED("output-name-in-table", MRP([A("1", "20") + ["x"]], S7 + ["ending_on_hand"])),
    RED("row-width", MRP([A("1", "20"), A("2", "30")[:6]])),
    RED("gross-not-decimal", MRP([A("1", "20"), A("2", "abc")])),
    RED("missing-lot-size-column", {k: v for k, v in MRP([A("1", "20")]).items() if k != "lot_size_column"}),
    RED("extra-field", {**MRP([A("1", "20")]), "lead_time": "2"}),
]
