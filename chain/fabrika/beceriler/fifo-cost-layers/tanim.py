from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "fifo-cost-layers"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Consume per-item inventory receipt layers first-in first-out over a movements table, exactly, and "
            "report quantities in and out, cost of goods out, and remaining quantity and value per item.")
GOVDE = (
    "Stok hareketleri tablosundan, her ürün için giriş katmanlarını FIFO (ilk giren ilk çıkar) ile tüketerek "
    "çıkışların maliyetini ve kalan stok miktarını ve değerini hesaplar. Kaynak: ABD IRS Publication 538, "
    "\"Inventories\" bölümündeki FIFO tanımı (kamu malı); tanım kendi sözlerimizle yazılmıştır.\n\n"
    "Girdi: `table`, `item_column`, `type_column`, `quantity_column`, `unit_cost_column` ve `decimals` (0–8 JSON "
    "tam sayısı; `2.0`, `\"2\"`, `true` geçersiz); hepsi zorunlu, başka alan yok; dört sütun adı birbirinden "
    "farklıdır ve tabloda vardır. Adlar birebir dizgi eşitliğiyle eşleşir (harf duyarlı, boşluk kırpılmaz; `\" \"` "
    "geçerli bir addır). Ad ve `decimals` kuralları satır olmasa da doğrulanır.\n\n"
    "- Bir satır = bir hareket. Ürün hücresi boş olmayan dizgidir; ürünler birebir dizgi eşitliğiyle ayrılır "
    "(`A`, `a`, `A ` ayrı ürünlerdir).\n"
    "- Tür hücresi tam olarak `IN` ya da `OUT`.\n"
    "- Miktar: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, baştaki sıfırlar geçerli) ve > 0.\n"
    "- Birim maliyet: `IN` satırında ondalık metin ve ≥ 0 (`-0` sıfırdır); `OUT` satırında tam olarak `\"\"`.\n"
    "- Adı geçmeyen sütunlar denetlenmez ve çıktıya taşınmaz.\n\n"
    "Hesap kesin kesirle yapılır. Hareketler satır sırasıyla, her ürün için ayrı işlenir. `IN` (q, c) kuyruğun "
    "sonuna katman ekler (aynı maliyetli ardışık girişler de ayrı katmandır). `OUT` (q) en eski katmandan "
    "başlayarak tüketilir; her katmandan min(kalan çıkış, katman miktarı) alınır, maliyete miktar × birim maliyet "
    "eklenir. q o anda ürünün kalan miktarından büyükse girdi geçersizdir, eşitse geçerlidir; sonradan gelen `IN` "
    "önceki `OUT`'u karşılamaz.\n\n"
    "Çıkış yeni bir tablodur; sütunlar `item`, `in_quantity`, `out_quantity`, `out_cost`, `remaining_quantity`, "
    "`remaining_value`; ürün başına bir satır, ürünler ilk geçtikleri sırayla; `item` birebir yazılır. Beş değer "
    "kesin değerlerinden yalnız son adımda `decimals` kesir basamağına `half_up` ile ayrı ayrı yuvarlanır ve tam "
    "`decimals` basamakla yazılır (`decimals` 0 ise nokta yok, negatif sıfır yok). Yuvarlanmış bir değerin tam "
    "kısmı 32 basamağı aşarsa girdi geçersizdir. Satırsız tablo: yalnız başlıklı satırsız çıktı.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir. Kurala uymayan tek bir hücre ya da hareket bütün girdiyi "
    "INVALID_INPUT yapar. Kapsam dışı: ağırlıklı ortalama, LIFO, özel tanımlama, tarihe göre sıralama, iadeler, "
    "birim ve para birimi dönüşümü.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_column", "type_column", "quantity_column", "unit_cost_column", "decimals"],
    "description": "Hareket tablosu, ürün, tür, miktar ve birim maliyet sütunlarının adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "item_column": SUTUN_ADI, "type_column": SUTUN_ADI, "quantity_column": SUTUN_ADI,
        "unit_cost_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["in-only", "interleaved-items", "multi-layer-out"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-quantity",
            "stock-limit", "zero-cost"]
UCLAR = ["column-name-forms", "deferred-rounding", "equal-decimal-forms", "exact-item-equality", "first-seen-order",
         "fixed-output-names", "half-up-tie", "restock-after-empty", "same-cost-layers", "unnamed-columns-ignored"]
KAPSAM = {
    "interleaved-items": "Sözleşme örneği 1: iki ürünün hareketleri araya karışık; çıkış iki katmanı keser, "
                         "yeni giriş kuyruğun sonuna eklenir.",
    "multi-layer-out": "Tek çıkış üç katmana yayılır; kalan katmanlar en yeni girişlerdir.",
    "in-only": "Yalnız girişi olan ürünler: çıkış miktarı ve maliyeti 0, kalan = giriş.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 (satırsız tabloda) ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı miktar ve maliyet geçerli; 9 kesir basamaklı miktar INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yuvarlanmış değerler geçerli (yazılmayan ara toplam 33 basamak olsa da); "
                          "çarpımla, toplamla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız altı sabit başlık; adı geçen sütun tabloda yoksa satırsızken de "
               "INVALID_INPUT.",
    "positive-quantity": "En küçük miktar `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "stock-limit": "Kalan miktara eşit çıkış geçerli (kalan `0.00`); `0.00000001` fazlası ve stoktan önce çıkış "
                   "INVALID_INPUT.",
    "zero-cost": "Birim maliyet `0` ve `-0` geçerli, `0.00` yazılır; `-0.00000001` INVALID_INPUT.",
    "deferred-rounding": "Sözleşme örneği 2: her çıkış 1.005, kesin toplam 2.01; ara yuvarlama 2.02 verirdi.",
    "half-up-tie": "Tam yarıda yukarı: 0.125 → `0.13`, 0.5 → `1`, 1.5 → `2`; yarıya yakın 0.12499999 → `0.12`. "
                   "Beş değer ayrı yuvarlandığından yazılı toplamlar tutmayabilir.",
    "same-cost-layers": "Aynı birim maliyetli ardışık girişler ayrı katman olsa da sonuç değişmez.",
    "restock-after-empty": "Kuyruk tam boşaldıktan sonra yeni giriş yeni katman açar.",
    "exact-item-equality": "`a`, `A`, `A `, `\" \"` ve birleşik/ayrışık `Ç` ayrı ürünlerdir; bir ürünün stoku "
                           "harf farkı olan ürünün çıkışını karşılamaz.",
    "first-seen-order": "Ürünler ilk geçtikleri sırayla yazılır, ada göre sıralanmaz.",
    "fixed-output-names": "Girdi sütun adları çıkış sabit adlarıyla (`item`, `out_cost` ...) aynı olabilir; çıkış "
                          "yine altı sabit sütundur.",
    "unnamed-columns-ignored": "Adı geçmeyen sütunlardaki `1e5`, `-x`, boş hücreler denetlenmez ve taşınmaz.",
    "column-name-forms": "Yalnız boşluktan oluşan sütun adı ve yalnız harf büyüklüğüyle ayrılan `Q`/`q` adları.",
    "equal-decimal-forms": "`007`, `03`, `2.50`, `010.0`, `4.000` sayısal değerleriyle hesaplanır.",
}
ORNEK_GECERLI = "interleaved-items"
ORNEK_GECERSIZ = "out-before-in"
OGRETI = ("Her ürünün giriş katmanları bir kuyruktur: çıkış en eski katmandan başlayarak tüketilir ve tükenen "
          "miktar o katmanın birim maliyetiyle maliyetlenir; kalan stok en son girişlerin maliyetini taşır. Hesap "
          "kesin kesirle yapılır ve beş değer yalnız sonda, ayrı ayrı yuvarlanır. Stoktan büyük bir çıkış ya da "
          "kurala uymayan tek bir hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("FIFO tanımı: ABD IRS Publication 538 (Accounting Periods and Methods), \"Inventories\" bölümü (ABD "
          "hükümeti belgesi, kamu malı): ilk alınan kalemlerin ilk satıldığı varsayılır, dönem sonu stok en son "
          "alınan kalemlerin maliyetiyle eşleşir. Beklenen sonuçlar beceri koşusundan önce elle, katman katman "
          "hesaplandı; yalnız aritmetik denetimi için ayrıca `fractions.Fraction` ile kesin çarpım ve toplamlar "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her ürünün kuyruğu katman katman yazıldı, her çıkışta en eski katmandan miktar × birim maliyet
toplandı. Beş değer kesin değerlerinden yalnız sonda `decimals` basamağına yarımda yukarı yuvarlandı. Çıkış
sütunları her vektörde item, in_quantity, out_quantity, out_cost, remaining_quantity, remaining_value. Gösterim
@: miktar@birim maliyet.

Notlar:
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden bu durum için vektör yoktur. Metin `"2"` vektörü vardır.
- Sözleşmenin sessiz olduğu noktalar için vektör yazılmadı: birden çok hata varken hangisinin önce bulunduğu (hepsi aynı INVALID_INPUT), ürün hücresinde boş olmama dışındaki kurallar (denetim karakteri, uzunluk), 65.536 bayt sınırı.
- 32 basamak sınırı sözleşmede "yuvarlanmış herhangi bir değer" için yazılıdır; bu yüzden hiçbir sütuna yazılmayan ara toplamın (giriş değeri toplamı) 33 basamak olması girdiyi geçersiz kılmaz (integer-digits-max).

## interleaved-items
Sözleşme örneği 1, decimals 2. A: [100@10, 50@12]. OUT 120 = 100×10 + 20×12 = 1240; kalan [30@12]. IN 30@11 →
[30@12, 30@11]. OUT 40 = 30×12 + 10×11 = 470; kalan [20@11]. in 180, out 160, out_cost 1710, kalan 20, değer 220
(denetim 1000 + 600 + 330 = 1930 = 1710 + 220). B: [20@5.5], OUT 5 = 27.5, kalan 15 → 82.5. `note` taşınmaz.

## multi-layer-out
decimals 3. M: [10@1.25, 5@2, 8@3.1, 4@0.5]. OUT 20 = 10×1.25 + 5×2 + 5×3.1 = 12.5 + 10 + 15.5 = 38; kalan
[3@3.1, 4@0.5] = 7, değer 9.3 + 2 = 11.3. in 27. Denetim: 12.5 + 10 + 24.8 + 2 = 49.3 = 38 + 11.3.

## in-only
decimals 1. P: 3@4 + 2@4.5 → in 5, değer 12 + 9 = 21. Q: 1.5@10 → 15. Çıkış 0 → `0.0`.

## decimals-range
decimals 0. A: [3@0.5], OUT 1 → out_cost 0.5 → `1` (yarıda yukarı); kalan 2, değer 1. B: [2.5@1], OUT 1.5 →
in 2.5 → `3`, out 1.5 → `2`, out_cost 1.5 → `2`, kalan 1, değer 1 (yazılı 3 − 2 ≠ 1: değerler ayrı yuvarlanır).
decimals 8. E: [3@0.33333333], OUT 1 → 0.33333333; kalan 2 → 0.66666666. F: [0.00000003@0.33333333], OUT
0.00000001 → 0.0000000033333333 → `0.00000000`; kalan 0.00000002, değer 0.0000000066666666 → 9. basamak 6 →
`0.00000001`; in 0.00000003.
decimals 9 (satırsız) ve -1 → INVALID_INPUT. `"2"` → INVALID_INPUT.

## stock-limit
decimals 2. K: [2.5@4, 1.5@6], OUT 4 = kalanın tamamı → 10 + 9 = 19; kalan `0.00`, değer `0.00`.
OUT 4.00000001 → kalandan fazla → INVALID_INPUT. Sözleşme örneği 2'nin önüne `D OUT 1` → stoktan önce çıkış →
INVALID_INPUT. A stoğu varken `a OUT 1` → a'nın stoku yok → INVALID_INPUT.

## positive-quantity
decimals 8. S: [0.00000001@100], OUT 0.00000001 → out_cost 0.000001 → `0.00000100`; kalan 0. Miktar `0` (çıkışta)
ve `-0` (girişte) → INVALID_INPUT.

## zero-cost
decimals 2. Z: [5@0, 5@-0, 2@3], OUT 7 = 5×0 + 2×0 = 0 → `0.00` (eksi sıfır yazılmaz); kalan [3@-0, 2@3] = 5,
değer 6. in 12. Maliyet `-0.00000001` → INVALID_INPUT.

## integer-digits-max
decimals 2. P31 = 3·10^31, S31 = 6·10^31 (32 basamak). G: [3@P31, 1@S31], OUT 3 → out_cost 9·10^31; kalan 1, değer
6·10^31; giriş değeri toplamı 1.5·10^32 (33 basamak) hiçbir sütuna yazılmaz, sınır yalnız yuvarlanmış beş değere
uygulanır. N: [1@(32 dokuz).994] → değer → `.99` (üçüncü basamak 4), 32 tam basamak.
INVALID_INPUT: 1@(32 dokuz).995 → 10^32 (33 basamak, yuvarlamayla); 2@5·10^31 → değer 10^32; iki giriş 6·10^31@0
→ in_quantity 1.2·10^32.

## no-rows
Satırsız tablo → altı başlık, rows []. Satırsızken `item_column` tabloda yok → INVALID_INPUT.

## deferred-rounding
Sözleşme örneği 2, decimals 2. D: [6@0.335], OUT 3 = 1.005, OUT 3 = 1.005; kesin 2.01 → `2.01` (ara yuvarlama
1.01 + 1.01 = 2.02 verirdi). in 6, out 6, kalan 0.

## half-up-tie
decimals 2. H: [1@0.125] → değer 0.125 → `0.13`. J: [4@0.0625], OUT 2 → 0.125 → `0.13`; kalan 2 → 0.125 →
`0.13` (yazılı 0.26, kesin giriş değeri 0.25). L: [1@0.12499999] → `0.12` (yarının altında).

## same-cost-layers
decimals 2. R: [2@5, 3@5], OUT 4 = 2×5 + 2×5 = 20; OUT 1 = 1×5 = 5, kuyruk boş. IN 4@6, OUT 1 = 6. in 9, out 6,
out_cost 31, kalan [3@6] = 3, değer 18.

## exact-item-equality
decimals 0. Sıra a, A, " ", "A ", Ç (U+00C7), Ç (C + U+0327). a: [2@2], OUT 1 → 2; kalan 1, değer 2. A: [1@1],
OUT 1 → 1, kalan 0. " ": [4@4] → 16. "A ": [3@3] → 9. Ç: [1@7] → 7. C+U+0327: [1@8] → 8.

## fixed-output-names
decimals 2. Ürün `remaining_value`, tür `item`, miktar `out_cost`, maliyet `in_quantity` sütunlarında. W: [4@2.5],
OUT 1 → 2.5; kalan 3 → 7.5. V: [2@0] → 0. `note` ve `x` (`1e5`, `-x`, `abc`, boş) denetlenmez, taşınmaz.

## column-name-forms
decimals 1. Ürün sütunu `" "`, miktar `Q`, maliyet `q`. X: [10@1.5], OUT 4 → 6.0; kalan 6, değer 9.0.

## equal-decimal-forms
decimals 2. V: [007@010.0, 2.50@4.000] = [7@10, 2.5@4]. OUT 03 = 3×10 = 30; kalan [4@10, 2.5@4] = 6.5, değer
40 + 10 = 50. in 9.5.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C4 = ["i", "t", "q", "c"]
SO = ["item", "in_quantity", "out_quantity", "out_cost", "remaining_quantity", "remaining_value"]


def F(satirlar, ondalik=2, sutunlar=C4, ad=("i", "t", "q", "c")):
    return {"table": T(sutunlar, satirlar), "item_column": ad[0], "type_column": ad[1], "quantity_column": ad[2],
            "unit_cost_column": ad[3], "decimals": ondalik}


def SONUC(satirlar):
    return {"table": T(SO, satirlar)}


ORNEK1 = {"table": T(["sku", "move", "qty", "cost", "note"],
                     [["A", "IN", "100", "10", "x"], ["A", "IN", "50", "12", ""], ["B", "IN", "20", "5.5", ""],
                      ["A", "OUT", "120", "", ""], ["B", "OUT", "5", "", ""], ["A", "IN", "30", "11", ""],
                      ["A", "OUT", "40", "", ""]]),
          "item_column": "sku", "type_column": "move", "quantity_column": "qty", "unit_cost_column": "cost",
          "decimals": 2}
ORNEK2 = [["D", "IN", "6", "0.335"], ["D", "OUT", "3", ""], ["D", "OUT", "3", ""]]
DEGIS = lambda satirlar, s, j, deger: [r if k != s else r[:j] + [deger] + r[j + 1:]  # noqa: E731
                                       for k, r in enumerate(satirlar)]
P31 = "3" + "0" * 31
S31 = "6" + "0" * 31
F31 = "5" + "0" * 31
N32 = "9" * 32
TUKET = [["K", "IN", "2.5", "4"], ["K", "IN", "1.5", "6"], ["K", "OUT", "4", ""]]
FIX = ["out_cost", "item", "remaining_value", "in_quantity", "note", "x"]

VEKTORLER = [
    # bölümler
    {"id": "interleaved-items", "case": "typical", "covers": ["interleaved-items", "unnamed-columns-ignored"],
     "oracle": "interleaved-items", "input": ORNEK1,
     "expected": SONUC([["A", "180.00", "160.00", "1710.00", "20.00", "220.00"],
                        ["B", "20.00", "5.00", "27.50", "15.00", "82.50"]])},
    {"id": "multi-layer-out", "case": "typical", "covers": ["multi-layer-out"], "oracle": "multi-layer-out",
     "input": F([["M", "IN", "10", "1.25"], ["M", "IN", "5", "2"], ["M", "IN", "8", "3.1"], ["M", "IN", "4", "0.5"],
                 ["M", "OUT", "20", ""]], 3),
     "expected": SONUC([["M", "27.000", "20.000", "38.000", "7.000", "11.300"]])},
    {"id": "in-only", "case": "typical", "covers": ["in-only"], "oracle": "in-only",
     "input": F([["P", "IN", "3", "4"], ["Q", "IN", "1.5", "10"], ["P", "IN", "2", "4.5"]], 1),
     "expected": SONUC([["P", "5.0", "0.0", "0.0", "5.0", "21.0"], ["Q", "1.5", "0.0", "0.0", "1.5", "15.0"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": F([["A", "IN", "3", "0.5"], ["A", "OUT", "1", ""], ["B", "IN", "2.5", "1"], ["B", "OUT", "1.5", ""]],
                0),
     "expected": SONUC([["A", "3", "1", "1", "2", "1"], ["B", "3", "2", "2", "1", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range",
     "input": F([["E", "IN", "3", "0.33333333"], ["F", "IN", "0.00000003", "0.33333333"], ["E", "OUT", "1", ""],
                 ["F", "OUT", "0.00000001", ""]], 8),
     "expected": SONUC([["E", "3.00000000", "1.00000000", "0.33333333", "2.00000000", "0.66666666"],
                        ["F", "0.00000003", "0.00000001", "0.00000000", "0.00000002", "0.00000001"]])},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": F([], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": F(ORNEK2, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": F(ORNEK2, "2")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": F([]), "expected": SONUC([])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": F([], ad=("item", "t", "q", "c"))},
    {"id": "out-equals-stock", "case": "boundary", "covers": ["stock-limit"], "oracle": "stock-limit",
     "input": F(TUKET), "expected": SONUC([["K", "4.00", "4.00", "19.00", "0.00", "0.00"]])},
    {"id": "out-just-over-stock", "case": "invalid", "covers": ["stock-limit"], "oracle": "sozlesme",
     "input": F(DEGIS(TUKET, 2, 2, "4.00000001"))},
    {"id": "out-before-in", "case": "invalid", "covers": ["stock-limit"], "oracle": "sozlesme",
     "input": F([["D", "OUT", "1", ""]] + ORNEK2)},
    {"id": "out-over-after-out", "case": "invalid", "covers": ["stock-limit"], "oracle": "sozlesme",
     "input": F(DEGIS(ORNEK2, 2, 2, "3.00000001"))},
    {"id": "other-item-no-stock", "case": "invalid", "covers": ["exact-item-equality", "stock-limit"],
     "oracle": "sozlesme", "input": F([["A", "IN", "1", "1"], ["a", "OUT", "1", ""]])},
    {"id": "min-quantity", "case": "boundary", "covers": ["fraction-digits-max", "positive-quantity", "stock-limit"],
     "oracle": "positive-quantity",
     "input": F([["S", "IN", "0.00000001", "100"], ["S", "OUT", "0.00000001", ""]], 8),
     "expected": SONUC([["S", "0.00000001", "0.00000001", "0.00000100", "0.00000000", "0.00000000"]])},
    {"id": "quantity-zero", "case": "invalid", "covers": ["positive-quantity"], "oracle": "sozlesme",
     "input": F([["D", "IN", "6", "0.335"], ["D", "OUT", "0", ""]])},
    {"id": "quantity-negative-zero", "case": "invalid", "covers": ["positive-quantity"], "oracle": "sozlesme",
     "input": F([["D", "IN", "6", "0.335"], ["D", "IN", "-0", "1"], ["D", "OUT", "3", ""]])},
    {"id": "quantity-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": F([["S", "IN", "1.000000001", "1"]], 8)},
    {"id": "zero-cost", "case": "boundary", "covers": ["zero-cost"], "oracle": "zero-cost",
     "input": F([["Z", "IN", "5", "0"], ["Z", "IN", "5", "-0"], ["Z", "IN", "2", "3"], ["Z", "OUT", "7", ""]]),
     "expected": SONUC([["Z", "12.00", "7.00", "0.00", "5.00", "6.00"]])},
    {"id": "cost-negative-tiny", "case": "invalid", "covers": ["zero-cost"], "oracle": "sozlesme",
     "input": F([["Z", "IN", "5", "-0.00000001"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": F([["G", "IN", "3", P31], ["N", "IN", "1", N32 + ".994"], ["G", "IN", "1", S31],
                 ["G", "OUT", "3", ""]]),
     "expected": SONUC([["G", "4.00", "3.00", "9" + "0" * 31 + ".00", "1.00", S31 + ".00"],
                        ["N", "1.00", "0.00", "0.00", "1.00", N32 + ".99"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": F([["N", "IN", "1", N32 + ".995"]])},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": F([["P", "IN", "2", F31]])},
    {"id": "integer-digits-over-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": F([["Q", "IN", S31, "0"], ["Q", "IN", S31, "0"]])},
    # uçlar
    {"id": "deferred-rounding", "case": "edge", "covers": ["deferred-rounding", "stock-limit"],
     "oracle": "deferred-rounding", "input": F(ORNEK2),
     "expected": SONUC([["D", "6.00", "6.00", "2.01", "0.00", "0.00"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": F([["H", "IN", "1", "0.125"], ["J", "IN", "4", "0.0625"], ["J", "OUT", "2", ""],
                 ["L", "IN", "1", "0.12499999"]]),
     "expected": SONUC([["H", "1.00", "0.00", "0.00", "1.00", "0.13"], ["J", "4.00", "2.00", "0.13", "2.00", "0.13"],
                        ["L", "1.00", "0.00", "0.00", "1.00", "0.12"]])},
    {"id": "same-cost-restock", "case": "edge", "covers": ["restock-after-empty", "same-cost-layers"],
     "oracle": "same-cost-layers",
     "input": F([["R", "IN", "2", "5"], ["R", "IN", "3", "5"], ["R", "OUT", "4", ""], ["R", "OUT", "1", ""],
                 ["R", "IN", "4", "6"], ["R", "OUT", "1", ""]]),
     "expected": SONUC([["R", "9.00", "6.00", "31.00", "3.00", "18.00"]])},
    {"id": "exact-item-equality", "case": "edge", "covers": ["exact-item-equality", "first-seen-order"],
     "oracle": "exact-item-equality",
     "input": F([["a", "IN", "2", "2"], ["A", "IN", "1", "1"], [" ", "IN", "4", "4"], ["A ", "IN", "3", "3"],
                 ["A", "OUT", "1", ""], ["a", "OUT", "1", ""], ["\u00c7", "IN", "1", "7"],
                 ["C\u0327", "IN", "1", "8"]], 0),
     "expected": SONUC([["a", "2", "1", "2", "1", "2"], ["A", "1", "1", "1", "0", "0"], [" ", "4", "0", "0", "4", "16"],
                        ["A ", "3", "0", "0", "3", "9"], ["\u00c7", "1", "0", "0", "1", "7"],
                        ["C\u0327", "1", "0", "0", "1", "8"]])},
    {"id": "fixed-output-names", "case": "edge", "covers": ["fixed-output-names", "unnamed-columns-ignored"],
     "oracle": "fixed-output-names",
     "input": F([["4", "IN", "W", "2.5", "1e5", ""], ["1", "OUT", "W", "", "-x", " "], ["2", "IN", "V", "0", "", "abc"]],
                2, FIX, ("remaining_value", "item", "out_cost", "in_quantity")),
     "expected": SONUC([["W", "4.00", "1.00", "2.50", "3.00", "7.50"], ["V", "2.00", "0.00", "0.00", "2.00", "0.00"]])},
    {"id": "column-name-forms", "case": "edge", "covers": ["column-name-forms"], "oracle": "column-name-forms",
     "input": F([["X", "IN", "10", "1.5"], ["X", "OUT", "4", ""]], 1, [" ", "T", "Q", "q"], (" ", "T", "Q", "q")),
     "expected": SONUC([["X", "10.0", "4.0", "6.0", "6.0", "9.0"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": F([["V", "IN", "007", "010.0"], ["V", "IN", "2.50", "4.000"], ["V", "OUT", "03", ""]]),
     "expected": SONUC([["V", "9.50", "3.00", "30.00", "6.50", "50.00"]])},
    # geçersiz (sözleşme örneği 3 ve şema)
    {"id": "type-lowercase", "case": "invalid", "oracle": "sozlesme", "input": F(DEGIS(ORNEK2, 1, 1, "out"))},
    {"id": "out-cost-zero", "case": "invalid", "oracle": "sozlesme", "input": F(DEGIS(ORNEK2, 1, 3, "0"))},
    {"id": "in-cost-empty", "case": "invalid", "oracle": "sozlesme", "input": F(DEGIS(ORNEK2, 0, 3, ""))},
    {"id": "item-empty", "case": "invalid", "oracle": "sozlesme", "input": F(ORNEK2 + [["", "IN", "1", "1"]])},
    {"id": "same-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": F(ORNEK2, ad=("i", "i", "q", "c"))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": F([["D", "IN", "6", "0.335"], ["D", "OUT", "3"]])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**F(ORNEK2), "method": "lifo"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in F(ORNEK2).items() if k != "unit_cost_column"}},
]
