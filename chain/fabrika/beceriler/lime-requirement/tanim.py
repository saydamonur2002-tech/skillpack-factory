from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "lime-requirement"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the lime requirement per row as max(0, target pH - current pH) x buffer coefficient / liming "
            "material efficiency, exactly, rounded half-up, appended as a new column of the shared table.")
GOVDE = (
    "Her satırda mevcut toprak pH'ı (M, `current_ph_column`), hedef pH (Y, `target_ph_column`) ve tampon "
    "katsayısından (B, `buffer_column`; pH'ı bir birim yükseltmek için gereken saf kireç, CaCO₃ eşdeğeri) "
    "istekte verilen kireç malzemesi etkinlik oranıyla (e, `efficiency`) kireç ihtiyacını "
    "K = max(0, Y − M) × B / e olarak hesaplar ve `output_column` adıyla tablonun en sonuna ekler. Kaynak: genel "
    "toprak bilimi tanımı (pH tampon kapasitesi, etkin nötrleştirme oranı); kamu malı dayanak USDA NRCS toprak "
    "kalitesi bilgi notları (Soil Quality Indicators: Soil pH); yalnız tanım ve formül alınmıştır. Hiçbir "
    "laboratuvar yorum tablosu, tampon pH → kireç dönüşüm tablosu, hedef pH tablosu ya da etkinlik değeri "
    "gömülmez.\n\n"
    "Girdi: `table`, `current_ph_column`, `target_ph_column`, `buffer_column`, `efficiency` (ondalık metin), "
    "`output_column`, `decimals` (0–8 tam sayı); yedisi de zorunlu, başka alan yok; üç girdi sütunu adı "
    "birbirinden farklıdır.\n\n"
    "- Bir satır = bir toprak örneği ya da parsel. Tampon pH'tan katsayı türetme, katsayı seçimi, derinlik "
    "düzeltmesi, pH düşürme, yıllara bölme ve azami doz sınırı yoktur. Alan çarpanı ve birim dönüşümü yoktur; "
    "sonuç tampon katsayısının miktar birimindedir.\n"
    "- M ve Y: ondalık metin, 0 ≤ değer ≤ 14 (`0`, `-0`, `14` geçerli). B: ondalık metin, B ≥ 0 (`0` geçerli; "
    "sonuç sıfır). Negatif geçersiz.\n"
    "- `efficiency`: JSON metni olarak ondalık metin (JSON sayısı geçersiz), **oran olarak, yüzde değil** (%90 → "
    "`0.9`); 0 < e ≤ 1; `0`, `-0`, negatif, 1'den büyük (ör. `90`) ve `%` işareti geçersiz; satır olmasa da "
    "doğrulanır. Sabit parametredir, sütun değildir; varsayılan yoktur.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerli; boş, boşluklu, `+`, `.5`, `6.`, virgül, binlik ayraç, `%` ve üslü gösterim geçersiz; boş hücre sıfır "
    "sayılmaz).\n"
    "- Hesap kesin: Δ = Y − M; Δ ≤ 0 ise ihtiyaç 0 (geçersiz değil), değilse K = Δ × B / e. K, `decimals` kesir "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve her zaman tam o kadar kesir basamağıyla "
    "yazılır (`decimals` 0 ise nokta yok; `-0` yazılmaz). Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa "
    "(≥ 10^32, yuvarlamayla ulaşma dahil) girdi geçersizdir; Δ ≤ 0 iken sonuç 0'dır ve bu sınıra takılmaz.\n"
    "- Girdi sütunları ve hücreleri değişmeden kalır; satır sırası değişmez; aynı değerli satırlar ayrı ayrı "
    "hesaplanır. Adı geçmeyen sütunlar denetlenmez.\n\n"
    "Önkoşullar: sütun adları birebir dizgi eşitliğiyle eşlenir (harf duyarlı, kırpma ve normalleştirme yok; "
    "yalnız boşluktan oluşan ad boş sayılmaz; `\"\"` her alanda geçersiz); üç girdi sütunu tabloda vardır; "
    "`output_column` tabloda yoktur; her satır başlık genişliğindedir. Satırsız tablo: `efficiency`, `decimals` "
    "ve adlar denetlenir, yalnız `output_column` adı eklenir. Kurala uymayan tek bir hücre ya da alan bütün "
    "girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "current_ph_column", "target_ph_column", "buffer_column", "efficiency", "output_column",
                 "decimals"],
    "description": "Tablo, mevcut pH, hedef pH ve tampon katsayısı sütunları, etkinlik oranı, yeni sütun adı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "current_ph_column": SUTUN_ADI, "target_ph_column": SUTUN_ADI, "buffer_column": SUTUN_ADI,
        "efficiency": {"type": "string", "pattern": ONDALIK}, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["partial-efficiency", "pure-equivalent"]
SINIRLAR = ["buffer-zero", "decimals-range", "delta-zero", "efficiency-range", "fraction-digits-max",
            "integer-digits-max", "no-rows", "ph-range"]
UCLAR = ["column-name-exact", "equal-decimal-forms", "half-up-tie", "negative-zero", "not-a-tie",
         "untouched-columns"]
KAPSAM = {
    "partial-efficiency": "Etkinlik 0.9, beş parsel: pH farkı pozitif, negatif ve sıfır; `decimals` 2.",
    "pure-equivalent": "Etkinlik 1 (saf CaCO₃ eşdeğeri), `decimals` 0: tam yarı 52.5 → `53`, tampon 0 → `0`.",
    "ph-range": "pH `0`, `-0`, `14` ve `13.99999999` geçerli (mevcut ve hedef sütununda); `14.00000001` ve "
                "`-0.00000001` INVALID_INPUT.",
    "buffer-zero": "Tampon `0` ve `-0` geçerli, sonuç sıfır; `-0.00000001` INVALID_INPUT.",
    "efficiency-range": "Etkinlik `0.00000001` geçerli; `0`, `-0`, `1.00000001`, yüzde yazımı `90` ve JSON sayısı "
                        "`0.9` INVALID_INPUT; `1` ve `00.90` başka vektörlerde.",
    "delta-zero": "Δ = 0 → `0.00`; Δ = 0.00000001 hesaplanır; Δ = −0.00000001 → `0.00`.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; Δ ≤ 0 iken çok büyük tampon ve çok küçük etkinlikle "
                          "sonuç `0`; bölmeyle ya da yuvarlamayla 10^32'ye ulaşan sonuç INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı pH ve tampon kesin hesaplanır, ara yuvarlama yok; 9 kesir basamağı pH "
                           "hücresinde, tamponda ya da etkinlikte INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` adı eklenir; etkinlik `0`, eksik etkinlik, aynı girdi sütunu "
               "adı ve tabloda var olan `output_column` yine INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa, etkinlik 0.6 ile: 0.015 → `0.02`, 0.025 → `0.03`.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar (`0.12499999`, `0.12500001`) en yakına.",
    "negative-zero": "`-0` pH hücreleri sıfırdır ve olduğu gibi kalır; sıfır ihtiyaç `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`06.5`, `7.0`, `0200`, `6.500` gibi hücreler ve etkinlik `00.90` sayısal değeriyle "
                           "hesaplanır; hücreler olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş ve sayı olmayan metin taşınır; yinelenen parsel satırları "
                         "ayrı ayrı hesaplanır.",
    "column-name-exact": "`pH`, `ph` ve yalnız boşluk ` ` üç ayrı girdi sütunu; çıkış `PH` tabloda yok, geçerli; "
                         "harf farkıyla eşleşmeyen ad INVALID_INPUT.",
}
ORNEK_GECERLI = "partial-efficiency"
ORNEK_GECERSIZ = "efficiency-percent"
OGRETI = ("Kireç ihtiyacı, hedef pH ile mevcut pH farkının tampon katsayısıyla çarpımının malzeme etkinliğine "
          "bölümüdür; mevcut pH hedefe eşit ya da yüksekse ihtiyaç sıfırdır. Etkinlik bütün satırlar için tek bir "
          "orandır, yüzde değildir. Hesap kesin yapılır ve yalnız sonda bir kez `half_up` ile istenen kesir "
          "basamağına yuvarlanır; tek bir kurala uymayan hücre ya da alan bütün girdiyi geçersiz kılar.")
KAYNAK = ("Toprak pH tampon kapasitesi ve kireç ihtiyacı tanımı (pH farkı × tampon katsayısı / etkin nötrleştirme "
          "oranı); kamu malı dayanak USDA NRCS Soil Quality Indicators: Soil pH; yalnız tanım ve formül. Yuvarlama: "
          "IEEE 754-2008 roundTiesToAway tanımı ondalık basamağa uygulanmış. Beklenen sonuçlar beceri koşusundan "
          "önce elle hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile kesin değer ve yarım farkı "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: Δ = Y − M kesin; Δ ≤ 0 ise K = 0, değilse K = Δ × B / e kesin kesir; sonra `decimals`
basamağından sonraki kalan yarıyla karşılaştırılarak `half_up` (tam yarıda sıfırdan uzağa). Sonuç tam `decimals`
kesir basamağıyla yazılır; `decimals` 0 ise nokta yok. Çıkış: girdi tablosu aynen + sonda `output_column`.
Kısa vektörlerde sütunlar m (mevcut), y (hedef), b (tampon); çıkış k.

Varsayımlar ve notlar (sözleşme bu noktalarda açık değil ya da vektörle sınanamıyor):
- Tampon `-0`: sözleşme yalnız "`0` geçerlidir" der; ortak desen maddesindeki "`-0` sıfırdır" ve B ≥ 0 koşulundan
  `-0`'ın geçerli olduğu çıkarıldı (buffer-zero vektörü).
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı. Metin `"2"` vektörle sınandı.
- JSON'da yinelenen anahtar `INVALID_JSON`'dur (standart §5.2); vektör nesnesiyle ifade edilemediği için yazılmadı.
- Sözleşmede satır sayısı ya da tablo boyutu için ayrı bir sınır yok; yalnız standardın 65536 bayt girdi sınırı.

## partial-efficiency
Sözleşme Örnek 1, e = 0.9, decimals 2.
T1 Δ = 6.5 − 5.5 = 1; 1 × 200 / 0.9 = 2000/9 = 222.222… → 222.22.
T2 Δ = 6.5 − 6.8 = −0.3 ≤ 0 → 0.00.
T3 Δ = 6.0 − 5.25 = 0.75; 0.75 × 150 = 112.5; 112.5 / 0.9 = 125 → 125.00.
T4 Δ = 0 → 0.00.
T5 Δ = 6.3 − 4.85 = 1.45; 1.45 × 120 = 174; 174 / 0.9 = 1740/9 = 580/3 = 193.333… → 193.33.

## pure-equivalent
Sözleşme Örnek 2, e = 1, decimals 0. 1.5 × 35 = 52.5 → tam yarı → 53; 0.4 × 2.5 = 1 → 1; tampon 0 → 0.

## ph-range
e = 1, decimals 0. (m, y, b): (0, 14, 1) → 14 × 1 = 14; (-0, 14, 1) → 14; (14, 0, 5) → Δ = −14 → 0;
(14, 14, 5) → 0; (0, -0, 5) → Δ = 0 → 0; (13.99999999, 14, 100000000) → 0.00000001 × 10^8 = 1 → 1.
Mevcut pH `14.00000001` (> 14) ve hedef pH `-0.00000001` (< 0) → INVALID_INPUT.

## buffer-zero
e = 0.75, decimals 2. (5, 6, 0) → 1 × 0 = 0 → 0.00; (5, 6, -0) → 0 → 0.00; (5, 6.5, 3) → 1.5 × 3 / 0.75 = 6 → 6.00.
Tampon `-0.00000001` → INVALID_INPUT.

## efficiency-range
e = 0.00000001 (en küçük pozitif), decimals 2. (6.0, 6.5, 0.00000002) → 0.5 × 0.00000002 = 0.00000001;
/ 0.00000001 = 1 → 1.00. (5, 6, 3) → 3 / 0.00000001 = 300000000 → 300000000.00.
Etkinlik `0`, `-0` (0 < e gerekir), `1.00000001` (> 1), `90` (yüzde yazımı) ve JSON sayısı 0.9 → INVALID_INPUT.
e = 1 sınırı pure-equivalent vektöründe.

## delta-zero
e = 0.9, decimals 2. (5.5, 5.5, 900000000) → Δ = 0 → 0.00. (5.5, 5.50000001, 900000000) → 0.00000001 ×
900000000 = 9; 9 / 0.9 = 10 → 10.00. (5.50000001, 5.5, 900000000) → Δ < 0 → 0.00.

## decimals-range
decimals 0: pure-equivalent vektörü (nokta yazılmaz).
decimals 8, e = 0.7: (5, 6, 1) → 1 / 0.7 = 10/7 = 1.42857142|857… → 1.42857143; (4, 6, 1) → 2 / 0.7 = 20/7 =
2.85714285|714… → 2.85714286; (6, 6.5, 0.35) → 0.175 / 0.7 = 0.25 → 0.25000000.
decimals 9, -1 ve metin "2" → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. e = 1, decimals 0: (0, 1, N) → N (32 basamak); (6, 6.00000001, N) → N × 10^-8 =
999999999999999999999999.99999999 → half_up → 10^24 = 1 ve 24 sıfır; (7, 6, N) → Δ < 0 → 0.
e = 0.00000001, decimals 0: (7, 6, N) → 0; (6, 6, N) → 0 (Δ ≤ 0 sınıra takılmaz); (0, 0.00000001, 1) →
0.00000001 / 0.00000001 = 1 → 1.
e = 0.9: (0, 1, N) → N / 0.9 = 111111111111111111111111111111110 (33 basamak) → INVALID_INPUT.
e = 1: (0, 1, N.5) → N.5 → half_up → 10^32 → INVALID_INPUT (yuvarlamayla ulaşma).

## fraction-digits-max
e = 1, decimals 8. (5.12345678, 6.12345679, 1) → Δ = 1.00000001 → 1.00000001. (6.00000001, 6.00000002,
0.12345678) → 0.00000001 × 0.12345678 = 0.0000000012345678 → 8. basamaktan sonrası < yarı → 0.00000000 (ara
yuvarlama yok). (5, 6, 0.00000001) → 0.00000001.
pH `6.123456789`, tampon `1.000000001` ve etkinlik `0.900000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: columns [m, y, b], rows [], e = 0.9, decimals 2, output k → columns [m, y, b, k], rows [].
Satırsız tabloda etkinlik `0`, etkinlik alanının hiç verilmemesi, current_ph_column = target_ph_column = m ve
output_column = b (zaten var) → INVALID_INPUT.

## half-up-tie
e = 0.6, decimals 2. (5, 6, 0.009) → 0.009 / 0.6 = 0.015 → tam yarı → 0.02. (6, 6.5, 0.03) → 0.015 / 0.6 = 0.025
→ 0.03. Tamsayıya yarı (52.5 → 53) pure-equivalent vektöründe.

## not-a-tie
e = 1, decimals 2. (5, 6, 0.12499999) → 0.12499999 → yarının altında → 0.12; (5, 6, 0.12500001) → yarının
üstünde → 0.13. Devirli sonuçlar (2000/9, 580/3, 10/7) partial-efficiency ve decimals-eight vektörlerinde.

## negative-zero
e = 1, decimals 2. (-0, 0, 5) → Δ = 0 → 0.00; (-0, 1, 5) → 5.00; (0, -0, 5) → Δ = 0 → 0.00. Hücreler `-0`
kalır.

## equal-decimal-forms
e = `00.90` = 0.9, decimals 2. (06.5, 7.0, 0200) → 0.5 × 200 / 0.9 = 1000/9 = 111.111… → 111.11;
(5.50, 6.500, 090) → 1 × 90 / 0.9 = 100 → 100.00; (4.0, 6.25, 16) → 2.25 × 16 = 36; 36 / 0.9 = 40 → 40.00.

## untouched-columns
e = 0.8, decimals 1. not sütunu "", "abc", "x" denetlenmez. T1 iki kez (5, 6, 40) → 40 / 0.8 = 50 → 50.0 her
satırda; T2 (6.2, 5.9, 40) → Δ < 0 → 0.0; T3 (4.5, 6, 7) → 1.5 × 7 = 10.5; / 0.8 = 13.125 → 13.1.

## column-name-exact
Tablo ["pH", "ph", " "]: current_ph_column "pH", target_ph_column "ph", buffer_column " ", output_column "PH",
e = 1, decimals 0. (5, 6, 10) → 10.
Tablo ["pH", "hedef", "b"] ile current_ph_column "ph" (harf farkı) → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def L(tablo, verim="1", ondalik=2, mevcut="m", hedef="y", tampon="b", cikti="k"):
    return {"table": tablo, "current_ph_column": mevcut, "target_ph_column": hedef, "buffer_column": tampon,
            "efficiency": verim, "output_column": cikti, "decimals": ondalik}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
MYB = ["m", "y", "b"]
MYBK = ["m", "y", "b", "k"]
N = "9" * 32
ORNEK1 = [["T1", "5.5", "6.5", "200"], ["T2", "6.8", "6.5", "300"], ["T3", "5.25", "6.0", "150"],
          ["T4", "6.5", "6.5", "200"], ["T5", "4.85", "6.3", "120"]]
ORNEK2 = [["4.9", "6.4", "35"], ["5.6", "6.0", "2.5"], ["5.0", "6.0", "0"]]
PH_SINIR = [["0", "14", "1"], ["-0", "14", "1"], ["14", "0", "5"], ["14", "14", "5"], ["0", "-0", "5"],
            ["13.99999999", "14", "100000000"]]
TAMPON0 = [["5", "6", "0"], ["5", "6", "-0"], ["5", "6.5", "3"]]
VERIM_MIN = [["6.0", "6.5", "0.00000002"], ["5", "6", "3"]]
DELTA0 = [["5.5", "5.5", "900000000"], ["5.5", "5.50000001", "900000000"], ["5.50000001", "5.5", "900000000"]]
ONDALIK8 = [["5", "6", "1"], ["4", "6", "1"], ["6", "6.5", "0.35"]]
BUYUK = [["0", "1", N], ["6", "6.00000001", N], ["7", "6", N]]
BUYUK_SIFIR = [["7", "6", N], ["6", "6", N], ["0", "0.00000001", "1"]]
KESIR8 = [["5.12345678", "6.12345679", "1"], ["6.00000001", "6.00000002", "0.12345678"], ["5", "6", "0.00000001"]]
YARI = [["5", "6", "0.009"], ["6", "6.5", "0.03"]]
YARI_DEGIL = [["5", "6", "0.12499999"], ["5", "6", "0.12500001"]]
EKSI_SIFIR = [["-0", "0", "5"], ["-0", "1", "5"], ["0", "-0", "5"]]
BICIM = [["06.5", "7.0", "0200"], ["5.50", "6.500", "090"], ["4.0", "6.25", "16"]]
DOKUNMA = [["T1", "", "5", "6", "40"], ["T1", "abc", "5", "6", "40"], ["T2", "x", "6.2", "5.9", "40"],
           ["T3", "", "4.5", "6", "7"]]
TEK = [["5", "6", "10"]]


def BOZUK(m="5", y="6", b="10"):
    """İlk satırı geçerli, ikinci satırında verilen hücre bozuk tablo."""
    return T(MYB, [["5.5", "6.5", "200"], [m, y, b]])


VEKTORLER = [
    # bölümler
    {"id": "partial-efficiency", "case": "typical", "covers": ["partial-efficiency"],
     "oracle": "partial-efficiency",
     "input": L(T(["parsel", "ph", "hedef", "tampon"], ORNEK1), "0.9", 2, "ph", "hedef", "tampon", "kirec"),
     "expected": SONUC(["parsel", "ph", "hedef", "tampon", "kirec"],
                       EK(ORNEK1, ["222.22", "0.00", "125.00", "0.00", "193.33"]))},
    {"id": "pure-equivalent", "case": "typical", "covers": ["decimals-range", "efficiency-range", "half-up-tie",
                                                             "pure-equivalent"],
     "oracle": "pure-equivalent", "input": L(T(MYB, ORNEK2), "1", 0),
     "expected": SONUC(MYBK, EK(ORNEK2, ["53", "1", "0"]))},
    # sınırlar: pH
    {"id": "ph-range", "case": "boundary", "covers": ["ph-range"], "oracle": "ph-range",
     "input": L(T(MYB, PH_SINIR), "1", 0), "expected": SONUC(MYBK, EK(PH_SINIR, ["14", "14", "0", "0", "0", "1"]))},
    {"id": "ph-current-above-14", "case": "invalid", "covers": ["ph-range"], "oracle": "sozlesme",
     "input": L(BOZUK(m="14.00000001", y="14"))},
    {"id": "ph-target-below-0", "case": "invalid", "covers": ["ph-range"], "oracle": "sozlesme",
     "input": L(BOZUK(m="0", y="-0.00000001"))},
    # sınırlar: tampon
    {"id": "buffer-zero", "case": "boundary", "covers": ["buffer-zero"], "oracle": "buffer-zero",
     "input": L(T(MYB, TAMPON0), "0.75"), "expected": SONUC(MYBK, EK(TAMPON0, ["0.00", "0.00", "6.00"]))},
    {"id": "buffer-negative", "case": "invalid", "covers": ["buffer-zero"], "oracle": "sozlesme",
     "input": L(BOZUK(b="-0.00000001"))},
    # sınırlar: etkinlik
    {"id": "efficiency-min", "case": "boundary", "covers": ["efficiency-range"], "oracle": "efficiency-range",
     "input": L(T(MYB, VERIM_MIN), "0.00000001"),
     "expected": SONUC(MYBK, EK(VERIM_MIN, ["1.00", "300000000.00"]))},
    {"id": "efficiency-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "0")},
    {"id": "efficiency-negative-zero", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "-0")},
    {"id": "efficiency-above-one", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "1.00000001")},
    {"id": "efficiency-percent", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "90")},
    {"id": "efficiency-json-number", "case": "invalid", "covers": ["efficiency-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), 0.9)},
    # sınırlar: pH farkı
    {"id": "delta-zero", "case": "boundary", "covers": ["delta-zero"], "oracle": "delta-zero",
     "input": L(T(MYB, DELTA0), "0.9"), "expected": SONUC(MYBK, EK(DELTA0, ["0.00", "10.00", "0.00"]))},
    # sınırlar: decimals
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": L(T(MYB, ONDALIK8), "0.7", 8),
     "expected": SONUC(MYBK, EK(ONDALIK8, ["1.42857143", "2.85714286", "0.25000000"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "1", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "1", -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": L(T(MYB, TEK), "1", "2")},
    # sınırlar: 32 tam basamak
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": L(T(MYB, BUYUK), "1", 0),
     "expected": SONUC(MYBK, EK(BUYUK, [N, "1" + "0" * 24, "0"]))},
    {"id": "integer-digits-non-positive-delta", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": L(T(MYB, BUYUK_SIFIR), "0.00000001", 0),
     "expected": SONUC(MYBK, EK(BUYUK_SIFIR, ["0", "0", "1"]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": L(T(MYB, [["0", "1", N]]), "0.9", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": L(T(MYB, [["0", "1", N + ".5"]]), "1", 0)},
    # sınırlar: 8 kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": L(T(MYB, KESIR8), "1", 8),
     "expected": SONUC(MYBK, EK(KESIR8, ["1.00000001", "0.00000000", "0.00000001"]))},
    {"id": "fraction-digits-over-ph", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": L(BOZUK(y="6.123456789"), "1", 8)},
    {"id": "fraction-digits-over-buffer", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": L(BOZUK(b="1.000000001"), "1", 8)},
    {"id": "fraction-digits-over-efficiency", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": L(T(MYB, TEK), "0.900000001", 8)},
    # sınırlar: satırsız tablo
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": L(T(MYB, []), "0.9"), "expected": SONUC(MYBK, [])},
    {"id": "no-rows-efficiency-zero", "case": "invalid", "covers": ["efficiency-range", "no-rows"],
     "oracle": "sozlesme", "input": L(T(MYB, []), "0")},
    {"id": "no-rows-efficiency-missing", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": {k: v for k, v in L(T(MYB, []), "0.9").items() if k != "efficiency"}},
    {"id": "no-rows-same-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": L(T(MYB, []), "0.9", hedef="m")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": L(T(MYB, []), "0.9", cikti="b")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": L(T(MYB, YARI), "0.6"), "expected": SONUC(MYBK, EK(YARI, ["0.02", "0.03"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": L(T(MYB, YARI_DEGIL), "1"), "expected": SONUC(MYBK, EK(YARI_DEGIL, ["0.12", "0.13"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": L(T(MYB, EKSI_SIFIR), "1"), "expected": SONUC(MYBK, EK(EKSI_SIFIR, ["0.00", "5.00", "0.00"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": L(T(MYB, BICIM), "00.90"), "expected": SONUC(MYBK, EK(BICIM, ["111.11", "100.00", "40.00"]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": L(T(["parsel", "not", "m", "y", "b"], DOKUNMA), "0.8", 1),
     "expected": SONUC(["parsel", "not", "m", "y", "b", "k"], EK(DOKUNMA, ["50.0", "50.0", "0.0", "13.1"]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": L(T(["pH", "ph", " "], TEK), "1", 0, "pH", "ph", " ", "PH"),
     "expected": SONUC(["pH", "ph", " ", "PH"], [["5", "6", "10", "10"]])},
    {"id": "column-name-case-mismatch", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": L(T(["pH", "hedef", "b"], TEK), "1", 0, "ph", "hedef", "b")},
    # önkoşullar ve şema
    {"id": "target-empty", "case": "invalid", "oracle": "sozlesme", "input": L(BOZUK(y=""))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**L(T(MYB, TEK), "0.9"), "depth": "20"}},
]
