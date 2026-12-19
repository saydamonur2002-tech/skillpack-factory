from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "nps-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute Net Promoter Score per group from 0-10 survey answers in the shared table: response count, "
            "promoter, passive and detractor percentages and exact NPS, rounded half-up. Use it for NPS reports.")
GOVDE = (
    "Satırları tek tek yanıtlar olan ortak tabloda, 0–10 puanlarından grup başına yanıt sayısını, destekçi, pasif "
    "ve kötüleyen yüzdelerini ve Net Promoter Score (NPS) değerini hesaplar. Bir satır = bir yanıt.\n\n"
    "Girdi: `table`, `score_column`, `group_column` (isteğe bağlı; yoksa bütün tablo tek gruptur), `decimals` "
    "(0–8 JSON tam sayısı; `2.0`, `\"2\"`, `true` geçersiz; satır olmasa da doğrulanır), `count_column`, "
    "`promoter_column`, `passive_column`, `detractor_column`, `nps_column`; başka alan yoktur.\n\n"
    "- Puan hücresi tam olarak `0`, `1`, … `10` dizgilerinden biridir; başka her değer geçersizdir (`07`, "
    "`7.0`, `-0`, `11`, `\"\"`, `\" 7\"`, `yedi`).\n"
    "- Sınıflar: destekçi 9–10, pasif 7–8, kötüleyen 0–6; her yanıt tam bir sınıfa düşer.\n"
    "- Grup başına c yanıt sayısı, P, A, D destekçi, pasif ve kötüleyen sayıları. Yüzdeler 100·P/c, 100·A/c, "
    "100·D/c; NPS = 100·(P − D)/c. Hepsi kesin kesirdir ve `decimals` kesir basamağına `half_up` ile (tam "
    "yarıda sıfırdan uzağa, negatifte de: `-37.5` → `-38`) yuvarlanır.\n"
    "- NPS yuvarlanmış yüzdelerin farkından değil kesin değerden hesaplanır; yazılan NPS yazılan iki yüzdenin "
    "farkından ayrılabilir. Üç yüzdenin yazılı toplamı 100'den sapabilir; düzeltme yapılmaz.\n"
    "- Değerler her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır "
    "yazılmaz (kesin NPS −0.4, `decimals` 0 → `0`). `count_column` ondalıksız tam sayı metnidir.\n"
    "- Grup değeri birebir dizgi eşitliğiyle, harf duyarlı, kırpmasız karşılaştırılır; yalnız boşluktan oluşan "
    "değer ayrı bir gruptur; boş hücre (`\"\"`) geçersizdir.\n"
    "- Çıkış yeni tablodur; sütunlar sırasıyla `group_column` (verilmişse), `count_column`, `promoter_column`, "
    "`passive_column`, `detractor_column`, `nps_column`. Çıkış adları boş değil ve birbirinden farklıdır; "
    "`group_column` bunlardan biriyle aynıysa girdi geçersizdir. Çıkış adlarının girdi tablosunda bulunması "
    "sorun değildir.\n"
    "- Gruplar girdide ilk görüldükleri sırayla yazılır (sıralama yapılmaz); grup yoksa tek satır. Satırsız "
    "tablo satırsız sonuç verir (`group_column` varsa altı, yoksa beş sütun).\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşleşir (harf duyarlı, kırpma yok; `\" \"` boş "
    "sayılmaz). `score_column` ve `group_column` tabloda vardır ve birbirinden farklıdır; adı geçmeyen sütunlar "
    "denetlenmez. Her satır başlık genişliğindedir. Sonuç 32 tam basamağı aşarsa girdi geçersizdir. Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: güven aralığı, ağırlıklı yanıt ve anlamlılık. Sonuç bilimsel ya da resmî bir sonuç, karar veya "
    "tavsiye değildir. \"Net Promoter\" adı hak sahiplerinin ticari markasıdır; beceri yalnız hesap tanımını "
    "uygular.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "score_column", "decimals", "count_column", "promoter_column", "passive_column",
                 "detractor_column", "nps_column"],
    "description": "Yanıt tablosu, puan sütunu, isteğe bağlı grup sütunu, kesir basamağı ve beş çıkış sütun adı.",
    "properties": {
        "table": TABLO, "score_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "count_column": SUTUN_ADI, "promoter_column": SUTUN_ADI, "passive_column": SUTUN_ADI,
        "detractor_column": SUTUN_ADI, "nps_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "ungrouped"]
SINIRLAR = ["class-boundaries", "decimals-range", "no-rows", "nps-extremes", "score-range"]
UCLAR = ["exact-group-equality", "exact-nps", "first-seen-order", "half-up-tie", "negative-zero", "output-names",
         "score-forms", "unchecked-columns"]
KAPSAM = {
    "ungrouped": "Grup sütunu yok: bütün tablo tek satır (sözleşme Örnek 1).",
    "grouped": "Grup sütunuyla iki şube, ilk görülme sırası (sözleşme Örnek 2).",
    "score-range": "Uç puanlar `0` ve `10` geçerli; hemen dışı `-1` ve `11` INVALID_INPUT.",
    "class-boundaries": "6 kötüleyen, 7 pasif, 8 pasif, 9 destekçi; 0–10 her puan bir kez.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT, satırsız tabloda da; "
                      "`\"2\"` INVALID_INPUT.",
    "no-rows": "Satırsız tablo: grupsuz beş, gruplu altı sütun, `rows` boş; puan sütunu yine tabloda olmalı.",
    "nps-extremes": "Hepsi destekçi `100.0`, hepsi kötüleyen `-100.0`, hepsi pasif `0.0`.",
    "exact-nps": "NPS kesin değerden: yazılı yüzdelerin farkından ayrılır (−16.67 → `-17`, −45.4545… → "
                 "`-45.45`).",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 12.5 → `13`, −37.5 → `-38`, 6.25 → `6.3`, −6.25 → `-6.3`, "
                   "99.5 → `100`, −0.5 → `-1`.",
    "negative-zero": "Kesin NPS −100/201 = −0.4975… `decimals` 0 ile `0` yazılır, `-0` değil; tam yarı −0.5 "
                     "`-1`.",
    "exact-group-equality": "`Sube-A`, `sube-a`, `Sube-A ` ve `\" \"` ayrı gruplardır; boş grup hücresi "
                            "INVALID_INPUT.",
    "first-seen-order": "Gruplar ilk görüldükleri sırayla (`Ç`, `B`, `a`, `Z`), kod noktasına göre sıralanmaz.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş ve metin hücreleri denetlenmez.",
    "output-names": "Çıkış adı girdi tablosunda bulunabilir (puan sütunuyla aynı ad dahil); yalnız boşluktan "
                    "oluşan adlar geçerli; yinelenen çıkış adı ve çıkış adıyla aynı `group_column` "
                    "INVALID_INPUT.",
    "score-forms": "`07`, `7.0`, `-0`, `\" 7\"` ve boş hücre puan değildir: INVALID_INPUT.",
}
ORNEK_GECERLI = "grouped-example"
ORNEK_GECERSIZ = "score-eleven"
OGRETI = ("Her yanıt puanına göre destekçi (9–10), pasif (7–8) ya da kötüleyen (0–6) sayılır. Grup başına üç "
          "yüzde ve NPS = 100·(P − D)/c kesin kesir olarak hesaplanır ve yalnız yazarken `half_up` ile bir kez "
          "yuvarlanır; NPS yuvarlanmış yüzdelerin farkı değildir. Puan hücresi yalnız `0`–`10` tam dizgileridir.")
KAYNAK = ("NPS tanımı: Reichheld, F. F. (2003), \"The One Number You Need to Grow\", Harvard Business Review "
          "(atıf bellekten, doğrulanmadı): destekçi 9–10, pasif 7–8, kötüleyen 0–6, NPS = destekçi yüzdesi − "
          "kötüleyen yüzdesi. Beklenen sonuçlar beceri koşusundan önce elle sayılıp bölündü; yalnız aritmetik "
          "denetimi için ayrı bir kesin kesir hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her grupta puanlar sayılır (c, P destekçi 9–10, A pasif 7–8, D kötüleyen 0–6), yüzdeler 100·P/c,
100·A/c, 100·D/c ve NPS = 100·(P − D)/c kesin kesir olarak bulunur, sonra `decimals` basamağında kalan kısım yarıyla
karşılaştırılarak `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır. Çıkış adları aksi yazılmadıkça yanit,
destekci_yuzde, pasif_yuzde, kotuleyen_yuzde, nps; satırlar "grup: c, destekçi, pasif, kötüleyen, NPS" sırasıyla.

Varsayımlar ve sınanmayan noktalar:
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- "Sonuç 32 tam basamağı aşarsa" kuralı yüzdeler ve NPS ≤ 100 olduğundan bir yüzde için ulaşılamaz; yanıt sayısı
  için 10^32 satır gerekir. Bu yüzden vektörü yoktur.
- `decimals` için `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` değeri `2` olur ve girdi geçerli
  hâle gelir; bu kural vektörle sınanmaz. `"2"` sınanır.

## ungrouped-example
Sözleşme Örnek 1, `decimals` 1. Puanlar 10, 9, 8, 7, 6, 3, 10, 9, 9, 2: c = 10; P = 5 (10, 9, 10, 9, 9); A = 2 (8, 7);
D = 3 (6, 3, 2). 500/10 = 50 → 50.0; 200/10 = 20.0; 300/10 = 30.0; NPS = 100·2/10 = 20.0.

## grouped-example
Sözleşme Örnek 2, `decimals` 0. Sube-B ilk satırda. Sube-B: 9, 7, 8, 7, 3, 6 → c = 6, P = 1, A = 3, D = 2;
100/6 = 16.666… → 17; 300/6 = 50; 200/6 = 33.333… → 33; NPS = −100/6 = −16.666… → −17 (yazılı fark 17 − 33 = −16
olurdu). Sube-A: 10, 10, 9, 6 → c = 4, P = 3, A = 0, D = 1 → 75, 0, 25, NPS 200/4 = 50.

## score-range
`decimals` 0. Puanlar 0, 10, 0, 10, 10: c = 5, P = 3, A = 0, D = 2 → 300/5 = 60, 0, 200/5 = 40, NPS 100/5 = 20.
`11` ve `-1` puan dizgisi değildir → INVALID_INPUT.

## class-boundaries
Gruplu, `decimals` 0, her grupta tek yanıt: g6 (6): 1, 0, 0, 100, −100. g7 (7): 1, 0, 100, 0, 0. g8 (8): 1, 0, 100,
0, 0. g9 (9): 1, 100, 0, 0, 100.
Grupsuz, `decimals` 2, puanlar 0–10 birer kez: c = 11, P = 2 (9, 10), A = 2 (7, 8), D = 7 (0–6).
200/11 = 18.1818… → 18.18 (üçüncü basamak 1); 700/11 = 63.6363… → 63.64 (üçüncü basamak 6);
NPS = −500/11 = −45.4545… → −45.45 (üçüncü basamak 4). Yazılı fark 18.18 − 63.64 = −45.46 olurdu.

## decimals-range
`decimals` 8, c = 7: puanlar 9, 10, 9, 7, 8, 6, 0 → P = 3, A = 2, D = 2.
300/7 = 42.857142857… → 8 basamak 42.85714285, dokuzuncu 7 → 42.85714286.
200/7 = 28.571428571… → 28.57142857, dokuzuncu 1 → 28.57142857.
NPS 100/7 = 14.285714285… → 14.28571428, dokuzuncu 5 ve ardı 714… (yarının üstü) → 14.28571429.
`decimals` 0 yazımı (noktasız) diğer bölümlerde. 9 ve −1 aralık dışı (satırsız tabloda da); `"2"` metin →
INVALID_INPUT.

## no-rows
Grupsuz: columns [puan], rows [] → [yanit, destekci_yuzde, pasif_yuzde, kotuleyen_yuzde, nps], rows [].
Gruplu (sözleşme Örnek 4): columns [sube, puan] → [sube, yanit, …, nps], rows []. Satırsız tabloda `puan` sütunu
yoksa INVALID_INPUT.

## nps-extremes
Gruplu, `decimals` 1, satırlar araya karışık. D: 9, 10, 10 → c = 3, 100.0, 0.0, 0.0, NPS 100.0. K: 0, 6, 3, 5 →
c = 4, 0.0, 0.0, 100.0, NPS −100.0. P: 7, 8 → c = 2, 0.0, 100.0, 0.0, NPS 0.0. Sıra D, K, P.

## half-up-tie
Sözleşme Örnek 3, `decimals` 0: 9, 7, 8, 7, 6, 4, 3, 2 → c = 8, P = 1, A = 3, D = 4; 100/8 = 12.5 → 13;
300/8 = 37.5 → 38; 400/8 = 50; NPS −300/8 = −37.5 → −38 (yazılı fark 13 − 50 = −37 olurdu).
`decimals` 1, c = 16: bir 9, on üç pasif (yedi 7, altı 8), iki kötüleyen (6, 0): 100/16 = 6.25 → 6.3;
1300/16 = 81.25 → 81.3; 200/16 = 12.5 → 12.5; NPS −100/16 = −6.25 → −6.3.

## negative-zero
`decimals` 0. c = 200: bir 6, yüz doksan dokuz 7: P = 0, A = 199, D = 1 → 0; 19900/200 = 99.5 → 100 (tam yarı);
100/200 = 0.5 → 1; NPS −100/200 = −0.5 → tam yarı, sıfırdan uzağa → −1. Yazılı toplam 101, düzeltilmez.
c = 201: bir 6, iki yüz 7: 0; 20000/201 = 99.502… → 100; 100/201 = 0.4975… → 0; NPS −100/201 = −0.4975… → −0 →
`0` (negatif sıfır yazılmaz).

## exact-group-equality
`decimals` 0. Satırlar (Sube-A, 10), (sube-a, 3), (Sube-A␠, 8), (␠, 9), (Sube-A, 6), (sube-a, 9).
Sube-A: 10, 6 → c = 2, P = 1, D = 1 → 50, 0, 50, NPS 0. sube-a: 3, 9 → 50, 0, 50, 0. "Sube-A " (sonda boşluk): 8 →
1, 0, 100, 0, 0. " " (yalnız boşluk): 9 → 1, 100, 0, 0, 100. Sıra ilk görülme. Boş grup hücresi → INVALID_INPUT.

## first-seen-order
`decimals` 0. Satırlar (Ç, 9), (B, 0), (a, 7), (B, 10), (Ç, 9), (a, 2), (Z, 8). Ç: 9, 9 → 2, 100, 0, 0, 100.
B: 0, 10 → 2, 50, 0, 50, 0. a: 7, 2 → 2, 0, 50, 50, −50. Z: 8 → 1, 0, 100, 0, 0. Sıra Ç, B, a, Z (kod noktası
sırası B, Z, a, Ç olurdu).

## unchecked-columns
`decimals` 0. Sütunlar kod, puan, not; kod ve not hücreleri boş ya da serbest metin. Puanlar 9, 6, 7: c = 3,
P = A = D = 1 → 100/3 = 33.33… → 33 (üçü de); NPS 0. Yazılı toplam 99, düzeltilmez.

## output-names
Tabloda `yanit` ve `nps` sütunları da var (serbest metin): puanlar 10, 2 → c = 2, 50, 0, 50, NPS 0; çıkış adları
aynen yanit, …, nps.
`nps_column` = `puan` (puan sütunuyla aynı ad, sözleşmeye göre çıkış adlarının girdi tablosunda bulunması sorun
değil): 9, 9, 7, 0 → c = 4, P = 2, A = 1, D = 1 → 50, 25, 25, NPS 25; çıkış sütunları yanit, destekci_yuzde,
pasif_yuzde, kotuleyen_yuzde, puan.
Yalnız boşluklu adlar, `decimals` 1: tablo [␠␠ (grup), ␠ (puan)], `count_column` ␠␠␠. g: 10, 6 → 2, 50.0, 0.0,
50.0, 0.0. h: 8 → 1, 0.0, 100.0, 0.0, 0.0. Çıkış [␠␠, ␠␠␠, destekci_yuzde, pasif_yuzde, kotuleyen_yuzde, nps].
`nps_column` = `count_column` ve `group_column` = `yanit` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CIKIS = ["yanit", "destekci_yuzde", "pasif_yuzde", "kotuleyen_yuzde", "nps"]
ADLAR = dict(zip(["count_column", "promoter_column", "passive_column", "detractor_column", "nps_column"], CIKIS))


def NPS(tablo, ondalik=0, grup=None, puan="puan", **adlar):
    girdi = {"table": tablo, "score_column": puan, "decimals": ondalik, **ADLAR, **adlar}
    if grup is not None:
        girdi["group_column"] = grup
    return girdi


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def PUAN(puanlar):
    return T(["puan"], [[p] for p in puanlar])


def GRUPLU(ciftler, sutunlar=("sube", "puan")):
    return T(list(sutunlar), [list(c) for c in ciftler])


ORN1 = ["10", "9", "8", "7", "6", "3", "10", "9", "9", "2"]
ORN2 = [["KT-11", "Sube-B", "9"], ["KT-12", "Sube-A", "10"], ["KT-13", "Sube-B", "7"], ["KT-14", "Sube-B", "8"],
        ["KT-16", "Sube-A", "10"], ["KT-17", "Sube-B", "7"], ["KT-18", "Sube-A", "9"], ["KT-19", "Sube-B", "3"],
        ["KT-21", "Sube-A", "6"], ["KT-22", "Sube-B", "6"]]
ORN3 = ["9", "7", "8", "7", "6", "4", "3", "2"]
YARIM16 = ["9"] + ["7"] * 7 + ["8"] * 6 + ["6", "0"]
IKIYUZ = ["6"] + ["7"] * 199
IKIYUZBIR = ["6"] + ["7"] * 200
GR = ["sube"] + CIKIS
TEK = [["Sube-A", "9"], ["Sube-A", "7"]]

VEKTORLER = [
    {"id": "ungrouped-example", "case": "typical", "covers": ["ungrouped"], "oracle": "ungrouped-example",
     "input": NPS(T(["kod", "puan"], [[f"KT-{i}", p] for i, p in zip([1, 2, 3, 4, 6, 7, 8, 9, 11, 12], ORN1)]), 1),
     "expected": SONUC(CIKIS, [["10", "50.0", "20.0", "30.0", "20.0"]])},
    {"id": "grouped-example", "case": "typical", "covers": ["exact-nps", "first-seen-order", "grouped"],
     "oracle": "grouped-example", "input": NPS(T(["kod", "sube", "puan"], ORN2), 0, "sube"),
     "expected": SONUC(GR, [["Sube-B", "6", "17", "50", "33", "-17"], ["Sube-A", "4", "75", "0", "25", "50"]])},
    # sınırlar
    {"id": "score-range-ends", "case": "boundary", "covers": ["score-range"], "oracle": "score-range",
     "input": NPS(PUAN(["0", "10", "0", "10", "10"])),
     "expected": SONUC(CIKIS, [["5", "60", "0", "40", "20"]])},
    {"id": "score-eleven", "case": "invalid", "covers": ["score-range"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9", "11"]))},
    {"id": "score-minus-one", "case": "invalid", "covers": ["score-range"], "oracle": "sozlesme",
     "input": NPS(PUAN(["0", "-1"]))},
    {"id": "class-boundaries-grouped", "case": "boundary", "covers": ["class-boundaries", "grouped",
                                                                      "nps-extremes"],
     "oracle": "class-boundaries",
     "input": NPS(GRUPLU([("g6", "6"), ("g7", "7"), ("g8", "8"), ("g9", "9")], ("sinif", "puan")), 0, "sinif"),
     "expected": SONUC(["sinif"] + CIKIS, [["g6", "1", "0", "0", "100", "-100"], ["g7", "1", "0", "100", "0", "0"],
                                          ["g8", "1", "0", "100", "0", "0"], ["g9", "1", "100", "0", "0", "100"]])},
    {"id": "all-scores", "case": "boundary", "covers": ["class-boundaries", "exact-nps", "score-range"],
     "oracle": "class-boundaries", "input": NPS(PUAN([str(i) for i in range(11)]), 2),
     "expected": SONUC(CIKIS, [["11", "18.18", "18.18", "63.64", "-45.45"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": NPS(PUAN(["9", "10", "9", "7", "8", "6", "0"]), 8),
     "expected": SONUC(CIKIS, [["7", "42.85714286", "28.57142857", "28.57142857", "14.28571429"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9"]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9"]), -1)},
    {"id": "decimals-nine-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": NPS(PUAN([]), 9)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9"]), "2")},
    {"id": "no-rows-ungrouped", "case": "boundary", "covers": ["no-rows", "ungrouped"], "oracle": "no-rows",
     "input": NPS(PUAN([]), 1), "expected": SONUC(CIKIS, [])},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["grouped", "no-rows"], "oracle": "no-rows",
     "input": NPS(T(["sube", "puan"], []), 0, "sube"), "expected": SONUC(GR, [])},
    {"id": "no-rows-missing-score-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": NPS(T(["sube"], []), 0, "sube")},
    {"id": "nps-extremes", "case": "boundary", "covers": ["grouped", "nps-extremes"], "oracle": "nps-extremes",
     "input": NPS(GRUPLU([("D", "9"), ("K", "0"), ("P", "7"), ("D", "10"), ("K", "6"), ("K", "3"), ("P", "8"),
                          ("D", "10"), ("K", "5")]), 1, "sube"),
     "expected": SONUC(GR, [["D", "3", "100.0", "0.0", "0.0", "100.0"], ["K", "4", "0.0", "0.0", "100.0", "-100.0"],
                            ["P", "2", "0.0", "100.0", "0.0", "0.0"]])},
    # uçlar
    {"id": "negative-tie-example", "case": "edge", "covers": ["exact-nps", "half-up-tie"], "oracle": "half-up-tie",
     "input": NPS(T(["kod", "puan"], [[f"KT-{i}", p] for i, p in zip([31, 32, 33, 34, 36, 37, 38, 39], ORN3)])),
     "expected": SONUC(CIKIS, [["8", "13", "38", "50", "-38"]])},
    {"id": "half-up-tie-one-decimal", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": NPS(PUAN(YARIM16), 1), "expected": SONUC(CIKIS, [["16", "6.3", "81.3", "12.5", "-6.3"]])},
    {"id": "negative-half-to-minus-one", "case": "edge", "covers": ["half-up-tie", "negative-zero"],
     "oracle": "negative-zero", "input": NPS(PUAN(IKIYUZ)),
     "expected": SONUC(CIKIS, [["200", "0", "100", "1", "-1"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": NPS(PUAN(IKIYUZBIR)), "expected": SONUC(CIKIS, [["201", "0", "100", "0", "0"]])},
    {"id": "exact-group-equality", "case": "edge", "covers": ["exact-group-equality", "first-seen-order"],
     "oracle": "exact-group-equality",
     "input": NPS(GRUPLU([("Sube-A", "10"), ("sube-a", "3"), ("Sube-A ", "8"), (" ", "9"), ("Sube-A", "6"),
                          ("sube-a", "9")]), 0, "sube"),
     "expected": SONUC(GR, [["Sube-A", "2", "50", "0", "50", "0"], ["sube-a", "2", "50", "0", "50", "0"],
                            ["Sube-A ", "1", "0", "100", "0", "0"], [" ", "1", "100", "0", "0", "100"]])},
    {"id": "empty-group-cell", "case": "invalid", "covers": ["exact-group-equality"], "oracle": "sozlesme",
     "input": NPS(GRUPLU([("Sube-A", "9"), ("", "7")]), 0, "sube")},
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": NPS(GRUPLU([("Ç", "9"), ("B", "0"), ("a", "7"), ("B", "10"), ("Ç", "9"), ("a", "2"), ("Z", "8")]),
                  0, "sube"),
     "expected": SONUC(GR, [["Ç", "2", "100", "0", "0", "100"], ["B", "2", "50", "0", "50", "0"],
                            ["a", "2", "0", "50", "50", "-50"], ["Z", "1", "0", "100", "0", "0"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": NPS(T(["kod", "puan", "not"], [["", "9", "abc"], ["x y", "6", ""], ["-", "7", "7.0"]])),
     "expected": SONUC(CIKIS, [["3", "33", "33", "33", "0"]])},
    {"id": "output-names-in-table", "case": "edge", "covers": ["output-names"], "oracle": "output-names",
     "input": NPS(T(["kod", "puan", "yanit", "nps"], [["KT-1", "10", "", "x"], ["KT-2", "2", "abc", ""]])),
     "expected": SONUC(CIKIS, [["2", "50", "0", "50", "0"]])},
    {"id": "output-name-equals-score", "case": "edge", "covers": ["output-names"], "oracle": "output-names",
     "input": NPS(PUAN(["9", "9", "7", "0"]), nps_column="puan"),
     "expected": SONUC(CIKIS[:4] + ["puan"], [["4", "50", "25", "25", "25"]])},
    {"id": "whitespace-names", "case": "edge", "covers": ["output-names"], "oracle": "output-names",
     "input": NPS(T(["  ", " "], [["g", "10"], ["g", "6"], ["h", "8"]]), 1, "  ", " ", count_column="   "),
     "expected": SONUC(["  ", "   "] + CIKIS[1:], [["g", "2", "50.0", "0.0", "50.0", "0.0"],
                                                   ["h", "1", "0.0", "100.0", "0.0", "0.0"]])},
    {"id": "duplicate-output-names", "case": "invalid", "covers": ["output-names"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9"]), nps_column="yanit")},
    {"id": "group-equals-output", "case": "invalid", "covers": ["output-names"], "oracle": "sozlesme",
     "input": NPS(GRUPLU(TEK, ("yanit", "puan")), 0, "yanit")},
    {"id": "score-leading-zero", "case": "invalid", "covers": ["score-forms"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9", "07"]))},
    {"id": "score-decimal", "case": "invalid", "covers": ["score-forms"], "oracle": "sozlesme",
     "input": NPS(PUAN(["7.0", "9"]))},
    {"id": "score-negative-zero", "case": "invalid", "covers": ["score-forms"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9", "-0"]))},
    {"id": "score-space", "case": "invalid", "covers": ["score-forms"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9", " 7"]))},
    {"id": "score-empty", "case": "invalid", "covers": ["score-forms"], "oracle": "sozlesme",
     "input": NPS(PUAN(["9", ""]))},
    # önkoşullar ve şema
    {"id": "score-equals-group", "case": "invalid", "oracle": "sozlesme",
     "input": NPS(PUAN(["9"]), 0, "puan")},
    {"id": "score-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": NPS(PUAN(["9"]), 0, None, "Puan")},
    {"id": "group-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": NPS(GRUPLU(TEK), 0, "Sube")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": NPS(T(["sube", "puan"], [["Sube-A", "9"], ["7"]]), 0, "sube")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in NPS(PUAN(["9"])).items() if k != "nps_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**NPS(PUAN(["9"])), "weight_column": "agirlik"}},
]
