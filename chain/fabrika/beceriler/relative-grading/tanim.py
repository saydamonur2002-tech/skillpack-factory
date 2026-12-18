from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "relative-grading"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Convert each raw score to an exact McCall T score (population SD), append it rounded half-up and the "
            "grade band label chosen from the exact T as two new columns of the shared table.")
GOVDE = (
    "Her satırda (bir öğrenci) ham puanı, bütün satırların ortalaması m ve popülasyon standart sapması s ile T "
    "puanına çevirir: T = 50 + 10 × (x − m) / s, V = Σ(x − m)² / n, s = √V. `t_column` (yuvarlanmış T) ve "
    "`grade_column` (kesin T'nin düştüğü bant etiketi) adlı iki yeni sütunu bu sırayla tablonun sonuna ekler. "
    "Girdi sütunları, hücreleri ve satır sırası değişmez. Kaynak: W. A. McCall'ın T puanı tanımı (atıf bellekten, "
    "doğrulanmadı); n paydalı sapma sözleşmenin kendi seçimidir.\n\n"
    "Girdi: `table`, `score_column`, `t_column`, `grade_column`, `decimals` (0–8 JSON tam sayısı), "
    "`grade_bands` (1–12 öğe; her öğe tam olarak `label` ve `min_t`), `fallback_label`; yedisi zorunlu, başka alan "
    "yoktur.\n\n"
    "- Puan hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar geçerli; "
    "`-0` sıfırdır); boş, boşluklu, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir. Adı geçmeyen sütunların "
    "metin hücreleri denetlenmez. Yinelenen satırlar ayrı gözlemdir.\n"
    "- `score_column` tabloda vardır; `t_column` ve `grade_column` tabloda yoktur ve birbirinden farklıdır. "
    "İstekteki adlar ve bütün etiketler boş ya da yalnız boşluk (`str.isspace()`) olamaz; eşleşme birebir dizgi "
    "eşitliğidir (harf duyarlı, kırpma ve Unicode normalleştirmesi yok).\n"
    "- `min_t` ondalık metindir ve dizi sırasında sayısal değerce kesin azalandır (`60` ile `60.0` eşittir); "
    "aralık denetimi yoktur. `label` değerleri birbirinden, `fallback_label` hepsinden farklıdır.\n"
    "- n ≥ 1 ve V = 0 (tek satır ya da bütün puanlar eşit) geçersizdir. Satırsız tablo geçerlidir: yalnız iki sütun "
    "adı eklenir; adlar, `decimals`, bantlar ve `fallback_label` yine doğrulanır.\n"
    "- Hesap tam sayı ve kesin kesirle yapılır; kayan nokta ve yaklaşık kök kullanılmaz. `t_column` kesin T'nin "
    "`decimals` basamağa `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır, tam `decimals` kesir basamağıyla "
    "yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. T < 0 olabilir (yalnız n ≥ 27).\n"
    "- Etiket yuvarlanmış değerden değil kesin T'den belirlenir: dizi sırasında `min_t` ≤ kesin T olan ilk bant "
    "(alt sınır dahil); hiçbirine düşmeyen satıra `fallback_label` yazılır.\n\n"
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.\n\n"
    "Kapsam dışı: resmi not, geçme kararı ya da öğrenci değerlendirmesi değildir; örneklem sapması, normalleştirilmiş "
    "T, z puanı yazımı, grup içi ortalama, ağırlıklı puan ve mutlak notlama yoktur; harf aralıkları beceride gömülü "
    "değildir.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
_METIN = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "score_column", "t_column", "grade_column", "decimals", "grade_bands", "fallback_label"],
    "description": "Tablo, puan sütunu, iki yeni sütun adı, T'nin kesir basamağı, azalan alt sınırlı harf "
                   "aralıkları ve hiçbir aralığa düşmeyen satırın etiketi.",
    "properties": {
        "table": TABLO, "score_column": SUTUN_ADI, "t_column": SUTUN_ADI, "grade_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "grade_bands": {"type": "array", "minItems": 1, "maxItems": 12, "items": {
            "type": "object", "additionalProperties": False, "required": ["label", "min_t"],
            "properties": {"label": _METIN, "min_t": _ONDALIK}}},
        "fallback_label": _METIN,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irrational-sd", "rational-sd"]
SINIRLAR = ["band-min-inclusive", "bands-count", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "min-t-decreasing", "negative-t", "no-rows", "zero-variance"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-names", "exact-t-band", "half-up-tie", "min-t-unbounded",
         "negative-zero", "passthrough-columns", "t-equals-50"]
KAPSAM = {
    "rational-sd": "V tam kare, s = 20 (sözleşme Örnek 1): kesin T tam yarıda ve bir `min_t`'ye tam eşit.",
    "irrational-sd": "V tam kare değil (s = √200, √(15/2), √(6425/36)): yuvarlama ve bant kararı kare "
                     "karşılaştırmasıyla.",
    "band-min-inclusive": "Kesin T = `min_t` olan satır o bantta (65, 57.5, 60, 52, 0, 66.25, −3.75); "
                          "0.00000001 üstündeki bantta değil.",
    "bands-count": "1 ve 12 bant geçerli; boş dizi ve 13 bant INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı puanlar (0.00000001…) kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı ± puanlar geçerli; 33 tam basamak INVALID_INPUT.",
    "min-t-decreasing": "`60` ardından `59.99999999` geçerli; `60`, `60.0` (eşit) ve `55`, `60` (artan) INVALID_INPUT.",
    "negative-t": "n = 26'da en düşük T tam 0 (`0.00`); n = 27'de T = 50 − 10√26 < 0; n = 32'de T = −3.75.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir (sözleşme Örnek 4); satırsızken `min_t` `6O` INVALID_INPUT.",
    "zero-variance": "En küçük sapma (70 ve 70.00000001) geçerli; bütün puanlar değerce eşit ya da tek satır "
                     "INVALID_INPUT.",
    "exact-t-band": "Yuvarlanmış T bir `min_t`'ye eşit ya da üstünde ama kesin T altında (ya da tersi): etiket "
                    "kesin T'den.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: 37.5 → 38, 47.5 → 48, 51.25 → 51.3, −3.75 → −3.8.",
    "negative-zero": "Kesin T = −0.2886… `decimals` 0 ile `0` yazılır, `-0` değil; `min_t` `0` bandına düşmez.",
    "min-t-unbounded": "`min_t` 120 (100 üstü), −10, −3.75, −0.99019514 geçerli; aralık denetimi yok.",
    "t-equals-50": "x = m olan satırın T'si tam 50; `min_t` `50` olan banda düşer.",
    "equal-decimal-forms": "`070`, `80.0`, `0090`, `-0`, `100.00000000` sayısal değeriyle; hücreler aynen kalır.",
    "exact-names": "`puan` ≠ `Puan`, `Harf` ≠ `harf`, NFC `é` ≠ NFD `é`; `A` ve `a`, ` B ` ayrı etiketler; yalnız "
                   "boşluktan oluşan tablo sütunu aynen taşınır.",
    "passthrough-columns": "Adı geçmeyen sütunlardaki boş ve metin hücreler denetlenmez, değişmeden çıkar.",
    "duplicate-rows": "Aynı öğrenci kodu iki satırda: iki ayrı gözlem, ortalamaya ve sapmaya ikisi de girer.",
}
ORNEK_GECERLI = "rational-sd"
ORNEK_GECERSIZ = "zero-variance-equal-forms"
OGRETI = ("T puanı, puanın ortalamadan kaç popülasyon standart sapması uzakta olduğunu 50 merkezli, 10 birimli "
          "ölçeğe taşır. Kök hiç yaklaşık alınmaz: yuvarlama ve bant kararı, karşılaştırılan iki tarafın kareleri "
          "kesin kesirle kıyaslanarak verilir. Yazılan T yuvarlanmıştır; harf etiketi yuvarlanmamış kesin T'ye "
          "göre seçilir, bu yüzden yazılan değer bir sınıra eşit görünse de satır alttaki banda düşebilir.")
KAYNAK = ("T puanı tanımı (ortalama 50, standart sapma 10 olan doğrusal standart puan) W. A. McCall'a atfedilir; "
          "atıf sözleşmede bellekten yapılmıştır. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: ortalama, "
          "kesin varyans, sözleşmenin tam sayı yuvarlama yolu (isqrt) ve u² × V ile 100 × d² karşılaştırmaları. "
          "Ayrıca yalnız aritmetik denetimi için ayrı bir yolla, `fractions.Fraction` ile kesin kesir ve 220 "
          "basamaklı Decimal kökle T değerleri karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her vektörde: n, m = Σx / n, V = Σ(x − m)² / n (kesin kesir). Yazılan T sözleşmedeki tam sayı
yoluyla: k = decimals, C = 50 × 10^k, Q = 10^(2k+2) × d² / V; d ≥ 0 → N = C + H(Q), H = ⌊(isqrt(⌊4Q⌋) + 1) / 2⌋;
d < 0 ve Q ≤ C² → N = C − L(Q), c = ⌈4Q⌉, r = isqrt(c − 1) + 1, tek değilse r + 1, L = (o − 1) / 2;
d < 0 ve Q > C² → N = C − H(Q). Yazılan değer N × 10^−k. Bant: u = min_t − 50; d ≥ 0, u ≤ 0 → içinde;
d < 0, u ≥ 0 → değil; d ≥ 0, u > 0 → u²V ≤ 100d²; d < 0, u < 0 → u²V ≥ 100d². Bütün değerler ayrıca
Fraction (rasyonel s) ve 220 basamaklı Decimal kökle (irrasyonel s) ayrı bir yoldan denetlendi; yaklaşık T
değerleri yalnız okuma kolaylığı içindir.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- `min_t` için "ondalık metin" puan hücresiyle aynı desen (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`) olarak
  şemaya yazıldı. Desenin `min_t` için uç biçimleri (9 kesir basamağı, 33 tam basamak, `+60`) sözleşmede ayrıca
  anılmadığından vektörle sınanmadı; yalnız sözleşmedeki `6O` sınandı.
- Etiketlerin uzunluk üst sınırı yok; sınanmadı.
- `decimals` için `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi
  geçerli hâle gelir; bu yüzden vektör yazılmadı. `"2"`, `true`, `null` şemada `integer` değildir.
- Yinelenen anahtar (`INVALID_JSON`) ve 65536 bayt sınırı vectors.json nesneleriyle ifade edilemez ya da bu
  becerinin kuralı değildir; vektör yok.
- Yuvarlanmış T'nin 32 tam basamak sınırına ulaşılamaz (sözleşme); vektör yok.

## rational-sd
Sözleşme Örnek 1, yeniden hesaplandı. n = 5, Σ = 350, m = 70; d = −25, −15, −5, 15, 30; Σd² = 625 + 225 + 25 +
225 + 900 = 2000; V = 400, s = 20; T = 50 + (x − 70) / 2 → 37.5, 42.5, 47.5, 57.5, 65 (kesin). k = 0, C = 50,
Q = d² / 4. 100: ⌊4Q⌋ = 900, isqrt 30, H 15 → 65. 85: 4Q = 225, isqrt 15, H 8 → 58 (57.5 yukarı). 65: c = 25, r = 5,
L = 2 → 48 (47.5 yukarı). 55: c = 225, r = 15, L = 7 → 43. 45: c = 625, r = 25, L = 12 → 38.
Bant (A 65, B 57.5, C 48, D 40, F): 100: u = 15, 225 × 400 = 90000 ≤ 100 × 900 = 90000 → A (tam eşit).
85: A 90000 ≤ 22500 yanlış; B u = 7.5, 56.25 × 400 = 22500 ≤ 22500 → B (tam eşit). 65 (d = −5): C u = −2,
1600 ≥ 2500 yanlış; D u = −10, 40000 ≥ 2500 → D (yazılan 48 ama kesin 47.5 < 48). 55: C 1600 ≥ 22500 yanlış,
D 40000 ≥ 22500 → D. 45: D 40000 ≥ 62500 yanlış → F.

## irrational-sd-example-2
Sözleşme Örnek 2, yeniden hesaplandı. n = 5, m = 68, d = 20, 10, 0, −10, −20, Σd² = 1000, V = 200 (tam kare değil).
k = 2, C = 5000, Q = 5000d². 88: ⌊4Q⌋ = 8000000, isqrt 2828 (2828² = 7997584, 2829² = 8003241), H 1414 → 64.14.
78: 2000000, isqrt 1414 (1999396; 1415² = 2002225), H 707 → 57.07. 68: d = 0 → 50.00. 58: c = 2000000,
r = 1415 (tek), L 707 → 42.93. 48: c = 8000000, r = 2829, L 1414 → 35.86. Yaklaşık T: 64.142…, 57.071…, 50,
42.929…, 35.858….
Bant (A 64.15, B 57.07, C 50, D 42.93, F): 88: A u² = 200.2225, × 200 = 40044.5 ≤ 40000 yanlış; B u² × V =
9996.98 ≤ 40000 → B. 78: A yanlış; B 499849 × 200 = 99969800 ≤ 100 × 100 × 10000 = 100000000 → B. 68: d = 0,
A ve B u > 0 → yanlış; C u = 0 → C. 58: D 99969800 ≥ 100000000 yanlış → F (yazılan 42.93 = min_t ama kesin
42.9289… altında). 48: D 9996.98 ≥ 40000 yanlış → F. `not` sütunundaki boş ve `x` hücreleri aynen kalır.

## irrational-sd-example-3
Sözleşme Örnek 3, yeniden hesaplandı. n = 4, Σ = 64, m = 16; d = −4, −1, 2, 3; Σd² = 30; V = 15/2.
k = 1, C = 500, Q = 4000d² / 3. 19: Q = 12000, ⌊4Q⌋ = 48000, isqrt 219 (47961; 220² = 48400), H 110 → 61.0.
18: Q = 16000/3, ⌊4Q⌋ = 21333, isqrt 146, H 73 → 57.3. 15: c = ⌈16000/3⌉ = 5334, r = isqrt(5333) + 1 = 74 (çift)
→ 75, L 37 → 46.3. 12: c = ⌈256000/3⌉ = 85334, r = 293 (tek), L 146 → 35.4.
Bant (A 60, B 55, C 45, F; u²V = 750, 187.5, 187.5): 19: 750 ≤ 900 → A. 18: 750 ≤ 400 yanlış, 187.5 ≤ 400 → B.
15: C 187.5 ≥ 100 → C. 12: C 187.5 ≥ 1600 yanlış → F.

## class-duplicate-codes
n = 6 (O-502 iki kez), puanlar 52, 61, 61, 74, 83, 90; Σ = 421, m = 421/6. 6d = −109, −55, −55, 23, 77, 119;
Σ(6d)² = 11881 + 3025 + 3025 + 529 + 5929 + 14161 = 38550; V = 38550 / 216 = 6425/36 (tam kare değil).
k = 1, C = 500, Q = 10^4 × d² / V = 10^4 × (6d)² / 6425. 90: Q = 5664400/257, ⌊4Q⌋ = 88161, isqrt 296, H 148 → 64.8.
83: ⌊4Q⌋ = 36912, isqrt 192, H 96 → 59.6. 74: ⌊4Q⌋ = 3293, isqrt 57, H 29 → 52.9. 61: c = 18833, r = 138 (çift)
→ 139, L 69 → 43.1. 52: c = 73968, r = 272 (çift) → 273, L 136 → 36.4. Yaklaşık T: 64.846, 59.606, 52.869, 43.138,
36.402.
Bant (AA 64.84, BA 58, BB 50, CB 43.14, CC 36.4, FF); (6d)² ile 36 × u² × V = u² × 6425 karşılaştırılır,
100 × (6d)² tarafında: 90: AA u = 14.84, 220.2256 × 6425 = 1414949.48 ≤ 1416100 → AA (yazılan 64.8 < 64.84 ama
kesin T üstünde). 83: AA 1414949.48 ≤ 592900 yanlış; BA u = 8, 64 × 6425 = 411200 ≤ 592900 → BA. 74: BA 411200 ≤
52900 yanlış; BB u = 0 → BB. 61 (iki satır): CB u = −6.86, 47.0596 × 6425 = 302357.93 ≥ 302500 yanlış; CC u = −13.6,
184.96 × 6425 = 1188368 ≥ 302500 → CC (yazılan 43.1, kesin 43.138… < 43.14). 52: CC 1188368 ≥ 1188100 → CC.
`ad` ve `sube` sütunları (boş hücre dahil) aynen kalır.

## no-rows
Sözleşme Örnek 4: satır yok → columns [kod, puan, t, harf], rows []. Bantlar (60, 45 azalan; A, B, C farklı)
ve decimals 2 geçerli.

## decimals-eight
n = 3, puanlar 3, 7, 8; m = 6; d = −3, 1, 2; Σd² = 14; V = 14/3. k = 8, C = 5000000000, Q = 10^18 × 3d² / 14.
8: Q = 6 × 10^18 / 7, ⌊4Q⌋ = 3428571428571428571, isqrt 1851640199, H 925820100 → N 5925820100 → 59.25820100.
7: Q = 1.5 × 10^18 / 7, ⌊4Q⌋ = 857142857142857142, isqrt 925820099, H 462910050 → 54.62910050.
3: c = 7714285714285714286, r = 2777460300 (çift) → 2777460301, L 1388730150 → N 3611269850 → 36.11269850.
Yaklaşık T: 59.258200998, 54.629100499, 36.112698503. Bant (A 55, B 45, C): 8 → A (u = 5, 25 × 14/3 = 116.67 ≤
400); 7 → B (A: 116.67 ≤ 100 yanlış; B u = −5 < 0, d > 0 → içinde); 3 → C (B: 116.67 ≥ 900 yanlış).

## bands-one
Tek bant (Üst, min_t 50), yedek Alt. n = 4, puanlar 10, 20, 30, 40; m = 25; d = −15, −5, 5, 15; Σd² = 500; V = 125.
k = 1, C = 500, Q = 80d². 40: ⌊4Q⌋ = 72000, isqrt 268, H 134 → 63.4. 30: 8000, isqrt 89, H 45 → 54.5.
20: c = 8000, r = 90 (çift) → 91, L 45 → 45.5. 10: c = 72000, r = 269, L 134 → 36.6. d ≥ 0 olanlar u = 0 → Üst;
d < 0 olanlar u = 0 ≥ 0 → değil → Alt.

## bands-twelve
n = 2, puanlar 40, 60; m = 50, V = 100, s = 10; kesin T = 40, 60. k = 0 → 40, 60.
12 bant, min_t sırası 120, 100, 90, 80, 70.5, 60.00000001, 60, 59.99999999, 50, 40, 39.99999999, −10 (kesin azalan;
60 → 59.99999999 en küçük düşüş). 60: 120…60.00000001 hepsi > 60 → değil; 60 ≤ 60 → B3. 40: 50'ye kadar
değil; 40 ≤ 40 → C2.

## zero-variance-near
n = 2, puanlar 70 ve 70.00000001; m = 70.000000005, d = ∓0.000000005, V = 25 × 10^−18, s = 5 × 10^−9; kesin T = 40,
60 (k = 0). Bant (A 60, B): 70.00000001 → A (tam eşit), 70 → B.

## n26-t-zero
n = 26: 25 satır 60, 1 satır 34. Σ = 1534, m = 59; d = 1 (×25), −25; Σd² = 25 + 625 = 650; V = 25, s = 5.
Kesin T = 50 + 2d → 52 (×25) ve 0 (z = −5 = −√(n − 1), popülasyon sapmasında en uç değer). k = 2 → 52.00, 0.00.
Bant (A 52, B 0.00000001, C 0, F): 60 → A (tam eşit); 34 → B: 0 < 0.00000001 → değil; C: 0 ≤ 0 → C.

## n27-negative-t
n = 27: 26 satır 60, 1 satır 35. m = 1595/27; 27d = 25 (×26) ve −650; Σ(27d)² = 26 × 625 + 422500 = 438750;
V = 438750 / 729 / 27 = 16250/729. Kesin T: 35 → 50 − 10√26 = −0.990195135927…; 60 → 50 + 10/√26 =
51.961161351…. k = 2, C = 5000. 35: Q = 10^6 × d² / V = 26000000 > C² = 25000000 → T < 0; ⌊4Q⌋ = 104000000,
isqrt 10198, H 5099 → N = −99 → −0.99. 60: Q = 500000/13, ⌊4Q⌋ = 153846, isqrt 392, H 196 → 51.96.
Bant (A 51.96, B −0.99, C −0.99019514, F); ortak 729 paydası atılır: 60 (d > 0): A u = 1.96, u² × 16250 = 62426 ≤
100 × 625 = 62500 → A. 35 (d < 0, u < 0; içinde ⇔ u² × 16250 ≥ 42250000 ⇔ u² ≥ 2600): B u² = 50.99² =
2599.9801 < 2600 → değil (yazılan −0.99 = min_t ama kesin T altında); C u² = 50.99019514² =
2600.000000415… > 2600 → C.

## n32-negative-tie
n = 32: 30 satır 11, 1 satır 0, 1 satır 14. Σ = 344, m = 43/4; d = 1/4 (×30), −43/4, 13/4; Σd² = 30/16 + 1849/16 +
169/16 = 2048/16 = 128; V = 4, s = 2. Kesin T = 50 + 5d → 51.25, −3.75, 66.25 (üçü de k = 1'de tam yarı).
k = 1, C = 500, Q = 10^4 × d² / 4 = 2500d². 14: ⌊4Q⌋ = 105625, isqrt 325, H 163 → 66.3. 11: ⌊4Q⌋ = 625, isqrt 25,
H 13 → 51.3. 0: Q = 1155625/4 > C² → T < 0; ⌊4Q⌋ = 1155625 = 1075², H = ⌊1076/2⌋ = 538 → N = −38 → −3.8 (tam
yarı sıfırdan uzağa; −3.7 değil).
Bant (A 66.25, B 51.3, C 50, D −3.75, F); u²V ile 100d²: 14: A u = 16.25, 264.0625 × 4 = 1056.25 ≤ 1056.25 → A
(tam eşit). 11: A 1056.25 ≤ 6.25 yanlış; B u = 1.3, 1.69 × 4 = 6.76 ≤ 6.25 yanlış (yazılan 51.3 = min_t ama
kesin 51.25 altında); C u = 0 → C. 0 (d < 0): A, B, C u ≥ 0 → değil; D u = −53.75, 2889.0625 × 4 = 11556.25 ≥
100 × 1849/16 = 11556.25 → D (negatif min_t'ye tam eşit).

## negative-zero
n = 27: 25 satır 6, 1 satır 0, 1 satır 5. Σ = 155, m = 155/27; 27d = 7 (×25), −155, −20; Σ(27d)² = 1225 + 24025 +
400 = 25650; V = 25650 / 729 / 27 = 950/729. k = 0, C = 50, Q = 100 × (27d)² / 950. 0: Q = 48050/19 = 2528.9… > 2500
→ T < 0; ⌊4Q⌋ = 10115, isqrt 100, H 50 → N = 0 → `0` (kesin T = −0.2886…; `-0` yazılmaz). 5: Q = 800/19, c = 169,
r = 13, L 6 → 44. 6: Q = 98/19, ⌊4Q⌋ = 20, isqrt 4, H 2 → 52.
Bant (A 50, B 0, F): 6 → A (d > 0, u = 0). 5: B u = −50, u² × 950 = 2375000 ≥ 100 × 400 = 40000 → B. 0: B
2375000 ≥ 100 × 24025 = 2402500 yanlış → F (kesin T < 0).

## fraction-digits-max
Puanlar 0.00000001, 0.00000002, 0.00000003; m = 0.00000002; d = ∓10^−8, 0; V = 2 × 10^−16 / 3. k = 3, C = 50000,
Q = 10^8 × 10^−16 × 1.5 × 10^16 = 150000000. 3e-8: ⌊4Q⌋ = 600000000, isqrt 24494 (599956036; 24495² = 600005025),
H 12247 → 62.247. 1e-8: c = 600000000, r = 24495 (tek), L 12247 → 37.753. 2e-8: 50.000.
Bant (A 62.24744871, B 50, C): 3e-8: u² ≤ 100d² / V = 150 ⇔ 12.24744871² = 149.99999998… ≤ 150 → A.
2e-8: d = 0, B u = 0 → B. 1e-8: d < 0, A ve B u ≥ 0 → C.

## integer-digits-max
X = 32 dokuz. Puanlar X, −X, 0; m = 0; V = 2X²/3. k = 2, C = 5000, Q = 10^6 × X² / V = 1500000 (X sadeleşir).
X: ⌊4Q⌋ = 6000000, isqrt 2449 (5997601; 2450² = 6002500), H 1225 → 62.25. −X: c = 6000000, r = 2450 (çift) → 2451,
L 1225 → 37.75. 0: 50.00. Yaklaşık T: 62.2474…, 37.7525…, 50.
Bant (A 62.25, B 37.75, C): X: A u² = 150.0625 ≤ 100d² / V = 150 yanlış (yazılan 62.25 = min_t ama kesin altında);
B u < 0, d > 0 → B. 0: A u > 0, d = 0 → değil; B → B. −X: B u² = 150.0625 ≥ 150 → B.

## equal-decimal-forms
Puan hücreleri `070`, `80.0`, `0090`, `-0`, `100.00000000` → 70, 80, 90, 0, 100. Σ = 340, m = 68; d = 2, 12, 22, −68,
32; Σd² = 4 + 144 + 484 + 4624 + 1024 = 6280; V = 1256. k = 2, C = 5000, Q = 10^6 d² / 1256.
070: ⌊4Q⌋ = 12738, isqrt 112, H 56 → 50.56. 80.0: 458598, isqrt 677, H 339 → 53.39. 0090: 1541401, isqrt 1241,
H 621 → 56.21. 100.00000000: 3261146, isqrt 1805, H 903 → 59.03. -0: Q = 578000000/157, c = 14726115, r = 3838
(çift) → 3839, L 1919 → 30.81.
Bant (A 55, B 45, C; u² × V = 25 × 1256 = 31400): 070: A 31400 ≤ 400 yanlış; B u < 0, d > 0 → B. 80.0: 31400 ≤ 14400
yanlış → B. 0090: 31400 ≤ 48400 → A. 100.00000000: 31400 ≤ 102400 → A. -0: B 31400 ≥ 462400 yanlış → C.
Hücreler yazıldıkları gibi kalır.

## exact-names
Tablo sütunları `kod`, `Puan`, `puan`, ` ` (tek boşluk), `harf`, NFC `é`; `score_column` `puan` (küçük harf; `Puan`
sütunundaki `yok` denetlenmez), `t_column` NFD `é` (e + U+0301; tablodaki NFC `é`'den farklı → yeni sütun),
`grade_column` `Harf` (tablodaki `harf`'tan farklı). Puanlar 30, 50, 70; m = 50; V = 800/3. k = 0, C = 50,
Q = 3d²/8. 70: Q = 150, ⌊4Q⌋ = 600, isqrt 24, H 12 → 62. 50: 50. 30: c = 600, r = 25 (tek), L 12 → 38.
Bant (A 60, a 50, ` B ` 37.75; yedek `b`): 70: A u = 10, 100 × 800/3 = 26666.7 ≤ 40000 → `A`. 50: d = 0; A u > 0
değil; a u = 0 → `a`. 30: ` B ` u = −12.25, 150.0625 × 800/3 = 40016.67 ≥ 40000 → ` B ` (boşluklarıyla, kırpılmadan).
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
BANT = lambda *ciftler: [{"label": e, "min_t": t} for e, t in ciftler]  # noqa: E731


def RG(tablo, bantlar, ondalik=1, yedek="F", puan="puan", t="t", harf="harf"):
    return {"table": tablo, "score_column": puan, "t_column": t, "grade_column": harf, "decimals": ondalik,
            "grade_bands": bantlar, "fallback_label": yedek}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def EK(satirlar, ekler):
    return [s + list(e) for s, e in zip(satirlar, ekler)]


KP = ["kod", "puan"]
KPT = ["kod", "puan", "t", "harf"]
X32 = "9" * 32
# geçersiz vektörlerin geçerli tabanı: 40 → T 40, 60 → T 60 (s = 10)
TABAN_SATIR = [["O-1", "40"], ["O-2", "60"]]
TABAN_BANT = BANT(("A", "60"), ("B", "45"))
TABAN = lambda **k: RG(T(KP, TABAN_SATIR), TABAN_BANT, **k)  # noqa: E731

ORN1 = [["O-411", "45"], ["O-412", "55"], ["O-413", "65"], ["O-414", "85"], ["O-415", "100"]]
ORN2 = [["O-421", "88", ""], ["O-422", "78", ""], ["O-423", "68", "x"], ["O-424", "58", ""], ["O-426", "48", ""]]
ORN3 = [["O-431", "12"], ["O-432", "15"], ["O-433", "18"], ["O-434", "19"]]
SINIF = [["O-501", "Ada", "52", "7A"], ["O-502", "", "61", "7A"], ["O-503", "Can", "74", ""],
         ["O-502", "", "61", "7B"], ["O-505", "Ece", "83", "7B"], ["O-506", "Efe", "90", "7A"]]
N26 = [[f"K-{i:02d}", "60"] for i in range(1, 26)] + [["K-26", "34"]]
N27 = [[f"K-{i:02d}", "60"] for i in range(1, 27)] + [["K-27", "35"]]
N32 = [[f"K-{i:02d}", "11"] for i in range(1, 31)] + [["K-31", "0"], ["K-32", "14"]]
NZ = [[f"K-{i:02d}", "6"] for i in range(1, 26)] + [["K-26", "0"], ["K-27", "5"]]
ESIT = [["E-1", "070"], ["E-2", "80.0"], ["E-3", "0090"], ["E-4", "-0"], ["E-5", "100.00000000"]]
ADLAR = ["kod", "Puan", "puan", " ", "harf", "\u00e9"]
ADLAR_SATIR = [["A-1", "yok", "30", "", "", "z"], ["A-2", "", "50", " ", "eski", ""], ["A-3", "x", "70", "", "", ""]]
ON_IKI = BANT(("AA", "120"), ("A1", "100"), ("A2", "90"), ("A3", "80"), ("B1", "70.5"), ("B2", "60.00000001"),
              ("B3", "60"), ("B4", "59.99999999"), ("C1", "50"), ("C2", "40"), ("C3", "39.99999999"), ("D", "-10"))
ON_UC = BANT(*[(f"L{i:02d}", str(120 - 10 * i)) for i in range(13)])

VEKTORLER = [
    # bölümler
    {"id": "rational-sd", "case": "typical", "oracle": "rational-sd",
     "covers": ["band-min-inclusive", "decimals-range", "exact-t-band", "half-up-tie", "rational-sd"],
     "input": {"table": T(["kod", "ham"], ORN1), "score_column": "ham", "t_column": "t_puani",
               "grade_column": "harf", "decimals": 0,
               "grade_bands": BANT(("A", "65"), ("B", "57.5"), ("C", "48"), ("D", "40")), "fallback_label": "F"},
     "expected": SONUC(["kod", "ham", "t_puani", "harf"],
                       EK(ORN1, [("38", "F"), ("43", "D"), ("48", "D"), ("58", "B"), ("65", "A")]))},
    {"id": "irrational-sd-example-2", "case": "typical", "oracle": "irrational-sd-example-2",
     "covers": ["exact-t-band", "irrational-sd", "passthrough-columns", "t-equals-50"],
     "input": RG(T(["kod", "puan", "not"], ORN2),
                 BANT(("A", "64.15"), ("B", "57.07"), ("C", "50"), ("D", "42.93")), 2, harf="harf_notu"),
     "expected": SONUC(["kod", "puan", "not", "t", "harf_notu"],
                       EK(ORN2, [("64.14", "B"), ("57.07", "B"), ("50.00", "C"), ("42.93", "F"), ("35.86", "F")]))},
    {"id": "irrational-sd-example-3", "case": "typical", "oracle": "irrational-sd-example-3",
     "covers": ["irrational-sd"],
     "input": RG(T(KP, ORN3), BANT(("A", "60"), ("B", "55"), ("C", "45")), 1),
     "expected": SONUC(KPT, EK(ORN3, [("35.4", "F"), ("46.3", "C"), ("57.3", "B"), ("61.0", "A")]))},
    {"id": "class-duplicate-codes", "case": "typical", "oracle": "class-duplicate-codes",
     "covers": ["duplicate-rows", "exact-t-band", "irrational-sd", "passthrough-columns"],
     "input": RG(T(["kod", "ad", "puan", "sube"], SINIF),
                 BANT(("AA", "64.84"), ("BA", "58"), ("BB", "50"), ("CB", "43.14"), ("CC", "36.4")), 1, "FF",
                 t="t_puani"),
     "expected": SONUC(["kod", "ad", "puan", "sube", "t_puani", "harf"],
                       EK(SINIF, [("36.4", "CC"), ("43.1", "CC"), ("52.9", "BB"), ("43.1", "CC"), ("59.6", "BA"),
                                  ("64.8", "AA")]))},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": RG(T(KP, []), BANT(("A", "60"), ("B", "45")), 2, "C"), "expected": SONUC(KPT, [])},
    {"id": "no-rows-bad-min-t", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": RG(T(KP, []), BANT(("A", "6O"), ("B", "45")), 2, "C")},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": RG(T(KP, [["D-1", "3"], ["D-2", "7"], ["D-3", "8"]]), BANT(("A", "55"), ("B", "45")), 8, "C"),
     "expected": SONUC(KPT, [["D-1", "3", "36.11269850", "C"], ["D-2", "7", "54.62910050", "B"],
                             ["D-3", "8", "59.25820100", "A"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TABAN(ondalik=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TABAN(ondalik=-1)},
    {"id": "bands-one", "case": "boundary", "covers": ["bands-count"], "oracle": "bands-one",
     "input": RG(T(KP, [["B-1", "10"], ["B-2", "20"], ["B-3", "30"], ["B-4", "40"]]), BANT(("Üst", "50")), 1,
                 "Alt"),
     "expected": SONUC(KPT, [["B-1", "10", "36.6", "Alt"], ["B-2", "20", "45.5", "Alt"], ["B-3", "30", "54.5", "Üst"],
                             ["B-4", "40", "63.4", "Üst"]])},
    {"id": "bands-twelve", "case": "boundary", "oracle": "bands-twelve",
     "covers": ["band-min-inclusive", "bands-count", "min-t-decreasing", "min-t-unbounded"],
     "input": RG(T(KP, TABAN_SATIR), ON_IKI, 0),
     "expected": SONUC(KPT, EK(TABAN_SATIR, [("40", "C2"), ("60", "B3")]))},
    {"id": "bands-empty", "case": "invalid", "covers": ["bands-count"], "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), [])},
    {"id": "bands-thirteen", "case": "invalid", "covers": ["bands-count"], "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), ON_UC)},
    {"id": "min-t-equal", "case": "invalid", "covers": ["min-t-decreasing"], "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), BANT(("A", "60"), ("B", "60.0")))},
    {"id": "min-t-increasing", "case": "invalid", "covers": ["min-t-decreasing"], "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), BANT(("A", "55"), ("B", "60")))},
    {"id": "zero-variance-near", "case": "boundary", "covers": ["zero-variance"], "oracle": "zero-variance-near",
     "input": RG(T(KP, [["Z-1", "70"], ["Z-2", "70.00000001"]]), BANT(("A", "60")), 0, "B"),
     "expected": SONUC(KPT, [["Z-1", "70", "40", "B"], ["Z-2", "70.00000001", "60", "A"]])},
    {"id": "zero-variance-equal-forms", "case": "invalid", "covers": ["equal-decimal-forms", "zero-variance"],
     "oracle": "sozlesme",
     "input": RG(T(KP, [["Z-1", "70"], ["Z-2", "70.0"], ["Z-3", "070"], ["Z-4", "70.00000000"]]), TABAN_BANT)},
    {"id": "single-row", "case": "invalid", "covers": ["zero-variance"], "oracle": "sozlesme",
     "input": RG(T(KP, [["O-1", "40"]]), TABAN_BANT)},
    {"id": "n26-t-zero", "case": "boundary", "covers": ["band-min-inclusive", "negative-t"], "oracle": "n26-t-zero",
     "input": RG(T(KP, N26), BANT(("A", "52"), ("B", "0.00000001"), ("C", "0")), 2),
     "expected": SONUC(KPT, EK(N26, [("52.00", "A")] * 25 + [("0.00", "C")]))},
    {"id": "n27-negative-t", "case": "boundary", "covers": ["exact-t-band", "min-t-unbounded", "negative-t"],
     "oracle": "n27-negative-t",
     "input": RG(T(KP, N27), BANT(("A", "51.96"), ("B", "-0.99"), ("C", "-0.99019514")), 2),
     "expected": SONUC(KPT, EK(N27, [("51.96", "A")] * 26 + [("-0.99", "C")]))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": RG(T(KP, [["F-1", "0.00000001"], ["F-2", "0.00000002"], ["F-3", "0.00000003"]]),
                 BANT(("A", "62.24744871"), ("B", "50")), 3, "C"),
     "expected": SONUC(KPT, [["F-1", "0.00000001", "37.753", "C"], ["F-2", "0.00000002", "50.000", "B"],
                             ["F-3", "0.00000003", "62.247", "A"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": RG(T(KP, [["O-1", "40.000000001"], ["O-2", "60"]]), TABAN_BANT)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["exact-t-band", "integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": RG(T(KP, [["G-1", X32], ["G-2", "-" + X32], ["G-3", "0"]]), BANT(("A", "62.25"), ("B", "37.75")), 2,
                 "C"),
     "expected": SONUC(KPT, [["G-1", X32, "62.25", "B"], ["G-2", "-" + X32, "37.75", "B"], ["G-3", "0", "50.00", "B"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": RG(T(KP, [["G-1", "9" * 33], ["G-2", "0"]]), TABAN_BANT)},
    # uçlar
    {"id": "n32-negative-tie", "case": "edge", "oracle": "n32-negative-tie",
     "covers": ["band-min-inclusive", "exact-t-band", "half-up-tie", "min-t-unbounded", "negative-t"],
     "input": RG(T(KP, N32), BANT(("A", "66.25"), ("B", "51.3"), ("C", "50"), ("D", "-3.75")), 1),
     "expected": SONUC(KPT, EK(N32, [("51.3", "C")] * 30 + [("-3.8", "D"), ("66.3", "A")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-t", "negative-zero"], "oracle": "negative-zero",
     "input": RG(T(KP, NZ), BANT(("A", "50"), ("B", "0")), 0),
     "expected": SONUC(KPT, EK(NZ, [("52", "A")] * 25 + [("0", "F"), ("44", "B")]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": RG(T(KP, ESIT), BANT(("A", "55"), ("B", "45")), 2, "C"),
     "expected": SONUC(KPT, EK(ESIT, [("50.56", "B"), ("53.39", "B"), ("56.21", "A"), ("30.81", "C"),
                                      ("59.03", "A")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "passthrough-columns"], "oracle": "exact-names",
     "input": RG(T(ADLAR, ADLAR_SATIR), BANT(("A", "60"), ("a", "50"), (" B ", "37.75")), 0, "b",
                 t="e\u0301", harf="Harf"),
     "expected": SONUC(ADLAR + ["e\u0301", "Harf"], EK(ADLAR_SATIR, [("38", " B "), ("50", "a"), ("62", "A")]))},
    {"id": "score-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": TABAN(puan="Puan")},
    {"id": "label-whitespace-only", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), BANT(("A", "60"), ("  ", "45")))},
    # önkoşullar ve şema
    {"id": "duplicate-label", "case": "invalid", "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), BANT(("A", "60"), ("A", "45")))},
    {"id": "fallback-equals-label", "case": "invalid", "oracle": "sozlesme", "input": TABAN(yedek="B")},
    {"id": "t-column-exists", "case": "invalid", "oracle": "sozlesme", "input": TABAN(t="kod")},
    {"id": "grade-column-exists", "case": "invalid", "oracle": "sozlesme", "input": TABAN(harf="puan")},
    {"id": "t-equals-grade", "case": "invalid", "oracle": "sozlesme", "input": TABAN(t="sonuc", harf="sonuc")},
    {"id": "score-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": RG(T(KP, [["O-1", "40"], ["O-2", "60"], ["O-3", ""]]), TABAN_BANT)},
    {"id": "score-cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": RG(T(KP, [["O-1", " 40"], ["O-2", "60"]]), TABAN_BANT)},
    {"id": "other-cell-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": RG(T(KP, [[None, "40"], ["O-2", "60"]]), TABAN_BANT)},
    {"id": "band-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": RG(T(KP, TABAN_SATIR), [{"label": "A", "min_t": "60", "max_t": "70"}, {"label": "B", "min_t": "45"}])},
    {"id": "extra-top-field", "case": "invalid", "oracle": "sozlesme", "input": {**TABAN(), "sample_sd": True}},
]
