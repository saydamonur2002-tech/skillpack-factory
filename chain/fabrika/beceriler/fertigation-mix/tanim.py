from fabrika.sema import ONDALIK, TABLO, TABLO_SONUC

AD = "fertigation-mix"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the kilograms of each fertilizer for an A or B stock tank from target ppm, nutrient percent, "
            "injection ratio and tank volume, exactly, as a new column. Use it for fertigation stock recipes.")
GOVDE = (
    "Her satırda bir gübrenin hedef besin derişimi, besin içeriği, enjeksiyon (stok) oranı ve tank hacminden o "
    "gübrenin stok tankına konacak miktarını (kg) hesaplar ve `stock_kg` adıyla tek yeni sütun olarak en sona ekler. "
    "Kaynak: seyreltme dengesi (stok derişimi × stok hacmi = sulama suyu derişimi × su hacmi) ve NIST SP 811 SI "
    "birim ilişkileri; seyreltik sulu çözeltide ppm = mg/L kabulü bu sözleşmenin tanımıdır. Gübre içerik tabloları "
    "gömülmez; değerler girdi sütunlarından gelir.\n\n"
    "Girdi: `table`, `stock_ratio`, `tank_volume_l`, `decimals`; dördü zorunlu, başka alan yok. Tabloda sabit adlı "
    "`fertilizer`, `target_ppm`, `nutrient_pct`, `tank` sütunları bulunur (sıra serbest, ek sütun olabilir); "
    "`stock_kg` tabloda yoktur. Sütun adları birebir, harf duyarlı ve kırpmasız eşlenir.\n\n"
    "- `fertilizer`: metin etiket; boş ya da yalnız boşluk (`str.isspace()`) olamaz, başka denetlenmez, aynen "
    "kopyalanır; yinelenen ad geçerlidir, satırlar birleştirilmez.\n"
    "- `target_ppm`: sulama suyunda hedef besin derişimi, mg/L, ≥ 0. `nutrient_pct`: gübrede besinin kütlece "
    "yüzdesi, 0 < x ≤ 100. `tank`: birebir `A` ya da `B` (harf duyarlı, kırpmasız).\n"
    "- `stock_ratio` R (1:R): JSON tam sayısı, 1 ≤ R ≤ 1000000. `tank_volume_l` V (L): ondalık metin, > 0; A ve B "
    "aynı hacimdedir. `decimals`: JSON tam sayısı, 0–8. Üçü satır olmasa da doğrulanır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerli; `-0` sıfırdır: "
    "`target_ppm` için geçerli, `nutrient_pct` ve `tank_volume_l` için > 0 koşulunu karşılamaz).\n\n"
    "Hesap (kesin kesir, ara yuvarlama yok): q = target_ppm / (nutrient_pct × 10) g/L; stok derişimi q × R; "
    "stock_kg = target_ppm × R × V / (nutrient_pct × 10000). Sonuç bir kez `decimals` basamağına `half_up` "
    "(tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); "
    "`-0` yazılmaz. Yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Kapsam: her satır tek besini tek gübreyle karşılar; ikinci besin katkısı ve satırlar arası mahsup yoktur. Tank "
    "ayrımına kullanıcı karar verir; uyumluluk denetimi yapılmaz. Tank toplamları üretilmez.\n\n"
    "Çıkış: girdi sütunları aynı sırayla, ardından `stock_kg`; satırlar ve hücreler değişmeden. Satırsız tablo: "
    "parametreler ve sabit sütunlar yine doğrulanır, yalnız `stock_kg` adı eklenir. Her satır başlık "
    "genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "stock_ratio", "tank_volume_l", "decimals"],
    "description": "Gübre tablosu (fertilizer, target_ppm, nutrient_pct, tank sütunlarıyla), enjeksiyon oranı R "
                   "(1:R), litre cinsinden stok tankı hacmi ve kesir basamağı.",
    "properties": {
        "table": TABLO,
        "stock_ratio": {"type": "integer", "minimum": 1, "maximum": 1000000},
        "tank_volume_l": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["reordered-extra-columns", "two-tanks"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "nutrient-pct-range",
            "stock-ratio-range", "tank-volume-positive", "target-ppm-zero"]
UCLAR = ["decimal-forms", "duplicate-fertilizer", "fertilizer-label", "half-up-tie", "not-a-tie"]
KAPSAM = {
    "two-tanks": "Sabit dört sütun, R 100, V 1000 L: kalsiyum nitrat ve Fe şelatı A tankında, potasyum nitrat, MKP "
                 "ve magnezyum sülfat B tankında.",
    "reordered-extra-columns": "Sütun sırası farklı, ek `note` ve `crop` sütunları (boş, `abc`, `-`) denetlenmeden "
                               "kopyalanır; R 50, ondalıklı V 500.5 L.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "stock-ratio-range": "R 1 ve 1000000 geçerli; 0, 1000001 ve metin `\"100\"` INVALID_INPUT.",
    "nutrient-pct-range": "`nutrient_pct` 100, `100.00000000` ve 0.00000001 geçerli; `0`, `-0` ve 100.00000001 "
                          "INVALID_INPUT.",
    "target-ppm-zero": "`target_ppm` `0`, `-0`, `-0.0` sonuç `0.00`; 0.00000001 sıfıra yuvarlanır; -0.00000001 "
                       "INVALID_INPUT.",
    "tank-volume-positive": "V 0.00000001 geçerli; `0` ve (satırsız tabloda) `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; çarpımla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı `target_ppm`, `nutrient_pct` ve V kesin hesaplanır; 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `stock_kg` adı eklenir; geçersiz V satırsızken de INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.125 → 0.13, 50.025 → 50.03, 0.005 → 0.01, 2.5 → 3, 0.5 → 1.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler (0.124999999, 0.125000001, 0.004999999) ve 1/30, 1/15 "
                 "en yakına.",
    "duplicate-fertilizer": "Aynı ad (`KNO3`) A ve B tankında ve iki kez B'de: her satır ayrı hesaplanır; `kno3` de "
                            "ayrı satırdır.",
    "decimal-forms": "`0150`, `015.0`, `022.70`, `100.00000000`, `000`, `-0`, V `0200.000` sayısal değeriyle "
                     "hesaplanır; hücreler olduğu gibi kalır.",
    "fertilizer-label": "Baştaki boşluklu, içi boşluklu, Unicode ve sıfır genişlikli boşluk (`str.isspace()` yanlış) "
                        "adlar geçerli ve aynen kopyalanır.",
}
ORNEK_GECERLI = "two-tanks"
ORNEK_GECERSIZ = "tank-lowercase"
OGRETI = ("Stok tankına konacak gübre, seyreltme dengesinden stock_kg = target_ppm × R × V / (nutrient_pct × 10000) "
          "ile kesin kesir olarak hesaplanır ve yalnız sonda bir kez `half_up` yuvarlanır. Her satır tek besini tek "
          "gübreyle karşılar; tank sütunu yalnız `A` ya da `B` olabilir ve toplamlar üretilmez. Tek bir kurala "
          "uymayan hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Seyreltme dengesi C_stok × V_stok = C_su × V_su (genel kimya tanımı) ve NIST SP 811 (SI birim "
          "ilişkileri: 1 g = 1000 mg, 1 kg = 1000 g); ppm = mg/L kabulü sözleşmenin tanımıdır. Beklenen sonuçlar "
          "beceri koşusundan önce elle hesaplandı (kesir sadeleştirme ve uzun bölme); yalnız aritmetik denetimi için "
          "ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: stock_kg = T × R × V / (P × 10000) (T = target_ppm, P = nutrient_pct), önce kesin kesir olarak
sadeleştirildi, sonra `decimals` basamağında kalan kısmın yarıyla karşılaştırılmasıyla `half_up` yuvarlandı.
Sonuç tablosu `{"table": {...}}`; `stock_kg` en sona eklenir, diğer hücreler değişmez.

Notlar:
- `decimals` ya da `stock_ratio` için JSON `2.0` / `100.0` gibi kesirli yazımla geçersiz vektör yazılmadı:
  vectors.json JCS ile yazıldığından `2.0` → `2`, `100.0` → `100` olur ve girdi geçerli hâle gelir. Bu kural
  (sözleşmede `100.0` ve `2.0` geçersiz) vektörle sınanamaz.
- `true` gibi mantıksal değer ve `"2"` gibi metin JSON tam sayısı değildir; `stock_ratio` için metin sınandı.

## two-tanks
R 100, V 1000 → stock_kg = T × 100 × 1000 / (P × 10000) = 10T / P; decimals 2.
CaN 180 / 19: 1800 / 19 = 94.736842… → 3. basamak 6 → 94.74.
KN 200 / 38.2: 2000 / 38.2 = 20000 / 382 = 52.356020… → 52.36.
MKP 50 / 22.7: 500 / 22.7 = 5000 / 227 = 22.026431… → 22.03.
MgS 48 / 9.9: 480 / 9.9 = 4800 / 99 = 48.4848… → 48.48.
FeE 2 / 6: 20 / 6 = 3.3333… → 3.33.

## reordered-extra-columns
Sütunlar tank, target_ppm, note, nutrient_pct, fertilizer, crop. R 50, V 500.5, decimals 3:
stock_kg = T × 50 × 500.5 / (P × 10000) = 2.5025 × T / P.
AN 120 / 12: 2.5025 × 10 = 25.025 → 25.025 (yuvarlama yok).
CN 75 / 15.5: 187.6875 / 15.5 = 12.108870… → 4. basamak 8 → 12.109.
SOP 60 / 61: 150.15 / 61 = 2.461475… → 2.461.
note (`abc`, boş, `-`) ve crop (`tom`, boş, `x y`) denetlenmez, aynen kalır.

## decimals-range
decimals 0, R 1, V 1000 → stock_kg = T / (10P): 200/10 → 2 → `2`; 25/1 → 2.5 → `3`; 5/1 → 0.5 → `1`;
14.9/1 → 1.49 → `1`; 0/40 → `0`. Nokta yazılmaz.
decimals 8, R 100, V 200 → 2T / P (sözleşme Örnek 1 verisi): 150/15 → 20 → 20.00000000;
50/22.7 → 1000/227 = 4.40528634|36… → 4.40528634; 0/40 → 0.00000000.
decimals -1 ve 9 şema aralığı dışında → INVALID_INPUT.

## stock-ratio-range
R 1, V 1000, decimals 2 → T / (10P): 100/10 → 1.00; 33/2 → 1.65; 7/3 → 7/30 = 0.2333… → 0.23.
R 1000000, V 1, decimals 2 → T × 10^6 / (P × 10^4) = 100T / P: 1/100 → 1.00; 3/7 → 300/7 = 42.857142… → 42.86;
0.5/12.5 → 4 → 4.00.
R 0, R 1000001 ve R `"100"` (metin) → INVALID_INPUT.

## nutrient-pct-range
R 1, V 1, decimals 8 → T / (P × 10000): 1/100 → 0.000001 → 0.00000100; 1/0.00000001 → 1 / 0.0001 = 10000 →
10000.00000000; 5/`100.00000000` (= 100) → 0.000005 → 0.00000500.
P `0`, `-0`, `100.00000001` → INVALID_INPUT.

## target-ppm-zero
R 100, V 200, decimals 2 → 2T / P: `0`/15 → 0.00; `-0`/22.7 → 0.00 (`-0.00` değil); 0.00000001/100 →
0.0000000002 → 0.00; `-0.0`/40 → 0.00.
T -0.00000001 → INVALID_INPUT.

## tank-volume-positive
V 0.00000001, R 1000000, decimals 8 → T × 10^6 × 10^-8 / (P × 10^4) = T / (P × 10^6):
100/10 → 0.00001 → 0.00001000; 1/3 → 0.000000333… → 0.00000033; 500/1 → 0.0005 → 0.00050000.
V `0` → INVALID_INPUT; satırsız tabloda V `-0` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. R 1, V 10000, decimals 0 → T / P: N/1 → N (32 basamak); N.4/1 → N (0.4 < 0.5); 5/2 → 2.5 → 3.
R 10 ile N/1 → 10N = 33 basamak → INVALID_INPUT. R 1, N.5/1 → half_up → N + 1 = 10^32 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
R 1, V 1.00000001, decimals 8 → T × 1.00000001 / (P × 10000).
10000.00000001/1: 10000.00000001 / 10000 = 1 + 10^-12; × (1 + 10^-8) = 1 + 10^-8 + 10^-12 + 10^-20 =
1.00000001000100000001 → 9. basamak 0 → 1.00000001.
20000/0.00000002: 20000 / 0.0002 = 10^8; × 1.00000001 = 100000001 → 100000001.00000000.
0.00000001/99.99999999: ≈ 10^-14 → 0.00000000.
T `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sütunlar note, tank, nutrient_pct, target_ppm, fertilizer; satır yok; R 100, V 200, decimals 2 → aynı sütunlar +
stock_kg, rows []. Satırsız tabloda V `-0` → INVALID_INPUT.

## half-up-tie
R 1, V 1000, decimals 2 → T / (10P): 1.25/1 → 0.125 → 0.13; 500.25/1 → 50.025 → 50.03; 0.05/1 → 0.005 → 0.01;
1.05/0.4 → 1.05 / 4 = 0.2625 → 0.26 (yarı değil). decimals 0 tam yarısı (2.5 → 3, 0.5 → 1) decimals-range
vektöründe.

## not-a-tie
R 1, V 1000, decimals 2 → T / (10P): 1.24999999/1 → 0.124999999 → 0.12; 1.25000001/1 → 0.125000001 → 0.13;
1/3 → 1/30 = 0.0333… → 0.03; 2/3 → 1/15 = 0.0666… → 0.07; 0.04999999/1 → 0.004999999 → 0.00.

## duplicate-fertilizer
R 100, V 100, decimals 2 → T × 100 × 100 / (P × 10000) = T / P.
KNO3 A 100/38 → 2.631578… → 2.63; KNO3 B 100/38 → 2.63; KNO3 B 50/13 → 3.846153… → 3.85;
kno3 B 10/38 → 0.263157… → 0.26. Satırlar birleştirilmez, toplam üretilmez.

## decimal-forms
R 100, V `0200.000` (= 200), decimals 2 → 2T / P: `0150`/`015.0` → 300/15 → 20.00; `-0`/40 → 0.00;
`50.000`/`022.70` → 100/22.7 = 4.405… → 4.41; `000`/`100.00000000` → 0.00; `007.5`/`0003` → 15/3 = 5 → 5.00.

## fertilizer-label
R 100, V 200, decimals 2 → 2T / P; her satır 150/15 → 20.00. Adlar ` KNO3` (baştaki boşluk korunur),
`Fe-EDDHA 6 %`, `Ca(NO3)2·4H2O`, U+200B sıfır genişlikli boşluk (`str.isspace()` yanlış → geçerli), `x`,
`GÜBRE ı` aynen kopyalanır. U+00A0 ve sekmeden oluşan ad (`isspace()` doğru) → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
F = ["fertilizer", "target_ppm", "nutrient_pct", "tank"]
FS = F + ["stock_kg"]


def FM(satirlar, r=100, v="200", d=2, sutunlar=F):
    return {"table": T(sutunlar, satirlar), "stock_ratio": r, "tank_volume_l": v, "decimals": d}


def SONUC(satirlar, sonuclar, sutunlar=FS):
    return {"table": T(sutunlar, [s + [k] for s, k in zip(satirlar, sonuclar)])}


N = "9" * 32
ORN1 = [["G1", "150", "15", "A"], ["G2", "50", "22.7", "B"], ["G3", "0", "40", "B"]]
IKI = [["CaN", "180", "19", "A"], ["KN", "200", "38.2", "B"], ["MKP", "50", "22.7", "B"], ["MgS", "48", "9.9", "B"],
       ["FeE", "2", "6", "A"]]
RS = ["tank", "target_ppm", "note", "nutrient_pct", "fertilizer", "crop"]
SIRA = [["B", "120", "abc", "12", "AN", "tom"], ["A", "75", "", "15.5", "CN", ""], ["B", "60", "-", "61", "SOP", "x y"]]
D0 = [["G1", "200", "10", "A"], ["G2", "25", "1", "B"], ["G3", "5", "1", "A"], ["G4", "14.9", "1", "B"],
      ["G5", "0", "40", "B"]]
R1 = [["G1", "100", "10", "A"], ["G2", "33", "2", "B"], ["G3", "7", "3", "B"]]
RM = [["G1", "1", "100", "A"], ["G2", "3", "7", "B"], ["G3", "0.5", "12.5", "A"]]
PCT = [["G1", "1", "100", "A"], ["G2", "1", "0.00000001", "B"], ["G3", "5", "100.00000000", "B"]]
SIFIR = [["G1", "0", "15", "A"], ["G2", "-0", "22.7", "B"], ["G3", "0.00000001", "100", "A"], ["G4", "-0.0", "40", "B"]]
VMIN = [["G1", "100", "10", "A"], ["G2", "1", "3", "B"], ["G3", "500", "1", "A"]]
TAM = [["G1", N, "1", "A"], ["G2", N + ".4", "1", "B"], ["G3", "5", "2", "A"]]
KESIR = [["G1", "10000.00000001", "1", "A"], ["G2", "20000", "0.00000002", "B"], ["G3", "0.00000001", "99.99999999", "A"]]
NR = ["note", "tank", "nutrient_pct", "target_ppm", "fertilizer"]
YARI = [["G1", "1.25", "1", "A"], ["G2", "500.25", "1", "B"], ["G3", "0.05", "1", "A"], ["G4", "1.05", "0.4", "B"]]
YAKIN = [["G1", "1.24999999", "1", "A"], ["G2", "1.25000001", "1", "B"], ["G3", "1", "3", "A"], ["G4", "2", "3", "B"],
         ["G5", "0.04999999", "1", "A"]]
AYNI = [["KNO3", "100", "38", "A"], ["KNO3", "100", "38", "B"], ["KNO3", "50", "13", "B"], ["kno3", "10", "38", "B"]]
BICIM = [["G1", "0150", "015.0", "A"], ["G2", "-0", "40", "B"], ["G3", "50.000", "022.70", "B"],
         ["G4", "000", "100.00000000", "A"], ["G5", "007.5", "0003", "A"]]
ADLAR = [[ad, "150", "15", tank] for ad, tank in
         ((" KNO3", "A"), ("Fe-EDDHA 6 %", "B"), ("Ca(NO3)2·4H2O", "A"), ("​", "B"), ("x", "A"), ("GÜBRE ı", "B"))]
VEKTORLER = [
    {"id": "two-tanks", "case": "typical", "covers": ["two-tanks"], "oracle": "two-tanks",
     "input": FM(IKI, 100, "1000", 2), "expected": SONUC(IKI, ["94.74", "52.36", "22.03", "48.48", "3.33"])},
    {"id": "reordered-extra-columns", "case": "typical", "covers": ["reordered-extra-columns"],
     "oracle": "reordered-extra-columns", "input": FM(SIRA, 50, "500.5", 3, RS),
     "expected": SONUC(SIRA, ["25.025", "12.109", "2.461"], RS + ["stock_kg"])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"], "oracle": "decimals-range",
     "input": FM(D0, 1, "1000", 0), "expected": SONUC(D0, ["2", "3", "1", "1", "0"])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": FM(ORN1, 100, "200", 8), "expected": SONUC(ORN1, ["20.00000000", "4.40528634", "0.00000000"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": FM(ORN1, d=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": FM(ORN1, d=-1)},
    {"id": "stock-ratio-min", "case": "boundary", "covers": ["stock-ratio-range"], "oracle": "stock-ratio-range",
     "input": FM(R1, 1, "1000", 2), "expected": SONUC(R1, ["1.00", "1.65", "0.23"])},
    {"id": "stock-ratio-max", "case": "boundary", "covers": ["stock-ratio-range"], "oracle": "stock-ratio-range",
     "input": FM(RM, 1000000, "1", 2), "expected": SONUC(RM, ["1.00", "42.86", "4.00"])},
    {"id": "stock-ratio-zero", "case": "invalid", "covers": ["stock-ratio-range"], "oracle": "sozlesme",
     "input": FM(ORN1, r=0)},
    {"id": "stock-ratio-over", "case": "invalid", "covers": ["stock-ratio-range"], "oracle": "sozlesme",
     "input": FM(ORN1, r=1000001)},
    {"id": "stock-ratio-string", "case": "invalid", "covers": ["stock-ratio-range"], "oracle": "sozlesme",
     "input": FM(ORN1, r="100")},
    {"id": "nutrient-pct-range", "case": "boundary", "covers": ["nutrient-pct-range"], "oracle": "nutrient-pct-range",
     "input": FM(PCT, 1, "1", 8), "expected": SONUC(PCT, ["0.00000100", "10000.00000000", "0.00000500"])},
    {"id": "nutrient-pct-zero", "case": "invalid", "covers": ["nutrient-pct-range"], "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"], ["G2", "50", "0", "B"]])},
    {"id": "nutrient-pct-negative-zero", "case": "invalid", "covers": ["nutrient-pct-range"], "oracle": "sozlesme",
     "input": FM([["G1", "150", "-0", "A"]])},
    {"id": "nutrient-pct-over", "case": "invalid", "covers": ["nutrient-pct-range"], "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"], ["G2", "50", "100.00000001", "B"]])},
    {"id": "target-ppm-zero", "case": "boundary", "covers": ["target-ppm-zero"], "oracle": "target-ppm-zero",
     "input": FM(SIFIR, 100, "200", 2), "expected": SONUC(SIFIR, ["0.00", "0.00", "0.00", "0.00"])},
    {"id": "target-ppm-negative", "case": "invalid", "covers": ["target-ppm-zero"], "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"], ["G2", "-0.00000001", "40", "B"]])},
    {"id": "tank-volume-min", "case": "boundary", "covers": ["tank-volume-positive"], "oracle": "tank-volume-positive",
     "input": FM(VMIN, 1000000, "0.00000001", 8), "expected": SONUC(VMIN, ["0.00001000", "0.00000033", "0.00050000"])},
    {"id": "tank-volume-zero", "case": "invalid", "covers": ["tank-volume-positive"], "oracle": "sozlesme",
     "input": FM(ORN1, v="0")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": FM(TAM, 1, "10000", 0), "expected": SONUC(TAM, [N, N, "3"])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": FM([["G1", N, "1", "A"]], 10, "10000", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": FM([["G1", N + ".5", "1", "A"]], 1, "10000", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": FM(KESIR, 1, "1.00000001", 8),
     "expected": SONUC(KESIR, ["1.00000001", "100000001.00000000", "0.00000000"])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": FM([["G1", "1.000000001", "15", "A"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": FM([], 100, "200", 2, NR), "expected": SONUC([], [], NR + ["stock_kg"])},
    {"id": "no-rows-negative-zero-volume", "case": "invalid", "covers": ["no-rows", "tank-volume-positive"],
     "oracle": "sozlesme", "input": FM([], 100, "-0", 2, NR)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": FM(YARI, 1, "1000", 2), "expected": SONUC(YARI, ["0.13", "50.03", "0.01", "0.26"])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": FM(YAKIN, 1, "1000", 2), "expected": SONUC(YAKIN, ["0.12", "0.13", "0.03", "0.07", "0.00"])},
    {"id": "duplicate-fertilizer", "case": "edge", "covers": ["duplicate-fertilizer"], "oracle": "duplicate-fertilizer",
     "input": FM(AYNI, 100, "100", 2), "expected": SONUC(AYNI, ["2.63", "2.63", "3.85", "0.26"])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": FM(BICIM, 100, "0200.000", 2), "expected": SONUC(BICIM, ["20.00", "0.00", "4.41", "0.00", "5.00"])},
    {"id": "fertilizer-label", "case": "edge", "covers": ["fertilizer-label"], "oracle": "fertilizer-label",
     "input": FM(ADLAR, 100, "200", 2), "expected": SONUC(ADLAR, ["20.00"] * 6)},
    # önkoşullar ve şema
    {"id": "fertilizer-whitespace", "case": "invalid", "covers": ["fertilizer-label"], "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"], [" \t", "50", "22.7", "B"]])},
    {"id": "tank-lowercase", "case": "invalid", "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "a"], ["G2", "50", "22.7", "B"]])},
    {"id": "tank-padded", "case": "invalid", "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"], ["G2", "50", "22.7", "B "]])},
    {"id": "target-exponent", "case": "invalid", "oracle": "sozlesme", "input": FM([["G1", "1e2", "15", "A"]])},
    {"id": "stock-kg-exists", "case": "invalid", "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A", "1"]], sutunlar=F + ["stock_kg"])},
    {"id": "column-case", "case": "invalid", "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"]], sutunlar=["fertilizer", "target_ppm", "nutrient_pct", "Tank"])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": FM([["G1", "150", "15", "A"], ["G2", "50", "22.7"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(F, ORN1), "stock_ratio": 100, "tank_volume_l": "200"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**FM(ORN1), "rounding": "half_up"}},
]
