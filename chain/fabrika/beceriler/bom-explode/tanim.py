from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bom-explode"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Explode one item through single-level bill of materials links to all lower levels, with the exact total "
            "quantity and low-level code of every component. Use it for material requirements and kit lists.")
GOVDE = (
    "Tek seviyeli ürün ağacı (BOM) bağlarından verilen bir ürünü bütün alt seviyelerine patlatır ve her bileşenin "
    "toplam ihtiyaç miktarını hesaplar.\n\n"
    "Girdi: `table`, `parent_column`, `child_column`, `quantity_column` (üç ad birbirinden farklı), `item` (metin) "
    "ve `quantity` (ondalık metin); başka alan yoktur.\n\n"
    "- Bir satır = bir birim `parent` için `quantity_column` kadar `child` kullanılır. Ürün hücreleri boş olamaz; "
    "eşitlik birebir dizgi eşitliğidir. Bağ miktarı > 0. Aynı (parent, child) çifti birden çok satırda geçerse "
    "miktarları toplanır.\n"
    "- `item` tabloda `parent` olarak bulunmalıdır; `quantity` > 0. İkisi satır olmasa da doğrulanır; satırsız "
    "tabloda `item` bulunamayacağından girdi geçersizdir.\n"
    "- Tabloda herhangi bir döngü (kendine bağ dahil, `item`'dan ulaşılmayan kısımda olsa da) varsa girdi "
    "geçersizdir.\n"
    "- Toplam miktar: `item`'dan bileşene giden her yol için yol boyunca bağ miktarlarının çarpımı × `quantity`; "
    "farklı yollardan gelen miktarlar toplanır. Ara montajlar da listelenir; `item` listelenmez.\n"
    "- Seviye: `item`'dan bileşene en uzun yolun bağ sayısı (alt seviye kodu; doğrudan bileşen 1).\n"
    "- Çıkış sütunları sabittir: `component`, `level` (ondalıksız tam sayı), `total_quantity`. Her ulaşılan bileşen "
    "bir kez; satırlar `level` sayısal artan, eşitlikte `component` Unicode kod noktası sırasıyla.\n"
    "- `total_quantity` kesin hesaplanır; 8'den çok kesir basamağı gerekirse en sonda bir kez 8 basamağa `half_up` "
    "(tam yarıda sıfırdan uzağa) yuvarlanır; sonra en kısa biçimde yazılır (sondaki kesir sıfırları ve boş kalan "
    "nokta atılır: `2.50`→`2.5`, `6.0`→`6`; yuvarlanınca 0 kalırsa `0`). 32 tam basamağı aşarsa girdi geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` "
    "yazılmaz).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: üç sabit "
    "ad birbirinden farklıdır ve girdi tablosunda aynı adlı sütun bulunması sorun değildir. Kurala uymayan tek bir "
    "hücre (yalnız `item`'dan ulaşılmayan satırlarda olsa da) bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "parent_column", "child_column", "quantity_column", "item", "quantity"],
    "description": "Ürün ağacı bağ tablosu, üst ürün, alt ürün ve bağ miktarı sütunlarının adları, patlatılacak ürün "
                   "ve miktarı.",
    "properties": {
        "table": TABLO, "parent_column": SUTUN_ADI, "child_column": SUTUN_ADI, "quantity_column": SUTUN_ADI,
        "item": {"type": "string"}, "quantity": {"type": "string", "pattern": ONDALIK},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fractional-quantities", "multi-level"]
SINIRLAR = ["fraction-digits-max", "integer-digits-max", "item-presence", "level-two-digits", "no-rows",
            "positive-quantities"]
UCLAR = ["codepoint-order", "cycle", "decimal-forms", "duplicate-pairs", "exact-equality", "fixed-name-columns",
         "half-up-rounding", "longest-path-level", "path-sum", "round-once-at-end", "rounds-to-zero",
         "unreachable-rows", "upstream-ignored"]
KAPSAM = {
    "multi-level": "Bisiklet, 10 adet: üç seviye; cıvata iki yoldan gelir; ulaşılmayan `ARABA` bağı sonuca girmez.",
    "fractional-quantities": "Boya 2.5 birim, kesirli bağ miktarları; sonuçlar en kısa biçimde (`2`, `0.3`).",
    "item-presence": "`item` hem çocuk hem ebeveyn olabilir; yalnız çocuk olan ya da tabloda olmayan `item` "
                     "INVALID_INPUT; tek satırlık tablo geçerli.",
    "no-rows": "Satırsız tablo `item` bulunamadığından INVALID_INPUT; tek satır geçerli.",
    "positive-quantities": "`quantity` ve bağ miktarı 0.00000001 geçerli; `0` ve `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı toplam geçerli; 33 tam basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı `quantity` kesin çarpılır; 9 kesir basamağı `quantity`'de ya da "
                           "hücrede INVALID_INPUT.",
    "level-two-digits": "11 bağlık zincir: `level` sayısal sıralanır (9 < 10 < 11), ad sırası değil.",
    "longest-path-level": "Seviye en uzun yolun bağ sayısıdır: kısa yolu 1 olan bileşen seviye 2 ve 3 alır.",
    "path-sum": "Farklı yollardan gelen miktarlar toplanır (cıvata 40 + 40; elmasta 6 + 5 + 7).",
    "duplicate-pairs": "Aynı (parent, child) çiftinin miktarları toplanır (2 + 0.5, 4 + 4).",
    "cycle": "Ulaşılan döngü, ulaşılmayan kendine bağ ve ulaşılmayan iki ürünlük döngü INVALID_INPUT.",
    "round-once-at-end": "Yuvarlama yalnız sonda bir kez: iki yolun 0.000000004'ü toplanıp 0.00000001 olur; ara "
                         "montajın yuvarlanmış değeri alt bileşene taşınmaz.",
    "half-up-rounding": "Tam yarıda sıfırdan uzağa: 0.000000025 → 0.00000003, 0.000000015 → 0.00000002, "
                        "0.000000005 → 0.00000001.",
    "rounds-to-zero": "0.00000000499 → `0`; yarının hemen üstü 0.00000000501 → 0.00000001; `0` yazılan ara montajın "
                      "alt bileşeni kesin değerle hesaplanır.",
    "codepoint-order": "Aynı seviyede kod noktası sırası: `B` < `Z` < `a10` < `a9` < `b` < `Ç`.",
    "exact-equality": "`a`, `A` ve `a ` ayrı ürünlerdir; `item` da birebir aranır.",
    "decimal-forms": "`02.50`, `0.40`, `4.000`, `002.4` sayısal değeriyle; sonuçlar `1`, `10`, `6`.",
    "upstream-ignored": "`item`'ın üst ürünü (X→P) sonuca girmez.",
    "unreachable-rows": "Ulaşılmayan geçerli satırlar yok sayılır; ulaşılmayan satırdaki sıfır miktar ya da boş hücre "
                        "INVALID_INPUT.",
    "fixed-name-columns": "Girdi sütunları `component`, `level`, `total_quantity` adını taşıyabilir.",
}
ORNEK_GECERLI = "multi-level"
ORNEK_GECERSIZ = "cycle-reachable"
OGRETI = ("Ürün ağacı yönlü, döngüsüz bir çizgedir. Bir bileşenin toplam miktarı, verilen üründen ona giden bütün "
          "yolların bağ miktarı çarpımlarının toplamıdır; seviyesi en uzun yolun bağ sayısıdır (alt seviye kodu). "
          "Hesap kesin kesirle yapılır ve yalnız yazarken bir kez 8 kesir basamağına yuvarlanır. Döngü ya da bozuk "
          "hücre, verilen ürünle ilgisiz olsa da bütün girdiyi reddeder.")
KAYNAK = ("Kavramlar: çok seviyeli ürün ağacı patlatma ve alt seviye kodu (low-level code), MRP ders kitaplarındaki "
          "tanımlarla (ör. Orlicky's Material Requirements Planning). Beklenen satırlar beceri koşusundan önce elle, "
          "her yol ayrı yazılıp çarpılarak bulundu; çarpım ve yuvarlamalar yalnız aritmetik denetimi için ayrıca "
          "`fractions.Fraction` ile karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: `item`'dan her bileşene giden yollar tek tek yazıldı; yol çarpımları × `quantity` toplandı, seviye en
uzun yolun bağ sayısı alındı. Yuvarlama yalnız yazarken, 8 kesir basamağında `half_up`. Sıra: level sayısal, sonra
component kod noktası. Sütunlar (aksi yazılmadıkça) ust, alt, miktar; çıkış component, level, total_quantity.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; `level` baştaki sıfırsız tam sayı metni.
- Vektörlerde adı geçmeyen başka sütun yoktur; böyle sütunların hücrelerinin denetlenip denetlenmediği sınanmadı.
- Yuvarlamanın 32 tam basamağı aşırdığı durum (ör. 32 dokuz ve .999999995) sınanmadı.

## multi-level
item BISIKLET, quantity 10. Bağlar: BISIKLET→KADRO 1, BISIKLET→TEKER 2, TEKER→TEL 32, TEKER→JANT 1, TEKER→POYRA 1,
POYRA→CIVATA 2, KADRO→CIVATA 4, ARABA→TEKER 4.
KADRO: 10 × 1 = 10, seviye 1. TEKER: 10 × 2 = 20, seviye 1. TEL: 20 × 32 = 640; JANT 20; POYRA 20 (seviye 2).
CIVATA: BISIKLET→KADRO→CIVATA 10 × 1 × 4 = 40 (2 bağ) ve BISIKLET→TEKER→POYRA→CIVATA 10 × 2 × 1 × 2 = 40 (3 bağ) →
80, seviye 3. ARABA ulaşılmaz; ARABA→TEKER bağı TEKER'in miktarını değiştirmez.
Sıra: KADRO, TEKER (K 4B < T 54); JANT, POYRA, TEL; CIVATA.

## fractional-quantities
item BOYA, quantity 2.5. BOYA→PIGMENT 0.12, BOYA→BAZ 0.8, BAZ→SU 0.65, BAZ→RECINE 0.35.
BAZ 2.5 × 0.8 = 2.00 → `2`; PIGMENT 2.5 × 0.12 = 0.300 → `0.3`; SU 2 × 0.65 = 1.30 → `1.3`; RECINE 2 × 0.35 = 0.70 →
`0.7`. Sıra: BAZ 1, PIGMENT 1, RECINE 2, SU 2.

## item-presence
Tek satır P→A 1, item P, quantity 1 → A 1 1.
X→P 5, P→A 2, item P (hem çocuk hem ebeveyn), quantity 1 → yalnız A 1 2; X üst üründür, listelenmez.
P→A 2 tablosunda item A (yalnız çocuk) ve item Q (tabloda yok) → INVALID_INPUT. Satırsız tablo → INVALID_INPUT.

## positive-quantities
quantity 0.00000001, P→A 1 → A 0.00000001. quantity 1, P→A 0.00000001, P→B 1 → A 0.00000001, B 1.
quantity `0`, `-0`; bağ `0`, `-0` → INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). quantity N; P→A 1 → N; P→B 0.5 → N / 2 =
49999999999999999999999999999999.5 (32 tam basamak). P→A 2 → 2N = 199999999999999999999999999999998 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
quantity 0.12345678; P→A 1 → 0.12345678; P→B 0.5 → 0.06172839 (kesin, 8 basamak, yuvarlama yok).
quantity `0.000000001` ve bağ `1.000000001` (9 kesir) → INVALID_INPUT.

## level-two-digits
Zincir M→L→K→J→I→H→G→F→E→D→C→B, her bağ 2, item M, quantity 1. L 1 2, K 2 4, J 3 8, I 4 16, H 5 32, G 6 64, F 7 128,
E 8 256, D 9 512, C 10 1024, B 11 2048. Metin sırasıyla level `1`, `10`, `11`, `2` … olurdu; ad sırasıyla B önce
gelirdi; beklenen ikisi de değil.

## longest-path-level
item A, quantity 1. A→B 2, B→C 3, A→C 5, C→D 1, A→D 7.
B: tek yol 2, seviye 1. C: A→B→C 6 ve A→C 5 → 11, en uzun 2 bağ → seviye 2. D: A→B→C→D 6, A→C→D 5, A→D 7 → 18, en uzun
3 bağ → seviye 3. Satırlar B 1 2; C 2 11; D 3 18.

## duplicate-pairs
item P, quantity 3. P→A 2 ve 0.5 → 2.5; A→B 4 ve 4 → 8. A 3 × 2.5 = 7.5; B 7.5 × 8 = 60.

## round-once-at-end
İki yol: item P, quantity 0.1. P→A 0.00000004, P→B 1, B→A 0.00000004. B 0.1 (seviye 1). A: 0.1 × 0.00000004 =
0.000000004 ve 0.1 × 1 × 0.00000004 = 0.000000004 → 0.000000008 → 0.00000001 (seviye 2, en uzun yol P→B→A). Yol başına
yuvarlansaydı 0 + 0 = 0 olurdu.
Zincir: item P, quantity 1. P→A 0.1, A→B 0.00000005, B→C 10. A 0.1; B 0.000000005 → yarı → 0.00000001; C kesin
0.000000005 × 10 = 0.00000005. B'nin yuvarlanmış değeri taşınsaydı C 0.0000001 olurdu.

## half-up-rounding
item P, quantity 0.5. P→A 0.00000005 → 0.000000025 → 0.00000003 (half_even 0.00000002 verirdi); P→B 0.00000001 →
0.000000005 → 0.00000001; P→C 0.00000003 → 0.000000015 → 0.00000002.

## rounds-to-zero
item P, quantity 0.001. P→A 0.00000499 → 0.00000000499 → 8. basamaktan sonra 499 < 500 → 0 → `0`. P→B 0.000005 →
0.000000005 → yarı → 0.00000001. P→C 0.00000501 → 0.00000000501 → 0.00000001. A→D 1000000 → D = 0.00000000499 ×
1000000 = 0.00499 (seviye 2; A'nın yazılan 0'ı kullanılmaz).

## codepoint-order
R→b, R→B, R→Ç, R→Z, R→a10, R→a9, her biri 1; item R, quantity 1. Kod noktaları B 42, Z 5A, a10 (61 31) < a9 (61 39),
b 62, Ç C7. Sıra: B, Z, a10, a9, b, Ç; hepsi seviye 1, miktar 1.

## exact-equality
P→a 1, P→A 2, A→x 3, `a `→y 4. item P, quantity 1. a 1; A 2; x 2 × 3 = 6 (seviye 2). `a ` ve y ulaşılmaz.
Sıra A (41), a (61), x. item `p` tabloda ebeveyn değil → INVALID_INPUT.

## decimal-forms
quantity `02.50` = 2.5. P→A `0.40` → 1.000 → `1`; P→B `4.000` → 10 → `10`; P→C `002.4` → 6.00 → `6`.

## upstream-ignored
item-presence bölümündeki X→P 5, P→A 2 vektörü: X listelenmez.

## unreachable-rows
multi-level vektöründe ARABA→TEKER ulaşılmaz, yok sayılır. P→A 1 ile ulaşılmayan X→Y `0` ya da boş ebeveyn hücresi →
INVALID_INPUT.

## fixed-name-columns
Sütunlar component (ebeveyn), level (çocuk), total_quantity (miktar). P→A 3, A→B 2, item P, quantity 1 → A 1 3;
B 2 6. Çıkış sütun adları sabit.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S3 = ["ust", "alt", "miktar"]
N = "9" * 32


def BX(baglar, item, miktar, sutunlar=S3, ust="ust", alt="alt", mik="miktar"):
    return {"table": T(sutunlar, [list(b) for b in baglar]), "parent_column": ust, "child_column": alt,
            "quantity_column": mik, "item": item, "quantity": miktar}


def SONUC(satirlar):
    return {"table": T(["component", "level", "total_quantity"], [[c, str(s), m] for c, s, m in satirlar])}


BISIKLET = [("BISIKLET", "KADRO", "1"), ("BISIKLET", "TEKER", "2"), ("TEKER", "TEL", "32"), ("TEKER", "JANT", "1"),
            ("TEKER", "POYRA", "1"), ("POYRA", "CIVATA", "2"), ("KADRO", "CIVATA", "4"), ("ARABA", "TEKER", "4")]
BOYA = [("BOYA", "PIGMENT", "0.12"), ("BOYA", "BAZ", "0.8"), ("BAZ", "SU", "0.65"), ("BAZ", "RECINE", "0.35")]
ZINCIR = [(chr(ord("M") - i), chr(ord("M") - i - 1), "2") for i in range(11)]  # M→L, …, C→B
VEKTORLER = [
    {"id": "multi-level", "case": "typical", "covers": ["multi-level", "path-sum", "unreachable-rows"],
     "oracle": "multi-level", "input": BX(BISIKLET, "BISIKLET", "10"),
     "expected": SONUC([("KADRO", 1, "10"), ("TEKER", 1, "20"), ("JANT", 2, "20"), ("POYRA", 2, "20"),
                        ("TEL", 2, "640"), ("CIVATA", 3, "80")])},
    {"id": "fractional-quantities", "case": "typical", "covers": ["fractional-quantities"],
     "oracle": "fractional-quantities", "input": BX(BOYA, "BOYA", "2.5"),
     "expected": SONUC([("BAZ", 1, "2"), ("PIGMENT", 1, "0.3"), ("RECINE", 2, "0.7"), ("SU", 2, "1.3")])},
    # sınırlar
    {"id": "single-row", "case": "boundary", "covers": ["item-presence", "no-rows"], "oracle": "item-presence",
     "input": BX([("P", "A", "1")], "P", "1"), "expected": SONUC([("A", 1, "1")])},
    {"id": "no-rows", "case": "invalid", "covers": ["item-presence", "no-rows"], "oracle": "sozlesme",
     "input": BX([], "P", "1")},
    {"id": "item-also-child", "case": "boundary", "covers": ["item-presence", "upstream-ignored"],
     "oracle": "item-presence", "input": BX([("X", "P", "5"), ("P", "A", "2")], "P", "1"),
     "expected": SONUC([("A", 1, "2")])},
    {"id": "item-only-child", "case": "invalid", "covers": ["item-presence"], "oracle": "sozlesme",
     "input": BX([("P", "A", "2")], "A", "1")},
    {"id": "item-not-in-table", "case": "invalid", "covers": ["item-presence"], "oracle": "sozlesme",
     "input": BX([("P", "A", "2")], "Q", "1")},
    {"id": "quantity-min", "case": "boundary", "covers": ["positive-quantities"], "oracle": "positive-quantities",
     "input": BX([("P", "A", "1")], "P", "0.00000001"), "expected": SONUC([("A", 1, "0.00000001")])},
    {"id": "link-min", "case": "boundary", "covers": ["positive-quantities"], "oracle": "positive-quantities",
     "input": BX([("P", "A", "0.00000001"), ("P", "B", "1")], "P", "1"),
     "expected": SONUC([("A", 1, "0.00000001"), ("B", 1, "1")])},
    {"id": "quantity-zero", "case": "invalid", "covers": ["positive-quantities"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1")], "P", "0")},
    {"id": "quantity-negative-zero", "case": "invalid", "covers": ["positive-quantities"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1")], "P", "-0")},
    {"id": "link-zero", "case": "invalid", "covers": ["positive-quantities"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("P", "B", "0")], "P", "1")},
    {"id": "link-negative-zero", "case": "invalid", "covers": ["positive-quantities"], "oracle": "sozlesme",
     "input": BX([("P", "A", "-0")], "P", "1")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": BX([("P", "A", "1"), ("P", "B", "0.5")], "P", N),
     "expected": SONUC([("A", 1, N), ("B", 1, "4" + "9" * 31 + ".5")])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BX([("P", "A", "2")], "P", N)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": BX([("P", "A", "1"), ("P", "B", "0.5")], "P", "0.12345678"),
     "expected": SONUC([("A", 1, "0.12345678"), ("B", 1, "0.06172839")])},
    {"id": "quantity-9-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1")], "P", "0.000000001")},
    {"id": "link-9-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1.000000001")], "P", "1")},
    {"id": "level-two-digits", "case": "boundary", "covers": ["level-two-digits"], "oracle": "level-two-digits",
     "input": BX(ZINCIR, "M", "1"),
     "expected": SONUC([(chr(ord("L") - i), i + 1, str(2 ** (i + 1))) for i in range(11)])},
    # uçlar
    {"id": "longest-path-level", "case": "edge", "covers": ["longest-path-level", "path-sum"],
     "oracle": "longest-path-level",
     "input": BX([("A", "B", "2"), ("B", "C", "3"), ("A", "C", "5"), ("C", "D", "1"), ("A", "D", "7")], "A", "1"),
     "expected": SONUC([("B", 1, "2"), ("C", 2, "11"), ("D", 3, "18")])},
    {"id": "duplicate-pairs", "case": "edge", "covers": ["duplicate-pairs"], "oracle": "duplicate-pairs",
     "input": BX([("P", "A", "2"), ("P", "A", "0.5"), ("A", "B", "4"), ("A", "B", "4")], "P", "3"),
     "expected": SONUC([("A", 1, "7.5"), ("B", 2, "60")])},
    {"id": "cycle-reachable", "case": "invalid", "covers": ["cycle"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("A", "P", "1")], "P", "1")},
    {"id": "self-loop-unreachable", "case": "invalid", "covers": ["cycle", "unreachable-rows"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("S", "S", "1")], "P", "1")},
    {"id": "cycle-unreachable", "case": "invalid", "covers": ["cycle", "unreachable-rows"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("Q", "R", "1"), ("R", "Q", "1")], "P", "1")},
    {"id": "round-once-path-sum", "case": "edge", "covers": ["path-sum", "round-once-at-end"],
     "oracle": "round-once-at-end",
     "input": BX([("P", "A", "0.00000004"), ("P", "B", "1"), ("B", "A", "0.00000004")], "P", "0.1"),
     "expected": SONUC([("B", 1, "0.1"), ("A", 2, "0.00000001")])},
    {"id": "round-once-chain", "case": "edge", "covers": ["round-once-at-end"], "oracle": "round-once-at-end",
     "input": BX([("P", "A", "0.1"), ("A", "B", "0.00000005"), ("B", "C", "10")], "P", "1"),
     "expected": SONUC([("A", 1, "0.1"), ("B", 2, "0.00000001"), ("C", 3, "0.00000005")])},
    {"id": "half-up-rounding", "case": "edge", "covers": ["half-up-rounding"], "oracle": "half-up-rounding",
     "input": BX([("P", "A", "0.00000005"), ("P", "B", "0.00000001"), ("P", "C", "0.00000003")], "P", "0.5"),
     "expected": SONUC([("A", 1, "0.00000003"), ("B", 1, "0.00000001"), ("C", 1, "0.00000002")])},
    {"id": "rounds-to-zero", "case": "edge", "covers": ["half-up-rounding", "round-once-at-end", "rounds-to-zero"],
     "oracle": "rounds-to-zero",
     "input": BX([("P", "A", "0.00000499"), ("P", "B", "0.000005"), ("P", "C", "0.00000501"), ("A", "D", "1000000")],
                 "P", "0.001"),
     "expected": SONUC([("A", 1, "0"), ("B", 1, "0.00000001"), ("C", 1, "0.00000001"), ("D", 2, "0.00499")])},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": BX([("R", c, "1") for c in ["b", "B", "Ç", "Z", "a10", "a9"]], "R", "1"),
     "expected": SONUC([(c, 1, "1") for c in ["B", "Z", "a10", "a9", "b", "Ç"]])},
    {"id": "exact-equality", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": BX([("P", "a", "1"), ("P", "A", "2"), ("A", "x", "3"), ("a ", "y", "4")], "P", "1"),
     "expected": SONUC([("A", 1, "2"), ("a", 1, "1"), ("x", 2, "6")])},
    {"id": "item-case-mismatch", "case": "invalid", "covers": ["exact-equality"], "oracle": "sozlesme",
     "input": BX([("P", "a", "1"), ("P", "A", "2"), ("A", "x", "3"), ("a ", "y", "4")], "p", "1")},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": BX([("P", "A", "0.40"), ("P", "B", "4.000"), ("P", "C", "002.4")], "P", "02.50"),
     "expected": SONUC([("A", 1, "1"), ("B", 1, "10"), ("C", 1, "6")])},
    {"id": "fixed-name-columns", "case": "edge", "covers": ["fixed-name-columns"], "oracle": "fixed-name-columns",
     "input": BX([("P", "A", "3"), ("A", "B", "2")], "P", "1", sutunlar=["component", "level", "total_quantity"],
                 ust="component", alt="level", mik="total_quantity"),
     "expected": SONUC([("A", 1, "3"), ("B", 2, "6")])},
    {"id": "unreachable-zero-quantity", "case": "invalid", "covers": ["unreachable-rows"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("X", "Y", "0")], "P", "1")},
    {"id": "unreachable-empty-cell", "case": "invalid", "covers": ["unreachable-rows"], "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("", "Y", "1")], "P", "1")},
    # geçersiz
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": BX([("P", "A", "1")], "P", "1", alt="ust")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": BX([("P", "A", "1")], "P", "1", mik="adet")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": BX([("P", "A", "1"), ("A", "B")], "P", "1")},
    {"id": "quantity-number", "case": "invalid", "oracle": "sozlesme",
     "input": {**BX([("P", "A", "1")], "P", "1"), "quantity": 1}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**BX([("P", "A", "1")], "P", "1"), "levels": "all"}},
]
