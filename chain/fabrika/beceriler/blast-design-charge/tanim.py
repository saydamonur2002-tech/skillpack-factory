from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "blast-design-charge"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute linear charge density, charge per hole and specific charge (powder factor) per blast hole "
            "from diameter, hole length, stemming, explosive density, burden, spacing and bench height, exactly, "
            "and append them to the shared table. Use it for bench blast design checks.")
GOVDE = (
    "Her satırda (bir delik) delik çapı, delik boyu, sıkılama boyu ve patlayıcı yoğunluğundan doğrusal şarj "
    "yoğunluğunu ve delik şarjını, yük, aralık ve basamak yüksekliğinden de özgül şarjı hesaplar ve üç yeni sütun "
    "olarak en sona ekler. Silindirik kolon şarjının kütlesi = π·D²/4 × şarj boyu × yoğunluk; özgül şarj = delik "
    "şarjı / (yük × aralık × basamak yüksekliği).\n\n"
    "Girdi: `table`, `diameter`, `hole_length`, `stemming`, `density`, `burden`, `spacing`, `bench_height` "
    "(her biri kaynak) ve `decimals` (0–8 JSON tam sayısı); bütün alanlar zorunlu, başka alan yok. Kaynak "
    "`{\"column\": ad}` ya da `{\"constant\": ondalık metin}` nesnesidir; tam olarak bu iki anahtardan biri "
    "bulunur. Aynı sütun birden çok alana verilebilir. Varsayılan değer yoktur.\n\n"
    "Birimler: D mm; L, T, B, S, H metre; ρ g/cm³ (= t/m³). Tek birim dönüşümü formüldeki 4000 sabitidir. "
    "Aralıklar (satır başına; sabitler satır olmasa da): D > 0, L > 0, T ≥ 0, ρ > 0, B > 0, S > 0, H > 0. "
    "Alanlar arası kural T < L yalnız satırlarda denetlenir. L ile H arasında ilişki denetlenmez (alt delme).\n\n"
    "Hesap kesin kesirle, π = 3.14159265358979323846264338327950288419716939937510 (50 kesir basamağı): "
    "`linear_charge_kg_m` = π × D² × ρ / 4000; `hole_charge_kg` = `linear_charge_kg_m` × (L − T); "
    "`specific_charge_kg_m3` = `hole_charge_kg` / (B × S × H). Ara değerler yuvarlanmaz; her çıkış kesin "
    "değerinden bir kez `decimals` basamağına `half_up` yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok). Yuvarlanmış bir çıkışın tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmeden, sonuna `linear_charge_kg_m`, `hole_charge_kg`, "
    "`specific_charge_kg_m3`; satır sırası korunur, satırlar bağımsızdır. Bu üç ad tabloda varsa girdi "
    "geçersizdir. Satırsız tablo: yalnız üç ad eklenir; `column` sütunları yine tabloda bulunmalı, sabitler ve "
    "`decimals` yine doğrulanır.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (`-0` sıfırdır); sütun adları birebir, "
    "harf duyarlı, kırpmasız eşlenir; `column` boş olamaz ve tabloda bulunur; adı geçen sütunlarda her hücre "
    "ondalık metindir, diğer sütunlar denetlenmez; her satır başlık genişliğinde, bütün hücreler JSON metni. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Kapsam dışı: ara tapa şarjı, yemleme, "
    "değişken yoğunluk, eğik delik.")
KAYNAK_SEMA = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
ALANLAR = ["diameter", "hole_length", "stemming", "density", "burden", "spacing", "bench_height"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table"] + ALANLAR + ["decimals"],
    "description": "Delik tablosu; çap (mm), delik boyu, sıkılama, yük, aralık, basamak yüksekliği (m) ve "
                   "patlayıcı yoğunluğu (g/cm³) için sütun ya da sabit kaynakları; kesir basamağı.",
    "properties": {
        "table": TABLO, **{a: KAYNAK_SEMA for a in ALANLAR},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-columns", "column-density", "constant-density"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-ranges",
            "stemming-vs-length", "stemming-zero"]
UCLAR = ["equal-decimal-forms", "exact-chain", "half-up-tie", "independent-rows", "name-matching", "not-a-tie",
         "shared-column", "subdrill", "unnamed-columns-unchecked"]
KAPSAM = {
    "constant-density": "D, L, T sütundan; ρ, B, S, H sabit (sözleşme örneği 1).",
    "column-density": "Yoğunluk sütundan, diğerleri sabit (sözleşme örneği 2).",
    "all-columns": "Yedi alanın hepsi sütundan; kare düzende yük ve aralık aynı sütun; `note` sütunu denetlenmez.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"3\"` INVALID_INPUT.",
    "stemming-vs-length": "T = L − 0.00000001 geçerli; T = L (hücrede ya da iki sabitle) INVALID_INPUT; satırsız "
                          "tabloda T > L sabitleri denetlenmez.",
    "stemming-zero": "T `0`, `-0`, `0.0` geçerli (şarj boyu L); T `-0.00000001` INVALID_INPUT.",
    "positive-ranges": "D, L, ρ, B, S, H için `0.00000001` geçerli; `0`, `-0`, `0.0` (hücrede ya da sabitte) ve "
                       "satırsız tabloda ρ `0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı delik şarjı ve özgül şarj geçerli; 33 basamaklı delik şarjı ya da "
                          "özgül şarj INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç ad eklenir, `rows` boş; eksik `column` sütunu ve geçersiz sabit INVALID_INPUT.",
    "half-up-tie": "π B × S × H içinde sadeleşince özgül şarj tam 0.125, 0.135, 0.115 olur: `0.13`, `0.14`, `0.12`.",
    "not-a-tie": "Aynı düzende 0.124999999975 → `0.12`.",
    "exact-chain": "Doğrusal şarj `0` yazılırken delik şarjı ve özgül şarj kesin değerden `3`.",
    "equal-decimal-forms": "`089.0`, `011`, `03.000`, `1.20`, `03`, `3.50`, `10.0` değerleriyle hesaplanır; hücreler "
                           "değişmeden kopyalanır.",
    "name-matching": "`D` ile `d` ayrı; `\" \"` adlı sütun delik boyu; `Hole_Charge_kg` çıkış adıyla çakışmaz; "
                     "`{\"column\": \"d\"}` tablo `D` iken INVALID_INPUT.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır.",
    "shared-column": "Aynı sütun birden çok alana (yük ve aralık; yük, aralık ve basamak yüksekliği) verilir.",
    "subdrill": "L > H (alt delme) geçerlidir, denetlenmez.",
    "unnamed-columns-unchecked": "Adı geçmeyen sütunlardaki boş, harfli ve `-` hücreler aynen kopyalanır.",
}
ORNEK_GECERLI = "constant-density"
ORNEK_GECERSIZ = "stemming-equals-length"
OGRETI = ("Doğrusal şarj yoğunluğu delik kesit alanı ile patlayıcı yoğunluğunun çarpımıdır: π·D²/4 mm² ve g/cm³ "
          "birlikte 4000'e bölünerek kg/m olur. Delik şarjı bunun şarj boyuyla (delik boyu eksi sıkılama) çarpımı, "
          "özgül şarj da delik şarjının delik başına kaya hacmine (yük × aralık × basamak yüksekliği) bölümüdür. "
          "Üç değer de yuvarlanmamış kesin değerlerden hesaplanır ve yalnız sonda bir kez yuvarlanır. Sıkılama "
          "delik boyuna eşit ya da büyükse delik şarjsızdır ve girdi geçersizdir.")
KAYNAK = ("Formüller tanım düzeyindedir: silindirin hacmi π·D²/4 × boy, kütle = hacim × yoğunluk; özgül şarj "
          "(powder factor) kamu malı ABD Bureau of Mines patlatma yayınlarındaki anlamıyla delik şarjı / kaya "
          "hacmi. Telifli el kitabı tablosu kullanılmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı "
          "ve yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla (50 basamaklı π sabitiyle) "
          "karşılaştırıldı; beceri kodu değil. π'nin sadeleştiği vektör için π × 10^49 tam sayısının asal "
          "çarpanları (10 · 1657 · 2767321 · 6851218613299640439836648376783398546983) ayrı hesapla bulundu. "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. π = 3.14159265358979323846264338327950288419716939937510 (sözleşmedeki 50 kesir basamaklı sabit).
lin = π × D² × ρ / 4000; hole = lin × (L − T); spec = hole / (B × S × H). Ara değerler yuvarlanmaz; her çıkış kesin
değerinden `half_up` ile bir kez yuvarlanır. Aşağıdaki "…" kesin değerin kesilmiş yazımıdır; yuvarlama kesin
değerle yapıldı (aritmetik ayrıca `fractions.Fraction` ile denetlendi, beceri kodu değil).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da yorum gerekiyor):
- Sözleşme 32 basamak sınırını yalnız yuvarlanmış çıkışlar için söyler; ara değerler (D², kaya hacmi B × S × H)
  için bir şey söylemez. Bu noktayı sınayan vektör yazılmadı; geçerli vektörlerde hiçbir ara değer 32 tam basamağı
  aşmaz.
- Tam yarı (`half_up` bağı) normal girdilerde oluşamaz: π'nin pay tam sayısı 10 dışında 2 ve 5'e bölünmez ve 50
  anlamlı basamaklıdır, çıkış 32 tam basamağı aşmadığı sürece kesin değerin son sıfır olmayan basamağı en az 18.
  kesir basamağındadır. Bağ yalnız B × S × H, π'nin payındaki çarpanları sadeleştirdiğinde kurulabilir (`half-up-tie`).
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; bu yalnız burada not edilir.
- Yinelenen JSON anahtarı (`INVALID_JSON`) nesne vektörüyle ifade edilemez; vektör yazılmadı.

## constant-density
Sözleşme örneği 1. D 89 → D² 7921; 7921 × 1.2 / 4000 = 2.37630; lin = 2.37630 × π = 7.46536662… → `7.465`.
H1: L − T = 8 → hole 59.72293298… → `59.723`; B × S × H = 3 × 3.5 × 10 = 105 → spec 0.56878983… → `0.569`.
H2: L − T = 7.5 → hole 55.99024967… → `55.990` (sondaki sıfır yazılır); spec 0.53324047… → `0.533`.

## column-density
Sözleşme örneği 2. D 102 → 10404. A: 10404 × 0.85 / 4000 = 2.21085; × π = 6.94559011… → `6.95`; L − T = 10 →
69.45590118… → `69.46`; 3.5 × 4 × 11 = 154 → 0.45101234… → `0.45`. B: 10404 × 1.25 / 4000 = 3.25125; × π =
10.21410311… → `10.21`; 102.14103114… → `102.14`; / 154 = 0.66325344… → `0.66`.

## all-columns
Bütün alanlar sütundan; `burden` ve `spacing` aynı `BS` sütunu; `note` denetlenmez (boş, `x`, `-`). decimals 3.
P1: 115² = 13225; × 1.15 = 15208.75; / 4000 = 3.8021875; × π = 11.94492431… → `11.945`. L − T = 15.5 − 3.5 = 12 →
143.33909181… → `143.339`. B × S × H = 4 × 4 × 12.5 = 200 → 0.71669545… → `0.717`. L 15.5 > H 12.5 (alt delme).
P2: 76² = 5776; × 0.8 = 4620.8; / 4000 = 1.1552; × π = 3.62916783… → `3.629`. L − T = 6 → 21.77500700… →
`21.775`. 2.5 × 2.5 × 7 = 43.75 → 0.49771444… → `0.498`.
P3: 165² = 27225; × 1.3 = 35392.5; / 4000 = 8.848125; × π = 27.79720449… → `27.797`. L − T = 13 →
361.36365847… → `361.364`. 5.5 × 5.5 × 15 = 453.75 → 0.79639373… → `0.796`.

## decimals-range
Örnek 1 tablosu, decimals 0: lin 7.4653… → `7`; H1 hole 59.7229… → `60`, spec 0.5687… → `1`; H2 hole 55.9902… →
`56`, spec 0.5332… → `1`. Nokta yazılmaz.
decimals 8: lin 7.46536662|27… → `7.46536662`; H1 hole 59.72293298|18… → `59.72293298`, spec 0.56878983|79… →
`0.56878984`; H2 hole 55.99024967|04… → `55.99024967`, spec 0.53324047|30… → `0.53324047`.
decimals 9, -1, metin `"3"` → INVALID_INPUT.

## stemming-vs-length
L 10, T 9.99999999 → şarj boyu 0.00000001. lin `7.46536662` (decimals 8); hole 7.46536662… × 10^-8 =
0.0000000746… → `0.00000007`; spec 0.00000000071… → `0.00000000`. T = L (`11`/`11` hücrede, `10`/`10` sabitle) →
INVALID_INPUT. Satırsız tabloda L 10, T 12 sabitleri: alanlar arası kural denetlenmez → yalnız üç ad eklenir.

## stemming-zero
D 89, L 10, ρ 1.2, B 3, S 3.5, H 10, decimals 3; T `0`, `-0`, `0.0` → şarj boyu 10: lin `7.465`; hole
74.65366622… → `74.654`; spec 74.65366622… / 105 = 0.71098729… → `0.711` (üç satır aynı). T `-0.00000001` →
INVALID_INPUT.

## positive-ranges
T sabit 0, decimals 8.
R1: D 0.00000001, L 1, ρ 1, B = S = H = 1 → lin = π × 10^-16 / 4000 ≈ 7.85 × 10^-20 → `0.00000000`; hole ve spec
aynı → `0.00000000`.
R2: D 100, L 1, ρ 1, B = S = H = 0.00000001 → lin = π × 10000 / 4000 = 2.5π = 7.85398163|39… → `7.85398163`; hole
(L − T = 1) aynı; spec = 2.5π / 10^-24 = 7853981633974483096156608.45819875|72… → `7853981633974483096156608.45819876`.
R3: D 100, L 0.00000001, ρ 0.00000001, B = S = H = 1 → lin = 2.5π × 10^-8 = 0.00000007853… → `0.00000008`; hole
= lin × 10^-8 → `0.00000000`; spec aynı → `0.00000000`.
D `0` hücresi, B `-0` hücresi, H `0.0` sabiti, satırsız tabloda ρ `0` sabiti → INVALID_INPUT.

## integer-digits-max
T 0, ρ 1, decimals 0; `V` sütunu yük, aralık ve basamak yüksekliği.
R1: D 10^15 (D² = 10^30), L 100000, V 100 → lin = π × 10^30 / 4000 = 785398163397448309615660845.81… →
`785398163397448309615660846` (27 basamak); hole = lin × 10^5 = 78539816339744830961566084581987.57… →
`78539816339744830961566084581988` (32 basamak); spec = hole / 10^6 = 78539816339744830961566084.58… →
`78539816339744830961566085`.
R2: D 100000 (D² = 10^10), L 10, V 0.00000001 → lin = π × 10^10 / 4000 = 7853981.63… → `7853982`; hole
78539816.33… → `78539816`; spec = hole / 10^-24 = 78539816339744830961566084581987.57… →
`78539816339744830961566084581988` (32 basamak).
Hemen dışı: R1 ile L 1000000 → hole 785398163397448309615660845819875.72… (33 basamak) → INVALID_INPUT. R2 ile L
100 → spec 785398163397448309615660845819875.72… (33 basamak; lin ve hole küçük) → INVALID_INPUT.

## fraction-digits-max
D 89.12345678, L 11.00000001, T 3.99999999, ρ 1.23456789, B 3.00000001 (hücreler); S 3.5, H 10; decimals 8.
D² = 7942.99054841652796…; × ρ / 4000 = 2.45154027…; lin = π × D² × ρ / 4000 = 7.70174090|35… → `7.70174090`; L − T = 7.00000002 → hole
53.91218647|85… → `53.91218648`; B × S × H = 105.00000035 → spec 0.51344939|33… → `0.51344939`.
D `89.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örneği 3: rows [] → üç ad eklenir. Satırsız tabloda ρ sabit `0` → INVALID_INPUT; `stemming` sütunu `T`
tabloda yok → INVALID_INPUT.

## half-up-tie
π × 10^49 = Q = 31415926535897932384626433832795028841971693993751 = 1657 × 2767321 × F,
F = 6851218613299640439836648376783398546983. B = F × 10^-8 = 68512186132996404398366483767833.98546983 (32 tam,
8 kesir basamağı), S = 1657 × 10^-8 = 0.00001657, H = 2767321 × 10^-8 = 0.02767321.
B × S × H = Q × 10^-24 (B × S ≈ 1.14 × 10^27, B × H ≈ 1.90 × 10^30; hiçbir ara çarpım 32 tam basamağı aşmaz),
π = Q × 10^-49.
spec = (Q × 10^-49) × D² × ρ × (L − T) / (4000 × Q × 10^-24) = D² × ρ × (L − T) / (4 × 10^28): π sadeleşir.
D 10^13 (D² = 10^26), ρ 1, T 0, decimals 2:
- L 50 → spec 10^26 × 50 / (4 × 10^28) = 0.125 (tam yarı) → `0.13`.
- L 54 → 0.135 → `0.14`. L 46 → 0.115 → `0.12`.
- L 49.99999999 → 0.124999999975 (yarı değil) → `0.12` (`not-a-tie`).
lin = π × 10^26 / 4000 = 78539816339744830961566.08458… → `78539816339744830961566.08` (her satır).
hole = lin × L: 50 → 3926990816987241548078304.22909… → `3926990816987241548078304.23`;
54 → 4241150082346220871924568.56742… → `4241150082346220871924568.57`;
46 → 3612831551628262224232039.89077… → `3612831551628262224232039.89`;
49.99999999 → 3926990816201843384680855.91948… → `3926990816201843384680855.92`.

## exact-chain
D 20, L 10, T 0, ρ 1, B = S = H = 1, decimals 0: lin = π × 400 / 4000 = 0.31415926… → `0`; hole = 10 × 0.314159… =
3.14159265… → `3` (yuvarlanmış lin'den hesaplansaydı `0` olurdu); spec = 3.14159… / 1 → `3`.

## equal-decimal-forms
Hücreler `089.0`, `011`, `03.000`; sabitler ρ `1.20`, B `03`, S `3.50`, H `10.0` → değerler örnek 1 H1 ile aynı:
`7.465`, `59.723`, `0.569`. Hücreler olduğu gibi kopyalanır.

## name-matching
Sütunlar `d`, `D`, `" "`, `Hole_Charge_kg`; çap `D`, delik boyu `" "`; T 3, ρ 1.2, B 3, S 3.5, H 10; decimals 3.
`d` ve `Hole_Charge_kg` adı geçmeyen sütunlardır, içerikleri (`x`, `?`, boş) denetlenmez.
Satır 1: D 89, L 11 → örnek 1 H1: `7.465`, `59.723`, `0.569`.
Satır 2: D 102, L 12.5 → 10404 × 1.2 / 4000 = 3.1212; × π = 9.80553899… → `9.806`; L − T = 9.5 → 93.15262040… →
`93.153`; / 105 = 0.88716781… → `0.887`.
Tabloda `D` varken `{"column": "d"}` (yalnız `D` ve başka sütunlar) → INVALID_INPUT.

## independent-rows
Örnek 1 H1 satırı iki kez: iki satır da `7.465`, `59.723`, `0.569`; tekilleştirme yok.

## invalid (sözleşme maddeleri)
T = L hücre; T = L sabit; T `-0.00000001`; D `0`; B `-0`; H `0.0`; 33 basamaklı hole ve spec; 9 kesir basamaklı
hücre; tabloda `hole_charge_kg`; boş hücre; `+89`; JSON sayısı sabit; iki anahtarlı kaynak; `{"column":"d"}`;
fazladan alan; eksik `bench_height`; decimals 9, -1, `"3"`; satırsız tabloda ρ `0` ve eksik sütun.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["linear_charge_kg_m", "hole_charge_kg", "specific_charge_kg_m3"]


def G(tablo, D, L, Tk, rho, B, S, H, ondalik):
    return {"table": tablo, "diameter": D, "hole_length": L, "stemming": Tk, "density": rho, "burden": B,
            "spacing": S, "bench_height": H, "decimals": ondalik}


C4 = ["hole", "D", "L", "T"]
ORN1 = [["H1", "89", "11", "3"], ["H2", "89", "10", "2.5"]]


def O1(satirlar, ondalik=3, sutunlar=C4, **degis):
    """Örnek 1 düzeni: D, L, T sütundan; ρ 1.2, B 3, S 3.5, H 10 sabit."""
    alan = {"D": SUT("D"), "L": SUT("L"), "Tk": SUT("T"), "rho": SAB("1.2"), "B": SAB("3"), "S": SAB("3.5"),
            "H": SAB("10")}
    alan.update(degis)
    return G(T(sutunlar, satirlar), ondalik=ondalik, **alan)


ORN2 = [["A", "0.85"], ["B", "1.25"]]
HEPSI_C = ["hole", "D", "L", "T", "rho", "BS", "H", "note"]
HEPSI = [["P1", "115", "15.5", "3.5", "1.15", "4", "12.5", ""], ["P2", "76", "8", "2", "0.8", "2.5", "7", "x"],
         ["P3", "165", "17", "4", "1.3", "5.5", "15", "-"]]
POZ_C = ["D", "L", "rho", "B", "S", "H"]
POZ = [["0.00000001", "1", "1", "1", "1", "1"],
       ["100", "1", "1", "0.00000001", "0.00000001", "0.00000001"],
       ["100", "0.00000001", "0.00000001", "1", "1", "1"]]
BUYUK = [["1000000000000000", "100000", "100"], ["100000", "10", "0.00000001"]]
SIKI = [["S1", "0"], ["S2", "-0"], ["S3", "0.0"]]
BAG = [["L50", "50"], ["L54", "54"], ["L46", "46"], ["L49", "49.99999999"]]
BAG_B = "68512186132996404398366483767833.98546983"
LIN_BAG = "78539816339744830961566.08"
KESIR = [["F1", "89.12345678", "11.00000001", "3.99999999", "1.23456789", "3.00000001"]]
ADLAR = ["d", "D", " ", "Hole_Charge_kg"]
ADLAR_S = [["x", "89", "11", "?"], ["", "102", "12.5", ""]]

VEKTORLER = [
    {"id": "constant-density", "case": "typical", "covers": ["constant-density", "subdrill"],
     "oracle": "constant-density", "input": O1(ORN1),
     "expected": SONUC(C4 + YENI, EK(ORN1, [["7.465", "59.723", "0.569"], ["7.465", "55.990", "0.533"]]))},
    {"id": "column-density", "case": "typical", "covers": ["column-density"], "oracle": "column-density",
     "input": G(T(["hole", "rho"], ORN2), SAB("102"), SAB("12.5"), SAB("2.5"), SUT("rho"), SAB("3.5"), SAB("4"),
                SAB("11"), 2),
     "expected": SONUC(["hole", "rho"] + YENI, EK(ORN2, [["6.95", "69.46", "0.45"], ["10.21", "102.14", "0.66"]]))},
    {"id": "all-columns", "case": "typical",
     "covers": ["all-columns", "shared-column", "subdrill", "unnamed-columns-unchecked"], "oracle": "all-columns",
     "input": G(T(HEPSI_C, HEPSI), SUT("D"), SUT("L"), SUT("T"), SUT("rho"), SUT("BS"), SUT("BS"), SUT("H"), 3),
     "expected": SONUC(HEPSI_C + YENI, EK(HEPSI, [["11.945", "143.339", "0.717"], ["3.629", "21.775", "0.498"],
                                                  ["27.797", "361.364", "0.796"]]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(ORN1, 0), "expected": SONUC(C4 + YENI, EK(ORN1, [["7", "60", "1"], ["7", "56", "1"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": O1(ORN1, 8),
     "expected": SONUC(C4 + YENI, EK(ORN1, [["7.46536662", "59.72293298", "0.56878984"],
                                            ["7.46536662", "55.99024967", "0.53324047"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(ORN1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(ORN1, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(ORN1, "3")},
    {"id": "stemming-just-below-length", "case": "boundary", "covers": ["stemming-vs-length"],
     "oracle": "stemming-vs-length", "input": O1([["H1", "89", "10", "9.99999999"]], 8),
     "expected": SONUC(C4 + YENI, [["H1", "89", "10", "9.99999999", "7.46536662", "0.00000007", "0.00000000"]])},
    {"id": "stemming-equals-length", "case": "invalid", "covers": ["stemming-vs-length"], "oracle": "sozlesme",
     "input": O1([["H1", "89", "11", "11"], ["H2", "89", "10", "2.5"]])},
    {"id": "stemming-equals-length-constants", "case": "invalid", "covers": ["stemming-vs-length"],
     "oracle": "sozlesme",
     "input": O1([["H1", "89"]], 3, ["hole", "D"], L=SAB("10"), Tk=SAB("10"))},
    {"id": "no-rows-cross-field-unchecked", "case": "boundary", "covers": ["no-rows", "stemming-vs-length"],
     "oracle": "stemming-vs-length", "input": O1([], 3, ["hole", "D"], L=SAB("10"), Tk=SAB("12")),
     "expected": SONUC(["hole", "D"] + YENI, [])},
    {"id": "stemming-zero", "case": "boundary", "covers": ["stemming-zero"], "oracle": "stemming-zero",
     "input": O1(SIKI, 3, ["hole", "T"], D=SAB("89"), L=SAB("10")),
     "expected": SONUC(["hole", "T"] + YENI, EK(SIKI, [["7.465", "74.654", "0.711"]] * 3))},
    {"id": "stemming-negative", "case": "invalid", "covers": ["stemming-zero"], "oracle": "sozlesme",
     "input": O1([["H1", "89", "11", "-0.00000001"]])},
    {"id": "positive-minimum", "case": "boundary", "covers": ["positive-ranges"], "oracle": "positive-ranges",
     "input": G(T(POZ_C, POZ), SUT("D"), SUT("L"), SAB("0"), SUT("rho"), SUT("B"), SUT("S"), SUT("H"), 8),
     "expected": SONUC(POZ_C + YENI, EK(POZ, [["0.00000000", "0.00000000", "0.00000000"],
                                             ["7.85398163", "7.85398163", "7853981633974483096156608.45819876"],
                                             ["0.00000008", "0.00000000", "0.00000000"]]))},
    {"id": "diameter-zero-cell", "case": "invalid", "covers": ["positive-ranges"], "oracle": "sozlesme",
     "input": O1([["H1", "89", "11", "3"], ["H2", "0", "10", "2.5"]])},
    {"id": "burden-negative-zero-cell", "case": "invalid", "covers": ["positive-ranges"], "oracle": "sozlesme",
     "input": O1([["H1", "89", "11", "3", "3"], ["H2", "89", "10", "2.5", "-0"]], 3, C4 + ["B"], B=SUT("B"))},
    {"id": "bench-height-zero-constant", "case": "invalid", "covers": ["positive-ranges"], "oracle": "sozlesme",
     "input": O1(ORN1, H=SAB("0.0"))},
    {"id": "no-rows-zero-density", "case": "invalid", "covers": ["no-rows", "positive-ranges"],
     "oracle": "sozlesme", "input": O1([], rho=SAB("0"))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "shared-column"],
     "oracle": "integer-digits-max",
     "input": G(T(["D", "L", "V"], BUYUK), SUT("D"), SUT("L"), SAB("0"), SAB("1"), SUT("V"), SUT("V"), SUT("V"), 0),
     "expected": SONUC(["D", "L", "V"] + YENI, EK(BUYUK, [
         ["785398163397448309615660846", "78539816339744830961566084581988", "78539816339744830961566085"],
         ["7853982", "78539816", "78539816339744830961566084581988"]]))},
    {"id": "hole-charge-over-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["D", "L", "V"], [["1000000000000000", "1000000", "100"]]), SUT("D"), SUT("L"), SAB("0"),
                SAB("1"), SUT("V"), SUT("V"), SUT("V"), 0)},
    {"id": "specific-charge-over-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": G(T(["D", "L", "V"], [["100000", "100", "0.00000001"]]), SUT("D"), SUT("L"), SAB("0"), SAB("1"),
                SUT("V"), SUT("V"), SUT("V"), 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": O1(KESIR, 8, C4 + ["rho", "B"], rho=SUT("rho"), B=SUT("B")),
     "expected": SONUC(C4 + ["rho", "B"] + YENI, EK(KESIR, [["7.70174090", "53.91218648", "0.51344939"]]))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1([["H1", "89.123456789", "11", "3"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1([]), "expected": SONUC(C4 + YENI, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": O1([], 3, ["hole", "D", "L"])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["exact-chain", "half-up-tie", "not-a-tie"],
     "oracle": "half-up-tie",
     "input": G(T(["case", "L"], BAG), SAB("10000000000000"), SUT("L"), SAB("0"), SAB("1"), SAB(BAG_B),
                SAB("0.00001657"), SAB("0.02767321"), 2),
     "expected": SONUC(["case", "L"] + YENI, EK(BAG, [
         [LIN_BAG, "3926990816987241548078304.23", "0.13"],
         [LIN_BAG, "4241150082346220871924568.57", "0.14"],
         [LIN_BAG, "3612831551628262224232039.89", "0.12"],
         [LIN_BAG, "3926990816201843384680855.92", "0.12"]]))},
    {"id": "exact-chain", "case": "edge", "covers": ["exact-chain"], "oracle": "exact-chain",
     "input": G(T(["hole"], [["E1"]]), SAB("20"), SAB("10"), SAB("0"), SAB("1"), SAB("1"), SAB("1"), SAB("1"), 0),
     "expected": SONUC(["hole"] + YENI, [["E1", "0", "3", "3"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": O1([["H1", "089.0", "011", "03.000"]], rho=SAB("1.20"), B=SAB("03"), S=SAB("3.50"), H=SAB("10.0")),
     "expected": SONUC(C4 + YENI, [["H1", "089.0", "011", "03.000", "7.465", "59.723", "0.569"]])},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-columns-unchecked"],
     "oracle": "name-matching", "input": O1(ADLAR_S, 3, ADLAR, L=SUT(" "), Tk=SAB("3")),
     "expected": SONUC(ADLAR + YENI, EK(ADLAR_S, [["7.465", "59.723", "0.569"], ["9.806", "93.153", "0.887"]]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": O1([ORN1[0], ORN1[0]]),
     "expected": SONUC(C4 + YENI, [ORN1[0] + ["7.465", "59.723", "0.569"]] * 2)},
    # önkoşullar ve şema
    {"id": "output-name-exists", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["H1", "89", "11", "3", ""]], 3, C4 + ["hole_charge_kg"])},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": O1([["H1", "", "11", "3"], ["H2", "89", "10", "2.5"]])},
    {"id": "plus-cell", "case": "invalid", "oracle": "sozlesme", "input": O1([["H1", "+89", "11", "3"]])},
    {"id": "constant-json-number", "case": "invalid", "oracle": "sozlesme", "input": O1(ORN1, rho={"constant": 1.2})},
    {"id": "source-both-keys", "case": "invalid", "oracle": "sozlesme",
     "input": O1(ORN1, D={"column": "D", "constant": "89"})},
    {"id": "unknown-column", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": O1(ORN1, D=SUT("d"))},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in O1(ORN1).items() if k != "bench_height"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**O1(ORN1), "unit": "mm"}},
]
