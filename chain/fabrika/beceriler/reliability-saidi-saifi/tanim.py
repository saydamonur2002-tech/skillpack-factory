from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "reliability-saidi-saifi"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the SAIDI, SAIFI and CAIDI distribution reliability indices exactly from outage records and "
            "the total customers served, as a one-row table. Use it for distribution reliability reports.")
GOVDE = (
    "Kesinti kayıtları tablosundan (satır başına etkilenen abone sayısı Ni ve kesinti süresi ri) ve istekte verilen "
    "toplam abone sayısından (NT) SAIDI, SAIFI ve CAIDI göstergelerini hesaplar ve tek satırlık yeni bir tablo "
    "yazar. Tanımlar IEEE Std 1366 ile aynı olan EIA-861 talimatlarındaki kamu malı tanımlardır: SAIDI = Σ(ri·Ni)/NT, "
    "SAIFI = ΣNi/NT, CAIDI = Σ(ri·Ni)/ΣNi. Beceri birim dönüştürmez (süre dakika ise SAIDI ve CAIDI dakika). Kapsam "
    "dışı: MAIFI, büyük olay günü ayıklaması, planlı/plansız ayrımı, gruplama; beceri gelen her satırı sayar.\n\n"
    "Girdi: `table`, `customers_column`, `duration_column` (ikisi farklı ve tabloda), `total_customers` (ondalık "
    "metin), `decimals` (0–8 JSON tam sayısı); beşi de zorunlu, başka alan yok.\n\n"
    "- Ni tam sayı değerli ondalık metindir (`200.0` = 200), 1 ≤ Ni ≤ NT; Ni > NT olan tek satır bütün girdiyi "
    "geçersiz kılar. ΣNi'nin NT'yi aşması geçerlidir (SAIFI > 1 olabilir).\n"
    "- ri ondalık metin ve ri > 0'dır. NT tam sayı değerli ondalık metin (JSON sayısı değil) ve NT ≥ 1'dir; satır "
    "olmasa da doğrulanır. Aynı satır iki kez gelirse iki kayıt sayılır.\n"
    "- S = Σ(Ni × ri), C = ΣNi kesin; SAIDI = S/NT, SAIFI = C/NT, CAIDI = S/C ayrı ayrı kesin kesir olarak "
    "hesaplanır (CAIDI yuvarlanmış değerlerden türetilmez), sonda bir kez `decimals` basamağına `half_up` "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır. Yuvarlanmış bir göstergenin tam kısmı 32 basamağı "
    "aşarsa (≥ 10^32) bütün girdi geçersizdir.\n"
    "- Çıkış sütunları sabit: `saidi`, `saifi`, `caidi`; tam bir satır; girdi sütunları taşınmaz. Satırsız tablo "
    "hata değildir: SAIDI ve SAIFI sıfır, CAIDI boş hücre `\"\"`.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Ad eşleşmesi "
    "birebir ve harf duyarlıdır. Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da satır bütün "
    "girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "customers_column", "duration_column", "total_customers", "decimals"],
    "description": "Kesinti kayıtları tablosu, etkilenen abone ve süre sütunlarının adları, toplam abone sayısı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "customers_column": SUTUN_ADI, "duration_column": SUTUN_ADI,
        "total_customers": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["duplicate-records", "multi-record", "single-record"]
SINIRLAR = ["customers-range", "decimals-range", "duration-positive", "fraction-digits-max", "integer-digits-max",
            "no-rows", "total-customers-min"]
UCLAR = ["caidi-exact", "decimal-forms", "half-up-tie", "name-matching", "saifi-above-one", "unnamed-columns"]
KAPSAM = {
    "multi-record": "Üç kayıt, biri bütün sistemi etkiliyor (Ni = NT); `decimals` 3.",
    "single-record": "Tek kayıt: SAIDI 5/8, SAIFI 1/8, CAIDI 5.",
    "duplicate-records": "Birebir aynı iki satır iki ayrı kayıt sayılır; tekrar eden kesirler 4 basamağa.",
    "customers-range": "Ni = 1 ve Ni = NT geçerli; Ni = NT + 1, `0` ve tam sayı olmayan `50.00000001` "
                       "INVALID_INPUT; `250.0` ve `0500` tam sayı değerli.",
    "duration-positive": "ri = 0.00000001 geçerli; `0` ve `-30` INVALID_INPUT.",
    "total-customers-min": "NT = 1 geçerli; `0`, `1000.5`, JSON sayısı 1000 ve alanın yokluğu (satırsız tabloda da "
                           "`0`) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"3\"` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı gösterge geçerli (S 33 basamak olsa da); tam 10^32'ye ulaşan SAIDI ve "
                          "yuvarlamayla 10^32 olan SAIDI INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı süre kesin kullanılır; 9 kesir basamaklı süre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: SAIDI ve SAIFI `0.00` (decimals 0 ile `0`), CAIDI `\"\"`; NT ve sütun adları yine "
               "denetlenir.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 0.625 → 0.63, 0.125 → 0.13, 2.5 → 3, 0.5 → 1.",
    "caidi-exact": "CAIDI kesin S/C'den: 5.5/3 → 1.83; yuvarlanmış 0.69/0.38 → 1.82 yanlış olurdu.",
    "saifi-above-one": "ΣNi > NT geçerli: SAIFI 1.25 ve 1.10.",
    "decimal-forms": "`0200`, `090.0`, `50.00000000`, NT `01000.000` sayısal değeriyle kullanılır.",
    "name-matching": "Yalnız boşluktan oluşan ad (`\" \"`) eşlenir; süre sütununun adı `saidi` olabilir; `Abone` ile "
                     "`abone` farklıdır.",
    "unnamed-columns": "Adı geçmeyen sütunlarda boş ya da sayı olmayan hücreler sonucu etkilemez; girdi sütunları "
                       "taşınmaz.",
}
ORNEK_GECERLI = "multi-record"
ORNEK_GECERSIZ = "customers-over-total"
OGRETI = ("SAIDI abone başına toplam kesinti süresi (Σ ri·Ni / NT), SAIFI abone başına kesinti sayısı (ΣNi / NT), "
          "CAIDI kesinti başına ortalama süredir (Σ ri·Ni / ΣNi). Üçü de girdiden ayrı ayrı kesin kesir olarak "
          "hesaplanır ve yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Bir kayıt toplam aboneden fazlasını "
          "etkileyemez; kesinti yoksa CAIDI tanımsızdır ve boş yazılır.")
KAYNAK = ("Gösterge tanımları: IEEE Std 1366 (telifli metin kopyalanmadı) ile aynı olan ABD Enerji Bilgi İdaresi "
          "Form EIA-861 talimatlarındaki güvenilirlik tanımları (ABD hükümeti belgesi, kamu malı). Beklenen değerler "
          "beceri koşusundan önce elle, S ve C toplanıp bölünerek hesaplandı; yalnız aritmetik denetimi için "
          "`fractions.Fraction` ile ayrıca bölündü ve yuvarlandı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: S = Σ(Ni × ri) ve C = ΣNi kesin toplandı; SAIDI = S/NT, SAIFI = C/NT, CAIDI = S/C kesin kesir
olarak bölündü, sonra `decimals` basamağında kalan kısım yarıyla karşılaştırıldı (tam yarıda sıfırdan uzağa).
Aritmetik ayrıca `fractions.Fraction` ile denetlendi. Çıkış her vektörde columns saidi, saifi, caidi; tek satır.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da çıkarımla bağlanan noktalar):
- Baştaki/sondaki sıfırlı yazımlar (`0500`, `090.0`, `01000.000`) desene uyar ve sayısal değeriyle kullanılır;
  `50.00000000` tam sayı değerlidir.
- 32 basamak sınırı yalnız yuvarlanmış göstergelere uygulanır; ara toplam S'nin 33 basamak olması tek başına
  geçersizlik değildir (sözleşme sınırı "yuvarlanmış bir gösterge" için koyar).
- `decimals` için JSON `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız ham JSON düzeyinde sınanabilir.

## multi-record
Sözleşme Örnek 1. NT 1000, decimals 3. S = 200·90 + 50·30 + 1000·12.5 = 18000 + 1500 + 12500 = 32000; C = 1250.
SAIDI 32 → 32.000; SAIFI 1.25 → 1.250 (ΣNi > NT geçerli); CAIDI 32000/1250 = 25.6 → 25.600. K3'te Ni = NT geçerli.

## single-record
Sözleşme Örnek 2. NT 8, decimals 2. S = 5, C = 1. SAIDI 5/8 = 0.625 → 0.63; SAIFI 1/8 = 0.125 → 0.13;
CAIDI 5 → 5.00.

## duplicate-records
Sözleşme Örnek 4. NT 1500, decimals 4. S = 5400 + 262.5 + 5400 = 11062.5; C = 275.
SAIDI 7.375 → 7.3750; SAIFI 275/1500 = 0.183333… → 0.1833; CAIDI 11062.5/275 = 40.227272… → 40.2273.

## caidi-exact
Sözleşme Örnek 3. NT 8, decimals 2. S = 5 + 2 × 0.25 = 5.5; C = 3. SAIDI 0.6875 → 0.69; SAIFI 0.375 → 0.38;
CAIDI 5.5/3 = 1.8333… → 1.83 (yuvarlanmış 0.69/0.38 = 1.8157… → 1.82 yanlış olurdu).

## customers-range
NT 500, decimals 4. Satırlar (Ni, ri): (1, 10), (500, 2), (250.0, 4), (0500, 1).
S = 10 + 1000 + 1000 + 500 = 2510; C = 1 + 500 + 250 + 500 = 1251.
SAIDI 2510/500 = 5.02 → 5.0200; SAIFI 1251/500 = 2.502 → 2.5020; CAIDI 2510/1251 = 2.006394… → 2.0064.
Örnek 1'den tek değişiklikle geçersiz: abone 1001 (NT + 1), 0, 50.00000001, boş hücre.

## duration-positive
NT 1, decimals 8, tek satır (1, 0.00000001): S = 0.00000001, C = 1. SAIDI 0.00000001; SAIFI 1.00000000;
CAIDI 0.00000001. NT = 1 ve Ni = NT = 1 sınırda. Örnek 1'den tek değişiklikle süre 0 ya da -30 ya da 30dk →
INVALID_INPUT.

## integer-digits-max
N = 32 dokuz = 10^32 − 1.
NT 3, decimals 0, tek satır (3, N): S = 3N (33 basamak, ara değer), C = 3. SAIDI 3N/3 = N; SAIFI 1; CAIDI N.
NT 1, decimals 8, tek satır (1, N.99999999): SAIDI = CAIDI = N.99999999 (32 tam basamak); SAIFI 1.00000000.
Geçersiz: NT 1, satırlar (1, N), (1, 1): S = 10^32 → SAIDI 10^32 (33 basamak) → INVALID_INPUT.
Geçersiz: NT 1, decimals 0, (1, N.5): SAIDI N.5 → half_up → 10^32 → INVALID_INPUT.

## no-rows
Sözleşme Örnek 5: Örnek 1, rows [], decimals 2 → 0.00, 0.00, "". decimals 0 → 0, 0, "".
Satırsız tabloda NT 0 ya da tabloda olmayan customers_column → INVALID_INPUT.

## half-up-tie
NT 2, decimals 0, tek satır (1, 5): SAIDI 5/2 = 2.5 → 3; SAIFI 1/2 = 0.5 → 1; CAIDI 5 → 5. Nokta yazılmaz.

## decimal-forms
NT 01000.000 = 1000, decimals 3. Satırlar (0200, 090.0), (50.00000000, 30): S = 200·90 + 50·30 = 19500; C = 250.
SAIDI 19.5 → 19.500; SAIFI 0.25 → 0.250; CAIDI 19500/250 = 78 → 78.000.

## name-matching
Sütunlar olay, saidi, " ", abone; customers_column " ", duration_column saidi; NT 40, decimals 2.
Satırlar (Ni, ri): (4, 15), (40, 7.5); olay ve abone hücreleri boş ya da abc, denetlenmez.
S = 60 + 300 = 360; C = 44 (> NT). SAIDI 9 → 9.00; SAIFI 44/40 = 1.1 → 1.10; CAIDI 360/44 = 8.1818… → 8.18.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
CIKIS = ["saidi", "saifi", "caidi"]
SONUC = lambda saidi, saifi, caidi: {"table": T(CIKIS, [[saidi, saifi, caidi]])}  # noqa: E731


def R(tablo, abone, sure, toplam, ondalik):
    return {"table": tablo, "customers_column": abone, "duration_column": sure, "total_customers": toplam,
            "decimals": ondalik}


N = "9" * 32
NR = ["n", "r"]
O1_SUT = ["olay", "abone", "sure_dk"]
O1_SAT = [["K1", "200", "90"], ["K2", "50", "30"], ["K3", "1000", "12.5"]]


def O1(**degisen):
    girdi = R(T(O1_SUT, O1_SAT), "abone", "sure_dk", "1000", 3)
    girdi.update(degisen)
    return girdi


def O1_HUCRE(sutun, deger):
    satirlar = [list(s) for s in O1_SAT]
    satirlar[1][sutun] = deger
    return O1(table=T(O1_SUT, satirlar))


VEKTORLER = [
    # bölümler
    {"id": "multi-record", "case": "typical", "covers": ["customers-range", "multi-record", "saifi-above-one"],
     "oracle": "multi-record", "input": O1(), "expected": SONUC("32.000", "1.250", "25.600")},
    {"id": "single-record", "case": "typical", "covers": ["half-up-tie", "single-record"], "oracle": "single-record",
     "input": R(T(NR, [["1", "5"]]), "n", "r", "8", 2), "expected": SONUC("0.63", "0.13", "5.00")},
    {"id": "duplicate-records", "case": "typical", "covers": ["duplicate-records"], "oracle": "duplicate-records",
     "input": R(T(["olay", "abone", "dk"], [["X", "120", "45"], ["Y", "35", "7.5"], ["X", "120", "45"]]),
                "abone", "dk", "1500", 4),
     "expected": SONUC("7.3750", "0.1833", "40.2273")},
    # sınırlar
    {"id": "customers-limits", "case": "boundary", "covers": ["customers-range", "decimal-forms"],
     "oracle": "customers-range",
     "input": R(T(NR, [["1", "10"], ["500", "2"], ["250.0", "4"], ["0500", "1"]]), "n", "r", "500", 4),
     "expected": SONUC("5.0200", "2.5020", "2.0064")},
    {"id": "duration-tiny", "case": "boundary",
     "covers": ["customers-range", "decimals-range", "duration-positive", "fraction-digits-max",
                "total-customers-min"],
     "oracle": "duration-positive", "input": R(T(NR, [["1", "0.00000001"]]), "n", "r", "1", 8),
     "expected": SONUC("0.00000001", "1.00000000", "0.00000001")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["decimals-range", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": R(T(NR, [["3", N]]), "n", "r", "3", 0),
     "expected": SONUC(N, "1", N)},
    {"id": "integer-digits-max-fraction", "case": "boundary",
     "covers": ["fraction-digits-max", "integer-digits-max"], "oracle": "integer-digits-max",
     "input": R(T(NR, [["1", N + ".99999999"]]), "n", "r", "1", 8),
     "expected": SONUC(N + ".99999999", "1.00000000", N + ".99999999")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1(table=T(O1_SUT, []), decimals=2), "expected": SONUC("0.00", "0.00", "")},
    {"id": "no-rows-decimals-zero", "case": "boundary", "covers": ["decimals-range", "no-rows"], "oracle": "no-rows",
     "input": O1(table=T(O1_SUT, []), decimals=0), "expected": SONUC("0", "0", "")},
    # uçlar
    {"id": "caidi-exact", "case": "edge", "covers": ["caidi-exact"], "oracle": "caidi-exact",
     "input": R(T(NR, [["1", "5"], ["2", "0.25"]]), "n", "r", "8", 2), "expected": SONUC("0.69", "0.38", "1.83")},
    {"id": "half-up-tie-integer", "case": "edge", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "half-up-tie", "input": R(T(NR, [["1", "5"]]), "n", "r", "2", 0), "expected": SONUC("3", "1", "5")},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": R(T(NR, [["0200", "090.0"], ["50.00000000", "30"]]), "n", "r", "01000.000", 3),
     "expected": SONUC("19.500", "0.250", "78.000")},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "saifi-above-one", "unnamed-columns"],
     "oracle": "name-matching",
     "input": R(T(["olay", "saidi", " ", "abone"], [["", "15", "4", "abc"], ["E2", "7.5", "40", ""]]),
                " ", "saidi", "40", 2),
     "expected": SONUC("9.00", "1.10", "8.18")},
    # geçersiz: hücreler
    {"id": "customers-over-total", "case": "invalid", "covers": ["customers-range"], "oracle": "sozlesme",
     "input": O1_HUCRE(1, "1001")},
    {"id": "customers-zero", "case": "invalid", "covers": ["customers-range"], "oracle": "sozlesme",
     "input": O1_HUCRE(1, "0")},
    {"id": "customers-fraction", "case": "invalid", "covers": ["customers-range"], "oracle": "sozlesme",
     "input": O1_HUCRE(1, "50.00000001")},
    {"id": "customers-empty", "case": "invalid", "oracle": "sozlesme", "input": O1_HUCRE(1, "")},
    {"id": "duration-zero", "case": "invalid", "covers": ["duration-positive"], "oracle": "sozlesme",
     "input": O1_HUCRE(2, "0")},
    {"id": "duration-negative", "case": "invalid", "covers": ["duration-positive"], "oracle": "sozlesme",
     "input": O1_HUCRE(2, "-30")},
    {"id": "duration-unit", "case": "invalid", "oracle": "sozlesme", "input": O1_HUCRE(2, "30dk")},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1_HUCRE(2, "30.000000001")},
    # geçersiz: total_customers
    {"id": "total-zero", "case": "invalid", "covers": ["total-customers-min"], "oracle": "sozlesme",
     "input": O1(total_customers="0")},
    {"id": "total-fraction", "case": "invalid", "covers": ["total-customers-min"], "oracle": "sozlesme",
     "input": O1(total_customers="1000.5")},
    {"id": "total-json-number", "case": "invalid", "covers": ["total-customers-min"], "oracle": "sozlesme",
     "input": O1(total_customers=1000)},
    {"id": "total-missing", "case": "invalid", "covers": ["total-customers-min"], "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "total_customers"}},
    {"id": "no-rows-total-zero", "case": "invalid", "covers": ["no-rows", "total-customers-min"],
     "oracle": "sozlesme", "input": O1(table=T(O1_SUT, []), total_customers="0")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": O1(table=T(O1_SUT, []), customers_column="musteri")},
    # geçersiz: adlar, decimals, sınır, şema
    {"id": "same-columns", "case": "invalid", "oracle": "sozlesme", "input": O1(duration_column="abone")},
    {"id": "customers-column-case", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": O1(customers_column="Abone")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(decimals=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(decimals="3")},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": R(T(NR, [["1", N], ["1", "1"]]), "n", "r", "1", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": R(T(NR, [["1", N + ".5"]]), "n", "r", "1", 0)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": O1(table=T(O1_SUT, [["K1", "200", "90"], ["K2", "50"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": O1(group_column="olay")},
]
