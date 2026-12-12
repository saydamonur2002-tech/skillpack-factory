from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "lot-genealogy-trace"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Trace all downstream and/or upstream lots of one lot through parent-child links in the shared table, "
            "with the shortest link depth. Use it for traceability and recall scope reports.")
GOVDE = (
    "Girdi→çıktı lot bağlantılarından verilen bir lotun ileri (türeyen) ve/veya geri (kaynak) bütün lotlarını "
    "bulur. Bir satır = `parent` lotu `child` lotunun üretiminde kullanıldı.\n\n"
    "Girdi: `table`, `parent_column`, `child_column` (iki ad farklı), `lot` (metin) ve `direction` (`forward`, "
    "`backward` ya da `both`); başka alan yoktur.\n\n"
    "- Lot hücreleri boş olamaz; lot eşitliği birebir dizgi eşitliğidir. Tekrar eden bağlar bir kez sayılır.\n"
    "- `lot` tabloda (iki sütundan birinde) bulunmalıdır; yoksa girdi geçersizdir.\n"
    "- `forward`: parent→child yönünde ulaşılan lotlar; `backward`: child→parent yönünde ulaşılan lotlar; `both`: "
    "ikisi ayrı ayrı.\n"
    "- Derinlik: o yönde verilen lottan en kısa bağ sayısı (1'den başlar). Döngüler sonsuz dolaşmaz; verilen lotun "
    "kendisi sonuca girmez.\n"
    "- Çıkış sütunları sabittir: `lot`, `direction` (`forward` ya da `backward`), `depth` (ondalıksız tam sayı "
    "metni). Satırlar `direction` sonra `depth` (sayısal artan) sonra `lot` (Unicode kod noktası) sırasıyla. "
    "Ulaşılan lot yoksa satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Kurala uymayan tek bir hücre "
    "bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "parent_column", "child_column", "lot", "direction"],
    "description": "Bağ tablosu, girdi ve çıktı lot sütunlarının adları, izlenecek lot ve yön.",
    "properties": {
        "table": TABLO, "parent_column": SUTUN_ADI, "child_column": SUTUN_ADI, "lot": {"type": "string"},
        "direction": {"enum": ["forward", "backward", "both"]},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["backward", "both", "forward"]
SINIRLAR = ["depth-two-digits", "lot-presence", "no-reach"]
UCLAR = ["codepoint-order", "cycle", "diamond", "duplicate-links", "exact-equality", "self-loop"]
KAPSAM = {
    "forward": "Süt ve maya lotlarından yoğurt, kap ve palet lotlarına ileri izleme; derinlik 1–3.",
    "backward": "Paletten hammaddelere geri izleme; aynı derinlikte lotlar kod noktası sırasıyla.",
    "both": "İki yön ayrı satırlarla; `backward` satırları `forward`'dan önce (kod noktası b < f).",
    "depth-two-digits": "11 bağlık zincir: derinlik sayısal sıralanır (9 < 10 < 11), metin sırası değil.",
    "no-reach": "Lot tabloda var ama o yönde bağ yok: satırsız sonuç.",
    "lot-presence": "Lot yalnız girdi ya da yalnız çıktı sütununda bulunabilir; tabloda olmayan lot ve satırsız "
                    "tablo INVALID_INPUT.",
    "cycle": "A→B→C→A döngüsü sonsuz dolaşmaz; verilen lot sonuca girmez; aynı lot iki yönde ayrı satırdır.",
    "diamond": "İki yoldan ulaşılan lot bir kez, en kısa derinlikle yazılır.",
    "duplicate-links": "Tekrar eden bağ satırları bir kez sayılır.",
    "exact-equality": "`L1`, `l1` ve `L1 ` ayrı lotlardır; `lot` alanı da birebir aranır.",
    "self-loop": "Kendine bağlı lot (B→B) sonuca bir kez girer; verilen lot kendi döngüsüyle sonuca girmez.",
    "codepoint-order": "Aynı derinlikte lotlar kod noktasıyla: `B` < `Z` < `a10` < `a9` < `b` < `Ç`.",
}
ORNEK_GECERLI = "forward"
ORNEK_GECERSIZ = "lot-not-in-table"
OGRETI = ("Bağ tablosu yönlü bir çizgedir: parent→child. İleri izleme çocuklara, geri izleme ebeveynlere doğru "
          "genişlik öncelikli yürür; her lot ilk ulaşıldığı en kısa derinlikle bir kez yazılır, verilen lot yazılmaz. "
          "Satırlar yön, sayısal derinlik ve lot adına göre dizilir. Tabloda olmayan lot ya da boş lot hücresi "
          "bütün girdiyi reddeder.")
KAYNAK = ("İzlenebilirlik tanımı: bir adım ileri, bir adım geri lot izleme (ör. AB 178/2002 Madde 18'deki "
          "izlenebilirlik ilkesi); derinlik çizgede en kısa yol uzunluğudur. Beklenen satırlar beceri koşusundan önce "
          "elle, çizge katman katman yürünerek bulundu; kod noktaları onaltılık yazıldı. Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: verilen lottan o yönde katman katman (derinlik 1, 2, …) yüründü; bir lot ilk göründüğü katmanda
yazıldı. Sıra: direction (`backward` < `forward`, kod noktası 62 < 66), depth sayısal, lot kod noktası.
Sütunlar her vektörde girdi, cikti; sonuç sütunları lot, direction, depth.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; depth baştaki sıfırsız (`1`, `10`).
- "`direction` sırasıyla" kod noktası artan anlamında alındı: `both` sonucunda `backward` satırları önce gelir.
- Kendine bağ (parent = child) sözleşmede yasaklanmadığı için geçerli bir döngü sayıldı.
- Boş lot hücresi, izlenen lotla ilgisiz bir satırda olsa da INVALID_INPUT'tur. Diğer sütunlar denetlenmez.
- Satırsız tabloda hiçbir lot bulunamaz; bu yüzden satırsız tablo her `lot` için INVALID_INPUT'tur.

## Örnek çizge (forward, backward, both, diamond, no-reach)
Bağlar: SUT-01→YOG-100, MAYA-7→YOG-100, SUT-02→YOG-101, MAYA-7→YOG-101, YOG-100→KAP-500, YOG-100→KAP-501,
YOG-101→KAP-501, KAP-500→PAL-9, KAP-501→PAL-9.

## forward
MAYA-7 ileri: 1: YOG-100, YOG-101. 2: KAP-500 (YOG-100'den), KAP-501 (iki yoldan, bir kez). 3: PAL-9 (iki
yoldan, bir kez). Satırlar: YOG-100/1, YOG-101/1, KAP-500/2, KAP-501/2, PAL-9/3.

## backward
PAL-9 geri: 1: KAP-500, KAP-501. 2: YOG-100, YOG-101. 3: MAYA-7, SUT-01, SUT-02 (M 4D < S 53; SUT-01 < SUT-02).
MAYA-7 iki yoldan, bir kez.

## both
YOG-100: geri 1: MAYA-7, SUT-01. İleri 1: KAP-500, KAP-501; 2: PAL-9.
Sıra: MAYA-7/backward/1, SUT-01/backward/1, KAP-500/forward/1, KAP-501/forward/1, PAL-9/forward/2.

## diamond
Bağlar A→B, B→C, C→D, A→D, B→D. A ileri: D hem 1 (A→D) hem 2, 3 bağla ulaşılır → en kısa 1.
1: B, D. 2: C. Satırlar B/1, D/1, C/2. D geri: 1: A, B, C; (A ayrıca 2 ve 3'te) → A/1, B/1, C/1.

## no-reach
Örnek çizgede PAL-9 ileri: çocuğu yok → rows []. SUT-01 geri: ebeveyni yok → rows [].

## lot-presence
Örnek çizgede SUT-02 yalnız girdi sütununda: ileri 1: YOG-101; 2: KAP-501; 3: PAL-9. KAP-500 hem çıktı hem
girdi sütununda (both): geri 1: YOG-100, 2: MAYA-7, SUT-01; ileri 1: PAL-9.
Geçersiz: `LOT-X` tabloda yok; satırsız tablo; boş `lot` alanı.

## depth-two-digits
Zincir M→L→K→J→I→H→G→F→E→D→C→B (11 bağ). M ileri: L/1, K/2, J/3, I/4, H/5, G/6, F/7, E/8, D/9, C/10, B/11.
Metin sırasıyla derinlik `1`, `10`, `11`, `2` … olurdu; lot adına göre B önce gelirdi; beklenen ikisi de değil.
B geri: C/1 … L/10, M/11.

## cycle
Bağlar A→B, B→C, C→A, C→D. A ileri: B/1, C/2, D/3 (C→A A'ya döner, A yazılmaz). A geri: C/1 (C→A), B/2 (B→C).
A both: C/backward/1, B/backward/2, B/forward/1, C/forward/2, D/forward/3.

## self-loop
Bağlar A→B, B→B, B→C. A ileri: B/1, C/2 (B→B yeni lot vermez). B both: geri 1: A (B kendi ebeveyni ama verilen
lot yazılmaz); ileri 1: C. Satırlar A/backward/1, C/forward/1.

## duplicate-links
Bağlar A→B, A→B, B→C, B→C, A→B. C geri: B/1, A/2 (her lot bir kez).

## exact-equality
Bağlar R→`L1`, `l1`→X, `L1 `→Y. R ileri: yalnız `L1`/1 (`L1`'in çocuğu yok; `l1` ve `L1 ` başka lotlar).
`l1` ileri: X/1. `r` tabloda yok → INVALID_INPUT.

## codepoint-order
R→b, R→B, R→Ç, R→Z, R→a10, R→a9 (hepsi derinlik 1). Kod noktaları: B 42, Z 5A, a10 (61 31) < a9 (61 39),
b 62, Ç C7. Sıra: B, Z, a10, a9, b, Ç.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
S2 = ["girdi", "cikti"]


def IZ(baglar, lot, yon, sutunlar=S2, ebeveyn="girdi", cocuk="cikti"):
    return {"table": T(sutunlar, [list(b) for b in baglar]), "parent_column": ebeveyn, "child_column": cocuk,
            "lot": lot, "direction": yon}


def SONUC(satirlar):
    return {"table": T(["lot", "direction", "depth"], [[lot, yon, str(d)] for lot, yon, d in satirlar])}


F, B = "forward", "backward"
CIZGE = [("SUT-01", "YOG-100"), ("MAYA-7", "YOG-100"), ("SUT-02", "YOG-101"), ("MAYA-7", "YOG-101"),
         ("YOG-100", "KAP-500"), ("YOG-100", "KAP-501"), ("YOG-101", "KAP-501"), ("KAP-500", "PAL-9"),
         ("KAP-501", "PAL-9")]
ZINCIR = [(chr(ord("M") - i), chr(ord("M") - i - 1)) for i in range(11)]  # M→L, L→K, …, C→B
ELMAS = [("A", "B"), ("B", "C"), ("C", "D"), ("A", "D"), ("B", "D")]
DONGU = [("A", "B"), ("B", "C"), ("C", "A"), ("C", "D")]
VEKTORLER = [
    {"id": "forward", "case": "typical", "covers": ["diamond", "forward"], "oracle": "forward",
     "input": IZ(CIZGE, "MAYA-7", F),
     "expected": SONUC([("YOG-100", F, 1), ("YOG-101", F, 1), ("KAP-500", F, 2), ("KAP-501", F, 2),
                        ("PAL-9", F, 3)])},
    {"id": "backward", "case": "typical", "covers": ["backward", "diamond"], "oracle": "backward",
     "input": IZ(CIZGE, "PAL-9", B),
     "expected": SONUC([("KAP-500", B, 1), ("KAP-501", B, 1), ("YOG-100", B, 2), ("YOG-101", B, 2),
                        ("MAYA-7", B, 3), ("SUT-01", B, 3), ("SUT-02", B, 3)])},
    {"id": "both", "case": "typical", "covers": ["both"], "oracle": "both",
     "input": IZ(CIZGE, "YOG-100", "both"),
     "expected": SONUC([("MAYA-7", B, 1), ("SUT-01", B, 1), ("KAP-500", F, 1), ("KAP-501", F, 1),
                        ("PAL-9", F, 2)])},
    # sınırlar
    {"id": "depth-two-digits", "case": "boundary", "covers": ["depth-two-digits", "forward"],
     "oracle": "depth-two-digits",
     "input": IZ(ZINCIR, "M", F),
     "expected": SONUC([(chr(ord("L") - i), F, i + 1) for i in range(11)])},
    {"id": "depth-two-digits-backward", "case": "boundary", "covers": ["backward", "depth-two-digits"],
     "oracle": "depth-two-digits",
     "input": IZ(ZINCIR, "B", B),
     "expected": SONUC([(chr(ord("C") + i), B, i + 1) for i in range(11)])},
    {"id": "no-reach-forward", "case": "boundary", "covers": ["no-reach"], "oracle": "no-reach",
     "input": IZ(CIZGE, "PAL-9", F), "expected": SONUC([])},
    {"id": "no-reach-backward", "case": "boundary", "covers": ["no-reach"], "oracle": "no-reach",
     "input": IZ(CIZGE, "SUT-01", B), "expected": SONUC([])},
    {"id": "lot-only-parent", "case": "boundary", "covers": ["lot-presence"], "oracle": "lot-presence",
     "input": IZ(CIZGE, "SUT-02", F),
     "expected": SONUC([("YOG-101", F, 1), ("KAP-501", F, 2), ("PAL-9", F, 3)])},
    {"id": "lot-both-columns", "case": "boundary", "covers": ["both", "lot-presence"], "oracle": "lot-presence",
     "input": IZ(CIZGE, "KAP-500", "both"),
     "expected": SONUC([("YOG-100", B, 1), ("MAYA-7", B, 2), ("SUT-01", B, 2), ("PAL-9", F, 1)])},
    {"id": "lot-not-in-table", "case": "invalid", "covers": ["lot-presence"], "oracle": "sozlesme",
     "input": IZ(CIZGE, "LOT-X", "both")},
    {"id": "no-rows", "case": "invalid", "covers": ["lot-presence"], "oracle": "sozlesme",
     "input": IZ([], "A", F)},
    {"id": "empty-lot-field", "case": "invalid", "covers": ["lot-presence"], "oracle": "sozlesme",
     "input": IZ(CIZGE, "", F)},
    # uçlar
    {"id": "diamond", "case": "edge", "covers": ["diamond"], "oracle": "diamond",
     "input": IZ(ELMAS, "A", F), "expected": SONUC([("B", F, 1), ("D", F, 1), ("C", F, 2)])},
    {"id": "diamond-backward", "case": "edge", "covers": ["diamond"], "oracle": "diamond",
     "input": IZ(ELMAS, "D", B), "expected": SONUC([("A", B, 1), ("B", B, 1), ("C", B, 1)])},
    {"id": "cycle-forward", "case": "edge", "covers": ["cycle"], "oracle": "cycle",
     "input": IZ(DONGU, "A", F), "expected": SONUC([("B", F, 1), ("C", F, 2), ("D", F, 3)])},
    {"id": "cycle-backward", "case": "edge", "covers": ["cycle"], "oracle": "cycle",
     "input": IZ(DONGU, "A", B), "expected": SONUC([("C", B, 1), ("B", B, 2)])},
    {"id": "cycle-both", "case": "edge", "covers": ["both", "cycle"], "oracle": "cycle",
     "input": IZ(DONGU, "A", "both"),
     "expected": SONUC([("C", B, 1), ("B", B, 2), ("B", F, 1), ("C", F, 2), ("D", F, 3)])},
    {"id": "self-loop", "case": "edge", "covers": ["self-loop"], "oracle": "self-loop",
     "input": IZ([("A", "B"), ("B", "B"), ("B", "C")], "A", F), "expected": SONUC([("B", F, 1), ("C", F, 2)])},
    {"id": "self-loop-given-lot", "case": "edge", "covers": ["self-loop"], "oracle": "self-loop",
     "input": IZ([("A", "B"), ("B", "B"), ("B", "C")], "B", "both"),
     "expected": SONUC([("A", B, 1), ("C", F, 1)])},
    {"id": "duplicate-links", "case": "edge", "covers": ["duplicate-links"], "oracle": "duplicate-links",
     "input": IZ([("A", "B"), ("A", "B"), ("B", "C"), ("B", "C"), ("A", "B")], "C", B),
     "expected": SONUC([("B", B, 1), ("A", B, 2)])},
    {"id": "exact-equality", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": IZ([("R", "L1"), ("l1", "X"), ("L1 ", "Y")], "R", F), "expected": SONUC([("L1", F, 1)])},
    {"id": "exact-equality-lowercase", "case": "edge", "covers": ["exact-equality"], "oracle": "exact-equality",
     "input": IZ([("R", "L1"), ("l1", "X"), ("L1 ", "Y")], "l1", F), "expected": SONUC([("X", F, 1)])},
    {"id": "lot-case-mismatch", "case": "invalid", "covers": ["exact-equality"], "oracle": "sozlesme",
     "input": IZ([("R", "L1"), ("l1", "X"), ("L1 ", "Y")], "r", F)},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order"], "oracle": "codepoint-order",
     "input": IZ([("R", "b"), ("R", "B"), ("R", "Ç"), ("R", "Z"), ("R", "a10"), ("R", "a9")], "R", F),
     "expected": SONUC([("B", F, 1), ("Z", F, 1), ("a10", F, 1), ("a9", F, 1), ("b", F, 1), ("Ç", F, 1)])},
    # geçersiz
    {"id": "empty-lot-cell", "case": "invalid", "oracle": "sozlesme",
     "input": IZ([("A", "B"), ("", "C")], "A", F)},
    {"id": "empty-child-cell", "case": "invalid", "oracle": "sozlesme",
     "input": IZ([("A", "B"), ("X", "")], "A", F)},
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme",
     "input": IZ([("A", "B")], "A", F, cocuk="girdi")},
    {"id": "unknown-parent-column", "case": "invalid", "oracle": "sozlesme",
     "input": IZ([("A", "B")], "A", F, ebeveyn="kaynak")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": IZ([("A", "B"), ("B",)], "A", F)},
    {"id": "bad-direction", "case": "invalid", "oracle": "sozlesme", "input": IZ([("A", "B")], "A", "up")},
    {"id": "lot-not-string", "case": "invalid", "oracle": "sozlesme", "input": {**IZ([("1", "2")], "1", F), "lot": 1}},
    {"id": "missing-direction", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in IZ([("A", "B")], "A", F).items() if k != "direction"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**IZ([("A", "B")], "A", F), "depth": "2"}},
]
