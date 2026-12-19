from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "factorial-design"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build the full factorial run plan in standard (Yates) order, first factor changing fastest, from a "
            "long shared table of factor and level rows. Use it to lay out experiment runs before testing.")
GOVDE = (
    "Her satırı bir (faktör, seviye) çifti olan uzun biçimli ortak tablodan, bütün seviye birleşimlerini standart "
    "(Yates) sırada dizen tam faktöriyel deney planını yeni bir ortak tablo olarak üretir. Yalnız planı üretir; "
    "ana etki ve etkileşim hesabı, kesirli faktöriyel, tekrar, bloklama, merkez noktası, rastgele sıralama ve "
    "seviye kodlama kapsam dışıdır.\n\n"
    "Girdi: `table`, `factor_column`, `level_column`, `run_column` (dördü de zorunlu, boş olmayan metin); başka "
    "alan yoktur.\n\n"
    "- `factor_column` ve `level_column` tabloda bulunur ve birbirinden farklıdır; sütun adları birebir eşleşir "
    "(harf duyarlı, kırpma ve Unicode normalleştirmesi yok; `\" \"` geçerli bir addır). Adı geçmeyen sütunlar "
    "denetlenmez ve çıktıya kopyalanmaz.\n"
    "- Bir satır = bir (faktör, seviye) çifti. Faktör ve seviye hücreleri boş olmayan metindir, en çok 32 Unicode "
    "kod noktasıdır. Eşitlik birebir dizgi eşitliğidir; seviyeler etikettir, sayı olarak okunmaz (`10` ile `10.0` "
    "ayrıdır).\n"
    "- Aynı faktörde aynı seviye ikinci kez geçerse girdi geçersizdir; farklı faktörlerde aynı seviye metni "
    "geçebilir. Tek seviyeli faktör ve satırsız tablo geçersizdir; tek faktörlü (en az iki seviyeli) plan "
    "geçerlidir.\n"
    "- Faktörler tabloda ilk görüldükleri sırayla F1…Fk, her faktörün seviyeleri o faktörün satırlarında ilk "
    "görüldükleri sırayla 0…nj−1 sıra numarası alır. N = n1·…·nk; N ≤ 4096 (N > 4096 geçersiz).\n"
    "- Satır sırası standart sıradır: ilk faktör en hızlı, son faktör en yavaş değişir. Deney r (1'den) için "
    "faktör j'nin sıra numarası ⌊(r − 1) / Pj⌋ mod nj; P1 = 1, Pj = n1·…·n(j−1).\n"
    "- Çıkış sütunları: `run_column`, sonra F1…Fk (faktör adlarının kendisi). `run_column` bir faktör adına "
    "birebir eşitse girdi geçersizdir; girdi tablosundaki bir sütunla aynı ad olabilir. Deney numarası 1…N, "
    "başında sıfır olmayan tam sayı metnidir; faktör hücreleri seviye metninin birebir kopyasıdır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; her hücre metindir. Kurala uymayan tek bir hücre bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "factor_column", "level_column", "run_column"],
    "description": "Uzun biçimli faktör-seviye tablosu, faktör ve seviye sütunlarının adları, deney numarası "
                   "sütununun adı.",
    "properties": {
        "table": TABLO, "factor_column": SUTUN_ADI, "level_column": SUTUN_ADI, "run_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["mixed-level", "single-factor", "two-level"]
SINIRLAR = ["factor-count-max", "factor-count-min", "level-count-min", "run-count-max", "text-length-max"]
UCLAR = ["case-sensitive-names", "first-appearance-order", "interleaved-rows", "labels-not-numbers",
         "no-normalization", "run-column-reuse", "shared-level-text", "unused-columns", "whitespace-exact"]
KAPSAM = {
    "two-level": "Bütün faktörler iki seviyeli (2×2, 2×2×2); 2^3 için kaynaktaki standart sıra.",
    "mixed-level": "Seviye sayıları farklı faktörler (2×3, 2×3×2): karışık tabanlı sayaç, ilk faktör en hızlı.",
    "single-factor": "Tek faktör, üç seviye: plan seviyelerin ilk görülme sırasıdır.",
    "run-count-max": "N = 4096 geçerli (2^12 ve 64×64); N = 4097 (17×241), 4352 (16×16×17) ve 8192 INVALID_INPUT.",
    "factor-count-max": "12 iki seviyeli faktör (N = 4096) geçerli; 13 faktör (N = 8192) INVALID_INPUT.",
    "factor-count-min": "Tek faktörlü plan geçerli; satırsız tablo (faktör yok) INVALID_INPUT.",
    "level-count-min": "İki seviyeli faktör geçerli; tek seviyeli faktör (tek başına ya da ortada) INVALID_INPUT.",
    "text-length-max": "32 kod noktalı faktör adı ve seviye geçerli (ASCII, BMP dışı karakter, birleşik é); 33 kod "
                       "noktası (ayrık e + U+0301 ile de) INVALID_INPUT.",
    "case-sensitive-names": "`Sicaklik` ile `sicaklik` iki ayrı faktör ve iki ayrı çıkış sütunudur.",
    "first-appearance-order": "Faktörler ve seviyeler alfabeye göre değil, ilk görülme sırasıyla dizilir.",
    "interleaved-rows": "Farklı faktörlerin satırları iç içe geçmiş olabilir.",
    "labels-not-numbers": "`10`, `10.0`, `010`, `+1`, `-1`, `1e3` ayrı etiketlerdir, sayı olarak okunmaz.",
    "no-normalization": "Birleşik `é` (U+00E9) ile ayrık `e` + U+0301 aynı faktörün iki ayrı seviyesidir.",
    "run-column-reuse": "`run_column` girdi tablosundaki `factor_column`, `level_column` ya da adı geçmeyen bir "
                        "sütunla aynı ad olabilir; yalnız harfi farklı faktör adı da olabilir.",
    "shared-level-text": "Farklı faktörlerde aynı seviye metni geçerli; her faktörde sıra ayrı belirlenir.",
    "unused-columns": "Adı geçmeyen sütunlar denetlenmez (boş hücre geçerli) ve çıktıya kopyalanmaz.",
    "whitespace-exact": "`\" \"` geçerli sütun adı, faktör adı ve seviyedir; `S1 ` ile `S1` ayrı seviyelerdir.",
}
ORNEK_GECERLI = "two-level-2x2"
ORNEK_GECERSIZ = "duplicate-level"
OGRETI = ("Plan, ilk faktörün en düşük basamak olduğu karışık tabanlı bir sayaçtır: ilk faktör her deneyde, "
          "ikinci faktör n1 deneyde bir, üçüncü n1·n2 deneyde bir değişir. Faktörlerin ve seviyelerin sırası "
          "tablodaki ilk görülme sırasıdır; seviyeler etiket olarak birebir kopyalanır. Yinelenen çift, tek seviyeli "
          "faktör ya da 4096'yı aşan deney sayısı bütün girdiyi reddeder.")
KAYNAK = ("Tam faktöriyel tasarım ve 2^k standart sıra tanımı: NIST/SEMATECH e-Handbook of Statistical Methods, "
          "süreç iyileştirme bölümü (ABD hükümeti eseri, kamu malı; bölüm numarası doğrulanmadı). Karışık seviyeler "
          "için genelleme sözleşmedeki ⌊(r − 1) / Pj⌋ mod nj kuralıdır. Beklenen satırlar beceri koşusundan önce "
          "elle, sayaç basamak basamak ilerletilerek yazıldı; 4096 satırlık iki sınır vektörü tümevarımlı blok "
          "kopyalamayla (her yeni faktörün her seviyesi için önceki planın kopyası) kuruldu ve ayrı bir küçük "
          "denetim hesabıyla bölme-kalan kuralına karşı satır satır karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle bulundu: faktörler ilk görülme sırasıyla F1…Fk, seviyeler her faktörde ilk görülme sırasıyla 0…nj−1.
N = n1·…·nk. Deney r için faktör j'nin sıra numarası ⌊(r − 1) / Pj⌋ mod nj; P1 = 1, Pj = n1·…·n(j−1).
Küçük vektörlerde her satır elle yazıldı. Sonuç `{"table": {"columns": [...], "rows": [...]}}`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yalnız örnekle söylüyor):
- Sonuç ortak tablo sonucu biçimindedir; satırlar r = 1…N sırasındadır.
- Kod noktası sayımı Python dizgi uzunluğudur: BMP dışı bir karakter (U+1D538) bir kod noktasıdır, UTF-16'daki
  iki birim değil. Ayrık `e` + U+0301 iki kod noktasıdır.
- Bu becerinin girdisinde tam sayı alanı yoktur; bu yüzden JSON `2.0` gibi bir değerle şema dışı tam sayı vektörü
  yazılmadı (vectors.json JCS ile yazıldığında `2.0` → `2` olurdu).
- 4096 satırlık sınır vektörlerinin yanıtı JCS ile 281642 bayt (2^12) ve 84979 bayt (64×64) tutar; künyedeki
  524288 baytlık yanıt sınırının altındadır.

## two-level-2x2 (sözleşme Örnek 1)
F1 = sicaklik (150, 180), F2 = basinc (2, 3); N = 4; P1 = 1, P2 = 2.
r1 (0,0) 150/2; r2 (1,0) 180/2; r3 (0,1) 150/3; r4 (1,1) 180/3. `not` sütunu (boş hücreli) çıktıya girmez.

## two-level-2x2x2 (Örnek 3)
F1, F2, F3 seviyeleri (-1, +1); N = 8; P = 1, 2, 4.
r: F1 F2 F3 = 1: - - -; 2: + - -; 3: - + -; 4: + + -; 5: - - +; 6: + - +; 7: - + +; 8: + + +.

## mixed-2x3 (Örnek 2, iç içe satırlar)
Satırlar hiz/dusuk, katki/K1, katki/K2, hiz/yuksek, katki/K3 → F1 = hiz (dusuk, yuksek), F2 = katki (K1, K2, K3).
N = 6; hiz: (r−1) mod 2 = 0,1,0,1,0,1; katki: ⌊(r−1)/2⌋ mod 3 = 0,0,1,1,2,2.

## mixed-2x3x2
F1 = sicaklik (160, 200), F2 = katalizor (K1, K2, K3), F3 = karistirma (yavas, hizli). N = 12; P = 1, 2, 6.
r−1 = 0…11: F1 = (r−1) mod 2; F2 = ⌊(r−1)/2⌋ mod 3; F3 = ⌊(r−1)/6⌋ mod 2.
1: 160 K1 yavas; 2: 200 K1 yavas; 3: 160 K2 yavas; 4: 200 K2 yavas; 5: 160 K3 yavas; 6: 200 K3 yavas;
7: 160 K1 hizli; 8: 200 K1 hizli; 9: 160 K2 hizli; 10: 200 K2 hizli; 11: 160 K3 hizli; 12: 200 K3 hizli.

## single-factor-three-levels
F1 = firin (B, A, C) → N = 3: 1 B, 2 A, 3 C (sıralama yok, ilk görülme sırası).

## min-plan (factor-count-min, level-count-min)
Tek faktör `kalip` (K-1, K-2): N = 2: 1 K-1, 2 K-2.
Geçersiz: satırsız tablo (faktör yok); `basinc` yalnız `2` ile (Örnek 1'in tek seviyeli hâli); üç faktörün ortadaki
yalnız bir seviyeli (2·1·2).

## run-count-max ve factor-count-max
2^12: F1…F12, her biri S1 sonra S2 (24 satır). N = 4096. Satır 1: hepsi S1; satır 2: F1 = S2, kalanı S1;
satır 3: F2 = S2; satır 4096: hepsi S2. Faktör j, 2^(j−1) deneyde bir değişir. Plan blok kopyalamayla kuruldu:
tek faktörlü plan (S1), (S2); her yeni faktör için önceki plan önce S1, sonra S2 ile eklenir.
Denetim: her r için bölme-kalan kuralı ayrı hesapla karşılaştırıldı; ayrıca satır 1000: r−1 = 999, ikilik yazımı
11 1110 0111 (en sağ basamak F1) → F1…F10 = S2,S2,S2,S1,S1,S2,S2,S2,S2,S2, F11 = F12 = S1.
64×64: A (a01…a64), B (b01…b64); N = 4096. Satır r: A = a(((r−1) mod 64)+1), B = b(⌊(r−1)/64⌋+1).
Satır 65: a01 b02; satır 4096: a64 b64.
Hemen dışı: 17×241 = 4097 > 4096; 16·16·17 = 4352; 2^13 = 8192 (13 faktör) → INVALID_INPUT.

## text-length-max
32 kod noktası geçerli: faktör adı 32 × `f`; seviyeler 32 × `b` ve 31 × `a` + birleşik `é` (U+00E9). İkinci
faktör `u` seviyeleri 32 × U+1D538 ve `x`. N = 4; P = 1, 2.
33 kod noktası geçersiz: 33 × `b` seviye; 31 × `a` + `e` + U+0301 (ekranda 32 harf, 33 kod noktası); 33 × `f`
faktör adı.

## case-sensitive-names (Örnek 4)
Sicaklik (S1, S2), sicaklik (10, 10.0); run_column `faktor` (girdi sütunu adı). N = 4:
1 S1 10; 2 S2 10; 3 S1 10.0; 4 S2 10.0.
Geçersiz: `factor_column` `Faktor` (tablodaki ad `faktor`).

## labels-not-numbers
x (10, 10.0, 010), y (+1, -1, 1e3). N = 9; P = 1, 3.
1: 10 +1; 2: 10.0 +1; 3: 010 +1; 4: 10 -1; 5: 10.0 -1; 6: 010 -1; 7: 10 1e3; 8: 10.0 1e3; 9: 010 1e3.

## whitespace-exact
Sütunlar `" "` ve `seviye`; factor_column `" "`. Satırlar (" ", S1), (" ", "S1 "), (B, " "), (B, b).
F1 = `" "` (S1, "S1 "), F2 = B (" ", b). N = 4: 1 S1 " "; 2 "S1 " " "; 3 S1 b; 4 "S1 " b.
Çıkış sütunları `deney`, `" "`, `B`.

## first-appearance-order ve interleaved-rows
Satırlar Z/yuksek, A/2, Z/dusuk, A/1, A/10 → F1 = Z (yuksek, dusuk), F2 = A (2, 1, 10). N = 6; P = 1, 2.
1 yuksek 2; 2 dusuk 2; 3 yuksek 1; 4 dusuk 1; 5 yuksek 10; 6 dusuk 10. Alfabe ya da sayı sırası değil.

## shared-level-text
A (x, y), B (y, x): her faktörün sırası ayrı. N = 4: 1 x y; 2 y y; 3 x x; 4 y x.

## no-normalization
renk: `é` (U+00E9), `e` + U+0301 iki ayrı seviye (yinelenen çift değil). Tek faktör, N = 2.

## run-column-reuse
Tabloda `deney` adlı adı geçmeyen sütun (hücreleri `x`, `""`, `7`, `""`); run_column `deney` → çıkışta yeni deney
numarası sütunu. İkinci vektör: run_column = level_column adı `seviye`. Üçüncü: faktör `deney` varken run_column
`Deney` (yalnız harfi farklı) geçerli. Hepsi 2×2: F1 (p, q), F2 (m, n): 1 p m; 2 q m; 3 p n; 4 q n.
Geçersiz: run_column `sicaklik` (Örnek 1'deki faktör adı).

## unused-columns
Örnek 1'deki `not` sütunu; ayrıca faktör sütunundan önce gelen `aciklama` sütunu (boş ve serbest metin) çıktıya
girmez.

## Geçersiz (sözleşme maddeleri)
Yinelenen çift (Örnek 5; ayrıca araya başka satırlar girmiş `A/a1 … A/a1`); boş faktör ya da seviye hücresi; JSON
sayısı hücre (adı geçmeyen sütunda); factor_column = level_column; tabloda olmayan factor_column (yalnız harfi
farklı `Faktor`); boş run_column;
eksik run_column; fazladan `randomize`; başlık genişliğinde olmayan satır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
FS = ["faktor", "seviye"]


def P(satirlar, sutunlar=FS, faktor="faktor", seviye="seviye", deney="deney"):
    return {"table": T(sutunlar, [list(s) for s in satirlar]), "factor_column": faktor, "level_column": seviye,
            "run_column": deney}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, [list(s) for s in satirlar])}


def NUMARALI(satirlar):
    return [[str(i + 1)] + list(s) for i, s in enumerate(satirlar)]


def BLOK_PLAN(seviyeler):
    """Yalnız 4096 satırlık sınır vektörleri için: tümevarımlı blok kopyalama (her yeni faktörün her seviyesi
    için önceki planın tamamı); ilk faktör en hızlı değişir."""
    plan = [[]]
    for sev in seviyeler:
        plan = [onceki + [s] for s in sev for onceki in plan]
    return NUMARALI(plan)


def UZUN(faktorler):
    return [(ad, s) for ad, sev in faktorler for s in sev]


ORNEK1 = [("sicaklik", "150", "C"), ("sicaklik", "180", ""), ("basinc", "2", "bar"), ("basinc", "3", "")]
FSN = ["faktor", "seviye", "not"]
IKI12 = [(f"F{j}", ["S1", "S2"]) for j in range(1, 13)]
IKI13 = [(f"F{j}", ["S1", "S2"]) for j in range(1, 14)]
A64 = [f"a{i:02d}" for i in range(1, 65)]
B64 = [f"b{i:02d}" for i in range(1, 65)]
NFC = "\u00e9"
NFD = "e\u0301"
U = "\U0001d538"
PQMN = [("p", "m"), ("q", "m"), ("p", "n"), ("q", "n")]

VEKTORLER = [
    # bölümler
    {"id": "two-level-2x2", "case": "typical", "covers": ["two-level", "unused-columns"], "oracle": "two-level-2x2",
     "input": P(ORNEK1, FSN),
     "expected": SONUC(["deney", "sicaklik", "basinc"],
                       [("1", "150", "2"), ("2", "180", "2"), ("3", "150", "3"), ("4", "180", "3")])},
    {"id": "two-level-2x2x2", "case": "typical", "covers": ["labels-not-numbers", "two-level"],
     "oracle": "two-level-2x2x2",
     "input": P([("F1", "-1"), ("F1", "+1"), ("F2", "-1"), ("F2", "+1"), ("F3", "-1"), ("F3", "+1")], deney="no"),
     "expected": SONUC(["no", "F1", "F2", "F3"],
                       [("1", "-1", "-1", "-1"), ("2", "+1", "-1", "-1"), ("3", "-1", "+1", "-1"),
                        ("4", "+1", "+1", "-1"), ("5", "-1", "-1", "+1"), ("6", "+1", "-1", "+1"),
                        ("7", "-1", "+1", "+1"), ("8", "+1", "+1", "+1")])},
    {"id": "mixed-2x3", "case": "typical", "covers": ["interleaved-rows", "mixed-level"], "oracle": "mixed-2x3",
     "input": P([("hiz", "dusuk"), ("katki", "K1"), ("katki", "K2"), ("hiz", "yuksek"), ("katki", "K3")],
                ["ad", "deger"], "ad", "deger"),
     "expected": SONUC(["deney", "hiz", "katki"],
                       [("1", "dusuk", "K1"), ("2", "yuksek", "K1"), ("3", "dusuk", "K2"), ("4", "yuksek", "K2"),
                        ("5", "dusuk", "K3"), ("6", "yuksek", "K3")])},
    {"id": "mixed-2x3x2", "case": "typical", "covers": ["mixed-level"], "oracle": "mixed-2x3x2",
     "input": P(UZUN([("sicaklik", ["160", "200"]), ("katalizor", ["K1", "K2", "K3"]),
                      ("karistirma", ["yavas", "hizli"])])),
     "expected": SONUC(["deney", "sicaklik", "katalizor", "karistirma"],
                       [("1", "160", "K1", "yavas"), ("2", "200", "K1", "yavas"), ("3", "160", "K2", "yavas"),
                        ("4", "200", "K2", "yavas"), ("5", "160", "K3", "yavas"), ("6", "200", "K3", "yavas"),
                        ("7", "160", "K1", "hizli"), ("8", "200", "K1", "hizli"), ("9", "160", "K2", "hizli"),
                        ("10", "200", "K2", "hizli"), ("11", "160", "K3", "hizli"),
                        ("12", "200", "K3", "hizli")])},
    {"id": "single-factor-three-levels", "case": "typical", "covers": ["first-appearance-order", "single-factor"],
     "oracle": "single-factor-three-levels",
     "input": P([("firin", "B"), ("firin", "A"), ("firin", "C")]),
     "expected": SONUC(["deney", "firin"], [("1", "B"), ("2", "A"), ("3", "C")])},
    # sınırlar
    {"id": "min-plan", "case": "boundary", "covers": ["factor-count-min", "level-count-min", "single-factor"],
     "oracle": "min-plan",
     "input": P([("kalip", "K-1"), ("kalip", "K-2")]),
     "expected": SONUC(["deney", "kalip"], [("1", "K-1"), ("2", "K-2")])},
    {"id": "no-rows", "case": "invalid", "covers": ["factor-count-min"], "oracle": "sozlesme", "input": P([])},
    {"id": "single-level-factor", "case": "invalid", "covers": ["level-count-min"], "oracle": "sozlesme",
     "input": P([("sicaklik", "150", "C"), ("sicaklik", "180", ""), ("basinc", "2", "bar")], FSN)},
    {"id": "single-level-middle", "case": "invalid", "covers": ["level-count-min"], "oracle": "sozlesme",
     "input": P(UZUN([("A", ["a1", "a2"]), ("B", ["b1"]), ("C", ["c1", "c2"])]))},
    {"id": "run-count-4096-twelve-factors", "case": "boundary",
     "covers": ["factor-count-max", "run-count-max", "two-level"], "oracle": "run-count-max",
     "input": P(UZUN(IKI12)),
     "expected": SONUC(["deney"] + [ad for ad, _ in IKI12], BLOK_PLAN([sev for _, sev in IKI12]))},
    {"id": "run-count-4096-two-factors", "case": "boundary", "covers": ["mixed-level", "run-count-max"],
     "oracle": "run-count-max",
     "input": P(UZUN([("A", A64), ("B", B64)])),
     "expected": SONUC(["deney", "A", "B"], BLOK_PLAN([A64, B64]))},
    {"id": "run-count-4097", "case": "invalid", "covers": ["run-count-max"], "oracle": "sozlesme",
     "input": P(UZUN([("x", [f"x{i}" for i in range(1, 18)]), ("y", [f"y{i}" for i in range(1, 242)])]))},
    {"id": "run-count-4352", "case": "invalid", "covers": ["run-count-max"], "oracle": "sozlesme",
     "input": P(UZUN([("p", [f"p{i}" for i in range(1, 17)]), ("q", [f"q{i}" for i in range(1, 17)]),
                      ("r", [f"r{i}" for i in range(1, 18)])]))},
    {"id": "thirteen-factors", "case": "invalid", "covers": ["factor-count-max", "run-count-max"],
     "oracle": "sozlesme", "input": P(UZUN(IKI13))},
    {"id": "text-length-32", "case": "boundary", "covers": ["text-length-max"], "oracle": "text-length-max",
     "input": P([("f" * 32, "b" * 32), ("f" * 32, "a" * 31 + NFC), ("u", U * 32), ("u", "x")]),
     "expected": SONUC(["deney", "f" * 32, "u"],
                       [("1", "b" * 32, U * 32), ("2", "a" * 31 + NFC, U * 32), ("3", "b" * 32, "x"),
                        ("4", "a" * 31 + NFC, "x")])},
    {"id": "level-length-33", "case": "invalid", "covers": ["text-length-max"], "oracle": "sozlesme",
     "input": P([("f", "b" * 33), ("f", "c")])},
    {"id": "level-length-33-decomposed", "case": "invalid", "covers": ["no-normalization", "text-length-max"],
     "oracle": "sozlesme", "input": P([("f", "a" * 31 + NFD), ("f", "c")])},
    {"id": "factor-length-33", "case": "invalid", "covers": ["text-length-max"], "oracle": "sozlesme",
     "input": P([("f" * 33, "a"), ("f" * 33, "b")])},
    # uçlar
    {"id": "case-sensitive-names", "case": "edge",
     "covers": ["case-sensitive-names", "labels-not-numbers", "run-column-reuse"], "oracle": "case-sensitive-names",
     "input": P([("Sicaklik", "S1"), ("sicaklik", "10"), ("Sicaklik", "S2"), ("sicaklik", "10.0")], deney="faktor"),
     "expected": SONUC(["faktor", "Sicaklik", "sicaklik"],
                       [("1", "S1", "10"), ("2", "S2", "10"), ("3", "S1", "10.0"), ("4", "S2", "10.0")])},
    {"id": "labels-not-numbers", "case": "edge", "covers": ["labels-not-numbers"], "oracle": "labels-not-numbers",
     "input": P(UZUN([("x", ["10", "10.0", "010"]), ("y", ["+1", "-1", "1e3"])])),
     "expected": SONUC(["deney", "x", "y"],
                       [("1", "10", "+1"), ("2", "10.0", "+1"), ("3", "010", "+1"), ("4", "10", "-1"),
                        ("5", "10.0", "-1"), ("6", "010", "-1"), ("7", "10", "1e3"), ("8", "10.0", "1e3"),
                        ("9", "010", "1e3")])},
    {"id": "whitespace-exact", "case": "edge", "covers": ["whitespace-exact"], "oracle": "whitespace-exact",
     "input": P([(" ", "S1"), (" ", "S1 "), ("B", " "), ("B", "b")], [" ", "seviye"], " "),
     "expected": SONUC(["deney", " ", "B"],
                       [("1", "S1", " "), ("2", "S1 ", " "), ("3", "S1", "b"), ("4", "S1 ", "b")])},
    {"id": "first-appearance-order", "case": "edge", "covers": ["first-appearance-order", "interleaved-rows"],
     "oracle": "first-appearance-order",
     "input": P([("Z", "yuksek"), ("A", "2"), ("Z", "dusuk"), ("A", "1"), ("A", "10")], deney="no"),
     "expected": SONUC(["no", "Z", "A"],
                       [("1", "yuksek", "2"), ("2", "dusuk", "2"), ("3", "yuksek", "1"), ("4", "dusuk", "1"),
                        ("5", "yuksek", "10"), ("6", "dusuk", "10")])},
    {"id": "shared-level-text", "case": "edge", "covers": ["first-appearance-order", "shared-level-text"],
     "oracle": "shared-level-text",
     "input": P([("A", "x"), ("A", "y"), ("B", "y"), ("B", "x")]),
     "expected": SONUC(["deney", "A", "B"], [("1", "x", "y"), ("2", "y", "y"), ("3", "x", "x"), ("4", "y", "x")])},
    {"id": "no-normalization", "case": "edge", "covers": ["no-normalization"], "oracle": "no-normalization",
     "input": P([("renk", NFC), ("renk", NFD)]),
     "expected": SONUC(["deney", "renk"], [("1", NFC), ("2", NFD)])},
    {"id": "run-column-unused-name", "case": "edge", "covers": ["run-column-reuse", "unused-columns"],
     "oracle": "run-column-reuse",
     "input": P([("x", "F1", "p"), ("", "F1", "q"), ("7", "F2", "m"), ("", "F2", "n")], ["deney", "ad", "deger"],
                "ad", "deger"),
     "expected": SONUC(["deney", "F1", "F2"], NUMARALI(PQMN))},
    {"id": "run-column-level-name", "case": "edge", "covers": ["run-column-reuse"], "oracle": "run-column-reuse",
     "input": P([("F1", "p"), ("F1", "q"), ("F2", "m"), ("F2", "n")], deney="seviye"),
     "expected": SONUC(["seviye", "F1", "F2"], NUMARALI(PQMN))},
    {"id": "run-column-case-variant", "case": "edge", "covers": ["case-sensitive-names", "run-column-reuse"],
     "oracle": "run-column-reuse",
     "input": P([("deney", "p"), ("deney", "q"), ("F2", "m"), ("F2", "n")], deney="Deney"),
     "expected": SONUC(["Deney", "deney", "F2"], NUMARALI(PQMN))},
    {"id": "unused-columns", "case": "edge", "covers": ["unused-columns"], "oracle": "unused-columns",
     "input": P([("", "F1", "p"), ("serbest metin", "F1", "q"), ("", "F2", "m"), ("-", "F2", "n")],
                ["aciklama", "faktor", "seviye"]),
     "expected": SONUC(["deney", "F1", "F2"], NUMARALI(PQMN))},
    # geçersiz
    {"id": "duplicate-level", "case": "invalid", "oracle": "sozlesme",
     "input": P([("sicaklik", "150"), ("sicaklik", "150"), ("basinc", "2"), ("basinc", "3")])},
    {"id": "duplicate-level-interleaved", "case": "invalid", "covers": ["interleaved-rows"], "oracle": "sozlesme",
     "input": P([("A", "a1"), ("B", "b1"), ("A", "a2"), ("B", "b2"), ("A", "a1")])},
    {"id": "run-column-equals-factor", "case": "invalid", "covers": ["run-column-reuse"], "oracle": "sozlesme",
     "input": P(ORNEK1, FSN, deney="sicaklik")},
    {"id": "empty-factor-cell", "case": "invalid", "oracle": "sozlesme",
     "input": P([("A", "a1"), ("A", "a2"), ("", "b1")])},
    {"id": "empty-level-cell", "case": "invalid", "oracle": "sozlesme",
     "input": P([("A", "a1"), ("A", "a2"), ("A", "")])},
    {"id": "factor-column-case", "case": "invalid", "covers": ["case-sensitive-names"], "oracle": "sozlesme",
     "input": P(ORNEK1, FSN, faktor="Faktor")},
    {"id": "same-factor-level-column", "case": "invalid", "oracle": "sozlesme",
     "input": P(ORNEK1, FSN, seviye="faktor")},
    {"id": "number-cell-unused-column", "case": "invalid", "covers": ["unused-columns"], "oracle": "sozlesme",
     "input": {**P(ORNEK1, FSN), "table": T(FSN, [["sicaklik", "150", 5], ["sicaklik", "180", ""],
                                                   ["basinc", "2", "bar"], ["basinc", "3", ""]])}},
    {"id": "empty-run-column", "case": "invalid", "oracle": "sozlesme", "input": P(ORNEK1, FSN, deney="")},
    {"id": "missing-run-column", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in P(ORNEK1, FSN).items() if k != "run_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**P(ORNEK1, FSN), "randomize": "yes"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": P([("A", "a1"), ("A", "a2", "x")])},
]
