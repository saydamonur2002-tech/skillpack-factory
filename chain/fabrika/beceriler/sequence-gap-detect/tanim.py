from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "sequence-gap-detect"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("List gaps between consecutive sequence numbers and duplicated numbers per series of the shared table "
            "as a new table. Use it for invoice or document numbering completeness checks.")
GOVDE = (
    "Tabloda seri başına sıra numaralarını sayıca dizer; ardışık numaralar arasındaki boşlukları ve aynı seride "
    "birden çok kez geçen (mükerrer) numaraları yeni bir tablo olarak listeler. Yalnız aritmetik boşluk ve "
    "yineleme listelenir; nedeni yorumlanmaz, vergi danışmanlığı ya da resmî denetim değildir.\n\n"
    "Girdi: `table`, `series_column`, `number_column`, `series_output_column`, `kind_output_column`, "
    "`first_output_column`, `last_output_column`, `count_output_column`, `gap_label`, `duplicate_label`; on "
    "alanın hepsi zorunlu, varsayılan yok, başka alan yok.\n\n"
    "- `series_column` ile `number_column` tabloda vardır ve farklıdır; ad eşleşmesi birebirdir (harf duyarlı, "
    "kırpma ve Unicode normalleştirme yok). Girdi sütun adlarına yalnız tablo kuralı uygulanır. Adı geçmeyen "
    "sütunlar denetlenmez ve çıktıya kopyalanmaz.\n"
    "- Seri hücresi metin olarak birebir kullanılır; boş ya da yalnız boşluktan oluşan seri hücresi geçersizdir. "
    "`FTA`, `FTA ` ve `fta` üç ayrı seridir.\n"
    "- Numara hücresi `^[1-9][0-9]{0,17}$` desenine uyar: yalnız ASCII rakamları, baştaki sıfır, işaret, boşluk, "
    "nokta, ayraç yok; en çok 18 hane (1 ≤ n < 10^18).\n"
    "- Beş çıkış sütun adı ve iki etiket: boş değil, yalnız boşluktan oluşmaz; beş ad birbirinden, iki etiket "
    "birbirinden birebir farklıdır (harf duyarlı). Çıkış adlarının girdi sütun adlarıyla aynı olması serbesttir. "
    "Etiketler kırpılmadan yazılır. Satır olmasa da doğrulanır.\n"
    "- Yalnız boşluk: bütün karakterleri U+0009–U+000D ya da U+0020 olan boş olmayan metin; başka karakter "
    "(ör. U+00A0) boşluk sayılmaz.\n\n"
    "Hesap (yalnız tamsayı): satırlar seriye göre gruplanır, numaralar sayıca dizilir (girdi sırası önemsiz). "
    "Bir seride k ≥ 2 kez geçen n için mükerrer satırı: ilk = son = n, adet = k − 1. Tekrarsız dizide ardışık "
    "a < b için b − a ≥ 2 ise boşluk satırı: ilk = a + 1, son = b − 1, adet = b − a − 1. En küçük numaradan "
    "önceki ve en büyükten sonraki eksikler raporlanmaz. Denetim: geçiş sayısı = (en büyük − en küçük + 1) − "
    "Σ boşluk adet + Σ mükerrer adet.\n\n"
    "Çıkış sütunları sırasıyla seri, tür, ilk, son, adet adlarıdır; ilk, son, adet ondalıksız tamsayı metni. "
    "Satırlar seri metnine göre Unicode kod noktası sırasıyla (önek önce), seri içinde ilk değerine göre sayıca "
    "artan dizilir. Düzensizlik yoksa satırsız tablo. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT "
    "yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "series_column", "number_column", "series_output_column", "kind_output_column",
                 "first_output_column", "last_output_column", "count_output_column", "gap_label",
                 "duplicate_label"],
    "description": "Tablo, seri ve numara sütunlarının adları, beş çıkış sütun adı ve iki tür etiketi.",
    "properties": {
        "table": TABLO, "series_column": SUTUN_ADI, "number_column": SUTUN_ADI,
        "series_output_column": SUTUN_ADI, "kind_output_column": SUTUN_ADI, "first_output_column": SUTUN_ADI,
        "last_output_column": SUTUN_ADI, "count_output_column": SUTUN_ADI,
        "gap_label": {"type": "string", "minLength": 1}, "duplicate_label": {"type": "string", "minLength": 1},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["duplicate", "gap", "multi-series"]
SINIRLAR = ["digit-length", "gap-width", "no-rows", "number-pattern", "range-ends", "series-size"]
UCLAR = ["adjacent-order", "codepoint-order", "exact-series", "input-column-names", "large-exact", "name-rules",
         "numeric-order", "whitespace-definition"]
KAPSAM = {
    "gap": "Tek seride sırasız numaralar; ardışık eksikler tek satırda birleşir (103–104, 107–109).",
    "duplicate": "İki ve üç geçişli numaralar: adet fazladan geçiş sayısıdır (k − 1).",
    "multi-series": "Üç seri; boşluk ve mükerrer aynı seride ilk değerine göre; tek numaralı seri satır vermez; "
                    "denetlenmeyen sütundaki `0`, `-3`, boş hücreler geçerli sayılır ve kopyalanmaz.",
    "gap-width": "b − a = 1 satır vermez; b − a = 2 adet 1, b − a = 3 adet 2.",
    "digit-length": "18 haneli en büyük numara (10^18 − 1) geçerli, 18 haneli adet yazılır; 17 haneden 18 haneye "
                    "geçişte sayısal ardışıklık; 19 haneli numara INVALID_INPUT.",
    "number-pattern": "`1` ve `10` geçerli; `0`, boş, `007`, `+7`, `7.0`, ` 7`, `7\\n`, `1_000`, tam genişlik `７` "
                      "INVALID_INPUT.",
    "series-size": "Tek geçişli seri, ardışık iki numaralı seri satır vermez; tek numarası üç kez geçen seri "
                   "yalnız mükerrer verir.",
    "range-ends": "En küçükten önceki (1–19) ve en büyükten sonraki eksikler raporlanmaz; tam ardışık seri boş.",
    "no-rows": "Satırsız tablo: yalnız beş çıkış adını taşıyan satırsız sonuç; eşit etiketler yine INVALID_INPUT.",
    "adjacent-order": "Aynı seride a'daki mükerrer, a + 1 … b − 1 boşluğu, b'deki mükerrer sırası.",
    "numeric-order": "Numaralar sayıca dizilir: 7 < 9 < 10 < 12 < 99 < 100; metin sırası kullanılmaz.",
    "large-exact": "2^53'ü aşan 17 haneli numaralar kesin tamsayıyla: 10^16 + 1 mükerrer, 10^16 + 2 boşluk.",
    "exact-series": "`FTA`, `FTA `, ` FTA`, `fta` ayrı seriler; NFC `Ö` ile NFD `O`+U+0308 ayrı seriler.",
    "codepoint-order": "Seri sırası kod noktasıyla: `FTA` < `FTA-2` < `Z` < `fta` < `Ç` < U+FF21 < U+1D400 "
                       "(UTF-16 sırası son ikisini ters dizerdi).",
    "whitespace-definition": "U+001C, U+0085, U+00A0, U+3000 boşluk sayılmaz: seri, etiket ve çıkış adı olarak "
                             "geçerli; U+0009, U+000B, U+000A, U+000D, U+000C ve U+0020 dizileri INVALID_INPUT.",
    "name-rules": "Çıkış adları girdi adlarıyla aynı olabilir; `x` ile `X` farklı adlardır; etiketler kırpılmaz: "
                  "` b ` ile `b` farklıdır ve olduğu gibi yazılır.",
    "input-column-names": "Girdi sütun adı ` ` (yalnız boşluk) tablo kuralına uyar ve seri sütunu olabilir; `No` "
                          "ile `no` ayrı sütunlardır.",
}
ORNEK_GECERLI = "gap"
ORNEK_GECERSIZ = "number-leading-zero"
OGRETI = ("Her seri kendi içinde sayıca dizilir. Aynı numara k kez geçiyorsa bir mükerrer satırı yazılır ve adet "
          "k − 1'dir. Tekrarsız dizide ardışık a ile b arasında b − a − 1 numara eksikse tek bir boşluk satırı "
          "a + 1'den b − 1'e kadar yazılır. Serinin ilk numarasından önce ve son numarasından sonra boşluk "
          "aranmaz. Satırlar seri adının kod noktası sırasıyla, seri içinde ilk değerine göre dizilir. Bozuk tek "
          "bir numara ya da boş seri hücresi bütün girdiyi reddeder.")
KAYNAK = ("Sıra numarası denetimi (sequence checking) kavramı: GAO, Federal Information System Controls Audit "
          "Manual (FISCAM, GAO-09-232G), uygulama denetimleri bölümü; ABD hükümeti eseri, kamu malı. Tamsayı "
          "ardışıklığı kamu malı aritmetiktir. Kaynaktan tablo ya da kod alınmadı. Beklenen satırlar beceri "
          "koşusundan önce elle, her seri ayrı ayrı sayıca dizilerek bulundu; her seride geçiş sayısı denetimi "
          "ayrı bir küçük aritmetik betiğiyle (tamsayı) sınandı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: her seri ayrı alındı, numaralar sayıca dizildi, her numaranın geçiş sayısı k sayıldı.
k ≥ 2 → mükerrer satırı (ilk = son = n, adet = k − 1). Tekrarsız dizide ardışık a < b, b − a ≥ 2 → boşluk satırı
(ilk a + 1, son b − 1, adet b − a − 1). Sıra: seri kod noktası, sonra ilk değeri sayıca.
Her seride denetim: geçiş sayısı = (en büyük − en küçük + 1) − Σ boşluk adet + Σ mükerrer adet.
Varsayılan adlar: girdi sütunları `seri`, `no`; çıkış `seri`, `tur`, `ilk`, `son`, `adet`; etiketler `boşluk`,
`mükerrer` (aksi yazılmadıkça).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız dolaylı söylüyor):
- `7\\n` (sonunda satır sonu) desene uymaz: desen bütün metne uygulanır ve sözleşme boşluğu (U+000A dahil)
  yasaklar. Bazı düzenli ifade motorlarında `$` satır sonundan önce de eşleşir; beklenen sonuç bunu dışlar.
- Tam genişlik `７` (U+FF17) ve `1_000` ASCII rakam deseninin dışındadır; bazı dillerin tamsayı ayrıştırıcıları
  bunları kabul eder, beklenen sonuç reddetmektir.
- U+001C, U+0085, U+3000 sözleşmenin boşluk listesinde yoktur; bazı dillerin "boşluk mu" sınaması bunları boşluk
  sayar. Beklenen: geçerli seri, etiket, çıkış adı.
- Girdide tamsayı alanı yoktur; JSON 2.0 / 2 ayrımı bu beceride sınanmaz.
- Yalnız gömülü (eşleştirilmemiş) vekil karakter taşıyan seri metni ve girdi boyutu / satır sayısı sınırı
  sözleşmede tanımlı değil; bunlar için vektör yazılmadı.

## gap
FTA: 105, 101, 110, 102, 106 → sayıca 101, 102, 105, 106, 110.
101→102 bitişik. 102→105: ilk 103, son 104, adet 105 − 102 − 1 = 2. 105→106 bitişik.
106→110: ilk 107, son 109, adet 3. Denetim: (110 − 101 + 1) − 5 + 0 = 5 geçiş.

## duplicate
Adlar Seri, Tür, İlk, Son, Adet; etiketler GAP, DUP. A: 7, 5, 7, 6, 5, 7.
5 iki kez → DUP 5–5 adet 1. 6 bir kez. 7 üç kez → DUP 7–7 adet 2. Tekrarsız {5, 6, 7} bitişik, boşluk yok.
Denetim: (7 − 5 + 1) − 0 + 3 = 6 geçiş.

## multi-series
Sütunlar seri, no, not. FTA: 3, 1, 4, 3 → tekrarsız {1, 3, 4}; 1→3 boşluk 2–2 adet 1; 3 iki kez → mükerrer 3
adet 1. Sıra ilk 2 (boşluk) sonra ilk 3 (mükerrer). Denetim: 4 − 1 + 1 = 4.
GBA: tek numara 50 → satır yok. IRS-B: 12, 8, 7 → {7, 8, 12}; 8→12 boşluk 9–11 adet 3. Denetim: 6 − 3 = 3.
Seri sırası F (46) < G (47) < I (49). `not` sütunundaki `0`, `-3`, boş ve `  ` denetlenmez, kopyalanmaz.

## gap-width
S: 4, 1, 7, 2 → 1, 2, 4, 7. 1→2 (fark 1) satır yok. 2→4 (fark 2): 3–3 adet 1. 4→7 (fark 3): 5–6 adet 2.
Denetim: 7 − 3 = 4.

## digit-length
En büyük: S: 1 ve 999999999999999999 (18 dokuz, 10^18 − 1) → ilk 2, son 999999999999999998,
adet 999999999999999999 − 1 − 1 = 999999999999999997 (18 hane). T: 999999999999999999 iki kez → mükerrer adet 1.
Denetim S: 999999999999999999 − 999999999999999997 = 2 geçiş.
Hane geçişi: S: 99999999999999999 (17 dokuz) ve 100000000000000000 (10^17, 18 hane) → fark 1, satır yok.
T: 99999999999999998 ve 100000000000000000 → fark 2: boşluk 99999999999999999 adet 1.
Metin sırasıyla `100000000000000000` < `99999999999999998` olurdu; beklenen sayısal sıradır.
Geçersiz: 1000000000000000000 (19 hane, 10^18).

## number-pattern
S: 1, 1, 10 → 1 iki kez: mükerrer 1–1 adet 1; 1→10: boşluk 2–9 adet 8. Denetim: 10 − 8 + 1 = 3.
`10` içindeki sıfır baştaki sıfır değildir. Geçersiz (gap girdisinde 110 yerine): `0`, boş, `007`, `+7`, `7.0`,
` 7`, `7\\n`, `1_000`, `７`.

## series-size
A: 5 (tek satır) → yok. B: 8, 8, 8 → tekrarsız {8}, boşluk yok; mükerrer 8–8 adet 3 − 1 = 2. C: 3, 4 → bitişik,
yok. Sonuç tek satır: B mükerrer 8 8 2.

## range-ends
S: 23, 20, 21 → 20, 21, 23: boşluk 22–22 adet 1; 1–19 ve 24 sonrası raporlanmaz.
T: 20, 21, 22, 23, 24, 25 (sırasız) → tam ardışık, satır yok.

## no-rows
Sütunlar seri, no; satır yok; çıkış adları Seri, Tür, İlk, Son, Adet → columns [Seri, Tür, İlk, Son, Adet],
rows []. Satırsızken etiketler X ve X → INVALID_INPUT.

## adjacent-order
Etiketler GAP, DUP. S: 13, 10, 13, 10, 13 → 10 iki kez (adet 1), 13 üç kez (adet 2); 10→13 boşluk 11–12 adet 2.
Sıra ilk 10 (DUP), 11 (GAP), 13 (DUP). Denetim: 4 − 2 + 3 = 5.

## numeric-order
S: 99, 9, 100, 12, 7, 10 → 7, 9, 10, 12, 99, 100. 7→9: 8–8 adet 1. 9→10 bitişik. 10→12: 11–11 adet 1.
12→99: 13–98 adet 98 − 13 + 1 = 86. 99→100 bitişik. Denetim: 94 − 88 = 6.
Metin sırası 10, 100, 12, 7, 9, 99 olurdu.

## large-exact
2^53 yaklaşık 9,007·10^15. S: 10000000000000003, 10000000000000001, 10000000000000001 (17 hane, 10^16 + 3 ve
10^16 + 1). 10^16 + 1 iki kez → DUP adet 1. 10^16 + 1 → 10^16 + 3: boşluk 10000000000000002 adet 1.
İkili kayan noktada 10^16 + 1 → 10^16, 10^16 + 3 → 10^16 + 4 olurdu. Sıra: ilk 10000000000000001 (DUP),
10000000000000002 (GAP). Denetim: 3 − 1 + 1 = 3.

## exact-series
FTA: 1, 3 → boşluk 2–2 adet 1. `FTA ` (sonda boşluk), ` FTA` (başta boşluk), `fta`: her biri tek numara 2 →
satır yok (kırpma ya da harf katlama olsaydı FTA'da 2 eklenir, boşluk kalkar, 2 mükerrer olurdu).
`Ö` (U+00D6, NFC): 5, 7 → boşluk 6–6 adet 1. `O` + U+0308 (NFD): tek numara 6 → satır yok.
Sıra: `FTA` (46) < `Ö` (D6).

## codepoint-order
Etiketler GAP, DUP. Her seride 1 ve 3 → boşluk 2–2 adet 1.
Seriler ve ilk kod noktaları: `FTA` 46 41 54; `FTA-2` (önek uzun, sonra); `Z` 5A; `fta` 66; `Ç` C7;
`Ａ` FF21; `𝐀` 1D400. Sıra: FTA, FTA-2, Z, fta, Ç, Ａ, 𝐀. UTF-16 birimleriyle 𝐀 (D835 DC00) Ａ'dan (FF21) önce
gelirdi; beklenen kod noktası sırasıdır.

## whitespace-definition
Etiketler: gap U+00A0, duplicate U+3000; tür sütunu adı U+0085.
Seri U+001C: 1, 1, 3 → mükerrer 1 adet 1, boşluk 2–2 adet 1. Seri U+0085: 1, 3 → boşluk 2. Seri U+00A0: 1, 3 →
boşluk 2. Seri U+3000: 1, 3 → boşluk 2. Sıra: 1C < 85 < A0 < 3000.
Geçersiz: seri hücresi U+0009 U+000B U+0020; duplicate_label U+000D U+000A; count_output_column U+000C.

## name-rules
Çıkış adları: seri (girdi seri sütunuyla aynı), no (girdi numara sütunuyla aynı), x, X, adet. Etiketler
gap ` b ` (iki yanda boşluk), duplicate `b`: kırpılmadan farklıdır.
S: 1, 1, 4 → mükerrer 1 adet 1 (`b`), boşluk 2–3 adet 2 (` b ` olduğu gibi). Denetim: 4 − 2 + 1 = 3.

## input-column-names
Tablo sütunları ` ` (U+0020), `No`, `no`; seri sütunu ` `, numara sütunu `no`. `No` sütunundaki `abc` ve boş
hücre denetlenmez. K: 2, 5 → boşluk 3–4 adet 2.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CIKIS = ["seri", "tur", "ilk", "son", "adet"]
BUYUK = ["Seri", "Tür", "İlk", "Son", "Adet"]


def GIR(satirlar, sutunlar=("seri", "no"), seri="seri", no="no", cikis=CIKIS, bosluk="boşluk",
        mukerrer="mükerrer"):
    return {"table": T(list(sutunlar), [list(s) for s in satirlar]), "series_column": seri, "number_column": no,
            "series_output_column": cikis[0], "kind_output_column": cikis[1], "first_output_column": cikis[2],
            "last_output_column": cikis[3], "count_output_column": cikis[4], "gap_label": bosluk,
            "duplicate_label": mukerrer}


def SONUC(satirlar, cikis=CIKIS):
    return {"table": T(list(cikis), [list(s) for s in satirlar])}


def NO(seri, *numaralar):
    return [(seri, n) for n in numaralar]


def DEG(girdi, **alanlar):
    return {**girdi, **alanlar}


def HUCRE(deger):
    g = GIR(NO("FTA", "105", "101", "110", "102", "106"))
    g["table"]["rows"][2][1] = deger
    return g


GAP_G = GIR(NO("FTA", "105", "101", "110", "102", "106"))
BO, MU = "boşluk", "mükerrer"
D18 = "999999999999999999"
E16 = "1000000000000"  # 10^16 + k = E16 + "000k" (17 hane)
KOD = ["𝐀", "Ａ", "Ç", "fta", "Z", "FTA-2", "FTA"]
VEKTORLER = [
    {"id": "gap", "case": "typical", "covers": ["gap"], "oracle": "gap", "input": GAP_G,
     "expected": SONUC([("FTA", BO, "103", "104", "2"), ("FTA", BO, "107", "109", "3")])},
    {"id": "duplicate", "case": "typical", "covers": ["duplicate"], "oracle": "duplicate",
     "input": GIR(NO("A", "7", "5", "7", "6", "5", "7"), cikis=BUYUK, bosluk="GAP", mukerrer="DUP"),
     "expected": SONUC([("A", "DUP", "5", "5", "1"), ("A", "DUP", "7", "7", "2")], BUYUK)},
    {"id": "multi-series", "case": "typical", "covers": ["duplicate", "gap", "multi-series"],
     "oracle": "multi-series",
     "input": GIR([("IRS-B", "12", "x"), ("FTA", "3", ""), ("GBA", "50", "?"), ("FTA", "1", "0"),
                   ("IRS-B", "8", "-3"), ("FTA", "4", "  "), ("IRS-B", "7", "x"), ("FTA", "3", "x")],
                  sutunlar=("seri", "no", "not")),
     "expected": SONUC([("FTA", BO, "2", "2", "1"), ("FTA", MU, "3", "3", "1"), ("IRS-B", BO, "9", "11", "3")])},
    # sınırlar
    {"id": "gap-width", "case": "boundary", "covers": ["gap", "gap-width"], "oracle": "gap-width",
     "input": GIR(NO("S", "4", "1", "7", "2")),
     "expected": SONUC([("S", BO, "3", "3", "1"), ("S", BO, "5", "6", "2")])},
    {"id": "digits-max", "case": "boundary", "covers": ["digit-length"], "oracle": "digit-length",
     "input": GIR(NO("S", D18, "1") + NO("T", D18, D18)),
     "expected": SONUC([("S", BO, "2", "999999999999999998", "999999999999999997"), ("T", MU, D18, D18, "1")])},
    {"id": "digit-crossing", "case": "boundary", "covers": ["digit-length", "numeric-order"],
     "oracle": "digit-length",
     "input": GIR(NO("S", "100000000000000000", "99999999999999999") + NO("T", "100000000000000000",
                                                                            "99999999999999998")),
     "expected": SONUC([("T", BO, "99999999999999999", "99999999999999999", "1")])},
    {"id": "min-number", "case": "boundary", "covers": ["number-pattern"], "oracle": "number-pattern",
     "input": GIR(NO("S", "10", "1", "1")),
     "expected": SONUC([("S", MU, "1", "1", "1"), ("S", BO, "2", "9", "8")])},
    {"id": "series-size", "case": "boundary", "covers": ["series-size"], "oracle": "series-size",
     "input": GIR(NO("A", "5") + NO("B", "8", "8", "8") + NO("C", "4", "3")),
     "expected": SONUC([("B", MU, "8", "8", "2")])},
    {"id": "range-ends", "case": "boundary", "covers": ["range-ends"], "oracle": "range-ends",
     "input": GIR(NO("S", "23", "20", "21") + NO("T", "22", "20", "25", "21", "24", "23")),
     "expected": SONUC([("S", BO, "22", "22", "1")])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": GIR([], cikis=BUYUK), "expected": SONUC([], BUYUK)},
    {"id": "no-rows-equal-labels", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": GIR([], bosluk="X", mukerrer="X")},
    # uçlar
    {"id": "adjacent-order", "case": "edge", "covers": ["adjacent-order", "duplicate", "gap"],
     "oracle": "adjacent-order",
     "input": GIR(NO("S", "13", "10", "13", "10", "13"), bosluk="GAP", mukerrer="DUP"),
     "expected": SONUC([("S", "DUP", "10", "10", "1"), ("S", "GAP", "11", "12", "2"), ("S", "DUP", "13", "13", "2")])},
    {"id": "numeric-order", "case": "edge", "covers": ["numeric-order"], "oracle": "numeric-order",
     "input": GIR(NO("S", "99", "9", "100", "12", "7", "10")),
     "expected": SONUC([("S", BO, "8", "8", "1"), ("S", BO, "11", "11", "1"), ("S", BO, "13", "98", "86")])},
    {"id": "large-exact", "case": "edge", "covers": ["large-exact"], "oracle": "large-exact",
     "input": GIR(NO("S", E16 + "0003", E16 + "0001", E16 + "0001")),
     "expected": SONUC([("S", MU, E16 + "0001", E16 + "0001", "1"), ("S", BO, E16 + "0002", E16 + "0002", "1")])},
    {"id": "exact-series", "case": "edge", "covers": ["exact-series"], "oracle": "exact-series",
     "input": GIR([("FTA", "1"), ("FTA ", "2"), ("FTA", "3"), ("fta", "2"), (" FTA", "2"), ("Ö", "5"),
                   ("O\u0308", "6"), ("Ö", "7")]),
     "expected": SONUC([("FTA", BO, "2", "2", "1"), ("Ö", BO, "6", "6", "1")])},
    {"id": "codepoint-order", "case": "edge", "covers": ["codepoint-order", "multi-series"],
     "oracle": "codepoint-order",
     "input": GIR([(s, "3") for s in KOD] + [(s, "1") for s in reversed(KOD)], bosluk="GAP", mukerrer="DUP"),
     "expected": SONUC([(s, "GAP", "2", "2", "1") for s in ["FTA", "FTA-2", "Z", "fta", "Ç", "Ａ", "𝐀"]])},
    {"id": "whitespace-definition", "case": "edge", "covers": ["whitespace-definition"],
     "oracle": "whitespace-definition",
     "input": GIR(NO("\u3000", "3", "1") + NO("\u00a0", "1", "3") + NO("\u001c", "3", "1", "1")
                  + NO("\u0085", "1", "3"), cikis=["seri", "\u0085", "ilk", "son", "adet"], bosluk="\u00a0",
                  mukerrer="\u3000"),
     "expected": SONUC([("\u001c", "\u3000", "1", "1", "1"), ("\u001c", "\u00a0", "2", "2", "1"),
                        ("\u0085", "\u00a0", "2", "2", "1"), ("\u00a0", "\u00a0", "2", "2", "1"),
                        ("\u3000", "\u00a0", "2", "2", "1")], ["seri", "\u0085", "ilk", "son", "adet"])},
    {"id": "name-rules", "case": "edge", "covers": ["name-rules"], "oracle": "name-rules",
     "input": GIR(NO("S", "4", "1", "1"), cikis=["seri", "no", "x", "X", "adet"], bosluk=" b ", mukerrer="b"),
     "expected": SONUC([("S", "b", "1", "1", "1"), ("S", " b ", "2", "3", "2")], ["seri", "no", "x", "X", "adet"])},
    {"id": "input-column-names", "case": "edge", "covers": ["input-column-names"], "oracle": "input-column-names",
     "input": GIR([("K", "abc", "5"), ("K", "", "2")], sutunlar=(" ", "No", "no"), seri=" ", no="no"),
     "expected": SONUC([("K", BO, "3", "4", "2")])},
    # geçersiz: numara deseni (gap girdisinde üçüncü satırın numarası)
    {"id": "number-zero", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("0")},
    {"id": "number-empty", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("")},
    {"id": "number-leading-zero", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("007")},
    {"id": "number-plus", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("+7")},
    {"id": "number-decimal", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("7.0")},
    {"id": "number-leading-space", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE(" 7")},
    {"id": "number-trailing-newline", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("7\n")},
    {"id": "number-underscore", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("1_000")},
    {"id": "number-fullwidth", "case": "invalid", "covers": ["number-pattern"], "oracle": "sozlesme",
     "input": HUCRE("\uff17")},
    {"id": "number-19-digits", "case": "invalid", "covers": ["digit-length"], "oracle": "sozlesme",
     "input": HUCRE("1000000000000000000")},
    # geçersiz: seri, adlar, etiketler, yapı
    {"id": "series-empty", "case": "invalid", "covers": ["exact-series"], "oracle": "sozlesme",
     "input": GIR(NO("FTA", "1", "3") + NO("", "2"))},
    {"id": "series-whitespace", "case": "invalid", "covers": ["whitespace-definition"], "oracle": "sozlesme",
     "input": GIR(NO("FTA", "1", "3") + NO("\t\u000b ", "2"))},
    {"id": "labels-equal", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": DEG(GAP_G, duplicate_label="boşluk")},
    {"id": "label-whitespace", "case": "invalid", "covers": ["whitespace-definition"], "oracle": "sozlesme",
     "input": DEG(GAP_G, duplicate_label="\r\n")},
    {"id": "output-duplicate", "case": "invalid", "covers": ["name-rules"], "oracle": "sozlesme",
     "input": DEG(GAP_G, last_output_column="ilk")},
    {"id": "output-whitespace", "case": "invalid", "covers": ["whitespace-definition"], "oracle": "sozlesme",
     "input": DEG(GAP_G, count_output_column="\u000c")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": DEG(GAP_G, series_column="no")},
    {"id": "number-column-case", "case": "invalid", "covers": ["input-column-names"], "oracle": "sozlesme",
     "input": DEG(GAP_G, number_column="No")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": DEG(GAP_G, mode="gap")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": GIR([("FTA", "1"), ("FTA",), ("FTA", "3")])},
    {"id": "numeric-cell", "case": "invalid", "oracle": "sozlesme",
     "input": GIR([("FTA", "1"), ("FTA", 3)])},
]
