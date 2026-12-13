from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "water-balance-nrw"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the IWA water balance terms non-revenue water, NRW percent, water losses and real losses per row "
            "exactly and append them as four columns of the shared table. Use it for water audits.")
GOVDE = (
    "Her satırda (bir dengeleme birimi, ör. bölge × dönem) sisteme giren su G, faturalı yetkili tüketim F, "
    "faturasız yetkili tüketim U ve görünür kayıp A hacimlerinden IWA su dengesinin dört bileşenini hesaplar ve "
    "sabit adlı `nrw`, `nrw_percent`, `water_losses`, `real_losses` sütunlarını bu sırayla tablonun sonuna ekler. "
    "Girdi sütunları ve hücreleri, satır sayısı ve sırası değişmez. Kaynak: IWA standart su dengesi terimleri "
    "(Lambert ve Hirner 2000) ve ABD EPA 816-F-13-002 (2013); yalnız terim tanımları kullanılır.\n\n"
    "Girdi: `table`, `system_input_column`, `billed_authorized_column`, `unbilled_authorized_column`, "
    "`apparent_losses_column` ve `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok; dört sütun adı "
    "birbirinden farklıdır. Birimler aynıdır (m³ beklenir), dönüşüm yoktur.\n\n"
    "- nrw = G − F; nrw_percent = (G − F) / G × 100; water_losses = G − (F + U); real_losses = (G − (F + U)) − A. "
    "Hesap kesin kesirle; kayan nokta yok.\n"
    "- Dört hücre ondalık metin ve ≥ 0 (`-0`, `-0.0` sıfırdır). Her satırda real_losses ≥ 0, yani G ≥ F + U + A; "
    "real_losses = 0 geçerlidir. Eksi fiziki kayıp tek satırda bile bütün girdiyi INVALID_INPUT yapar.\n"
    "- G = 0 geçerlidir (F = U = A = 0): nrw, water_losses, real_losses sıfır yazılır, nrw_percent hücresi boş "
    "metin `\"\"`.\n"
    "- Her çıktı kendi kesin değerinden `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve "
    "tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); bir çıktı diğerinin yuvarlanmış "
    "değerinden hesaplanmaz. `-0` yazılmaz. Yazılacak değer 32 tam basamağa sığmazsa girdi geçersizdir.\n"
    "- Satırlar bağımsızdır; anahtar kavramı yoktur, aynı bölge ve dönem birleştirilmez.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç, kırpma yok); adı geçen dört "
    "sütun tabloda vardır; dört çıkış adı tabloda yoktur; sütun adları birebir dizgi eşitliğiyle eşlenir (harf "
    "duyarlı, yalnız boşluktan oluşan ad geçerlidir); her satır başlık genişliğindedir; adı geçmeyen sütunlar "
    "denetlenmez. Kurala uymayan tek bir hücre ya da satır bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: dört "
    "sütun adı eklenir; sütunların varlığı, ad çakışması ve `decimals` yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "system_input_column", "billed_authorized_column", "unbilled_authorized_column",
                 "apparent_losses_column", "decimals"],
    "description": "Tablo; sisteme giren, faturalı yetkili, faturasız yetkili tüketim ve görünür kayıp sütunlarının "
                   "adları; kesir basamağı.",
    "properties": {
        "table": TABLO, "system_input_column": SUTUN_ADI, "billed_authorized_column": SUTUN_ADI,
        "unbilled_authorized_column": SUTUN_ADI, "apparent_losses_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["extra-columns", "multi-zone"]
SINIRLAR = ["cell-nonnegative", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "real-losses-nonnegative", "zero-input"]
UCLAR = ["duplicate-keys", "equal-decimal-forms", "half-up-tie", "independent-rounding", "name-matching",
         "negative-zero", "not-a-tie"]
KAPSAM = {
    "multi-zone": "Dört bölge, `decimals` 2: tipik denge, kesirli hacimler, 2/3 oranı ve G = 0 satırı.",
    "extra-columns": "Adı geçmeyen sütunlarda boş, boşluklu ve sayı olmayan metin aynen kalır; adı geçen sütunlar "
                     "tablonun herhangi bir yerinde.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"` ve `true` INVALID_INPUT.",
    "real-losses-nonnegative": "G = F + U + A (fiziki kayıp 0) ve 0.00000001 fazlası geçerli; 0.00000001 eksik "
                               "fiziki kayıp, F + U > G ve F > G INVALID_INPUT (ilk satır geçerli olsa da).",
    "zero-input": "G = 0 satırında yüzde boş metin, diğerleri sıfır; G = 0.00000001 yüzdesi 100. G = 0 iken A "
                  "0.00000001 INVALID_INPUT.",
    "cell-nonnegative": "`-0`, `-0.0`, `-0.00000000` sıfırdır ve geçerli; `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 dokuzlu G ve 32 dokuz.5 G (`decimals` 1) geçerli; 32 dokuz.5, `decimals` 0 ile "
                          "yuvarlamada 10^32 olur → INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: dört sütun adı eklenir; `decimals` 9 ve tablodaki `real_losses` adı yine "
               "INVALID_INPUT.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: 96.25 → 96.3, 0.005 → 0.01, 12.5 → 13.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan değerler en yakına: yüzde 0.005000005 → 0.01, 0.004999995 → 0.00.",
    "independent-rounding": "Her çıktı kendi kesin değerinden yuvarlanır: yazılan fiziki kayıp, yazılan su kaybı "
                            "eksi A değildir.",
    "negative-zero": "`-0` biçimli hücreler sıfır sayılır; sıfır sonuç `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`0100`, `0090.50`, `5.00000000`, `000` sayısal değeriyle hesaplanır; hücreler olduğu "
                           "gibi kalır.",
    "duplicate-keys": "Aynı bölge ve dönemi taşıyan iki satır birleştirilmez, ayrı ayrı hesaplanır.",
    "name-matching": "Yalnız boşluktan oluşan sütun adı ve harf duyarlı eşleme: `giren` ile `Giren` ayrı; tablodaki "
                     "`NRW` çıkış adı `nrw` ile çakışmaz.",
}
ORNEK_GECERLI = "multi-zone"
ORNEK_GECERSIZ = "real-losses-negative"
OGRETI = ("Gelir getirmeyen su G − F, su kaybı G − (F + U), fiziki kayıp su kaybı eksi görünür kayıptır; yüzde "
          "(G − F) / G × 100. Hepsi kesin kesirle hesaplanır ve her biri kendi kesin değerinden bir kez yuvarlanır. "
          "Eksi fiziki kayıp tutarsız veridir ve bütün girdiyi geçersiz kılar; G = 0 ise yalnız yüzde boş kalır.")
KAYNAK = ("Terimler: IWA standart su dengesi (Lambert ve Hirner 2000, \"Losses from Water Supply Systems: Standard "
          "Terminology and Recommended Performance Measures\") ve ABD EPA, \"Water Audits and Water Loss Control for "
          "Public Water Systems\" (EPA 816-F-13-002, 2013); hiçbir tablo ya da örnek kopyalanmadı, yalnız tanımlar. "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda G giren, F faturalı, U faturasız, A görünür kayıp. nrw = G − F; yüzde = (G − F) / G × 100;
su kaybı = G − (F + U); fiziki = su kaybı − A. Her çıktı kendi kesin değerinden `half_up` ile yuvarlandı. Çıkış
sütunları girdi sütunlarından sonra `nrw`, `nrw_percent`, `water_losses`, `real_losses`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da şemaya yansımıyor):
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazılır ve `2.0` orada `2` olur, girdi
  geçerli hâle gelir. Sözleşmedeki `2.0` kuralı bu yüzden vektörle sınanmadı.
- Tablodaki `NRW` adı `nrw` ile çakışmaz: sözleşmenin birebir dizgi eşitliği kuralından çıkarıldı.
- Geçersizlik sırası ya da hangi kuralın önce denetlendiği sonucu değiştirmez; hepsi aynı hata zarfıdır.

## multi-zone
decimals 2.
K1: G 12500, F 9800, U 350, A 410 → nrw 2700; yüzde 2700/12500 × 100 = 21.6 → 21.60; su kaybı 12500 − 10150 = 2350;
fiziki 2350 − 410 = 1940.
K2: G 8400.5, F 6100.25, U 120, A 95.75 → nrw 2300.25; yüzde 230025/8400.5 = 27.3822… (8400.5 × 27.38 = 230005.69,
kalan 19.31 → 0.0023) → 27.38; su kaybı 8400.5 − 6220.25 = 2180.25; fiziki 2180.25 − 95.75 = 2084.50.
K3: G 3, F 2, U 0, A 0 → nrw 1; yüzde 100/3 = 33.333… → 33.33; su kaybı 1; fiziki 1.
K4: G 0, F 0, U 0, A 0 → 0.00, boş, 0.00, 0.00.

## extra-columns
decimals 1. Sütun sırası: not, al, si, aciklama, ba, ua (adı geçen sütunlar dağınık).
Satır 1: G 500, F 400, U 20, A 30 → nrw 100.0; yüzde 20.0; su kaybı 80.0; fiziki 50.0.
Satır 2: G 1000, F 1000, U 0, A 0 → 0.0, 0.0 (100'de 0), 0.0, 0.0.
`not` ve `aciklama` hücreleri (`""`, `" x "`, `abc`, `-5`) denetlenmez, aynen yazılır.

## decimals-range
decimals 0: G 8, F 7.5, U 0, A 0.25 → nrw 0.5 → 1; yüzde 0.5/8 × 100 = 6.25 → 6; su kaybı 0.5 → 1; fiziki 0.25 → 0.
G 7, F 2, U 1, A 1 → nrw 5; yüzde 500/7 = 71.43… → 71; su kaybı 4; fiziki 3. Nokta yazılmaz.
Üçüncü satır G 4, F 3.5, U 0, A 0 → nrw 0.5 → 1; yüzde 12.5 → 13; su kaybı 0.5 → 1; fiziki 0.5 → 1 (tam yarılar).
decimals 8: G 3, F 1, U 0.5, A 0.25 → 2.00000000; 200/3 = 66.66666666|67… → 66.66666667; 1.50000000; 1.25000000.
G 7, F 1, U 0, A 0 → 6.00000000; 600/7 = 85.71428571|43… → 85.71428571; 6.00000000; 6.00000000.
decimals 9, -1, `"2"`, `true` → INVALID_INPUT. Satırsız tabloda decimals 9 → INVALID_INPUT.

## real-losses-nonnegative
decimals 8. G 100, F 90, U 5, A 5 → nrw 10; yüzde 10; su kaybı 5; fiziki 0 → 0.00000000 (sınırın kendisi, geçerli).
G 100.00000001, F 90, U 5, A 5 → nrw 10.00000001; yüzde 1000.000001/100.00000001 = 10.0000000099999… →
10.00000001; su kaybı 5.00000001; fiziki 0.00000001.
Geçersiz: ilk satır G 100, F 90, U 5, A 5 (geçerli) ve ikinci satır G 100, F 90, U 5, A 5.00000001 → fiziki
−0.00000001 → INVALID_INPUT. G 100, F 90, U 10.00000001, A 0 → su kaybı −0.00000001 → INVALID_INPUT. G 100,
F 100.00000001, U 0, A 0 → nrw eksi → INVALID_INPUT.

## zero-input
decimals 8. G 0 (F, U, A 0) → 0.00000000, boş, 0.00000000, 0.00000000. G 0.00000001, F 0, U 0, A 0 →
nrw 0.00000001; yüzde 100 → 100.00000000; su kaybı 0.00000001; fiziki 0.00000001.
G 0, F 0, U 0, A 0.00000001 → fiziki −0.00000001 → INVALID_INPUT.

## cell-nonnegative
F `-0.00000001` (G 5) → INVALID_INPUT. Geçerli taraf `negative-zero` bölümünde.

## integer-digits-max
N = 32 dokuz. decimals 0: G N, F 0, U 0, A 0 → nrw N, yüzde 100, su kaybı N, fiziki N.
G N.5, F 0.5, U 0, A 0 → nrw N (kesin), yüzde 100·N/(N + 0.5) = 100 − 50/(N + 0.5) → 99.99… → 100; su kaybı N;
fiziki N. G N.4, F 0 → N.4 → N; yüzde 100.
decimals 1: G N.5, F 0, U 0, A 0 → N.5, 100.0, N.5, N.5 (32 tam basamak, geçerli).
decimals 0: G N.5, F 0, U 0, A 0 → nrw N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
decimals 8: G 1.00000003, F 0.00000001, U 0.00000001, A 0.00000001 → nrw 1.00000002; yüzde
100 × 1.00000002 / 1.00000003 = 100 × (1 − 0.00000001/1.00000003) = 99.99999900000003… → 99.99999900;
su kaybı 1.00000001; fiziki 1.00000000. G `1.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
columns [zone, si, ba, ua, al], rows [] → columns + nrw, nrw_percent, water_losses, real_losses; rows [].
Satırsız, decimals 9 → INVALID_INPUT. Satırsız, tabloda `real_losses` sütunu → INVALID_INPUT.

## half-up-tie
decimals 1: G 640, F 512.5, U 31.25, A 16 → nrw 127.5; yüzde 127.5/640 × 100 = 19.921875 → 19.9; su kaybı
640 − 543.75 = 96.25 → 96.3; fiziki 80.25 → 80.3.
decimals 1: G 2400.5, F 1800, U 100.25, A 60 → 600.5; 25.0156… → 25.0; 500.25 → 500.3; 440.25 → 440.3.
Tamsayı yarıları (12.5 → 13) `decimals-range` bölümünde, 0.005 → 0.01 `not-a-tie` bölümünde.

## not-a-tie
decimals 2: G 3, F 1, U 0, A 0 → 2.00, 200/3 = 66.666… → 66.67, 2.00, 2.00.
G 7.5, F 7.49999999 → nrw 0.00000001 → 0.00; yüzde 0.000000133… → 0.00; 0.00; 0.00.
G 200, F 199.98999999 → nrw 0.01000001 → 0.01; yüzde 0.005000005 (yarının üstü) → 0.01; 0.01; 0.01.
G 200, F 199.99000001 → nrw 0.00999999 → 0.01; yüzde 0.004999995 (yarının altı) → 0.00; 0.01; 0.01.
G 10, F 9.995, U 0, A 0.005 → nrw 0.005 → tam yarı → 0.01; yüzde 0.05 → 0.05; su kaybı 0.005 → 0.01; fiziki 0 →
0.00 (yazılan su kaybı 0.01 eksi A 0.005 değil; bağımsız yuvarlama).

## independent-rounding
decimals 1: G 10, F 9.95, U 0, A 0.04 → nrw 0.05 → 0.1; yüzde 0.5 → 0.5; su kaybı 0.05 → 0.1; fiziki 0.01 → 0.0.
Yazılan su kaybı eksi A (0.1 − 0.04 = 0.06) yazılan fiziki kayıp değildir.
İkinci örnek (`not-a-tie` vektörünün son satırı) `not-a-tie` bölümünde.

## negative-zero
decimals 2: G 5, F `-0`, U `-0.0`, A `-0.00000000` → nrw 5.00, yüzde 100.00, su kaybı 5.00, fiziki 5.00.
G `-0`, F `0`, U `-0`, A `-0.0` → G = 0 → 0.00, boş, 0.00, 0.00 (`-0.00` değil).

## equal-decimal-forms
decimals 2: G `0100`, F `0090.50`, U `5.00000000`, A `000` → nrw 9.5 → 9.50; yüzde 9.5/100 × 100 = 9.50; su kaybı
4.50; fiziki 4.50. Hücreler aynen kalır.

## duplicate-keys
decimals 0: (Z, 2026-02) G 100, F 60, U 10, A 5 → 40, 40, 30, 25. (Z, 2026-02) G 50, F 40, U 0, A 5 → 10, 20, 10, 5.
İki satır ayrı yazılır (toplansaydı G 150, F 100 olurdu).

## name-matching
Sütunlar `giren`, `Giren`, `" "`, `ua`, `al`, `NRW`. İstek: G `giren`, F `" "`. decimals 2.
G 250, F 125, U 25, A 12.5 → nrw 125.00; yüzde 50.00; su kaybı 100.00; fiziki 87.50. `Giren` (999) ve `NRW`
denetlenmez, aynen yazılır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C4 = ["nrw", "nrw_percent", "water_losses", "real_losses"]
S = ["si", "ba", "ua", "al"]


def WB(satirlar, ondalik=2, sutunlar=S, g="si", f="ba", u="ua", a="al"):
    return {"table": T(sutunlar, satirlar), "system_input_column": g, "billed_authorized_column": f,
            "unbilled_authorized_column": u, "apparent_losses_column": a, "decimals": ondalik}


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar + C4, [r + e for r, e in zip(satirlar, ekler)])}


N = "9" * 32
MZ_S = ["bolge", "donem", "si", "ba", "ua", "al"]
MZ = [["K1", "2026-01", "12500", "9800", "350", "410"], ["K2", "2026-01", "8400.5", "6100.25", "120", "95.75"],
      ["K3", "2026-01", "3", "2", "0", "0"], ["K4", "2026-01", "0", "0", "0", "0"]]
EC_S = ["not", "al", "si", "aciklama", "ba", "ua"]
EC = [["", "30", "500", " x ", "400", "20"], ["abc", "0", "1000", "-5", "1000", "0"]]
D0 = [["8", "7.5", "0", "0.25"], ["7", "2", "1", "1"], ["4", "3.5", "0", "0"]]
D8 = [["3", "1", "0.5", "0.25"], ["7", "1", "0", "0"]]
RL = [["100", "90", "5", "5"], ["100.00000001", "90", "5", "5"]]
ZI = [["0", "0", "0", "0"], ["0.00000001", "0", "0", "0"]]
IM = [[N, "0", "0", "0"], [N + ".5", "0.5", "0", "0"], [N + ".4", "0", "0", "0"]]
HT = [["640", "512.5", "31.25", "16"], ["2400.5", "1800", "100.25", "60"]]
NT = [["3", "1", "0", "0"], ["7.5", "7.49999999", "0", "0"], ["200", "199.98999999", "0", "0"],
      ["200", "199.99000001", "0", "0"], ["10", "9.995", "0", "0.005"]]
NZ = [["5", "-0", "-0.0", "-0.00000000"], ["-0", "0", "-0", "-0.0"]]
EF = [["0100", "0090.50", "5.00000000", "000"]]
DK_S = ["bolge", "donem", "si", "ba", "ua", "al"]
DK = [["Z", "2026-02", "100", "60", "10", "5"], ["Z", "2026-02", "50", "40", "0", "5"]]
NM_S = ["giren", "Giren", " ", "ua", "al", "NRW"]
NM = [["250", "999", "125", "25", "12.5", "x"]]
TEK = [["100", "50", "10", "5"]]

VEKTORLER = [
    {"id": "multi-zone", "case": "typical", "covers": ["multi-zone", "zero-input"], "oracle": "multi-zone",
     "input": WB(MZ, 2, MZ_S),
     "expected": SONUC(MZ_S, MZ, [["2700.00", "21.60", "2350.00", "1940.00"], ["2300.25", "27.38", "2180.25", "2084.50"],
                                  ["1.00", "33.33", "1.00", "1.00"], ["0.00", "", "0.00", "0.00"]])},
    {"id": "extra-columns", "case": "typical", "covers": ["extra-columns"], "oracle": "extra-columns",
     "input": WB(EC, 1, EC_S),
     "expected": SONUC(EC_S, EC, [["100.0", "20.0", "80.0", "50.0"], ["0.0", "0.0", "0.0", "0.0"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "independent-rounding"],
     "oracle": "decimals-range", "input": WB(D0, 0),
     "expected": SONUC(S, D0, [["1", "6", "1", "0"], ["5", "71", "4", "3"], ["1", "13", "1", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": WB(D8, 8),
     "expected": SONUC(S, D8, [["2.00000000", "66.66666667", "1.50000000", "1.25000000"],
                               ["6.00000000", "85.71428571", "6.00000000", "6.00000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(TEK, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(TEK, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(TEK, "2")},
    {"id": "decimals-boolean", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": WB(TEK, True)},
    {"id": "real-losses-zero", "case": "boundary", "covers": ["real-losses-nonnegative"],
     "oracle": "real-losses-nonnegative", "input": WB(RL, 8),
     "expected": SONUC(S, RL, [["10.00000000", "10.00000000", "5.00000000", "0.00000000"],
                               ["10.00000001", "10.00000001", "5.00000001", "0.00000001"]])},
    {"id": "real-losses-negative", "case": "invalid", "covers": ["real-losses-nonnegative"], "oracle": "sozlesme",
     "input": WB([["100", "90", "5", "5"], ["100", "90", "5", "5.00000001"]], 2)},
    {"id": "water-losses-negative", "case": "invalid", "covers": ["real-losses-nonnegative"], "oracle": "sozlesme",
     "input": WB([["100", "90", "10.00000001", "0"]], 2)},
    {"id": "billed-exceeds-input", "case": "invalid", "covers": ["real-losses-nonnegative"], "oracle": "sozlesme",
     "input": WB([["100", "100.00000001", "0", "0"]], 2)},
    {"id": "zero-input", "case": "boundary", "covers": ["zero-input"], "oracle": "zero-input",
     "input": WB(ZI, 8),
     "expected": SONUC(S, ZI, [["0.00000000", "", "0.00000000", "0.00000000"],
                               ["0.00000001", "100.00000000", "0.00000001", "0.00000001"]])},
    {"id": "zero-input-apparent-loss", "case": "invalid", "covers": ["zero-input"], "oracle": "sozlesme",
     "input": WB([["0", "0", "0", "0.00000001"]], 2)},
    {"id": "cell-negative", "case": "invalid", "covers": ["cell-nonnegative"], "oracle": "sozlesme",
     "input": WB([["5", "-0.00000001", "0", "0"]], 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": WB(IM, 0),
     "expected": SONUC(S, IM, [[N, "100", N, N], [N, "100", N, N], [N, "100", N, N]])},
    {"id": "integer-digits-max-half", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": WB([[N + ".5", "0", "0", "0"]], 1),
     "expected": SONUC(S, [[N + ".5", "0", "0", "0"]], [[N + ".5", "100.0", N + ".5", N + ".5"]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": WB([[N + ".5", "0", "0", "0"]], 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": WB([["1.00000003", "0.00000001", "0.00000001", "0.00000001"]], 8),
     "expected": SONUC(S, [["1.00000003", "0.00000001", "0.00000001", "0.00000001"]],
                       [["1.00000002", "99.99999900", "1.00000001", "1.00000000"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": WB([["1.000000001", "0", "0", "0"]], 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": WB([], 2, ["zone"] + S),
     "expected": {"table": T(["zone"] + S + C4, [])}},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["no-rows", "decimals-range"],
     "oracle": "sozlesme", "input": WB([], 9)},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": WB([], 2, S + ["real_losses"])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": WB(HT, 1),
     "expected": SONUC(S, HT, [["127.5", "19.9", "96.3", "80.3"], ["600.5", "25.0", "500.3", "440.3"]])},
    {"id": "not-a-tie", "case": "edge", "covers": ["half-up-tie", "independent-rounding", "not-a-tie"], "oracle": "not-a-tie",
     "input": WB(NT, 2),
     "expected": SONUC(S, NT, [["2.00", "66.67", "2.00", "2.00"], ["0.00", "0.00", "0.00", "0.00"],
                               ["0.01", "0.01", "0.01", "0.01"], ["0.01", "0.00", "0.01", "0.01"],
                               ["0.01", "0.05", "0.01", "0.00"]])},
    {"id": "independent-rounding", "case": "edge", "covers": ["half-up-tie", "independent-rounding"],
     "oracle": "independent-rounding", "input": WB([["10", "9.95", "0", "0.04"]], 1),
     "expected": SONUC(S, [["10", "9.95", "0", "0.04"]], [["0.1", "0.5", "0.1", "0.0"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["cell-nonnegative", "negative-zero", "zero-input"],
     "oracle": "negative-zero", "input": WB(NZ, 2),
     "expected": SONUC(S, NZ, [["5.00", "100.00", "5.00", "5.00"], ["0.00", "", "0.00", "0.00"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": WB(EF, 2), "expected": SONUC(S, EF, [["9.50", "9.50", "4.50", "4.50"]])},
    {"id": "duplicate-keys", "case": "edge", "covers": ["duplicate-keys"], "oracle": "duplicate-keys",
     "input": WB(DK, 0, DK_S), "expected": SONUC(DK_S, DK, [["40", "40", "30", "25"], ["10", "20", "10", "5"]])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": WB(NM, 2, NM_S, g="giren", f=" "),
     "expected": SONUC(NM_S, NM, [["125.00", "50.00", "100.00", "87.50"]])},
    # önkoşullar ve şema
    {"id": "output-name-clash", "case": "invalid", "oracle": "sozlesme",
     "input": WB([["100", "50", "10", "5", "x"]], 2, S + ["nrw"])},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": WB([["100", "50", "10", "5"], ["100", "", "10", "5"]], 2)},
    {"id": "whitespace-cell", "case": "invalid", "oracle": "sozlesme",
     "input": WB([[" 100", "50", "10", "5"]], 2)},
    {"id": "plus-sign-cell", "case": "invalid", "oracle": "sozlesme",
     "input": WB([["100", "50", "+10", "5"]], 2)},
    {"id": "exponent-cell", "case": "invalid", "oracle": "sozlesme",
     "input": WB([["1e3", "50", "10", "5"]], 2)},
    {"id": "duplicate-request-names", "case": "invalid", "oracle": "sozlesme",
     "input": WB(TEK, 2, f="si")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": WB(TEK, 2, a="gorunur")},
    {"id": "empty-name", "case": "invalid", "oracle": "sozlesme",
     "input": WB(TEK, 2, u="")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**WB(TEK, 2), "unit": "m3"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": WB([["100", "50", "10", "5"], ["100", "50", "10"]], 2)},
]
