from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "aircraft-weight-balance"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute total weight, total moment and center of gravity per flight or loading plan from load item "
            "weights and arms plus empty weight and moment, exactly, and flag them against a maximum weight and a CG "
            "range. Use it for weight and balance arithmetic.")
GOVDE = (
    "Yük kalemlerinin ağırlık ve kollarından, boş ağırlık ve boş momenti ekleyerek grup (uçuş ya da yükleme planı) "
    "başına toplam ağırlığı (W), toplam momenti (M) ve ağırlık merkezini (CG) hesaplar ve sonucu verilen azami "
    "ağırlık ve CG aralığına göre işaretler. Yöntem: moment = ağırlık × kol, CG = ΣM / ΣW (FAA-H-8083-1 genel "
    "yöntemi). Yalnız aritmetik bir hesap adımıdır: uçuşa elverişlilik, yükleme onayı ya da talimatı vermez; "
    "`status` yalnız girdideki sınırlarla sayısal karşılaştırmanın sonucudur.\n\n"
    "Girdi: `table`, `group_column`, `weight_column`, `arm_column`, `empty_weight`, `empty_moment`, `max_weight`, "
    "`cg_min`, `cg_max` (ondalık metinler), `total_weight_column`, `total_moment_column`, `cg_column`, "
    "`status_column` (yeni sütun adları) ve `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok.\n\n"
    "- Bir satır = bir yük kalemi. Üç girdi sütun adı birbirinden farklıdır ve tabloda bulunur. Birim belirtilmez, "
    "dönüşüm yapılmaz.\n"
    "- Ondalık metin: `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar kabul; `-0` sıfırdır). "
    "Ağırlık hücresi ≥ 0 (`0`, `-0` kabul); kol eksi olabilir.\n"
    "- Grup hücresi metin olarak birebir karşılaştırılır (harf duyarlı, kırpma yok); boş ya da `str.strip()` "
    "sonucu boş grup hücresi girdiyi geçersiz yapar.\n"
    "- İstek düzeyi (satır olmasa da doğrulanır): `empty_weight` > 0; `empty_moment` eksi olabilir; `max_weight` "
    "> 0; `cg_min` < `cg_max` (sayısal; eşitlik geçersiz). Başka tutarlılık denetimi yoktur.\n"
    "- Yeni sütun adları boş değildir, birbirinden ve `group_column`'dan farklıdır; girdi tablosunda bulunmaları "
    "sorun değildir. Ad karşılaştırmaları birebir ve harf duyarlıdır.\n\n"
    "Hesap (kesin kesir): her grup için W = `empty_weight` + Σ ağırlık; M = `empty_moment` + Σ (ağırlık × kol); "
    "CG = M / W. `status` yuvarlanmamış W ve CG ile, bu sırayla: W > `max_weight` → `overweight`; değilse "
    "CG < `cg_min` → `forward`; değilse CG > `cg_max` → `aft`; değilse `ok` (sınıra eşitlik `ok`). W, M, CG "
    "`decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar basamakla yazılır "
    "(`decimals` 0 ise nokta yok); sıfıra yuvarlanan değer eksi işaretsiz yazılır. Yuvarlanmış W, M ya da CG'nin "
    "mutlak değeri ≥ 10^32 ise girdi geçersizdir; ara toplamlar sınırlanmaz.\n\n"
    "Çıkış: sütunlar `group_column`, `total_weight_column`, `total_moment_column`, `cg_column`, `status_column`; "
    "grup başına bir satır, gruplar ilk görüldükleri sırayla; diğer sütunlar taşınmaz. Satırsız tablo: beş sütunlu "
    "satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçmeyen sütunların hücreleri denetlenmez. Kurala uymayan "
    "tek bir hücre bütün girdiyi INVALID_INPUT yapar. Kapsam dışı: yakıt yakılması, çokgen zarf, MAC yüzdesi, ayrı "
    "kalkış/iniş limitleri, yanal denge, bölme yük sınırları.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "group_column", "weight_column", "arm_column", "empty_weight", "empty_moment",
                 "max_weight", "cg_min", "cg_max", "total_weight_column", "total_moment_column", "cg_column",
                 "status_column", "decimals"],
    "description": ("Yük kalemi tablosu, grup/ağırlık/kol sütun adları, boş ağırlık ve moment, azami ağırlık, CG "
                    "aralığı, dört yeni sütun adı ve kesir basamağı."),
    "properties": {
        "table": TABLO, "group_column": SUTUN_ADI, "weight_column": SUTUN_ADI, "arm_column": SUTUN_ADI,
        "empty_weight": _ONDALIK, "empty_moment": _ONDALIK, "max_weight": _ONDALIK, "cg_min": _ONDALIK,
        "cg_max": _ONDALIK, "total_weight_column": SUTUN_ADI, "total_moment_column": SUTUN_ADI,
        "cg_column": SUTUN_ADI, "status_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["multi-group", "single-group"]
SINIRLAR = ["cg-limit-order", "cg-range-edges", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "max-weight-edge", "no-rows", "positive-minimums", "zero-weight"]
UCLAR = ["decimal-forms", "exact-comparison", "first-seen-order", "group-exact-text", "half-up-tie",
         "intermediate-unbounded", "negative-arm", "negative-zero", "output-names-reuse", "status-priority"]
KAPSAM = {
    "multi-group": "Dört uçuş araya karışık: `ok`, `aft`, `overweight` (CG aralıkta olsa da) ve `forward`; adı "
                   "geçmeyen sütunlar (boş ya da sayı olmayan) denetlenmez ve taşınmaz.",
    "single-group": "Tek uçuş, beş yük kalemi (pilot, yolcu, arka koltuk, yakıt, bagaj), `decimals` 1.",
    "cg-limit-order": "`cg_min` 1, `cg_max` 1.00000001 geçerli (CG tam iki sınırda `ok`); `cg_min` 0 ile `cg_max` "
                      "-0 (sayıca eşit, satırsız) INVALID_INPUT.",
    "cg-range-edges": "CG tam `cg_min` ve tam `cg_max` `ok`; 0.000000005 altı `forward`, üstü `aft`.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin çarpılır (moment 16 kesir basamağı); 9 kesir basamaklı "
                           "ağırlık INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı W, M ve CG yazılır; M = 10^32 (toplamla ya da yuvarlamayla) ve "
                          "CG = 10 × (10^32 − 1) INVALID_INPUT.",
    "max-weight-edge": "W = `max_weight` `ok`; 0.00000001 fazlası `overweight` (yazılan W yine `2500.00`).",
    "no-rows": "Satırsız tablo: beş sütunlu satırsız sonuç; istek düzeyi kurallar yine uygulanır.",
    "positive-minimums": "`empty_weight` ve `max_weight` 0.00000001 geçerli; `empty_weight` 0 (satırsız) ve "
                         "`max_weight` 0 INVALID_INPUT.",
    "zero-weight": "Ağırlık `0`, `-0`, `0.0` geçerli ve W, M'ye katkısızdır; -0.00000001 INVALID_INPUT.",
    "status-priority": "W aşımı, CG `forward` ya da `aft` olsa da `overweight`; ağırlık uygunken `forward`, `aft`.",
    "exact-comparison": "Yazılan `30.00`, `25.00`, `2500.00` sınıra eşit görünür; karar kesin 30.004, 24.996, "
                        "2500.004 ile verilir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: CG 2.125 → `2.13`, -2.125 → `-2.13`; M 0.005 → `0.01`, -0.005 → "
                   "`-0.01`; 2.12499999 → `2.12`.",
    "negative-zero": "Sıfıra yuvarlanan eksi M ve CG (-0.000625, -10^-16) eksi işaretsiz yazılır.",
    "negative-arm": "Eksi kollar, eksi boş moment ve eksi CG aralığı (-6 … -2): dört durumun dördü.",
    "group-exact-text": "`F1`, `f1`, `F1 `, ` F1` dört ayrı grup; aynı `F1` satırları birleşir.",
    "first-seen-order": "Gruplar `9`, `10`, `2` ilk görüldükleri sırayla; ada ya da sayıya göre sıralanmaz.",
    "decimal-forms": "`01000`, `030000.000`, `2500.0`, `025`, `0200`, `010.0`, `-0` sayısal değerleriyle "
                     "hesaplanır; grup metni `007` olduğu gibi yazılır.",
    "output-names-reuse": "Yeni sütun adları girdi sütun adlarıyla (`weight`, `arm`, `station`) aynı olabilir; "
                          "yalnız boşluktan oluşan ` ` geçerli bir durum sütunu adıdır.",
    "intermediate-unbounded": "Ara moment toplamı 2 × (10^32 − 1) olsa da son M = 10^32 − 1 geçerli; CG 32 üç.",
}
ORNEK_GECERLI = "multi-group"
ORNEK_GECERSIZ = "cg-equal-no-rows"
OGRETI = ("Her grup için boş ağırlık ve boş moment bir kez eklenir; moment ağırlık × koldur, CG toplam momentin "
          "toplam ağırlığa bölümüdür. Durum yuvarlanmamış kesin W ve CG ile, öncelik sırasıyla (aşırı ağırlık, ön, "
          "arka, uygun) belirlenir; sınıra eşitlik uygundur. Yazılan değerler yalnız sonda bir kez `half_up` ile "
          "yuvarlanır.")
KAYNAK = ("Yöntem: ABD Federal Havacılık İdaresi, Aircraft Weight and Balance Handbook (FAA-H-8083-1; ABD hükümeti "
          "eseri, kamu malı): moment = ağırlık × kol, CG = toplam moment / toplam ağırlık. Örnek ağırlık ve kollar "
          "kurgusaldır; üretici el kitaplarından, IATA yayınlarından ya da ticari yazılımlardan veri alınmadı. "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir "
          "`fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her grup için W = boş ağırlık + Σ ağırlık, M = boş moment + Σ (ağırlık × kol), CG = M / W, kesin
kesirle; durum kesin W ve CG ile (W > max → overweight; CG < cg_min → forward; CG > cg_max → aft; değilse ok);
yazım `decimals` basamağına half_up. Aksi yazılmadıkça istek: boş ağırlık 1000, boş moment 30000 (boş CG 30),
azami ağırlık 2500, CG aralığı 25–35, yeni sütunlar tw, tm, cg, st.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da biçim gereği):
- Çıkıştaki grup hücresi girdideki metnin aynısıdır (`007`, `F1 ` değiştirilmeden yazılır).
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur ve
  girdi geçerli hâle gelir. `2.0`'ın geçersizliği yalnız sözleşmede kayıtlıdır.
- Grup metinlerinin Unicode normalleştirmesi (NFC/NFD) sözleşmede ayrıca anılmadığından sınanmadı.

## multi-group
decimals 2. A1: W = 1000 + 200 + 300 = 1500; M = 30000 + 200×10 + 300×40 = 44000; CG = 44000/1500 = 29.333… →
29.33; 25 ≤ CG ≤ 35 → ok. B2: W = 1000 + 300 + 100 = 1400; M = 30000 + 15000 + 6000 = 51000; CG = 51000/1400 =
36.428571… → 36.43 > 35 → aft. C3: W = 2600 > 2500 → overweight; M = 30000 + 48000 = 78000; CG = 30 (aralıkta,
ağırlık öncelikli). D4: W = 1500; M = 30000 + 2500 = 32500; CG = 21.666… → 21.67 < 25 → forward.
`station` ve `note` sütunları (boş, `abc`, `-`) denetlenmez ve çıkışa taşınmaz.

## single-group
Boş ağırlık 1500, boş moment 57000, azami 2400, CG 35–47.3, decimals 1. Kalemler 170×37 = 6290, 180×37 = 6660,
160×73 = 11680, 240×48 = 11520, 50×95 = 4750; Σ ağırlık 800, Σ moment 40900. W = 2300, M = 97900,
CG = 97900/2300 = 42.565217… → 42.6 (ikinci kesir 6). ok.

## max-weight-edge
decimals 2, hepsi kol 30 (boş CG de 30, bu yüzden CG her grupta tam 30).
eq: 1500 → W = 2500 = azami → ok; M = 75000. over: 1500.00000001 → W = 2500.00000001 > 2500 → overweight;
yazılan W 2500.00; M = 30000 + 45000.0000003 = 75000.0000003 → 75000.00. under: 1499.99999999 → W =
2499.99999999 → 2500.00, ok; M = 74999.9999997 → 75000.00.

## cg-range-edges
decimals 2, her grupta ağırlık 1000, W = 2000, CG = (30000 + 1000·kol)/2000 = 15 + kol/2.
min: kol 20 → M 50000, CG 25 = cg_min → ok. max: kol 40 → M 70000, CG 35 = cg_max → ok.
below: kol 19.99999999 → M 49999.99999 → 50000.00; CG 24.999999995 → 25.00, kesin < 25 → forward.
above: kol 40.00000001 → M 70000.00001 → 70000.00; CG 35.000000005 → 35.00, kesin > 35 → aft.

## cg-limit-order
Boş ağırlık 1, boş moment 1, azami 100, cg_min 1, cg_max 1.00000001, decimals 8.
p: 0 × 0 → W 1, M 1, CG 1 = cg_min → ok. q: 1 × 1.00000002 → W 2, M 2.00000002, CG 1.00000001 = cg_max → ok.
r: 1 × 1.00000003 → W 2, M 2.00000003, CG 1.000000015 > cg_max → aft; yazım tam yarı → 1.00000002.
Geçersiz: cg_min 0, cg_max -0 (ikisi de sıfır, eşit) satırsız tabloda da INVALID_INPUT.

## decimals-range
decimals 0: a: 1000 × 20.5 → W 2000, M 50500, CG 25.25 → 25, ok. b: 1000 × 21 → M 51000, CG 25.5 → 26 (half_up),
ok. c: 0.5 × 30 → W 1000.5 → 1001, M 30015, CG 30 → 30, ok. Ondalık nokta yazılmaz.
decimals 8 (boş ağırlık 3, boş moment 1, azami 10, CG -1–1): g: 0 × 5 → W 3, M 1, CG 1/3 = 0.33333333|3 →
0.33333333, ok. h: 1 × -1 → W 4, M 0, CG 0, ok. k: 3 × 2 → W 6, M 7, CG 7/6 = 1.16666666|66 → 1.16666667,
> 1 → aft. decimals 9, -1 ve "2" INVALID_INPUT.

## fraction-digits-max
Boş ağırlık 1, boş moment 0, azami 10, CG -1–1, decimals 8.
g: 0.5 × 0.00000001 = 0.000000005 → M tam yarı → 0.00000001; W 1.5; CG = 0.000000005/1.5 = 0.0000000033… →
0.00000000; ok. h: 0.00000001 × -0.00000001 = -10^-16 → M 0.00000000 (eksi işaret yok);
W 1.00000001; CG ≈ -10^-16 → 0.00000000; ok. Ağırlık 1.000000001 (9 kesir) INVALID_INPUT.

## integer-digits-max
N = 10^32 − 1 (32 dokuz). Boş ağırlık 1, boş moment N, azami N, CG -1–N, decimals 0.
e: 0 × 0 → W 1, M N, CG N = cg_max → ok. h: (N − 1) × 0 → W N = azami → ok, M N, CG 1.
n: 1 × -N → W 2, M 0, CG 0 → ok. r: 1 × 0.4 → W 2, M N + 0.4 → N, CG (N + 0.4)/2 =
49999999999999999999999999999999.7 → 5 × 10^31 (32 basamak) → ok.
Geçersiz: M = N + 1 = 10^32; boş moment N.5 ile M yuvarlanınca 10^32; boş ağırlık 0.1 ile CG = 10N (33 basamak).

## no-rows
columns [plan, weight, arm], rows [] → columns [plan, tw, tm, cg, st], rows [].

## positive-minimums
Boş ağırlık 0.00000001, boş moment 0, azami 0.00000001, CG -1–1, decimals 8.
g: 0 × 5 → W 0.00000001 = azami → ok; M 0; CG 0. h: 0.00000001 × 1 → W 0.00000002 > azami → overweight;
M 0.00000001; CG 0.5.

## zero-weight
z: 0 × 100, -0 × -100, 0.0 × 5 → W 1000, M 30000, CG 30 → ok.

## status-priority
OF: 2000 × 0 → W 3000 > 2500 → overweight (CG 10). OA: 2000 × 60 → W 3000, M 150000, CG 50 → overweight.
FW: 200 × -20 → W 1200, M 26000, CG 21.666… → 21.67 forward. AF: 200 × 100 → W 1200, M 50000, CG 41.666… →
41.67 aft.

## exact-comparison
cg_max 30. A: 1000 × 30.008 → W 2000, M 60008, CG 30.004 → yazım 30.00, kesin > 30 → aft.
F: 1000 × 19.992 → M 49992, CG 24.996 → 25.00, kesin < 25 → forward.
W: 1500.004 × 30 → W 2500.004 → 2500.00 ama kesin > 2500 → overweight; M 75000.12; CG = 75000.12/2500.004 = 30.

## half-up-tie
Boş ağırlık 4, boş moment 0, azami 100, CG -10–10, decimals 2; her kalem ağırlığı 4, W = 8.
p: kol 4.25 → M 17, CG 2.125 → 2.13. n: kol -4.25 → M -17, CG -2.125 → -2.13.
m: kol 0.00125 → M 0.005 → 0.01; CG 0.000625 → 0.00. k: kol -0.00125 → M -0.005 → -0.01; CG -0.000625 → 0.00
(eksi işaretsiz). q: kol 4.24999998 → M 16.99999992 → 17.00; CG 2.12499999 → 2.12 (yarı değil). Hepsi ok.

## negative-arm
Boş ağırlık 500, boş moment -2500, azami 1000, CG -6 … -2, decimals 2.
a: 200 × -10 → W 700, M -4500, CG -6.428571… → -6.43 < -6 → forward. b: 200 × 5 → W 700, M -1500,
CG -2.142857… → -2.14, ok. d: 300 × 5 → W 800, M -1000, CG -1.25 > -2 → aft. o: 600 × -3 → W 1100 > 1000 →
overweight; M -4300; CG -3.909090… → -3.91.

## group-exact-text
Kol hep 30, CG hep 30. F1: 100 + 100 → W 1200, M 36000. f1: 250 → W 1250, M 37500. `F1 `: 300 → W 1300,
M 39000. ` F1`: 400 → W 1400, M 42000. Sıra: F1, f1, `F1 `, ` F1`.

## first-seen-order
decimals 1. 9: 100 × 20 + 100 × 40 → W 1200, M 36000, CG 30. 10: 200 × 40 + 100 × 10 → W 1300, M 39000,
CG 30. 2: 300 × 50 → W 1300, M 45000, CG 34.615384… → 34.6. Hepsi ok; sıra 9, 10, 2.

## decimal-forms
Boş ağırlık 01000, boş moment 030000.000, azami 2500.0, CG 025–35.00000000. 007: 0200 × 010.0 = 2000,
300.000 × 40 = 12000, -0 × -0 = 0 → W 1500, M 44000, CG 29.333… → 29.33, ok.

## output-names-reuse
decimals 0, yeni adlar weight, arm, station ve tek boşluk. A: 500 × 30 → W 1500, M 45000, CG 30, ok.
B: 0 × 0 → W 1000, M 30000, CG 30, ok. Çıkış sütunları [g, weight, arm, station, " "].

## intermediate-unbounded
N = 10^32 − 1; boş ağırlık 1, boş moment N, azami N, CG -1–N, decimals 0. g: 1 × N, 1 × -N → ara toplam
N + N = 2N (33 basamak) ama W 3, M N, CG N/3 = 33333333333333333333333333333333 (32 üç, kesin) → ok.
"""

N = "9" * 32
CG3 = "3" * 32
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
PWA = ["plan", "weight", "arm"]
CIKIS = ["plan", "tw", "tm", "cg", "st"]


def B(tablo, decimals=2, grup="plan", agirlik="weight", kol="arm", ew="1000", em="30000", mw="2500", cmin="25",
      cmax="35", tw="tw", tm="tm", cg="cg", st="st"):
    return {"table": tablo, "group_column": grup, "weight_column": agirlik, "arm_column": kol, "empty_weight": ew,
            "empty_moment": em, "max_weight": mw, "cg_min": cmin, "cg_max": cmax, "total_weight_column": tw,
            "total_moment_column": tm, "cg_column": cg, "status_column": st, "decimals": decimals}


TEK = T(PWA, [["g", "100", "30"]])
VEKTORLER = [
    {"id": "multi-group", "case": "typical", "covers": ["multi-group"], "oracle": "multi-group",
     "input": B(T(["flight", "station", "weight", "arm", "note"],
                  [["A1", "front", "200", "10", ""], ["B2", "front", "300", "50", "x"],
                   ["A1", "rear", "300", "40", "abc"], ["C3", "cargo", "1600", "30", "-"],
                   ["B2", "rear", "100", "60", "9"], ["D4", "front", "500", "5", ""]]), grup="flight"),
     "expected": SONUC(["flight", "tw", "tm", "cg", "st"],
                       [["A1", "1500.00", "44000.00", "29.33", "ok"], ["B2", "1400.00", "51000.00", "36.43", "aft"],
                        ["C3", "2600.00", "78000.00", "30.00", "overweight"],
                        ["D4", "1500.00", "32500.00", "21.67", "forward"]])},
    {"id": "single-group", "case": "typical", "covers": ["single-group"], "oracle": "single-group",
     "input": B(T(["trip", "item", "weight", "arm"],
                  [["T", "pilot", "170", "37"], ["T", "passenger", "180", "37"], ["T", "rear", "160", "73"],
                   ["T", "fuel", "240", "48"], ["T", "baggage", "50", "95"]]), decimals=1, grup="trip",
                ew="1500", em="57000", mw="2400", cmin="35", cmax="47.3"),
     "expected": SONUC(["trip", "tw", "tm", "cg", "st"], [["T", "2300.0", "97900.0", "42.6", "ok"]])},
    # sınırlar
    {"id": "max-weight-edge", "case": "boundary", "covers": ["exact-comparison", "max-weight-edge"],
     "oracle": "max-weight-edge",
     "input": B(T(PWA, [["eq", "1500", "30"], ["over", "1500.00000001", "30"], ["under", "1499.99999999", "30"]])),
     "expected": SONUC(CIKIS, [["eq", "2500.00", "75000.00", "30.00", "ok"],
                               ["over", "2500.00", "75000.00", "30.00", "overweight"],
                               ["under", "2500.00", "75000.00", "30.00", "ok"]])},
    {"id": "cg-range-edges", "case": "boundary", "covers": ["cg-range-edges", "exact-comparison"],
     "oracle": "cg-range-edges",
     "input": B(T(PWA, [["min", "1000", "20"], ["max", "1000", "40"], ["below", "1000", "19.99999999"],
                        ["above", "1000", "40.00000001"]])),
     "expected": SONUC(CIKIS, [["min", "2000.00", "50000.00", "25.00", "ok"],
                               ["max", "2000.00", "70000.00", "35.00", "ok"],
                               ["below", "2000.00", "50000.00", "25.00", "forward"],
                               ["above", "2000.00", "70000.00", "35.00", "aft"]])},
    {"id": "cg-limit-order", "case": "boundary", "covers": ["cg-limit-order", "half-up-tie"],
     "oracle": "cg-limit-order",
     "input": B(T(PWA, [["p", "0", "0"], ["q", "1", "1.00000002"], ["r", "1", "1.00000003"]]), decimals=8,
                ew="1", em="1", mw="100", cmin="1", cmax="1.00000001"),
     "expected": SONUC(CIKIS, [["p", "1.00000000", "1.00000000", "1.00000000", "ok"],
                               ["q", "2.00000000", "2.00000002", "1.00000001", "ok"],
                               ["r", "2.00000000", "2.00000003", "1.00000002", "aft"]])},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": B(T(PWA, [["a", "1000", "20.5"], ["b", "1000", "21"], ["c", "0.5", "30"]]), decimals=0),
     "expected": SONUC(CIKIS, [["a", "2000", "50500", "25", "ok"], ["b", "2000", "51000", "26", "ok"],
                               ["c", "1001", "30015", "30", "ok"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(PWA, [["g", "0", "5"], ["h", "1", "-1"], ["k", "3", "2"]]), decimals=8, ew="3", em="1", mw="10",
                cmin="-1", cmax="1"),
     "expected": SONUC(CIKIS, [["g", "3.00000000", "1.00000000", "0.33333333", "ok"],
                               ["h", "4.00000000", "0.00000000", "0.00000000", "ok"],
                               ["k", "6.00000000", "7.00000000", "1.16666667", "aft"]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "negative-zero"],
     "oracle": "fraction-digits-max",
     "input": B(T(PWA, [["g", "0.5", "0.00000001"], ["h", "0.00000001", "-0.00000001"]]), decimals=8, ew="1",
                em="0", mw="10", cmin="-1", cmax="1"),
     "expected": SONUC(CIKIS, [["g", "1.50000000", "0.00000001", "0.00000000", "ok"],
                               ["h", "1.00000001", "0.00000000", "0.00000000", "ok"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(PWA, [["e", "0", "0"], ["h", "9" * 31 + "8", "0"], ["n", "1", "-" + N], ["r", "1", "0.4"]]),
                decimals=0, ew="1", em=N, mw=N, cmin="-1", cmax=N),
     "expected": SONUC(CIKIS, [["e", "1", N, N, "ok"], ["h", N, N, "1", "ok"], ["n", "2", "0", "0", "ok"],
                               ["r", "2", N, "5" + "0" * 31, "ok"]])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(PWA, [])), "expected": SONUC(CIKIS, [])},
    {"id": "positive-minimums", "case": "boundary", "covers": ["max-weight-edge", "positive-minimums"],
     "oracle": "positive-minimums",
     "input": B(T(PWA, [["g", "0", "5"], ["h", "0.00000001", "1"]]), decimals=8, ew="0.00000001", em="0",
                mw="0.00000001", cmin="-1", cmax="1"),
     "expected": SONUC(CIKIS, [["g", "0.00000001", "0.00000000", "0.00000000", "ok"],
                               ["h", "0.00000002", "0.00000001", "0.50000000", "overweight"]])},
    {"id": "zero-weight", "case": "boundary", "covers": ["zero-weight"], "oracle": "zero-weight",
     "input": B(T(PWA, [["z", "0", "100"], ["z", "-0", "-100"], ["z", "0.0", "5"]])),
     "expected": SONUC(CIKIS, [["z", "1000.00", "30000.00", "30.00", "ok"]])},
    # uçlar
    {"id": "status-priority", "case": "edge", "covers": ["status-priority"], "oracle": "status-priority",
     "input": B(T(PWA, [["OF", "2000", "0"], ["OA", "2000", "60"], ["FW", "200", "-20"], ["AF", "200", "100"]])),
     "expected": SONUC(CIKIS, [["OF", "3000.00", "30000.00", "10.00", "overweight"],
                               ["OA", "3000.00", "150000.00", "50.00", "overweight"],
                               ["FW", "1200.00", "26000.00", "21.67", "forward"],
                               ["AF", "1200.00", "50000.00", "41.67", "aft"]])},
    {"id": "exact-comparison", "case": "edge", "covers": ["exact-comparison"], "oracle": "exact-comparison",
     "input": B(T(PWA, [["A", "1000", "30.008"], ["F", "1000", "19.992"], ["W", "1500.004", "30"]]), cmax="30"),
     "expected": SONUC(CIKIS, [["A", "2000.00", "60008.00", "30.00", "aft"],
                               ["F", "2000.00", "49992.00", "25.00", "forward"],
                               ["W", "2500.00", "75000.12", "30.00", "overweight"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "half-up-tie",
     "input": B(T(PWA, [["p", "4", "4.25"], ["n", "4", "-4.25"], ["m", "4", "0.00125"], ["k", "4", "-0.00125"],
                        ["q", "4", "4.24999998"]]), ew="4", em="0", mw="100", cmin="-10", cmax="10"),
     "expected": SONUC(CIKIS, [["p", "8.00", "17.00", "2.13", "ok"], ["n", "8.00", "-17.00", "-2.13", "ok"],
                               ["m", "8.00", "0.01", "0.00", "ok"], ["k", "8.00", "-0.01", "0.00", "ok"],
                               ["q", "8.00", "17.00", "2.12", "ok"]])},
    {"id": "negative-arm", "case": "edge", "covers": ["negative-arm"], "oracle": "negative-arm",
     "input": B(T(PWA, [["a", "200", "-10"], ["b", "200", "5"], ["d", "300", "5"], ["o", "600", "-3"]]),
                ew="500", em="-2500", mw="1000", cmin="-6", cmax="-2"),
     "expected": SONUC(CIKIS, [["a", "700.00", "-4500.00", "-6.43", "forward"],
                               ["b", "700.00", "-1500.00", "-2.14", "ok"],
                               ["d", "800.00", "-1000.00", "-1.25", "aft"],
                               ["o", "1100.00", "-4300.00", "-3.91", "overweight"]])},
    {"id": "group-exact-text", "case": "edge", "covers": ["group-exact-text"], "oracle": "group-exact-text",
     "input": B(T(PWA, [["F1", "100", "30"], ["f1", "250", "30"], ["F1 ", "300", "30"], [" F1", "400", "30"],
                        ["F1", "100", "30"]])),
     "expected": SONUC(CIKIS, [["F1", "1200.00", "36000.00", "30.00", "ok"],
                               ["f1", "1250.00", "37500.00", "30.00", "ok"],
                               ["F1 ", "1300.00", "39000.00", "30.00", "ok"],
                               [" F1", "1400.00", "42000.00", "30.00", "ok"]])},
    {"id": "first-seen-order", "case": "edge", "covers": ["first-seen-order"], "oracle": "first-seen-order",
     "input": B(T(PWA, [["9", "100", "20"], ["10", "200", "40"], ["2", "300", "50"], ["10", "100", "10"],
                        ["9", "100", "40"]]), decimals=1),
     "expected": SONUC(CIKIS, [["9", "1200.0", "36000.0", "30.0", "ok"], ["10", "1300.0", "39000.0", "30.0", "ok"],
                               ["2", "1300.0", "45000.0", "34.6", "ok"]])},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(PWA, [["007", "0200", "010.0"], ["007", "300.000", "40"], ["007", "-0", "-0"]]), ew="01000",
                em="030000.000", mw="2500.0", cmin="025", cmax="35.00000000"),
     "expected": SONUC(CIKIS, [["007", "1500.00", "44000.00", "29.33", "ok"]])},
    {"id": "output-names-reuse", "case": "edge", "covers": ["output-names-reuse"], "oracle": "output-names-reuse",
     "input": B(T(["g", "weight", "arm", "station"], [["A", "500", "30", "fwd"], ["B", "0", "0", ""]]), decimals=0,
                grup="g", tw="weight", tm="arm", cg="station", st=" "),
     "expected": SONUC(["g", "weight", "arm", "station", " "],
                       [["A", "1500", "45000", "30", "ok"], ["B", "1000", "30000", "30", "ok"]])},
    {"id": "intermediate-unbounded", "case": "edge", "covers": ["intermediate-unbounded"],
     "oracle": "intermediate-unbounded",
     "input": B(T(PWA, [["g", "1", N], ["g", "1", "-" + N]]), decimals=0, ew="1", em=N, mw=N, cmin="-1", cmax=N),
     "expected": SONUC(CIKIS, [["g", "3", N, CG3, "ok"]])},
    # geçersiz
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, decimals=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, decimals="2")},
    {"id": "empty-weight-zero-no-rows", "case": "invalid", "covers": ["no-rows", "positive-minimums"],
     "oracle": "sozlesme", "input": B(T(PWA, []), ew="0")},
    {"id": "max-weight-zero", "case": "invalid", "covers": ["positive-minimums"], "oracle": "sozlesme",
     "input": B(TEK, mw="0")},
    {"id": "cg-equal-no-rows", "case": "invalid", "covers": ["cg-limit-order", "no-rows"], "oracle": "sozlesme",
     "input": B(T(PWA, []), cmin="0", cmax="-0")},
    {"id": "moment-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "1", "1"]]), decimals=0, ew="1", em=N, mw=N, cmin="-1", cmax=N)},
    {"id": "moment-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "0", "0"]]), decimals=0, ew="2", em=N + ".5", mw=N, cmin="-1", cmax=N)},
    {"id": "cg-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "0", "0"]]), decimals=0, ew="0.1", em=N, mw=N, cmin="-1", cmax=N)},
    {"id": "weight-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"], ["g", "1.000000001", "30"]]))},
    {"id": "weight-negative", "case": "invalid", "covers": ["zero-weight"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"], ["h", "-0.00000001", "30"]]))},
    {"id": "arm-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "1,5"]]))},
    {"id": "group-whitespace", "case": "invalid", "covers": ["group-exact-text"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"], ["\t ", "100", "30"]]))},
    {"id": "input-names-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"]]), kol="weight")},
    {"id": "arm-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"]]), kol="station")},
    {"id": "new-name-equals-group", "case": "invalid", "covers": ["output-names-reuse"], "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"]]), st="plan")},
    {"id": "empty-weight-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(PWA, [["g", "100", "30"]]), ew=1000)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(PWA, [["g", "100", "30"]])).items() if k != "cg_max"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(PWA, [["g", "100", "30"]])), "fuel_burn": "0"}},
]
