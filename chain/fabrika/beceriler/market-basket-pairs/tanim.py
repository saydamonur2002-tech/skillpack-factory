from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "market-basket-pairs"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count every unordered product pair bought together in receipt line rows and return pair count, support, "
            "both confidences and lift as exact fractions rounded half-up into a new shared table.")
GOVDE = (
    "Fiş satırları tablosundan birlikte satın alınan her sırasız ürün çifti için birlikte görülme sayısını, desteği, "
    "iki yöndeki güveni ve kaldıracı (lift) hesaplayıp yeni bir tablo olarak döndürür. Kaldıraç yalnız lift "
    "demektir; leverage hesaplanmaz.\n\n"
    "Girdi: `table` (ortak tablo), `transaction_column`, `item_column` (iki ad farklı ve tabloda var; ad eşleşmesi "
    "birebir), `min_count` (JSON tam sayı, ≥ 1, üst sınırsız) ve `decimals` (JSON tam sayı, 0–8); beş alan zorunlu, "
    "başka alan yoktur. Sütun ve parametre koşulları satır olmasa da denetlenir.\n\n"
    "- Her hücre JSON metnidir. Fiş ve ürün hücreleri boş olamaz ve yalnız `str.isspace()` boşluk karakterlerinden "
    "oluşamaz. Diğer sütunlar denetlenmez ve hesaba girmez.\n"
    "- Fiş ve ürün değerleri birebir dizgi eşitliğiyle karşılaştırılır (kırpma, harf katlama, normalleştirme yok) "
    "ve çıkışa birebir yazılır. Aynı fiş değerli bütün satırlar, ardışık olmasalar da, tek fiştir; yinelenen "
    "(fiş, ürün) satırı bir kez sayılır.\n"
    "- T = farklı fiş sayısı; n_X = X'i içeren fiş sayısı; n_AB = A ile B'yi birlikte içeren fiş sayısı. Çift "
    "{A, B}: A < B (Unicode kod noktası sırası), n_AB ≥ `min_count`.\n"
    "- `support` = n_AB / T, `confidence_a_b` = n_AB / n_A, `confidence_b_a` = n_AB / n_B, `lift` = n_AB × T / "
    "(n_A × n_B); kesin kesir, yalnız sonda `half_up` ile `decimals` basamağa yuvarlanır ve tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok). `pair_count` = n_AB tam sayı metni.\n"
    "- Çıkış sütunları: `item_a`, `item_b`, `pair_count`, `support`, `confidence_a_b`, `confidence_b_a`, `lift`. "
    "Satırlar `pair_count` sayısal azalan, sonra `item_a`, sonra `item_b` kod noktası artan.\n"
    "- Yazılacak çift sayısı en çok 10.000'dir (`min_count` süzgecinden sonra); 10.001 ve üstü INVALID_INPUT. "
    "Satırsız tablo ya da çiftsiz sonuç: yedi sütun adlı satırsız tablo.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "transaction_column", "item_column", "min_count", "decimals"],
    "description": "Fiş satırları tablosu, fiş ve ürün sütunlarının adları, en küçük çift sayısı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "transaction_column": SUTUN_ADI, "item_column": SUTUN_ADI,
        "min_count": {"type": "integer", "minimum": 1},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["min-count-filter", "pair-metrics"]
SINIRLAR = ["decimals-range", "min-count-range", "min-count-threshold", "no-pairs", "pair-limit", "whitespace-cell"]
UCLAR = ["codepoint-order", "duplicate-rows", "exact-equality", "half-up-tie", "non-contiguous-receipts",
         "numeric-count-order", "reserved-column-names", "round-to-zero", "unchecked-columns"]
KAPSAM = {
    "pair-metrics": "Beş fişlik süt-ekmek-yumurta-peynir tablosunda bütün çiftler ve dört ölçü, 4 kesir basamağı.",
    "min-count-filter": "`min_count` 2 ile yalnız en az iki fişte birlikte görülen çiftler kalır.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1, satırsız tabloda 9 da INVALID_INPUT.",
    "min-count-range": "`min_count` 1 geçerli, 0 INVALID_INPUT; hiçbir çiftin ulaşamadığı 8·10^15 satırsız sonuç.",
    "min-count-threshold": "n_AB = `min_count` olan çift yazılır, n_AB = `min_count` − 1 olan yazılmaz.",
    "no-pairs": "Satırsız tablo (T = 0) ve yalnız tek ürünlü fişler (yinelenen aynı ürün dahil): satırsız sonuç.",
    "pair-limit": "Tam 10.000 çift geçerli; 10.001 çift INVALID_INPUT; 10.011 aday çiftten `min_count` süzgeciyle "
                  "kalan tek çift geçerli, süzgeçsiz hâli INVALID_INPUT.",
    "whitespace-cell": "Yalnız boşluk, U+00A0, U+3000, boş ürün ve sekme fiş INVALID_INPUT; `str.isspace()` yanlış "
                       "dönen U+200B ve U+00A0 ile başlayan metin geçerli ürün.",
    "half-up-tie": "Tam yarı yukarı: 0.625 → `0.63`, 1.25 → `1.3`, 0.5 → `1`, 1/512 = 0.001953125 → `0.00195313`.",
    "round-to-zero": "1/201 = 0.004975… → `0.00`; `decimals` 0 ile 0.2 → `0`; lift T'ye eşit `201.00`.",
    "exact-equality": "`süt`, `Süt`, ` x`, `x` ayrı ürün; `T1`, `t1`, `T1 ` ayrı fiş; değerler birebir yazılır.",
    "codepoint-order": "Kod noktası sırası: `ab` < `abc` < `z` < `Ç` < U+FF5E < U+1F600 (UTF-16 sırası değil).",
    "numeric-count-order": "`pair_count` 10 olan çift 9 olandan önce gelir (metin sırası değil), `item_a` büyük olsa da.",
    "duplicate-rows": "Aynı (fiş, ürün) satırı iki kez geçse de bir kez sayılır; aynı ürün kendisiyle çift olmaz.",
    "non-contiguous-receipts": "Bir fişin satırları tabloda araya başka fiş girerek dağılmış olsa da tek fiştir.",
    "unchecked-columns": "Adı geçmeyen sütunda boş, `abc`, yalnız boşluk ve `-1.5` hücreleri denetlenmez, hesaba girmez.",
    "reserved-column-names": "Girdi sütunları `item_a`, `support`, `lift` adlı ve fiş sütunu `item_a` olsa da çıkış "
                             "yedi sabit sütundur; girdi sütunları taşınmaz.",
}
ORNEK_GECERLI = "pair-metrics"
ORNEK_GECERSIZ = "item-only-spaces"
OGRETI = ("Her fiş bir ürün kümesine indirgenir (yinelenen satır bir kez), sonra her sırasız ürün çifti için birlikte "
          "görüldüğü fiş sayısı sayılır. Destek, iki yöndeki güven ve lift kesin kesirdir ve yalnız sonda bir kez "
          "`half_up` ile yuvarlanır; biri ötekinden türetilmez. Karşılaştırma ve sıralama birebir dizgi ve kod noktası "
          "sırasıyladır; boş ya da yalnız boşluklu tek bir fiş veya ürün hücresi bütün girdiyi reddeder.")
KAYNAK = ("Ölçü tanımları: destek ve güven Agrawal, Imieliński ve Swami (1993), lift Brin, Motwani, Ullman ve Tsur "
          "(1997, \"interest\") genel tanımları; sözleşmenin kendi örnekleri dahil bütün beklenen satırlar beceri "
          "koşusundan önce elle, fiş kümeleri yazılarak ve kesirler sayılarak bulundu; yalnız yuvarlama aritmetiği "
          "`fractions.Fraction` ile ayrıca denetlendi (beceri kodu değil). 10.000 çiftlik vektörün satırları elle "
          "çıkarılan dört çift sınıfından üretildi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her fişin farklı ürün kümesi yazıldı; T, n_X ve n_AB sayıldı; dört ölçü kesir olarak kuruldu ve
x·10^decimals + 1/2'nin tabanı alınarak (half_up) yuvarlandı. Sıra: pair_count sayısal azalan, sonra item_a, sonra
item_b (kod noktası). Çıkış sütunları her vektörde item_a, item_b, pair_count, support, confidence_a_b,
confidence_b_a, lift.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- `min_count` ya da `decimals` için `2.0`, `1.0`, `2e0` geçersizdir (sözleşme), ama vectors.json JCS ile
  yazıldığından bu değerler `2`/`1` olur ve girdi geçerli hâle gelir; bu yüzden vektör yazılmadı. Kesirli `1.5`
  JCS'de de `1.5` kaldığından vektör olarak yazıldı.
- Çıkış bayt sınırı (künyede 524.288 bayt) ile 10.000 çift üst sınırı arasındaki ilişki sözleşmede yok; 10.000
  çift `decimals` 8 ve uzun ürün adlarıyla bu sınırı aşabilir. Sınır vektörü kısa adlar ve `decimals` 0 ile
  yaklaşık 360 KB çıkış üretir; sınırı aşan geçerli girdi sınanmadı.
- Eşleşmemiş vekil (lone surrogate) içeren fiş ya da ürün değerlerinin karşılaştırılması ve yazımı sözleşmede yok;
  sınanmadı.
- 2^53 − 1'den büyük `min_count` standart düzeyinde reddedilir (hangi kodla, sözleşmede yok); sınanmadı. Büyük
  değer 8·10^15 ile sınandı.
- "Desen dışı çıkış değeri" sözleşmeye göre oluşamaz (lift ≤ T); sınanmadı.

## Örnek tablo (pair-metrics, min-count-filter, decimals-zero, half-up-tie-two, min-count-threshold)
Sözleşmedeki tablo: T = 5. T1 {bread, eggs, milk}, T2 {bread, milk}, T3 {bread, cheese}, T4 {bread, cheese, milk}
(milk iki kez, bir sayılır), T5 {eggs}. n_bread 4, n_milk 3, n_eggs 2, n_cheese 2.
(bread, milk) 3: 3/5, 3/4, 3/3, 15/12 = 5/4. (bread, cheese) 2: 2/5, 2/4, 2/2, 10/8 = 5/4.
(bread, eggs) 1: 1/5, 1/4, 1/2, 5/8. (cheese, milk) 1: 1/5, 1/2, 1/3, 5/6. (eggs, milk) 1: 1/5, 1/2, 1/3, 5/6.
Sayı 1 olan üç çift item_a sırasıyla: bread < cheese < eggs.

## pair-metrics
decimals 4: 0.6000 0.7500 1.0000 1.2500 | 0.4000 0.5000 1.0000 1.2500 | 0.2000 0.2500 0.5000 0.6250 |
0.2000 0.5000 0.3333 0.8333 (1/3 = 0.3333|33…, 5/6 = 0.8333|33…) | eggs, milk aynı.

## min-count-filter
min_count 2, decimals 1: yalnız (bread, milk) 3 ve (bread, cheese) 2. 3/4 = 0.75 → 0.8 (tam yarı yukarı);
5/4 = 1.25 → 1.3 (half_even olsaydı 1.2). (bread, milk) 0.6 0.8 1.0 1.3; (bread, cheese) 0.4 0.5 1.0 1.3.
n_AB = 1 olan çiftler (min_count − 1) yazılmaz.

## min-count-threshold
min_count 3, decimals 2: yalnız (bread, milk) 3 (= min_count): 0.60 0.75 1.00 1.25. (bread, cheese) 2 yazılmaz.

## decimals-range
decimals 0, örnek tablo: (bread, milk) 0.6 → 1, 0.75 → 1, 1 → 1, 1.25 → 1. (bread, cheese) 0.4 → 0, 0.5 → 1
(tam yarı), 1, 1.25 → 1. (bread, eggs) 0.2 → 0, 0.25 → 0, 0.5 → 1, 0.625 → 1. (cheese, milk) ve (eggs, milk)
0.2 → 0, 0.5 → 1, 1/3 → 0, 5/6 → 1. Nokta yazılmaz.
decimals 8: R1 {a, b}, R2 {a, b}, R3 {a}, R4–R7 {c}; T = 7, n_a 3, n_b 2, (a, b) 2.
support 2/7 = 0.28571428|5714… → 0.28571429; conf_a_b 2/3 = 0.66666666|66… → 0.66666667; conf_b_a 2/2 →
1.00000000; lift 2·7/(3·2) = 7/3 = 2.33333333|33… → 2.33333333.
decimals 9, -1 ve satırsız tabloda 9 → INVALID_INPUT.

## min-count-range
min_count 8000000000000000 (8·10^15): en büyük n_AB 3 → satırsız sonuç. min_count 0 → INVALID_INPUT.

## no-pairs
Satırsız tablo → satırsız sonuç. T1 {milk} (milk iki satır), T2 {bread} → çift yok → satırsız sonuç.

## pair-limit
I = i000 … i140 (141 ürün). R1 = bütün I; R2 = x ve i000 … i129 (130 ürün). T = 2. n = 2: i000–i129;
n = 1: i130–i140 ve x. Çift sınıfları:
(1) ikisi de i000–i129: C(130, 2) = 8385 çift, n_AB 2: 2/2, 2/2, 2/2, 2·2/(2·2) = 1 → `2`,`1`,`1`,`1`,`1`.
(2) i000–i129 ile i130–i140: 130·11 = 1430 çift, n_AB 1: 1/2 → 1, 1/2 → 1, 1/1 → 1, 1·2/(2·1) = 1.
(3) i000–i129 ile x: 130 çift: 1/2 → 1, 1/2 → 1, 1/1 → 1, 1·2/(2·1) = 1.
(4) ikisi de i130–i140: C(11, 2) = 55 çift: 1/2 → 1, 1/1, 1/1, 1·2/(1·1) = 2 → lift `2`.
Toplam 8385 + 1430 + 130 + 55 = 10000 → geçerli (decimals 0; 1/2 tam yarı → 1). Sıra: önce sınıf (1) (sayı 2),
sonra sayı 1 olanlar item_a, item_b sırasıyla: her i000–i129 için i130 … i140 sonra x (x > i…); sonra i130–i139
ile büyük i'ler.
R2 = x ve i000 … i130 (131 ürün): C(141, 2) + 131 = 9870 + 131 = 10001 → INVALID_INPUT.
R1 = i000 … i141 (142 ürün), R2 = {i000, i001}: aday C(142, 2) = 10011. min_count 2 → yalnız (i000, i001) 2:
T 2, n 2 ve 2: 1.00 1.00 1.00 1.00 → geçerli. min_count 1 → 10011 çift → INVALID_INPUT.

## whitespace-cell
U+200B `str.isspace()` yanlış, U+00A0 ile başlayan `\\u00a0x` yalnız boşluk değil → geçerli. Tek fiş T = 1, kod
noktası sırası a (61) < `\\u00a0x` (A0) < U+200B: üç çift, her ölçü 1 → decimals 0 ile `1`.
Geçersiz: ürün `  `, U+00A0, U+3000, boş ürün, fiş `\\t`.

## half-up-tie
Örnek tablo decimals 2: (bread, eggs) lift 5/8 = 0.625 → 0.63; 0.75, 1.25 tam yazılır; 1/3 → 0.33; 5/6 → 0.83.
Satırlar: 0.60 0.75 1.00 1.25 | 0.40 0.50 1.00 1.25 | 0.20 0.25 0.50 0.63 | 0.20 0.50 0.33 0.83 (iki kez).
decimals 8: R0 {a, b}, R1 … R511 {c}; T = 512, n_a = n_b = 1. support 1/512 = 0.001953125 (9. basamakta tam yarı)
→ 0.00195313 (half_even 0.00195312 olurdu); conf 1, 1; lift 1·512/(1·1) = 512 → 512.00000000.

## round-to-zero
R0 {a, b}, R1 … R200 {c}; T = 201. support 1/201 = 0.004975… → 0.00; conf 1.00, 1.00; lift 201 → 201.00.

## exact-equality
Sözleşme örneği 3: T = 3; F1 {süt, Süt}, F2 {süt, Zeytin}, F3 {Zeytin, süt}. S 53 < Z 5A < s 73.
(Zeytin, süt) 2: 2/3 → 0.67, 2/2 → 1.00, 2/3 → 0.67, 2·3/(2·3) → 1.00. (Süt, süt) 1: 0.33, 1.00, 0.33, 1.00.
Fiş eşitliği: T1 {x, y}, t1 {y, ` x`}, `T1 ` {x}; T = 3; n_x 2, n_y 2, n_` x` 1.
(` x`, y) 1: 1/3 → 0.33, 1/1 → 1.00, 1/2 → 0.50, 1·3/(1·2) = 1.5 → 1.50.
(x, y) 1: 0.33, 1/2 → 0.50, 1/2 → 0.50, 1·3/(2·2) = 0.75 → 0.75. Boşluk 20 < x 78: ` x` önce.

## codepoint-order
Tek fiş {😀, z, abc, Ç, ～, ab}, T = 1: her ölçü 1 → decimals 1 ile 1.0. Sıra ab < abc (önek) < z (7A) <
Ç (C7) < ～ (FF5E) < 😀 (1F600). UTF-16 sırasında 😀 (D83D) ～'dan önce gelirdi. 15 çift item_a, item_b sırasıyla;
son çift (～, 😀).

## numeric-count-order
A01–A10 {y, z}, B1–B9 {a, b}; T = 19. (y, z) 10: 10/19 = 0.526… → 0.53, 1.00, 1.00, 10·19/(10·10) = 1.9 → 1.90.
(a, b) 9: 9/19 = 0.473… → 0.47, 1.00, 1.00, 9·19/(9·9) = 19/9 = 2.111… → 2.11. 10 > 9: (y, z) önce.

## duplicate-rows ve non-contiguous-receipts
Satırlar T1 a, T2 b, T1 b, T2 c (adet sütunu `abc`, boş, `  `, `-1.5`, denetlenmez). T1 {a, b}, T2 {b, c}; T = 2;
n_a 1, n_b 2, n_c 1. (a, b) 1: 0.5, 1/1 → 1.0, 1/2 → 0.5, 1·2/(1·2) → 1.0. (b, c) 1: 0.5, 1/2 → 0.5, 1/1 → 1.0,
1.0. decimals 1.

## reserved-column-names
Sütunlar item_a (fiş), support (ürün), lift (denetlenmez). Fiş 1 {x, y}, fiş 2 {x}; T = 2; n_x 2, n_y 1.
(x, y) 1: 1/2 → 0.50, 1/2 → 0.50, 1/1 → 1.00, 1·2/(2·1) → 1.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
RP = ["receipt", "product"]
SUTUNLAR = ["item_a", "item_b", "pair_count", "support", "confidence_a_b", "confidence_b_a", "lift"]


def MB(tablo, min_count=1, decimals=2, fis="receipt", urun="product"):
    return {"table": tablo, "transaction_column": fis, "item_column": urun, "min_count": min_count,
            "decimals": decimals}


def SONUC(satirlar):
    return {"table": T(SUTUNLAR, [list(s) for s in satirlar])}


ORNEK = T(["receipt", "product", "qty"], [
    ["T1", "milk", "2"], ["T1", "bread", "1"], ["T1", "eggs", "12"],
    ["T2", "milk", "1"], ["T2", "bread", "1"],
    ["T3", "bread", "1"], ["T3", "cheese", "1"],
    ["T4", "milk", "1"], ["T4", "bread", "2"], ["T4", "cheese", "1"], ["T4", "milk", "1"],
    ["T5", "eggs", "6"]])
TEK = T(RP, [["T1", "milk"], ["T2", "bread"]])
BOS = T(RP, [])
I = ["i%03d" % k for k in range(142)]


def SINIR_TABLO(r2_eski):
    """R1 = i000..i140, R2 = x + i000..i(r2_eski-1)."""
    return T(RP, [["R1", I[k]] for k in range(141)] + [["R2", "x"]] + [["R2", I[k]] for k in range(r2_eski)])


# 10.000 çiftlik beklenen satırlar, BEKLENEN_MD'deki dört elle çıkarılmış sınıftan:
SINIR_SATIRLAR = (
    [[I[a], I[b], "2", "1", "1", "1", "1"] for a in range(130) for b in range(a + 1, 130)]
    + [r for a in range(130)
       for r in ([[I[a], I[b], "1", "1", "1", "1", "1"] for b in range(130, 141)] + [[I[a], "x", "1", "1", "1", "1", "1"]])]
    + [[I[a], I[b], "1", "1", "1", "1", "2"] for a in range(130, 141) for b in range(a + 1, 141)])
SUZGEC_TABLO = T(RP, [["R1", I[k]] for k in range(142)] + [["R2", "i000"], ["R2", "i001"]])
SEKIZ = T(RP, [["R1", "a"], ["R1", "b"], ["R2", "a"], ["R2", "b"], ["R3", "a"]]
          + [["R%d" % k, "c"] for k in range(4, 8)])
YARI512 = T(RP, [["R0", "a"], ["R0", "b"]] + [["R%d" % k, "c"] for k in range(1, 512)])
SIFIR201 = T(RP, [["R0", "a"], ["R0", "b"]] + [["R%d" % k, "c"] for k in range(1, 201)])
SAYI = T(RP, [[f"A{k:02d}", u] for k in range(1, 11) for u in ("y", "z")]
         + [[f"B{k}", u] for k in range(1, 10) for u in ("a", "b")])
KOD = ["ab", "abc", "z", "Ç", "～", "\U0001f600"]
DAGINIK = T(["fis", "urun", "adet"], [["T1", "a", "abc"], ["T2", "b", ""], ["T1", "b", "  "], ["T2", "c", "-1.5"]])
ORNEK3 = T(["fis", "urun"], [["F1", "süt"], ["F1", "Süt"], ["F2", "süt"], ["F2", "Zeytin"], ["F3", "Zeytin"],
                             ["F3", "süt"]])
FISLER = T(RP, [["T1", "x"], ["t1", "y"], ["T1", "y"], ["t1", " x"], ["T1 ", "x"]])
AYRILMIS = T(["item_a", "support", "lift"], [["1", "x", ""], ["1", "y", "abc"], ["2", "x", "0"]])

VEKTORLER = [
    {"id": "pair-metrics", "case": "typical", "covers": ["duplicate-rows", "pair-metrics", "unchecked-columns"],
     "oracle": "pair-metrics", "input": MB(ORNEK, 1, 4),
     "expected": SONUC([["bread", "milk", "3", "0.6000", "0.7500", "1.0000", "1.2500"],
                        ["bread", "cheese", "2", "0.4000", "0.5000", "1.0000", "1.2500"],
                        ["bread", "eggs", "1", "0.2000", "0.2500", "0.5000", "0.6250"],
                        ["cheese", "milk", "1", "0.2000", "0.5000", "0.3333", "0.8333"],
                        ["eggs", "milk", "1", "0.2000", "0.5000", "0.3333", "0.8333"]])},
    {"id": "min-count-filter", "case": "typical", "covers": ["half-up-tie", "min-count-filter", "min-count-threshold"],
     "oracle": "min-count-filter", "input": MB(ORNEK, 2, 1),
     "expected": SONUC([["bread", "milk", "3", "0.6", "0.8", "1.0", "1.3"],
                        ["bread", "cheese", "2", "0.4", "0.5", "1.0", "1.3"]])},
    {"id": "non-contiguous-receipts", "case": "typical",
     "covers": ["non-contiguous-receipts", "pair-metrics", "unchecked-columns"],
     "oracle": "duplicate-rows-ve-non-contiguous-receipts", "input": MB(DAGINIK, 1, 1, "fis", "urun"),
     "expected": SONUC([["a", "b", "1", "0.5", "1.0", "0.5", "1.0"], ["b", "c", "1", "0.5", "0.5", "1.0", "1.0"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "round-to-zero"],
     "oracle": "decimals-range", "input": MB(ORNEK, 1, 0),
     "expected": SONUC([["bread", "milk", "3", "1", "1", "1", "1"], ["bread", "cheese", "2", "0", "1", "1", "1"],
                        ["bread", "eggs", "1", "0", "0", "1", "1"], ["cheese", "milk", "1", "0", "1", "0", "1"],
                        ["eggs", "milk", "1", "0", "1", "0", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": MB(SEKIZ, 1, 8),
     "expected": SONUC([["a", "b", "2", "0.28571429", "0.66666667", "1.00000000", "2.33333333"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MB(ORNEK, 1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": MB(ORNEK, 1, -1)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-pairs"], "oracle": "sozlesme",
     "input": MB(BOS, 1, 9)},
    {"id": "min-count-large", "case": "boundary", "covers": ["min-count-range"], "oracle": "min-count-range",
     "input": MB(ORNEK, 8000000000000000, 2), "expected": SONUC([])},
    {"id": "min-count-zero", "case": "invalid", "covers": ["min-count-range"], "oracle": "sozlesme",
     "input": MB(TEK, 0, 2)},
    {"id": "min-count-threshold", "case": "boundary", "covers": ["min-count-filter", "min-count-threshold"],
     "oracle": "min-count-threshold", "input": MB(ORNEK, 3, 2),
     "expected": SONUC([["bread", "milk", "3", "0.60", "0.75", "1.00", "1.25"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-pairs"], "oracle": "no-pairs", "input": MB(BOS, 1, 2),
     "expected": SONUC([])},
    {"id": "single-item-receipts", "case": "boundary", "covers": ["duplicate-rows", "no-pairs"], "oracle": "no-pairs",
     "input": MB(T(RP, [["T1", "milk"], ["T2", "bread"], ["T1", "milk"]]), 1, 2), "expected": SONUC([])},
    {"id": "pair-limit-max", "case": "boundary", "covers": ["half-up-tie", "pair-limit"], "oracle": "pair-limit",
     "input": MB(SINIR_TABLO(130), 1, 0), "expected": SONUC(SINIR_SATIRLAR)},
    {"id": "pair-limit-over", "case": "invalid", "covers": ["pair-limit"], "oracle": "sozlesme",
     "input": MB(SINIR_TABLO(131), 1, 0)},
    {"id": "pair-limit-after-filter", "case": "boundary", "covers": ["min-count-filter", "pair-limit"],
     "oracle": "pair-limit", "input": MB(SUZGEC_TABLO, 2, 2),
     "expected": SONUC([["i000", "i001", "2", "1.00", "1.00", "1.00", "1.00"]])},
    {"id": "pair-limit-before-filter", "case": "invalid", "covers": ["pair-limit"], "oracle": "sozlesme",
     "input": MB(SUZGEC_TABLO, 1, 2)},
    {"id": "whitespace-lookalike", "case": "boundary", "covers": ["codepoint-order", "whitespace-cell"],
     "oracle": "whitespace-cell",
     "input": MB(T(RP, [["T1", "​"], ["T1", " x"], ["T1", "a"]]), 1, 0),
     "expected": SONUC([["a", " x", "1", "1", "1", "1", "1"], ["a", "​", "1", "1", "1", "1", "1"],
                        [" x", "​", "1", "1", "1", "1", "1"]])},
    {"id": "item-only-spaces", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": MB(T(RP, [["T1", "milk"], ["T2", "  "]]), 1, 2)},
    {"id": "item-nbsp", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": MB(T(RP, [["T1", "milk"], ["T1", " "]]), 1, 2)},
    {"id": "item-ideographic-space", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": MB(T(RP, [["T1", "milk"], ["T1", "　"]]), 1, 2)},
    {"id": "item-empty", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": MB(T(RP, [["T1", "milk"], ["T1", ""]]), 1, 2)},
    {"id": "receipt-tab", "case": "invalid", "covers": ["whitespace-cell"], "oracle": "sozlesme",
     "input": MB(T(RP, [["T1", "milk"], ["\t", "bread"]]), 1, 2)},
    # uçlar
    {"id": "half-up-tie-two", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": MB(ORNEK, 1, 2),
     "expected": SONUC([["bread", "milk", "3", "0.60", "0.75", "1.00", "1.25"],
                        ["bread", "cheese", "2", "0.40", "0.50", "1.00", "1.25"],
                        ["bread", "eggs", "1", "0.20", "0.25", "0.50", "0.63"],
                        ["cheese", "milk", "1", "0.20", "0.50", "0.33", "0.83"],
                        ["eggs", "milk", "1", "0.20", "0.50", "0.33", "0.83"]])},
    {"id": "half-up-tie-eight", "case": "edge", "covers": ["decimals-range", "half-up-tie"], "oracle": "half-up-tie",
     "input": MB(YARI512, 1, 8),
     "expected": SONUC([["a", "b", "1", "0.00195313", "1.00000000", "1.00000000", "512.00000000"]])},
    {"id": "round-to-zero", "case": "edge", "covers": ["round-to-zero"], "oracle": "round-to-zero",
     "input": MB(SIFIR201, 1, 2), "expected": SONUC([["a", "b", "1", "0.00", "1.00", "1.00", "201.00"]])},
    {"id": "exact-equality", "case": "edge", "covers": ["codepoint-order", "exact-equality"],
     "oracle": "exact-equality", "input": MB(ORNEK3, 1, 2, "fis", "urun"),
     "expected": SONUC([["Zeytin", "süt", "2", "0.67", "1.00", "0.67", "1.00"],
                        ["Süt", "süt", "1", "0.33", "1.00", "0.33", "1.00"]])},
    {"id": "exact-equality-receipts", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": MB(FISLER, 1, 2),
     "expected": SONUC([[" x", "y", "1", "0.33", "1.00", "0.50", "1.50"],
                        ["x", "y", "1", "0.33", "0.50", "0.50", "0.75"]])},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": MB(T(RP, [["T1", u] for u in ["\U0001f600", "z", "abc", "Ç", "～", "ab"]]), 1, 1),
     "expected": SONUC([[KOD[a], KOD[b], "1", "1.0", "1.0", "1.0", "1.0"]
                        for a in range(6) for b in range(a + 1, 6)])},
    {"id": "numeric-count-order", "case": "edge", "covers": ["numeric-count-order"], "oracle": "numeric-count-order",
     "input": MB(SAYI, 1, 2),
     "expected": SONUC([["y", "z", "10", "0.53", "1.00", "1.00", "1.90"],
                        ["a", "b", "9", "0.47", "1.00", "1.00", "2.11"]])},
    {"id": "reserved-column-names", "case": "edge", "covers": ["reserved-column-names", "unchecked-columns"],
     "oracle": "reserved-column-names", "input": MB(AYRILMIS, 1, 2, "item_a", "support"),
     "expected": SONUC([["x", "y", "1", "0.50", "0.50", "1.00", "1.00"]])},
    # şema ve alan kuralları
    {"id": "missing-min-count", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in MB(TEK).items() if k != "min_count"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**MB(TEK), "min_support": "0.1"}},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme", "input": MB(TEK, 1, 2, "receipt", "receipt")},
    {"id": "column-case-mismatch", "case": "invalid", "oracle": "sozlesme",
     "input": MB(TEK, 1, 2, "receipt", "Product")},
    {"id": "unknown-column-no-rows", "case": "invalid", "covers": ["no-pairs"], "oracle": "sozlesme",
     "input": MB(BOS, 1, 2, "fis")},
    {"id": "non-string-cell-other-column", "case": "invalid", "covers": ["unchecked-columns"], "oracle": "sozlesme",
     "input": MB(T(["receipt", "product", "qty"], [["T1", "milk", "1"], ["T1", "bread", None]]), 1, 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": MB(T(RP, [["T1", "milk"], ["T1"]]), 1, 2)},
    {"id": "min-count-string", "case": "invalid", "oracle": "sozlesme", "input": MB(TEK, "2", 2)},
    {"id": "min-count-fraction", "case": "invalid", "oracle": "sozlesme", "input": MB(TEK, 1.5, 2)},
]
