from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "wind-shear-extrapolate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Carry a measured wind speed to another height with the power law v2 = v1*(h2/h1)^alpha per row and "
            "append the result as a new column of the shared table. Use it for hub-height wind estimates.")
GOVDE = (
    "Her satırda ölçüm yüksekliğindeki rüzgâr hızını üstel kayma yasasıyla (v2 = v1·(h2/h1)^α) hedef yüksekliğe "
    "taşır ve sonucu `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. "
    "Kayma üssünü kestirmek, logaritmik profil, kararlılık düzeltmesi ve birim dönüşümü kapsam dışıdır.\n\n"
    "Girdi: `table`, `speed_column`, `measurement_height`, `target_height`, `alpha`, `output_column`, "
    "`decimals` (0–8 tam sayı); yedisi de zorunlu, başka alan yok. Yükseklikler ve α birer kaynaktır: tam olarak "
    "`{\"column\": ad}` ya da `{\"constant\": ondalık metin}`.\n\n"
    "- Ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). v1 ≥ 0; h1 > 0 ve h2 > 0 "
    "(üst sınır yok; aşağı taşıma ve h1 = h2 geçerli); 0 ≤ α ≤ 1.\n"
    "- Kesin durumlar kesir aritmetiğiyle: v1 = 0 → 0; h2/h1 = 1 ya da α = 0 → v1; α = 1 → v1·h2/h1. Öteki "
    "satırlarda v* = v1·exp(α·ln(h2/h1)) en az 50 anlamlı basamaklı Decimal ile, mutlak hatası 1e-40'tan küçük "
    "hesaplanır, 30 kesir basamağına `half_even`, sonra `decimals` basamağına `half_up` yuvarlanır. Kayan "
    "nokta kullanılmaz.\n"
    "- Değer tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise noktasız); negatif sıfır yazılmaz. "
    "Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: adı geçen girdi sütunları tabloda vardır ve birbirinden farklıdır (harf duyarlı, kırpma yok); "
    "`output_column` tabloda yoktur; sabitler ve `decimals` satır olmasa da doğrulanır. Adı geçmeyen sütunlar "
    "denetlenmez ve aynen aktarılır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. "
    "Satırsız tablo: yalnız sütun adı eklenir.")
KAYNAK_SEMA = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "speed_column", "measurement_height", "target_height", "alpha", "output_column",
                 "decimals"],
    "description": "Tablo, hız sütunu, ölçüm ve hedef yüksekliği, kayma üssü (sütun ya da sabit), yeni sütun adı "
                   "ve kesir basamağı.",
    "properties": {
        "table": TABLO, "speed_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "measurement_height": KAYNAK_SEMA, "target_height": KAYNAK_SEMA, "alpha": KAYNAK_SEMA,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-sources", "constant-sources", "mixed-sources"]
SINIRLAR = ["alpha-range", "decimals-range", "fraction-digits-max", "height-positive", "integer-digits-max",
            "no-rows", "speed-nonnegative"]
UCLAR = ["column-name-rules", "decimal-forms", "downward", "exact-cases", "half-up-tie", "negative-zero",
         "rational-general", "untouched-columns"]
KAPSAM = {
    "constant-sources": "Yükseklikler ve α sabit (10 m → 100 m, α 0.14); sıfır hız kesin durum.",
    "column-sources": "Yükseklikler ve α her satırda sütundan; aşağı taşıma, h1 = h2 ve tam yarılar.",
    "mixed-sources": "h1 sabit, h2 ve α sütundan; genel durum, h1 = h2 ve sıfır hız aynı tabloda.",
    "alpha-range": "α `0`, `-0`, `1`, `1.00000000`, `0.00000001`, `0.99999999` geçerli; `-0.00000001` ve "
                   "`1.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hız ve yükseklik hücreleri geçerli; α sabitinde 9 kesir basamağı "
                           "INVALID_INPUT.",
    "height-positive": "h `0.00000001` ve 21 basamaklı h2 geçerli; h `0`, `-0` (satırsız tabloda da) "
                       "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç (kesin ve genel durumda) geçerli; genel durumda, kesin α = 1 "
                          "durumunda ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; sabitler, sütun varlığı ve `decimals` yine "
               "denetlenir.",
    "speed-nonnegative": "v1 `0`, `-0`, `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "exact-cases": "v1 = 0, h1 = h2 (`80` = `080` = `80.000`), α = 0, α = 1 (v1·r kesin) ve aynı değerli iki sabit "
                   "yükseklik.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: kesin durumda 9.345 → 9.35, 0.125 → 0.13; genel durumda rasyonel "
                   "v* 0.625 → 0.63, 1.125 → 1.13, 4.5 → 5.",
    "rational-general": "Genel durumda rasyonel çarpan: 9^0.5 = 3, 0.01^0.5 = 0.1, 1.21^0.5 = 1.1, 16^0.25 = 2, "
                        "1024^0.1 = 2, 10^8^0.5 = 10^4.",
    "downward": "h2 < h1: 1/8^0.143, 1/5^0.25, 1/4^0.5 = 0.5, 1/5^0.11 ve kesin α = 1 ile 1/2.",
    "negative-zero": "`-0` hız ve `-0` α sıfırdır; çıktı `0.00000000`, negatif sıfır yok.",
    "decimal-forms": "`007.50`, `080`, `0320`, `0.50`, `10.0`, `0.14000000`, `00.5` sayısal değerleriyle; "
                     "hücreler olduğu gibi kalır.",
    "column-name-rules": "Adlar harf duyarlı: `v`/`V`, `h`/`H`, `v_hub`/`V_hub` ayrı; `\" \"` geçerli α sütunu; "
                         "`V10` tablodaki `v10` ile eşleşmez.",
    "untouched-columns": "Adı geçmeyen sütunda `abc`, boş, ` 5`, `1e3` denetlenmez ve aynen aktarılır; yinelenen "
                         "satırlar ayrı işlenir.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "alpha-above-one"
OGRETI = ("Hız, yükseklik oranının α kuvvetiyle çarpılır: v2 = v1·(h2/h1)^α. Oran kesin kesirdir; v1 = 0, oran 1, "
          "α = 0 ya da α = 1 iken sonuç rasyoneldir ve kesir aritmetiğiyle bulunur. Öteki satırlarda yüksek "
          "kesinlikli Decimal ile exp(α·ln r) hesaplanır. Sonuç yalnız sonda `decimals` basamağına yarımda sıfırdan "
          "uzağa yuvarlanır; kayan nokta yoktur.")
KAYNAK = ("Tanım: rüzgâr hızı profilinin üstel (Hellmann) yasası u(z) = u_r·(z/z_r)^p; U.S. EPA ISC3 Kullanım "
          "Kılavuzu Cilt II (EPA-454/B-95-003b, 1995) ve U.S. DOE Wind Energy Resource Atlas (DOE/CH 10093-4, "
          "1986), kamu malı. Kesin durumlar elle kesir aritmetiğiyle hesaplandı. Genel durum değerleri ayrı küçük "
          "bir aritmetik hesapla (Decimal, 150 basamak, ln/exp) bulundu ve Decimal'ın kesirli üs kuvvetiyle "
          "(60 basamak) karşılaştırıldı; her değerin `decimals` basamağındaki yarım noktaya uzaklığı denetlendi "
          "(beceri kodu değil). Sözleşmedeki elle hesaplanmış örnekler (10^0.14, 0.5^0.2) aynı değerleri verdi. "
          "Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Beceri koşusundan önce, elle hesaplandı. Her satırda r = h2/h1 kesin kesir. Kesin durumlar (v1 = 0; r = 1; α = 0;
α = 1) kesir aritmetiğiyle, doğrudan `decimals` basamağına half_up. Genel durumda f = r^α = exp(α·ln r) ve
v* = v1·f; aşağıda 20 kesir basamağına kısaltılmış değerler yazıldı (ayrı aritmetik hesap, 150 basamaklı Decimal;
Decimal kuvvet işlemiyle çapraz denetlendi). Genel durumdaki bütün irrasyonel v* değerleri, `decimals`
basamağındaki en yakın yarım noktadan en az 1e-9 uzaktadır; rasyonel v* değerleri (tam yarılar dahil) 30 basamaklı
ızgaradadır. Böylece sözleşmedeki "30 basamağa half_even, sonra half_up" adımları half_up(v*) verir.

Varsayımlar: yok; sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı.

Not (vektör değil): `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı; vectors.json JCS ile yazıldığından
`2.0` değeri `2` olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir.

## constant-sources
Sözleşme örnek 1. r = 10, α = 0.14, f = 10^0.14 = 1.38038426460288483784…, decimals 3.
- 5.0 · f = 6.90192132301442418921… → `6.902`.
- 0 → kesin durum (v1 = 0) → `0.000`.
- 7.25 · f = 10.00778591837091507436… → `10.008`.
`not` sütunu (boş hücre dahil) denetlenmez, aynen aktarılır.

## column-sources
Sözleşme örnek 2, decimals 1.
- 6, 40 → 160, α 0.5: r = 4, f = 2 (rasyonel) → v* = 12 → `12.0`.
- 8, 100 → 50, α 0.2: r = 1/2, f = 0.87055056329612413914… → v* = 6.96440450636899311309… → `7.0`.
- 9.35, 80 → 80.0: r = 1 → kesin, v* = 9.35 tam yarı → `9.4`.
- 1.125, 25 → 100, α 0.5: f = 2 → v* = 2.25 tam yarı (ızgarada) → half_up → `2.3`.

## mixed-sources
h1 sabit 10, h2 ve α sütundan, decimals 2.
- 6.5, h2 80, α 0.2: r = 8, f = 8^0.2 = 1.51571656651039808235… → v* = 9.85215768231758753526… → `9.85`.
- 4, h2 120, α 0.143: r = 12, f = 1.42666799345884961231… → v* = 5.70667197383539844924… → `5.71`.
- 3.333, h2 10, α 0.3: r = 1 → kesin → 3.333 → `3.33`.
- 0, h2 50, α 0.25: v1 = 0 → `0.00`.

## decimals-range
decimals 8 (genel durum):
- 1, 10 → 100, α 0.14: v* = 1.38038426460288483784… → `1.38038426`.
- 2.5, 10 → 100, α 0.5: f = √10 = 3.16227766016837933200… → v* = 7.90569415042094833000… → `7.90569415`.
- 0.3, 50 → 10, α 0.11: r = 1/5, f = 0.83774780677082940050… → v* = 0.25132434203124882015… → `0.25132434`.
decimals 0:
- 5.0 · 10^0.14 = 6.9019… → `7`; 7.25 · 10^0.14 = 10.0077… → `10`.
- 9, 40 → 10, α 0.5: r = 1/4, f = 1/2 → v* = 4.5 tam yarı → `5`.
- 3.4, 10 → 100, α 0.3: f = 10^0.3 = 1.99526231496887960135… → v* = 6.78389187089419064460… → `7`.
`decimals` 9, -1, `"2"` → INVALID_INPUT.

## alpha-range
v1 1, h1 3, h2 7 (r = 7/3), decimals 4; α sütundan.
- α `0` ve `-0` → kesin (α = 0) → 1 → `1.0000`.
- α `1` ve `1.00000000` → kesin (α = 1) → 7/3 = 2.33333… → `2.3333`.
- α `0.00000001`: f = 1.00000000847297863977… → `1.0000`.
- α `0.99999999`: f = 2.33333331356305000806… → `2.3333`.
α `-0.00000001` (sütunda) ve `1.00000001` (sabit) → INVALID_INPUT.

## height-positive
α sütundan, decimals 2.
- 3, h1 0.00000001, h2 0.00000004, α 0.5: r = 4, f = 2 → `6.00`.
- 2, h1 0.00000001, h2 1, α 0.5: r = 10^8, f = 10^4 → 20000 → `20000.00`.
- 1.5, h1 1, h2 10^20 (21 basamak), α 0.1: f = 10^2 → 150 → `150.00` (üst sınır yok).
h1 hücresi `0`, h2 sabiti `-0`, satırsız tabloda h2 sabiti `0` → INVALID_INPUT.

## speed-nonnegative
r = 10, α 0.14 (sabit), decimals 8.
- `0` ve `-0` → kesin (v1 = 0) → `0.00000000` (negatif sıfır yok).
- `0.00000001` · f = 0.0000000138038426… → `0.00000001`.
- `00.5` · f = 0.69019213230144241892… → `0.69019213`.
`-0.00000001` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz, E31 = 10^31 (1 ve 31 sıfır). decimals 0, kaynaklar sütundan.
- N, 10 → 100, α 0 → kesin → N.
- E31, 25 → 100, α 0.5: f = 2 → 2·10^31 (32 basamak) → `2` ve 31 sıfır.
- N.4, 3 → 3, α 0.2 → kesin (r = 1) → N.4 → N.
Geçersiz: E31, 1 → 100, α 0.5 → f = 10 → 10^32 (33 basamak); N, 1 → 10, α 1 → 10N (33 basamak);
N.5, r = 1 → half_up → 10^32 (33 basamak).

## no-rows
Sözleşme örnek 3: sabit kaynaklar, satırsız → columns [v, v80], rows []. Sütun kaynaklı satırsız tablo →
columns [v, h1, h2, a, out], rows []. Satırsızken h2 sabiti `0`, α sabiti `1.01`, tabloda olmayan α sütunu →
INVALID_INPUT.

## exact-cases
Kaynaklar sütundan, decimals 3.
- 0, 10 → 100, α 0.3 → `0.000`.
- 4.4444, 80 → `080`, α 0.3 → r = 1 → `4.444`.
- 4.4444, 80 → `80.000`, α 0 → `4.444`.
- 7.5, 100 → 50, α 1 → 7.5/2 = 3.75 → `3.750`.
- 0.00000001, 100 → 1, α 1 → 10^-10 → `0.000`.
- 3.2, 50 → 50, α 0.5 → `3.200`.
Aynı değerli iki sabit yükseklik (h1 `50`, h2 `50`, α 0.3), decimals 2: 2.345 → kesin → tam yarı → `2.35`.

## half-up-tie
decimals 2, kaynaklar sütundan.
- 0.25, 2 → 1, α 1 → 0.125 (kesin) → `0.13`.
- 0.3125, 5 → 80, α 0.25: r = 16, f = 2 → 0.625 (ızgarada) → `0.63`.
- 0.5625, 25 → 100, α 0.5: f = 2 → 1.125 → `1.13`.
- 9.345, 80 → 80, α 0.3 → kesin → `9.35`.

## downward
decimals 3, kaynaklar sütundan.
- 9, 80 → 10, α 0.143: f = (1/8)^0.143 = 0.74277646033041437102… → v* = 6.68498814297372933916… → `6.685`.
- 12, 100 → 20, α 0.25: f = (1/5)^0.25 = 0.66874030497642202400… → v* = 8.02488365971706428804… → `8.025`.
- 9, 40 → 10, α 0.5: f = 1/2 → 4.5 → `4.500`.

## rational-general
decimals 2, kaynaklar sütundan (genel durum, rasyonel çarpan).
- 1.5, 10 → 90, α 0.5: f = 3 → `4.50`.
- 7, 100 → 1, α 0.5: f = 0.1 → `0.70`.
- 10, 100 → 121, α 0.5: f = 1.1 → `11.00`.
- 0.3125, 5 → 80, α 0.25: f = 2 → 0.625 → `0.63`.
- 1.125, 25 → 100, α 0.5: f = 2 → `2.25`.
- 2, 1 → 1024, α 0.1: f = 2 → `4.00`.

## decimal-forms
decimals 3, kaynaklar sütundan.
- `007.50`, `080` → `0320`, α `0.50`: r = 4, f = 2 → 15 → `15.000`.
- `07.5`, `10.0` → `0100`, α `0.14000000`: f = 10^0.14 → v* = 10.35288198452163628382… → `10.353`.
Hücreler olduğu gibi kalır.

## column-name-rules
Tablo [V, v, H, h, " ", V_hub]; speed_column `v`, h1 `H`, h2 `h`, α `" "`, output_column `v_hub`; decimals 1.
`V` (`x`, `y`) ve `V_hub` (`keep`, boş) denetlenmez.
- 6, 10 → 40, α 0.5: f = 2 → `12.0`. 2, 5 → 20, α 0.5: f = 2 → `4.0`.
speed_column `V10` (tabloda `v10`) → INVALID_INPUT.

## untouched-columns
Sabitler 10 → 100, α 0.14, decimals 3. Her satırda v1 5.0 → `6.902` (bkz. constant-sources). `not`
sütunundaki `abc`, boş, ` 5`, `1e3` denetlenmez; iki özdeş satır ayrı ayrı işlenir.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
B = lambda tablo, hiz, h1, h2, a, cikis, ondalik: {  # noqa: E731
    "table": tablo, "speed_column": hiz, "measurement_height": h1, "target_height": h2, "alpha": a,
    "output_column": cikis, "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
VHA = ["v", "h1", "h2", "a"]
VHAO = VHA + ["out"]
S4 = lambda tablo, ondalik: B(tablo, "v", SUT("h1"), SUT("h2"), SUT("a"), "out", ondalik)  # noqa: E731
N = "9" * 32
E31 = "1" + "0" * 31
E20 = "1" + "0" * 20

EX1 = [["00:00", "5.0", "a"], ["00:10", "0", ""], ["00:20", "7.25", "b"]]
EX2 = [["6", "40", "160", "0.5"], ["8", "100", "50", "0.2"], ["9.35", "80", "80.0", "0.3"],
       ["1.125", "25", "100", "0.5"]]
KARMA = [["a1", "6.5", "80", "0.2"], ["a2", "4", "120", "0.143"], ["a3", "3.333", "10", "0.3"],
         ["a4", "0", "50", "0.25"]]
SEKIZ = [["1", "10", "100", "0.14"], ["2.5", "10", "100", "0.5"], ["0.3", "50", "10", "0.11"]]
SIFIR = [["5.0", "10", "100", "0.14"], ["7.25", "10", "100", "0.14"], ["9", "40", "10", "0.5"],
         ["3.4", "10", "100", "0.3"]]
ALFA = [["1", "3", "7", a] for a in ("0", "1", "-0", "1.00000000", "0.00000001", "0.99999999")]
YUKSEK = [["3", "0.00000001", "0.00000004", "0.5"], ["2", "0.00000001", "1", "0.5"], ["1.5", "1", E20, "0.1"]]
HIZ = [["0"], ["-0"], ["0.00000001"], ["00.5"]]
BUYUK = [[N, "10", "100", "0"], [E31, "25", "100", "0.5"], [N + ".4", "3", "3", "0.2"]]
KESIN = [["0", "10", "100", "0.3"], ["4.4444", "80", "080", "0.3"], ["4.4444", "80", "80.000", "0"],
         ["7.5", "100", "50", "1"], ["0.00000001", "100", "1", "1"], ["3.2", "50", "50", "0.5"]]
YARI = [["0.25", "2", "1", "1"], ["0.3125", "5", "80", "0.25"], ["0.5625", "25", "100", "0.5"],
        ["9.345", "80", "80", "0.3"]]
ASAGI = [["9", "80", "10", "0.143"], ["12", "100", "20", "0.25"], ["9", "40", "10", "0.5"]]
RASYONEL = [["1.5", "10", "90", "0.5"], ["7", "100", "1", "0.5"], ["10", "100", "121", "0.5"],
            ["0.3125", "5", "80", "0.25"], ["1.125", "25", "100", "0.5"], ["2", "1", "1024", "0.1"]]
BICIM = [["007.50", "080", "0320", "0.50"], ["07.5", "10.0", "0100", "0.14000000"]]
ADLAR = ["V", "v", "H", "h", " ", "V_hub"]
AD_SATIR = [["x", "6", "10", "40", "0.5", "keep"], ["y", "2", "5", "20", "0.5", ""]]
DOKUNMA = [["1", "5.0", "abc"], ["1", "5.0", "abc"], ["2", "5.0", ""], ["3", "5.0", " 5"], ["4", "5.0", "1e3"]]
SABIT_EX1 = lambda tablo, ondalik=3, cikis="v100", hiz="v10": B(  # noqa: E731
    tablo, hiz, SAB("10"), SAB("100"), SAB("0.14"), cikis, ondalik)
TEK = T(VHA, [["5", "10", "100", "0.14"]])

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["constant-sources", "exact-cases"],
     "oracle": "constant-sources", "input": SABIT_EX1(T(["zaman", "v10", "not"], EX1)),
     "expected": SONUC(["zaman", "v10", "not", "v100"], EK(EX1, ["6.902", "0.000", "10.008"]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["column-sources", "downward", "exact-cases", "half-up-tie", "rational-general"],
     "oracle": "column-sources",
     "input": B(T(["v", "h1", "h2", "a"], EX2), "v", SUT("h1"), SUT("h2"), SUT("a"), "v_hub", 1),
     "expected": SONUC(["v", "h1", "h2", "a", "v_hub"], EK(EX2, ["12.0", "7.0", "9.4", "2.3"]))},
    {"id": "mixed-sources", "case": "typical", "covers": ["exact-cases", "mixed-sources"], "oracle": "mixed-sources",
     "input": B(T(["t", "v", "hub", "a"], KARMA), "v", SAB("10"), SUT("hub"), SUT("a"), "v_hub", 2),
     "expected": SONUC(["t", "v", "hub", "a", "v_hub"], EK(KARMA, ["9.85", "5.71", "3.33", "0.00"]))},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "downward"],
     "oracle": "decimals-range", "input": S4(T(VHA, SEKIZ), 8),
     "expected": SONUC(VHAO, EK(SEKIZ, ["1.38038426", "7.90569415", "0.25132434"]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": S4(T(VHA, SIFIR), 0),
     "expected": SONUC(VHAO, EK(SIFIR, ["7", "10", "5", "7"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": S4(TEK, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": S4(TEK, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": S4(TEK, "2")},
    {"id": "alpha-range", "case": "boundary", "covers": ["alpha-range", "exact-cases", "negative-zero"],
     "oracle": "alpha-range", "input": S4(T(VHA, ALFA), 4),
     "expected": SONUC(VHAO, EK(ALFA, ["1.0000", "2.3333", "1.0000", "2.3333", "1.0000", "2.3333"]))},
    {"id": "alpha-below-zero", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": S4(T(VHA, [["5", "10", "100", "0.14"], ["5", "10", "100", "-0.00000001"]]), 2)},
    {"id": "alpha-above-one", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": B(T(["v"], [["5"]]), "v", SAB("10"), SAB("100"), SAB("1.00000001"), "out", 2)},
    {"id": "height-small-and-large", "case": "boundary",
     "covers": ["fraction-digits-max", "height-positive", "rational-general"], "oracle": "height-positive",
     "input": S4(T(VHA, YUKSEK), 2),
     "expected": SONUC(VHAO, EK(YUKSEK, ["6.00", "20000.00", "150.00"]))},
    {"id": "height-zero-cell", "case": "invalid", "covers": ["height-positive"], "oracle": "sozlesme",
     "input": S4(T(VHA, [["5", "10", "100", "0.14"], ["5", "0", "100", "0.14"]]), 2)},
    {"id": "height-negative-zero-constant", "case": "invalid", "covers": ["height-positive"], "oracle": "sozlesme",
     "input": B(T(["v"], [["5"]]), "v", SAB("10"), SAB("-0"), SAB("0.14"), "out", 2)},
    {"id": "speed-nonnegative", "case": "boundary",
     "covers": ["decimal-forms", "fraction-digits-max", "negative-zero", "speed-nonnegative"],
     "oracle": "speed-nonnegative", "input": SABIT_EX1(T(["v10"], HIZ), 8),
     "expected": SONUC(["v10", "v100"], EK(HIZ, ["0.00000000", "0.00000000", "0.00000001", "0.69019213"]))},
    {"id": "speed-negative", "case": "invalid", "covers": ["speed-nonnegative"], "oracle": "sozlesme",
     "input": SABIT_EX1(T(["v10"], [["1"], ["-0.00000001"]]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["exact-cases", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": S4(T(VHA, BUYUK), 0),
     "expected": SONUC(VHAO, EK(BUYUK, [N, "2" + "0" * 31, N]))},
    {"id": "integer-digits-over-general", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": S4(T(VHA, [[E31, "1", "100", "0.5"]]), 0)},
    {"id": "integer-digits-over-exact", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": S4(T(VHA, [[N, "1", "10", "1"]]), 0)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": S4(T(VHA, [[N + ".5", "3", "3", "0.2"]]), 0)},
    {"id": "fraction-digits-over-alpha", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(["v"], [["5"]]), "v", SAB("10"), SAB("100"), SAB("0.123456789"), "out", 2)},
    {"id": "contract-example-3", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["v"], []), "v", SAB("10"), SAB("80"), SAB("0.143"), "v80", 2),
     "expected": SONUC(["v", "v80"], [])},
    {"id": "no-rows-columns", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": S4(T(VHA, []), 3), "expected": SONUC(VHAO, [])},
    {"id": "no-rows-target-zero", "case": "invalid", "covers": ["height-positive", "no-rows"], "oracle": "sozlesme",
     "input": B(T(["v"], []), "v", SAB("10"), SAB("0"), SAB("0.14"), "out", 2)},
    {"id": "no-rows-unknown-alpha-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(["v", "h1", "h2"], []), "v", SUT("h1"), SUT("h2"), SUT("a"), "out", 2)},
    # uçlar
    {"id": "exact-cases", "case": "edge", "covers": ["decimal-forms", "downward", "exact-cases"],
     "oracle": "exact-cases", "input": S4(T(VHA, KESIN), 3),
     "expected": SONUC(VHAO, EK(KESIN, ["0.000", "4.444", "4.444", "3.750", "0.000", "3.200"]))},
    {"id": "equal-constant-heights", "case": "edge", "covers": ["exact-cases", "half-up-tie"],
     "oracle": "exact-cases",
     "input": B(T(["v"], [["2.345"]]), "v", SAB("50"), SAB("50"), SAB("0.3"), "out", 2),
     "expected": SONUC(["v", "out"], [["2.345", "2.35"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["downward", "half-up-tie", "rational-general"],
     "oracle": "half-up-tie", "input": S4(T(VHA, YARI), 2),
     "expected": SONUC(VHAO, EK(YARI, ["0.13", "0.63", "1.13", "9.35"]))},
    {"id": "downward", "case": "edge", "covers": ["downward"], "oracle": "downward",
     "input": S4(T(VHA, ASAGI), 3), "expected": SONUC(VHAO, EK(ASAGI, ["6.685", "8.025", "4.500"]))},
    {"id": "rational-general", "case": "edge", "covers": ["downward", "half-up-tie", "rational-general"],
     "oracle": "rational-general", "input": S4(T(VHA, RASYONEL), 2),
     "expected": SONUC(VHAO, EK(RASYONEL, ["4.50", "0.70", "11.00", "0.63", "2.25", "4.00"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": S4(T(VHA, BICIM), 3), "expected": SONUC(VHAO, EK(BICIM, ["15.000", "10.353"]))},
    {"id": "column-name-rules", "case": "edge", "covers": ["column-name-rules", "untouched-columns"],
     "oracle": "column-name-rules",
     "input": B(T(ADLAR, AD_SATIR), "v", SUT("H"), SUT("h"), SUT(" "), "v_hub", 1),
     "expected": SONUC(ADLAR + ["v_hub"], EK(AD_SATIR, ["12.0", "4.0"]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": SABIT_EX1(T(["id", "v10", "not"], DOKUNMA)),
     "expected": SONUC(["id", "v10", "not", "v100"], EK(DOKUNMA, ["6.902"] * 5))},
    # önkoşullar ve şema
    {"id": "speed-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": SABIT_EX1(T(["v10"], [["5"], [""]]))},
    {"id": "case-sensitive-speed-column", "case": "invalid", "covers": ["column-name-rules"], "oracle": "sozlesme",
     "input": SABIT_EX1(T(["v10"], [["5"]]), hiz="V10")},
    {"id": "alpha-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v"], [["5"]]), "v", SAB("10"), SAB("100"), {"constant": 0.14}, "out", 2)},
    {"id": "alpha-both-forms", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(VHA, [["5", "10", "100", "0.2"]]), "v", SUT("h1"), SUT("h2"), {"column": "a", "constant": "0.2"},
                "out", 2)},
    {"id": "same-speed-and-height-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v", "a"], [["5", "0.2"]]), "v", SUT("v"), SAB("100"), SUT("a"), "out", 2)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["v", "out"], [["5", "x"]]), "v", SAB("10"), SAB("100"), SAB("0.14"), "out", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**SABIT_EX1(T(["v10"], [["5"]])), "mode": "estimate"}},
]
