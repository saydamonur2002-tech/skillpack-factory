from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "demurrage-charge"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute demurrage per row: chargeable days after free days and an exact block-tiered daily charge, "
            "appended as two new columns of the shared table. Use it for container or port demurrage statements.")
GOVDE = (
    "Her satırda (bir konteyner ya da çağrı) kullanılan günden serbest günü düşerek ücretli günü bulur, ücretli "
    "günlere kademeli günlük ücreti blok modeliyle uygular ve `chargeable_column` ile `charge_column` adlı iki yeni "
    "sütunu tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `id_column`, `days_column`, `free_days` (ondalık metin) ya da `free_days_column` (tam olarak "
    "biri; `null` verilmez, alan yazılmaz), `tiers` (1–10 öğe; her öğe tam olarak `up_to` ve `rate`), "
    "`chargeable_column`, `charge_column`, `decimals` (0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "- Gün birimi her yerde aynıdır; kesirli gün oransal ücretlenir. Para birimi yoktur; bedel ücretlerle aynı "
    "birimdedir. Beceri tarih okumaz.\n"
    "- `up_to` kümülatif ücretli gün sınırıdır. Son öğenin `up_to` değeri `null`; diğerleri ondalık metin, > 0 ve "
    "sayısal değerce kesin artan (`5` ile `5.0` eşittir). Her `rate` ondalık metin ve ≥ 0; kademeler arasında "
    "artma ya da azalma şartı yoktur. Serbest gün (istekte ya da hücrede) ve kullanılan gün ≥ 0.\n"
    "- U = max(0, kullanılan − serbest). Bedel = Σ rateᵢ × max(0, min(U, sᵢ) − sᵢ₋₁), s₀ = 0, son kademe "
    "sınırsız; kesin hesap. U bir sınıra tam eşitse üst kademe uygulanmaz.\n"
    "- `chargeable_column` kesin U'nun en kısa yazımıdır (`12.50` → `12.5`, `5.0` → `5`, 0 → `0`). "
    "`charge_column` `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` basamakla yazılır (`decimals` 0 ise nokta yok). `-0` yazılmaz.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; JSON sayısı yerine geçmez). "
    "İstek alanları satır olmasa da doğrulanır. Girdi sütunları tabloda vardır ve birbirinden farklıdır; yeni "
    "sütunlar tabloda yoktur ve birbirinden farklıdır. Kimlik hücresi boş olmayan metindir; yinelenen kimlik "
    "serbesttir, her satır bağımsız hesaplanır. Yazılacak bir değer 32 tam basamağı aşarsa bütün girdi "
    "geçersizdir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: iki yeni sütun "
    "adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: demuraj/detention ayrımı, tatil günleri, tarihlerden gün sayımı, vergi, kur çevirisi, indirim ve "
    "sözleşme yorumu; beceri ücretin makul ya da hukuken geçerli olup olmadığına dair görüş vermez.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "days_column", "tiers", "chargeable_column", "charge_column", "decimals"],
    "oneOf": [{"required": ["free_days"]}, {"required": ["free_days_column"]}],
    "description": "Tablo, kimlik ve kullanılan gün sütunları, serbest gün (istekte ya da sütunda), kademeler, "
                   "iki yeni sütun adı ve bedelin kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "days_column": SUTUN_ADI,
        "free_days": _ONDALIK, "free_days_column": SUTUN_ADI,
        "tiers": {"type": "array", "minItems": 1, "maxItems": 10, "items": {
            "type": "object", "additionalProperties": False, "required": ["up_to", "rate"],
            "properties": {"up_to": {"type": ["string", "null"], "pattern": ONDALIK}, "rate": _ONDALIK}}},
        "chargeable_column": SUTUN_ADI, "charge_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-free-days", "request-free-days", "single-tier"]
SINIRLAR = ["chargeable-zero", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "non-negative-values", "tier-boundary", "tiers-count", "up-to-increasing", "up-to-positive"]
UCLAR = ["duplicate-ids", "equal-decimal-forms", "exact-names", "fractional-days", "half-up-tie",
         "rates-not-monotonic"]
KAPSAM = {
    "request-free-days": "İstek düzeyinde serbest gün, üç kademe (sözleşme Örnek 1): U = 0, U = s₁ ve üç kademeye "
                         "yayılan U.",
    "column-free-days": "Satır başına serbest gün sütunu; adı geçmeyen sütun denetlenmez ve aynen taşınır.",
    "single-tier": "Tek kademe `[{\"up_to\":null,...}]`: bedel = U × rate.",
    "chargeable-zero": "Kullanılan = serbest ve hemen altı U = 0 (`0`, bedel sıfır); hemen üstü U = 0.00000001.",
    "tier-boundary": "U = 5 ve 10 sınırlarında üst kademe uygulanmaz; 0.00000001 altı ve üstü kesin ayrışır.",
    "tiers-count": "10 kademe geçerli; 11 kademe ve boş `tiers` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı U ve bedel geçerli; çarpımla ya da `half_up` yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı ücret ve gün kesin çarpılır; 9 kesir basamaklı gün INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki yeni sütun adı, `rows` boş; geçersiz kademe satırsız tabloda da INVALID_INPUT.",
    "up-to-positive": "İlk `up_to` 0.00000001 geçerli; `0` INVALID_INPUT.",
    "up-to-increasing": "`5` ardından `5.00000001` geçerli; `5`, `5.0` ve azalan `7`, `3` INVALID_INPUT.",
    "non-negative-values": "Ücret `0` ve `-0`, serbest gün `-0`, kullanılan gün `-0` geçerli; ücret ve gün "
                           "-0.00000001 INVALID_INPUT.",
    "half-up-tie": "Bedel tam yarıda sıfırdan uzağa: 74.5 → 75, 0.25 → 0.3, 281.25 → 281.3, 9. basamakta 5 → yukarı.",
    "fractional-days": "Kesirli serbest ve kullanılan gün, kesirli `up_to`: kesirli gün oransal ücretlenir; "
                       "`0.75` gibi 1'den küçük U baştaki sıfırla yazılır.",
    "rates-not-monotonic": "Azalıp yeniden artan ücretler ve ortada sıfır ücretli kademe olduğu gibi uygulanır.",
    "duplicate-ids": "Aynı kimlikli satırlar birleştirilmez; yalnız boşluktan oluşan kimlik geçerli ve aynen taşınır.",
    "equal-decimal-forms": "`007`, `02.50`, `03.0`, `010.00`, `-0.0` sayısal değeriyle hesaplanır; hücreler aynen "
                           "kalır, U en kısa biçimde yazılır.",
    "exact-names": "Sütun adları harf duyarlı birebir eşleşir (`gun` ile `Gun`, `id` ile `ID` ayrı); yeni sütun "
                   "adı `\" \"` geçerli.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "up-to-equal-forms"
OGRETI = ("Ücretli gün, kullanılan günden serbest gün düşülerek bulunur ve sıfırın altına inmez. Kademe sınırları "
          "kümülatif ücretli gün sınırıdır: ilk s₁ gün birinci ücretle, sonraki (s₂ − s₁) gün ikinci ücretle "
          "ücretlenir; ücretli gün bir sınıra tam eşitse üst kademe uygulanmaz. Bedel kesin kesirle hesaplanır ve "
          "yalnız sonda bir kez `half_up` ile yuvarlanır. Tek bir kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Demurajın genel tanımı: serbest süreyi aşan kullanım için gün başına alınan ücret (ABD Federal "
          "Denizcilik Komisyonu yorum kuralı 46 CFR 545.5; ABD hükümeti belgesi, kamu malı). Kademe hesabı genel "
          "blok tarifesi aritmetiğidir; tanım kendi sözlerimizle yazıldı. Beklenen sonuçlar beceri koşusundan önce "
          "elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı "
          "(beceri kodu değil). Sözleşmenin iki elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` "
          "gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda U = max(0, kullanılan − serbest); bedel = Σ rateᵢ × max(0, min(U, sᵢ) − sᵢ₋₁),
s₀ = 0, son kademe sınırsız; kesin değer `decimals` basamağına `half_up` yuvarlanır ve tam o kadar basamakla
yazılır. U en kısa biçimde yazılır. Yeni sütunlar en sona, önce `chargeable_column` sonra `charge_column`.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- 1'den küçük U'nun en kısa yazımı baştaki sıfırla yapılır (`0.75`): sözleşme `.5` yazımını ondalık metin
  olarak kabul etmediği ve yazılan değerin desene sığmasını istediği için.
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi.
- `N` = 32 dokuz (99999999999999999999999999999999).

## contract-example-1
Sözleşme Örnek 1 aynen. Serbest 4; kademeler (5, 100), (10, 150), (∞, 200); decimals 2.
C1 3 → U 0 → `0`, `0.00`. C2 9 → U 5 = s₁ → 5 × 100 = 500 → `500.00`. C3 16.5 → U 12.5 → 500 + 750 + 2.5 × 200
= 1750 → `12.5`, `1750.00`. C4 4 → U 0.

## contract-example-2
Sözleşme Örnek 2 aynen. Serbest sütunu; kademeler (3, 74.5), (∞, 120.25); decimals 0.
K1 7.25 − 2 = 5.25 → 223.5 + 2.25 × 120.25 = 223.5 + 270.5625 = 494.0625 → `494`. K2 U 1 → 74.5 → tam yarı →
`75`. K3 U 0 → `0`.

## column-free-days
Kademeler (2, 10), (∞, 25); decimals 2. Sütun sırası id, serbest, kullanilan, yer; `yer` denetlenmez.
R1 8 − 3 = 5 → 2 × 10 + 3 × 25 = 95 → `5`, `95.00`. R2 1.5 − 0 = 1.5 → 15 → `1.5`, `15.00`.
R3 4 − 10 < 0 → `0`, `0.00`. R4 2.5 − 0.5 = 2 = s₁ → 20 → `2`, `20.00`.

## single-tier
Serbest 2.5; tek kademe 37.5; decimals 1.
S1 10 → U 7.5 → 281.25 → tam yarı → `281.3`. S2 2 → `0`, `0.0`. S3 3.1 → U 0.6 → 22.5 → `22.5`.
S4 100 → U 97.5 → 3656.25 → `3656.3`.

## tier-boundary-exact
Serbest 0; kademeler (5, 100), (10, 150), (∞, 200); decimals 8.
5 → 500 → `500.00000000`. 4.99999999 → 499.999999 → `499.99999900`. 5.00000001 → 500 + 0.00000001 × 150 =
500.0000015 → `500.00000150`. 10 → 500 + 750 = 1250 → `1250.00000000`. 9.99999999 → 500 + 4.99999999 × 150 =
500 + 749.9999985 = 1249.9999985 → `1249.99999850`. 10.00000001 → 1250 + 0.00000001 × 200 = 1250.000002 →
`1250.00000200`. U her satırda gün hücresiyle aynı değerdir.

## chargeable-zero
Serbest 4; tek kademe 100; decimals 6.
4 → `0`, `0.000000`. 3.99999999 → `0`, `0.000000`. 4.00000001 → U 0.00000001 → 0.000001 → `0.00000001`,
`0.000001`. -0 → `0`, `0.000000`. 0 → `0`, `0.000000`.

## tiers-ten
Serbest 0; up_to 1…9 ve null, ücret 1…10; decimals 1.
12 → 1 + 2 + … + 9 = 45, + 3 × 10 = 75 → `75.0`. 9.5 → 45 + 0.5 × 10 = 50 → `50.0`. 0.5 → 0.5 × 1 → `0.5`.
9 → 45 (sınır, onuncu kademe uygulanmaz) → `45.0`.

## integer-digits-max
Serbest 0; tek kademe 1; decimals 3.
N → U N, bedel `N.000` (32 tam basamak). N.995 → U `N.995`, bedel `N.995` (yuvarlama gerekmez).
0.0005 → 0.0005 → tam yarı → `0.001`.
Geçersiz: N × 10 = 33 basamak (decimals 0). N.995 decimals 2 ile `half_up` → N + 1 = 10^32 (33 basamak).

## fraction-digits-max
Serbest 0; tek kademe 12.34567891; decimals 8.
0.5 → 6.172839455 → 9. basamak 5, tam yarı → `6.17283946`. 0.00000001 → 0.0000001234567891 → `0.00000012`.
1 → `12.34567891`.

## no-rows
columns [id, gun], rows [] → columns [id, gun, ucretli_gun, bedel], rows [].

## up-to-tiny-first
Kademeler (0.00000001, 1000), (∞, 1); serbest 0; decimals 8.
1 → 0.00000001 × 1000 + 0.99999999 × 1 = 0.00001 + 0.99999999 = 1.00000999 → `1.00000999`.
0.00000001 → 0.00001 → `0.00001000`. 0 → `0.00000000`.

## up-to-nearly-equal
Kademeler (5, 1), (5.00000001, 100000000), (∞, 0); serbest 0; decimals 2.
6 → 5 × 1 + 0.00000001 × 100000000 + 0.99999999 × 0 = 6 → `6.00`. 5.00000001 → 6 → `6.00`. 5 → 5 → `5.00`.

## zero-values
Kademeler (2, 0), (4, -0), (∞, 5); serbest `-0`; decimals 0.
-0 → U 0 → `0`, `0`. 3 → U 3 → 2 × 0 + 1 × 0 = 0 → `3`, `0`. 6 → 0 + 0 + 2 × 5 = 10 → `6`, `10`.

## fractional-days
Serbest 1.5; kademeler (0.5, 10), (∞, 20); decimals 2.
2.25 → U 0.75 → 5 + 0.25 × 20 = 10 → `0.75`, `10.00`. 1.75 → U 0.25 → 2.5 → `0.25`, `2.50`.
3.123 → U 1.623 → 5 + 1.123 × 20 = 5 + 22.46 = 27.46 → `1.623`, `27.46`. 1.5 → `0`, `0.00`.

## rates-not-monotonic
Serbest 0; kademeler (2, 300), (5, 100), (∞, 250); decimals 0.
7 → 600 + 300 + 500 = 1400. 3.5 → 600 + 1.5 × 100 = 750. 2 → 600.

## duplicate-ids
Serbest 5; tek kademe 12.5; decimals 2.
K1 6 → U 1 → `12.50` (iki kez, ayrı satır). " " 7 → U 2 → `25.00`. K1 1 → `0`, `0.00`.
`aciklama` sütunu denetlenmez.

## equal-decimal-forms
Serbest `02.50`; kademeler (`03.0`, `010.00`), (∞, `0020`); decimals 2.
007 → U 4.5 → 3 × 10 + 1.5 × 20 = 60 → `4.5`, `60.00`. 10.000 → U 7.5 → 30 + 90 = 120 → `7.5`, `120.00`.
-0.0 → `0`, `0.00`. 002.50000000 → U 0 → `0`, `0.00`.

## exact-names
Sütunlar Gun, gun, ID, id; `id_column` id, `days_column` gun; yeni sütunlar `" "` ve `Bedel`. Serbest 1; tek
kademe 3; decimals 0. `Gun` ve `ID` denetlenmez.
A: gun 4 → U 3 → 9. B: gun 1.5 → U 0.5 → 1.5 → tam yarı → `2`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
K = lambda up_to, rate: {"up_to": up_to, "rate": rate}  # noqa: E731
T3 = [K("5", "100"), K("10", "150"), K(None, "200")]


def B(tablo, tiers, ondalik, serbest=None, serbest_sutun=None, kimlik="id", gun="gun", ucretli="ucretli_gun",
      bedel="bedel"):
    girdi = {"table": tablo, "id_column": kimlik, "days_column": gun}
    if serbest is not None:
        girdi["free_days"] = serbest
    if serbest_sutun is not None:
        girdi["free_days_column"] = serbest_sutun
    girdi.update({"tiers": tiers, "chargeable_column": ucretli, "charge_column": bedel, "decimals": ondalik})
    return girdi


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
IG = ["id", "gun"]
IGUB = ["id", "gun", "ucretli_gun", "bedel"]
GUNLER = lambda *gunler: [[f"S{i + 1}", g] for i, g in enumerate(gunler)]  # noqa: E731
TEK = lambda rate: [K(None, rate)]  # noqa: E731

ORNEK1 = [["C1", "3"], ["C2", "9"], ["C3", "16.5"], ["C4", "4"]]
ORNEK2 = [["K1", "7.25", "2"], ["K2", "3", "2"], ["K3", "1", "2"]]
SERBEST_SUTUN = [["R1", "3", "8", "Ambar A"], ["R2", "0", "1.5", "Ambar B"], ["R3", "10", "4", ""],
                 ["R4", "0.5", "2.5", "x"]]
SINIR = GUNLER("5", "4.99999999", "5.00000001", "10", "9.99999999", "10.00000001")
SIFIR = GUNLER("4", "3.99999999", "4.00000001", "-0", "0")
ON = [K(str(i), str(i)) for i in range(1, 10)] + [K(None, "10")]
ONBIR = [K(str(i), "1") for i in range(1, 11)] + [K(None, "1")]
KESIR = GUNLER("2.25", "1.75", "3.123", "1.5")
TEKRAR = [["K1", "6", "a"], ["K1", "6", "b"], [" ", "7", "{}"], ["K1", "1", ""]]
BICIM = GUNLER("007", "10.000", "-0.0", "002.50000000")
ADLAR = [["999", "4", "x", "A"], ["abc", "1.5", "", "B"]]
SERBEST_GECERSIZ = [["R1", "x", "8"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["chargeable-zero", "request-free-days", "tier-boundary"], "oracle": "contract-example-1",
     "input": B(T(["konteyner", "gun"], ORNEK1), T3, 2, serbest="4", kimlik="konteyner"),
     "expected": SONUC(["konteyner", "gun", "ucretli_gun", "bedel"],
                       EK(ORNEK1, [["0", "0.00"], ["5", "500.00"], ["12.5", "1750.00"], ["0", "0.00"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["column-free-days", "decimals-range", "half-up-tie"],
     "oracle": "contract-example-2",
     "input": B(T(["id", "kullanilan", "serbest"], ORNEK2), [K("3", "74.5"), K(None, "120.25")], 0,
                serbest_sutun="serbest", gun="kullanilan", ucretli="U", bedel="B"),
     "expected": SONUC(["id", "kullanilan", "serbest", "U", "B"],
                       EK(ORNEK2, [["5.25", "494"], ["1", "75"], ["0", "0"]]))},
    {"id": "column-free-days", "case": "typical", "covers": ["column-free-days"], "oracle": "column-free-days",
     "input": B(T(["id", "serbest", "kullanilan", "yer"], SERBEST_SUTUN), [K("2", "10"), K(None, "25")], 2,
                serbest_sutun="serbest", gun="kullanilan"),
     "expected": SONUC(["id", "serbest", "kullanilan", "yer", "ucretli_gun", "bedel"],
                       EK(SERBEST_SUTUN, [["5", "95.00"], ["1.5", "15.00"], ["0", "0.00"], ["2", "20.00"]]))},
    {"id": "single-tier", "case": "typical", "covers": ["half-up-tie", "single-tier"], "oracle": "single-tier",
     "input": B(T(IG, GUNLER("10", "2", "3.1", "100")), TEK("37.5"), 1, serbest="2.5"),
     "expected": SONUC(IGUB, EK(GUNLER("10", "2", "3.1", "100"),
                                [["7.5", "281.3"], ["0", "0.0"], ["0.6", "22.5"], ["97.5", "3656.3"]]))},
    # sınırlar
    {"id": "tier-boundary-exact", "case": "boundary", "covers": ["decimals-range", "tier-boundary"],
     "oracle": "tier-boundary-exact", "input": B(T(IG, SINIR), T3, 8, serbest="0"),
     "expected": SONUC(IGUB, EK(SINIR, [["5", "500.00000000"], ["4.99999999", "499.99999900"],
                                        ["5.00000001", "500.00000150"], ["10", "1250.00000000"],
                                        ["9.99999999", "1249.99999850"], ["10.00000001", "1250.00000200"]]))},
    {"id": "chargeable-zero", "case": "boundary", "covers": ["chargeable-zero", "non-negative-values"],
     "oracle": "chargeable-zero", "input": B(T(IG, SIFIR), TEK("100"), 6, serbest="4"),
     "expected": SONUC(IGUB, EK(SIFIR, [["0", "0.000000"], ["0", "0.000000"], ["0.00000001", "0.000001"],
                                        ["0", "0.000000"], ["0", "0.000000"]]))},
    {"id": "tiers-ten", "case": "boundary", "covers": ["tier-boundary", "tiers-count"], "oracle": "tiers-ten",
     "input": B(T(IG, GUNLER("12", "9.5", "0.5", "9")), ON, 1, serbest="0"),
     "expected": SONUC(IGUB, EK(GUNLER("12", "9.5", "0.5", "9"),
                                [["12", "75.0"], ["9.5", "50.0"], ["0.5", "0.5"], ["9", "45.0"]]))},
    {"id": "tiers-eleven", "case": "invalid", "covers": ["tiers-count"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), ONBIR, 2, serbest="0")},
    {"id": "tiers-empty", "case": "invalid", "covers": ["tiers-count"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [], 2, serbest="0")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), T3, 9, serbest="0")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), T3, -1, serbest="0")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(IG, GUNLER(N, N + ".995", "0.0005")), TEK("1"), 3, serbest="0"),
     "expected": SONUC(IGUB, EK(GUNLER(N, N + ".995", "0.0005"),
                                [[N, N + ".000"], [N + ".995", N + ".995"], ["0.0005", "0.001"]]))},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("1", N)), TEK("10"), 0, serbest="0")},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(IG, GUNLER(N + ".995")), TEK("1"), 2, serbest="0")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max",
     "input": B(T(IG, GUNLER("0.5", "0.00000001", "1")), TEK("12.34567891"), 8, serbest="0"),
     "expected": SONUC(IGUB, EK(GUNLER("0.5", "0.00000001", "1"),
                                [["0.5", "6.17283946"], ["0.00000001", "0.00000012"], ["1", "12.34567891"]]))},
    {"id": "fraction-digits-over-days", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("1.000000001")), TEK("1"), 2, serbest="0")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(IG, []), T3, 2, serbest="1"), "expected": SONUC(IGUB, [])},
    {"id": "no-rows-bad-tiers", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(IG, []), [K("5", "100"), K("20", "150")], 2, serbest="1")},
    {"id": "up-to-tiny-first", "case": "boundary", "covers": ["up-to-positive"], "oracle": "up-to-tiny-first",
     "input": B(T(IG, GUNLER("1", "0.00000001", "0")), [K("0.00000001", "1000"), K(None, "1")], 8, serbest="0"),
     "expected": SONUC(IGUB, EK(GUNLER("1", "0.00000001", "0"),
                                [["1", "1.00000999"], ["0.00000001", "0.00001000"], ["0", "0.00000000"]]))},
    {"id": "up-to-zero", "case": "invalid", "covers": ["up-to-positive"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [K("0", "1"), K(None, "2")], 2, serbest="0")},
    {"id": "up-to-nearly-equal", "case": "boundary", "covers": ["up-to-increasing"], "oracle": "up-to-nearly-equal",
     "input": B(T(IG, GUNLER("6", "5.00000001", "5")),
                [K("5", "1"), K("5.00000001", "100000000"), K(None, "0")], 2, serbest="0"),
     "expected": SONUC(IGUB, EK(GUNLER("6", "5.00000001", "5"),
                                [["6", "6.00"], ["5.00000001", "6.00"], ["5", "5.00"]]))},
    {"id": "up-to-equal-forms", "case": "invalid", "covers": ["up-to-increasing"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [K("5", "1"), K("5.0", "2"), K(None, "3")], 2, serbest="0")},
    {"id": "up-to-decreasing", "case": "invalid", "covers": ["up-to-increasing"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [K("7", "1"), K("3", "2"), K(None, "3")], 2, serbest="0")},
    {"id": "zero-values", "case": "boundary", "covers": ["non-negative-values", "rates-not-monotonic"],
     "oracle": "zero-values",
     "input": B(T(IG, GUNLER("-0", "3", "6")), [K("2", "0"), K("4", "-0"), K(None, "5")], 0, serbest="-0"),
     "expected": SONUC(IGUB, EK(GUNLER("-0", "3", "6"), [["0", "0"], ["3", "0"], ["6", "10"]]))},
    {"id": "rate-negative", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), TEK("-0.00000001"), 2, serbest="0")},
    {"id": "days-negative", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3", "-0.00000001")), TEK("1"), 2, serbest="0")},
    # uçlar
    {"id": "fractional-days", "case": "edge", "covers": ["fractional-days"], "oracle": "fractional-days",
     "input": B(T(IG, KESIR), [K("0.5", "10"), K(None, "20")], 2, serbest="1.5"),
     "expected": SONUC(IGUB, EK(KESIR, [["0.75", "10.00"], ["0.25", "2.50"], ["1.623", "27.46"], ["0", "0.00"]]))},
    {"id": "rates-not-monotonic", "case": "edge", "covers": ["rates-not-monotonic"], "oracle": "rates-not-monotonic",
     "input": B(T(IG, GUNLER("7", "3.5", "2")), [K("2", "300"), K("5", "100"), K(None, "250")], 0, serbest="0"),
     "expected": SONUC(IGUB, EK(GUNLER("7", "3.5", "2"), [["7", "1400"], ["3.5", "750"], ["2", "600"]]))},
    {"id": "duplicate-ids", "case": "edge", "covers": ["duplicate-ids"], "oracle": "duplicate-ids",
     "input": B(T(["id", "gun", "aciklama"], TEKRAR), TEK("12.5"), 2, serbest="5"),
     "expected": SONUC(["id", "gun", "aciklama", "ucretli_gun", "bedel"],
                       EK(TEKRAR, [["1", "12.50"], ["1", "12.50"], ["2", "25.00"], ["0", "0.00"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(IG, BICIM), [K("03.0", "010.00"), K(None, "0020")], 2, serbest="02.50"),
     "expected": SONUC(IGUB, EK(BICIM, [["4.5", "60.00"], ["7.5", "120.00"], ["0", "0.00"], ["0", "0.00"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "half-up-tie"], "oracle": "exact-names",
     "input": B(T(["Gun", "gun", "ID", "id"], ADLAR), TEK("3"), 0, serbest="1", ucretli=" ", bedel="Bedel"),
     "expected": SONUC(["Gun", "gun", "ID", "id", " ", "Bedel"], EK(ADLAR, [["3", "9"], ["0.5", "2"]]))},
    # önkoşullar ve şema
    {"id": "free-both", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["id", "serbest", "gun"], [["R1", "1", "3"]]), T3, 2, serbest="1", serbest_sutun="serbest")},
    {"id": "free-neither", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), T3, 2)},
    {"id": "last-up-to-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [K("5", "100"), K("20", "150")], 2, serbest="0")},
    {"id": "middle-up-to-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [K("5", "100"), K(None, "150"), K(None, "200")], 2, serbest="0")},
    {"id": "free-cell-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["id", "serbest", "gun"], SERBEST_GECERSIZ), T3, 2, serbest_sutun="serbest")},
    {"id": "charge-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["id", "gun", "bedel"], [["R1", "3", "x"]]), T3, 2, serbest="0")},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), T3, 2, serbest="0", ucretli="bedel")},
    {"id": "id-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IG, [["S1", "3"], ["", "4"]]), T3, 2, serbest="0")},
    {"id": "rate-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IG, GUNLER("3")), [K("5", 100), K(None, "200")], 2, serbest="0")},
]
