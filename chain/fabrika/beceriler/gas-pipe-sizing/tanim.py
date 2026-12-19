from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "gas-pipe-sizing"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Pick the smallest candidate inner diameter whose pressure loss from the user-supplied power-law formula "
            "dP = k*L*Q^a*D^-b stays within the allowed loss, and append the diameter and its loss as new columns of "
            "the shared table, in exact decimal arithmetic. Use it for gas pipe sizing checks.")
GOVDE = (
    "Her satırda debi Q (m³/h), uzunluk L (m) ve izin verilen basınç kaybından, istekteki aday iç çaplar (mm) "
    "arasında genel üslü formül ΔP = k·L·Q^a·D^(−b) ile kaybı izin verilenin altında ya da ona eşit kalan en "
    "küçük çapı seçer; `diameter_mm` ve `pressure_loss` sütunlarını (bu sırayla) tablonun sonuna ekler. Diğer "
    "sütunlar ve satır sırası değişmez. Kaynak: güç yasası biçimi; sabit sürtünmeli Darcy–Weisbach (a = 2, b = 5) "
    "ve Renouard, Pole gibi ampirik gaz formülleri bu biçimdedir. Hiçbir katsayı gömülü değildir: k, a, b her "
    "istekte kullanıcıdan gelir; k'nın birimi ve gaz türü denetlenmez.\n\n"
    "Girdi (on bir alanın hepsi zorunlu, başka alan yok): `table`, `flow_column`, `length_column`, "
    "`allowed_loss_column` (üçü birbirinden farklı), `allowed_loss_unit` ve `formula_unit` (yalnız birebir `mbar` "
    "ya da `Pa`), `k`, `a`, `b` (ondalık metin), `diameters` (1–100 ondalık metin) ve `decimals` (0–8 JSON tam "
    "sayısı). Sütun adları birebir dizgi eşitliğiyle bulunur (harf duyarlı, kırpma ve normalleştirme yok; `\" \"` "
    "geçerli bir addır). Tabloda `diameter_mm` ya da `pressure_loss` zaten varsa girdi geçersizdir "
    "(`Pressure_Loss` sorun değildir).\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç, `-0` sıfırdır; JSON sayısı "
    "geçersiz). Hücreler: Q > 0, L > 0, izin > 0; bu üç sütunda boş ya da boşluklu hücre geçersizdir; diğer "
    "sütunlar denetlenmez ve olduğu gibi aktarılır. `k` > 0; 0 < `a` ≤ 10; 0 < `b` ≤ 10 (tam sayı olmak zorunda "
    "değil). `diameters` öğeleri > 0 ve sayısal değerce kesin artandır (`26` ile `26.0` eşittir).\n"
    "- Birim: c = 1 (aynı birim), 100 (`mbar` formül → `Pa` izin) ya da 1/100 (`Pa` → `mbar`); 1 mbar = 100 Pa. "
    "izin_f = izin / c (kesin).\n"
    "- Hesap: her aday için ΔP*ᵢ = k·L·Q^a·Dᵢ^(−b) (kesirli üs x^y = exp(y·ln x)); Iᵢ, ΔP*ᵢ'nin 30 kesir basamağına "
    "`half_even` yuvarlanmışı; Iᵢ ≤ izin_f ise çap yeterlidir (eşitlik yeterli; izin_f < ΔP* < izin_f + 5e-31 "
    "aralığı da I = izin_f verdiğinden yeterlidir). Çaplar sırayla taranır, ilk yeterli çap seçilir; hiçbiri "
    "yetmezse iki hücre de boş metin `\"\"` olur.\n"
    "- Yazım: `pressure_loss` = seçilen çapta Iᵢ·c'nin `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanmışı, her zaman tam `decimals` basamakla (0 ise noktasız), `allowed_loss_unit` biriminde. "
    "Decimal ya da kesirle en az 50 anlamlı basamak, mutlak hata < 1e-40; kayan nokta yok. `diameter_mm` seçilen "
    "öğenin en kısa yazımıdır (`032.0` → `32`, `26.50` → `26.5`, `0.5` kalır). Yazılan değer 32 tam basamağı "
    "aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır; `k`, `a`, `b`, `diameters`, "
    "birimler ve `decimals` satır olmasa da doğrulanır. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir.")
DESEN = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "flow_column", "length_column", "allowed_loss_column", "allowed_loss_unit", "formula_unit",
                 "k", "a", "b", "diameters", "decimals"],
    "description": "Tablo, debi, uzunluk ve izin verilen kayıp sütunlarının adları, iki basınç birimi, formül "
                   "katsayısı ve üsleri, aday iç çaplar ve kesir basamağı.",
    "properties": {
        "table": TABLO, "flow_column": SUTUN_ADI, "length_column": SUTUN_ADI, "allowed_loss_column": SUTUN_ADI,
        "allowed_loss_unit": {"enum": ["mbar", "Pa"]}, "formula_unit": {"enum": ["mbar", "Pa"]},
        "k": DESEN, "a": DESEN, "b": DESEN,
        "diameters": {"type": "array", "minItems": 1, "maxItems": 100, "items": DESEN},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["formula-mbar-allowance-pa", "formula-pa-allowance-mbar", "fractional-exponents", "integer-exponents",
            "same-unit"]
SINIRLAR = ["decimals-range", "diameters-count", "diameters-order", "equality-sufficient", "exponent-range",
            "fraction-digits-max", "integer-digits-max", "no-rows", "positive-values", "thirty-digit-equality"]
UCLAR = ["column-name-exactness", "decimal-forms", "diameter-canonical", "exact-fractional-power", "half-up-tie",
         "huge-unselected-loss", "no-sufficient-diameter", "tiny-loss-zero", "untouched-columns"]
KAPSAM = {
    "integer-exponents": "a = 2, b = 5 (Darcy biçimi), kesin hesap (sözleşme Örnek 1; Pa formül → mbar izin).",
    "fractional-exponents": "Kesirli üsler: a = 1.82, b = 4.82 (sözleşme Örnek 2) ve a = 1.75, b = 4.75; ayrıca "
                            "kesin kök veren a = 0.5 (Örnek 3).",
    "formula-mbar-allowance-pa": "Formül mbar, izin ve çıkış Pa: c = 100, izin_f = izin / 100.",
    "formula-pa-allowance-mbar": "Formül Pa, izin ve çıkış mbar: c = 1/100, izin_f = izin · 100.",
    "same-unit": "Formül ve izin aynı birimde (mbar/mbar, Pa/Pa): c = 1.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 INVALID_INPUT.",
    "exponent-range": "a = b = 10 ve a = b = 0.00000001 geçerli; a = 0 ve b = 10.00000001 INVALID_INPUT.",
    "positive-values": "Q, L, izin ve k için 0.00000001 geçerli; Q `0`, izin `-0`, çap `0` INVALID_INPUT.",
    "diameters-count": "1 ve 100 öğeli `diameters` geçerli; 0 ve 101 öğe INVALID_INPUT.",
    "diameters-order": "`20`, `20.00000001` (en küçük artış) geçerli; `20`, `20.0` (eşit) ve azalan sıra "
                       "INVALID_INPUT (satırsız tabloda da).",
    "equality-sufficient": "Kayıp izin verilene tam eşitken çap yeterli (1.28 mbar = 128 Pa, 0.1 Pa, 1e-10 mbar).",
    "thirty-digit-equality": "ΔP* = 1 + 1e-31 > izin_f = 1 ama 30 basamakta eşit (I = 1) → yeterli; ΔP* = "
                             "1 + 6e-31 → I = 1.000…001 > 1 → yetmez.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve çap geçerli; 9 kesir basamaklı debi INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yazılan kayıp geçerli; yukarı yuvarlamayla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; satırsızken azalan `diameters` yine INVALID_INPUT.",
    "half-up-tie": "Yazımda tam yarı sıfırdan uzağa: 97.65625 → `97.6563`, 2.5 → `3`, 7.5 → `8`, 0.5 → `1`.",
    "diameter-canonical": "`32.0` → `32`, `050.00` → `50`; değer aynı, yazım kanonik.",
    "no-sufficient-diameter": "Hiçbir aday yetmezse iki hücre boş metin; satır geçersiz sayılmaz.",
    "exact-fractional-power": "Kesirli üs tam sonuç verdiğinde (√4 = 2) sınır eşitliği yeterli sayılır.",
    "huge-unselected-loss": "İlk aday 1e-8 mm, b = 10: ΔP* = 1e80 yetmez; 32 basamak kuralı yalnız yazılan değere "
                            "uygulanır, sonraki çap seçilir.",
    "tiny-loss-zero": "ΔP* < 5e-31 ise I = 0 ve `0.00000000` yazılır.",
    "column-name-exactness": "Yalnız boşluktan oluşan `\" \"` sütun adı ve `q` ≠ `Q` kullanılır; tabloda "
                             "`Pressure_Loss` olması sorun değildir.",
    "decimal-forms": "`010`, `20.000`, `0300` hücreleri sayısal değeriyle hesaplanır, olduğu gibi kalır.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş ve boşluklu hücreler denetlenmez, aynen aktarılır; "
                         "yinelenen satırlar ayrı ayrı hesaplanır.",
}
ORNEK_GECERLI = "ornek-1-darcy"
ORNEK_GECERSIZ = "diameters-decreasing"
OGRETI = ("Her aday çap için kayıp k·L·Q^a·D^(−b) formülüyle yüksek kesinlikte hesaplanır, 30 kesir basamağına "
          "yarımda çifte yuvarlanır ve izin verilen kaybın formül birimindeki değeriyle karşılaştırılır; eşitlik "
          "yeterlidir. Çaplar artan sırayla taranır ve ilk yeterli çap seçilir; hiçbiri yetmezse iki hücre boş "
          "kalır. Yazılan kayıp izin sütununun birimindedir ve yalnız sonda yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Borularda basınç kaybının güç yasası biçimi ΔP = k·L·Q^a·D^(−b); sabit sürtünme katsayılı Darcy–Weisbach "
          "denklemi (Darcy 1857, Weisbach 1845; kamu malı) a = 2, b = 5 özel hâlidir. Katsayılar vektörlerde "
          "UYDURMADIR, yalnız hesabı sınar. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; tam sayı "
          "üslerde kesin kesir, kesirli üslerde yalnız aritmetik denetimi için 150 basamaklı `decimal` ln/exp ile "
          "ayrı bir hesap kullanıldı ve 30. basamak yarım noktalarına uzaklık denetlendi (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her aday için ΔP* = k·L·Q^a·D^(−b) (formül biriminde), I = ΔP*'nin 30 kesir basamağına half_even
yuvarlanmışı, izin_f = izin / c; ilk I ≤ izin_f çap seçilir; yazılan kayıp I·c'nin `decimals` basamağına half_up
yuvarlanmışı. c: aynı birim 1, mbar formül → Pa izin 100, Pa formül → mbar izin 1/100. Tam sayı üslerde değerler
kesindir; kesirli üslerde ara değerler 12 kesir basamağına kısaltılmıştır. Bütün vektörlerde ΔP*, 30 basamak
ızgarasının yarım noktalarından 1e-40'tan çok uzaktır ve I·c `decimals` ızgarasının yarım noktasında tam durur ya da
ondan 1e-30'dan çok uzaktır (sözleşmenin test vektörü koşulu). Katsayılar uydurmadır.

Notlar:
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` → `2` olur ve
  girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir; JSON metni olarak sınanabilir.
- Sözleşmede kural olmayan noktalar için vektör yazılmadı (raporda listelendi).

## ornek-1-darcy
Sözleşme Örnek 1. k 50000, a 2, b 5; formül mbar, izin Pa (c = 100); decimals 4; çaplar 20, 25, 32.0, 40.
A (10, 20, 300 Pa → 3 mbar): D20 31.25; D25 10.24; D32 2.98023223876953125 ≤ 3 → `32`; 298.023223876953125 Pa →
`298.0232`.
B (5, 10, 128 → 1.28): D20 3.90625; D25 1.28 = izin_f (eşitlik) → `25`, `128.0000`.
C (10, 20, 100 → 1): … D40 0.9765625 ≤ 1 → `40`; 97.65625 Pa → tam yarı → `97.6563`.
D (40, 50, 300 → 3): D40 39.0625 > 3 → `""`, `""`.

## ornek-2-power-law
Sözleşme Örnek 2. k 13920, a 1.82, b 4.82; mbar/mbar; decimals 3. I değerleri (12 basamağa kısaltılmış):
H1: D16 1.738293049700 > 1; D20 0.592948167219 → `20`, `0.593`.
H2: D16 17.105566012451; D20 5.834870028438; D26 1.647495467548; D33 0.522105869399 → `33`, `0.522`.
H3: D16 0.582726390059 > 0.5; D20 0.198773472077 → `20`, `0.199`.
H4: D33 11.684842561079 > 1 → `""`, `""`.

## ornek-3-exact-root
Sözleşme Örnek 3. k 1, a 0.5, b 1; Pa/Pa; decimals 4. Satır 1: √4 = 2; D10 0.2 > 0.1; D20 tam 0.1 = izin → `20`,
`0.1000`. Satır 2: √9 = 3; D10 0.3, D20 0.15, D25 0.12 > 0.1 → `""`, `""`.

## formula-pa-allowance-mbar
k 5000000, a 2, b 5; formül Pa, izin mbar (c = 1/100, izin_f = izin · 100 Pa); decimals 4; çaplar 20, 25, 32, 40.
A (10, 20, 3 mbar → 300 Pa): ΔP = 1e10/D⁵: D20 3125; D25 1024; D32 298.023223876953125 ≤ 300 → `32`;
2.98023223876953125 mbar → `2.9802`.
B (5, 10, 1.28 → 128 Pa): 1.25e9/D⁵: D20 390.625; D25 128 = izin_f → `25`, `1.2800`.
C (2, 100, 0.5 → 50 Pa): 2e9/D⁵: D20 625; D25 204.8; D32 59.6046447753906 > 50; D40 19.53125 → `40`; 0.1953125 mbar →
`0.1953`.

## fractional-pa-allowance-mbar
k 750000, a 1.75, b 4.75; formül Pa, izin mbar (c = 1/100); decimals 5; çaplar 15, 22, 28, 35. I (Pa):
1 (Q 3, L 12, izin 1 mbar → 100 Pa): D15 159.503869996930 > 100; D22 25.864076210833 → `22`; 0.258640762108… mbar →
`0.25864`.
2 (12.5, 60, 2.5 → 250 Pa): D15 9691.066105482458; D22 1571.438187181606; D28 499.809363111478; D35
173.173656044374 → `35`; 1.731736560443… → `1.73174`.
3 (0.35, 8, 0.04 → 4 Pa): D15 2.476491532955 → `15`; 0.024764915329… → `0.02476`.
4 (40, 100, 3 → 300 Pa): D35 2209.749465647602 > 300 → `""`, `""`.

## decimals-zero
k 2.5, a 1, b 1; Pa/Pa; tek çap 1; decimals 0; ΔP = 2.5·L. L 1 → 2.5 ≤ 3 → `3` (tam yarı); L 3 → 7.5 ≤ 10 → `8`;
L 0.2 → 0.5 ≤ 1 → `1`; L 0.1 → 0.25 → `0`. Nokta yazılmaz.

## decimals-eight
k 1, a 1, b 1; mbar/mbar; çaplar 3, 7; decimals 8. ΔP = L·Q/D.
L 1, izin 0.5: D3 1/3 → I 0.333…333 (30 basamak) → `3`, `0.33333333`.
L 2, izin 0.5: D3 0.666… > 0.5; D7 2/7 = 0.28571428|5714… → `7`, `0.28571429`.
Q 0.00000001, L 0.00000001: D3 1e-16/3 → `3`, `0.00000000`.

## exponent-max
k 1, a 10, b 10; mbar/mbar; çaplar 1, 2; decimals 2. Q 2: D1 1024 > 1; D2 (2/2)^10 = 1 = izin → `2`, `1.00`.
Q 1.5: D1 57.6650390625 > 1; D2 0.75^10 = 0.0563135147094726562 → `2`, `0.06`.

## exponent-min
k 1, a 0.00000001, b 0.00000001; mbar/mbar; çaplar 1, 2, 100000000; decimals 4; Q 1 (1^a = 1 tam), L 0.5.
izin 0.5: D1 0.5 = izin → `1`, `0.5000`.
izin 0.49999999: D1 0.5 >; D2 0.5·2^(−1e-8) = 0.499999996534264109… > 0.49999999; D1e8 0.5·exp(−1e-8·ln 1e8) =
0.499999907896604763… ≤ 0.49999999 → `100000000`, `0.5000` (yazılan değer izin değerinin üstüne yuvarlanır;
karar I ile verilir).
izin 0.4: üç çap da > 0.4 → `""`, `""`.

## positive-floor
k 0.00000001, a 1, b 10; mbar/mbar; çap 10 (10^−10); decimals 8.
Q 0.00000001, L 0.00000001, izin 0.00000001: ΔP* = 1e-8·1e-8·1e-8·1e-10 = 1e-34 < 5e-31 → I = 0 ≤ izin →
`10`, `0.00000000`.
Q 1, L 1, izin 0.00000001: ΔP* = 1e-18 ≤ 1e-8 → `10`, `0.00000000`.

## allowance-floor-pa
k 1, a 1, b 10; formül mbar, izin Pa (c = 100); çap 10; decimals 8. izin 0.00000001 Pa → izin_f 1e-10 mbar.
Q 1: ΔP* = 1e-10 = izin_f → `10`; 1e-10·100 = 1e-8 Pa → `0.00000001`. Q 2: 2e-10 > 1e-10 → `""`, `""`.

## diameters-hundred
k 1, a 1, b 1; mbar/mbar; çaplar 1, 2, …, 100; decimals 4; ΔP = 1/D.
izin 0.01 → D100 1/100 = izin → `100`, `0.0100`. izin 0.0102 → D98 0.010204… > 0.0102; D99 0.010101… → `99`,
`0.0101`. izin 1 → D1 → `1`, `1.0000`. izin 0.00999999 → D100 0.01 > izin → `""`, `""`.

## diameters-single
k 1, a 1, b 1; mbar/mbar; tek çap `050.00`; decimals 3. izin 0.02: 1/50 = 0.02 = izin → `50`, `0.020`.
izin 0.01 → `""`, `""`.

## diameters-adjacent
k 1, a 1, b 1; formül mbar, izin Pa (c = 100); çaplar 20, 20.00000001; decimals 8; Q 1, L 20.
izin 99.99999996 Pa → izin_f 0.9999999996: D20 1 > izin_f; D20.00000001: 20/20.00000001 = 1/(1 + 5e-10) =
0.999999999500000000249999999875|00… ≤ izin_f → `20.00000001`; I·100 = 99.99999995000000002499… → `99.99999995`.
izin 100 → izin_f 1: D20 1 = izin_f → `20`, `100.00000000`.

## thirty-digit-equality
k 0.001, a 1, b 10; mbar/mbar; çaplar 100, 1000; decimals 4; L 0.00000001; izin 1. k·L·100^−10 = 1e-31.
Q 10^31 + 1 (32 basamak): D100 ΔP* = 1 + 1e-31 > 1 ama 30 basamakta I = 1 = izin_f → yeterli → `100`, `1.0000`.
Q 10^31 + 6: D100 ΔP* = 1 + 6e-31 → I = 1.000…001 (30. basamak 1) > 1 → yetmez; D1000 ΔP* = 1e-10 + 6e-41 →
I = 1e-10 → `1000`, `0.0000`.
Q 10^31 − 1 (31 dokuz): D100 ΔP* = 1 − 1e-31 → I = 1 → `100`, `1.0000`.

## integer-digits-max
N = 32 dokuz. k = N.5, a 1, b 1; Pa/Pa; Q 1, L 1, çap 1; izin N.5. ΔP* = N.5 = izin → yeterli.
decimals 1 → `N.5` (32 tam basamak). decimals 0 → half_up → 10^32 (33 tam basamak) → INVALID_INPUT
(integer-digits-over vektörü).

## no-rows
columns [Q, L, izin], rows [] → columns [Q, L, izin, diameter_mm, pressure_loss], rows [].

## huge-unselected-loss
k 1, a 2, b 10; mbar/mbar; çaplar 0.00000001, 2; decimals 8; Q 1, L 1.
izin 1: D1e-8 ΔP* = 1e80 (81 tam basamak) > 1, yazılmaz; D2 2^−10 = 0.0009765625 → `2`, `0.00097656`.
izin 0.0009765: D2 0.0009765625 > izin → `""`, `""`.

## column-name-exactness
columns [" ", q, izin, Q, Pressure_Loss]; flow " " (tek boşluk), length q, allowed izin; Q ve Pressure_Loss adı
geçmeyen sütunlar. k 1, a 1, b 1; mbar/mbar; çaplar 4, 8; decimals 2. Q 2, L 4 → ΔP = 8/D: D4 2 = izin 2 → `4`,
`2.00`.

## decimal-forms-untouched
Örnek 1 parametreleri. Q `010`, L `20.000`, izin `0300` = A satırı → `32`, `298.0232`; iki yinelenen satır ve
`not` sütunundaki `""`, `" x "` aynen aktarılır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
QLI = ["Q", "L", "izin"]
EK2 = ["diameter_mm", "pressure_loss"]


def GP(satirlar, k, a, b, caplar, fu, au, dec, sutunlar=QLI, q="Q", l="L", izin="izin"):
    return {"table": T(sutunlar, satirlar), "flow_column": q, "length_column": l, "allowed_loss_column": izin,
            "allowed_loss_unit": au, "formula_unit": fu, "k": k, "a": a, "b": b, "diameters": caplar,
            "decimals": dec}


def VK(kimlik, case, covers, girdi, ekler=None):
    v = {"id": kimlik, "case": case, "covers": covers, "oracle": kimlik if ekler is not None else "sozlesme",
         "input": girdi}
    if ekler is not None:
        tab = girdi["table"]
        v["expected"] = {"table": T(tab["columns"] + EK2, [s + e for s, e in zip(tab["rows"], ekler)])}
    return v


N = "9" * 32
BOS = ["", ""]
D4 = ["20", "25", "32.0", "40"]
BASIT = lambda satirlar, **kw: GP(satirlar, "1", "1", "1", ["10", "20"], "mbar", "mbar", 2, **kw)  # noqa: E731
OR1 = GP([["A", "10", "20", "300"], ["B", "5", "10", "128"], ["C", "10", "20", "100"], ["D", "40", "50", "300"]],
         "50000", "2", "5", D4, "mbar", "Pa", 4, sutunlar=["hat", "Q", "L", "izin"])
OR2 = GP([["H1", "2.5", "15", "1"], ["H2", "6", "30", "1"], ["H3", "0.8", "40", "0.5"], ["H4", "25", "50", "1"]],
         "13920", "1.82", "4.82", ["16", "20", "26", "33"], "mbar", "mbar", 3, sutunlar=["hat", "Q", "L", "izin"])
VEKTORLER = [
    VK("ornek-1-darcy", "typical",
       ["diameter-canonical", "equality-sufficient", "formula-mbar-allowance-pa", "half-up-tie", "integer-exponents",
        "no-sufficient-diameter"],
       OR1, [["32", "298.0232"], ["25", "128.0000"], ["40", "97.6563"], BOS]),
    VK("ornek-2-power-law", "typical", ["fractional-exponents", "no-sufficient-diameter", "same-unit"],
       OR2, [["20", "0.593"], ["33", "0.522"], ["20", "0.199"], BOS]),
    VK("ornek-3-exact-root", "typical",
       ["equality-sufficient", "exact-fractional-power", "fractional-exponents", "same-unit"],
       GP([["4", "1", "0.1"], ["9", "1", "0.1"]], "1", "0.5", "1", ["10", "20", "25"], "Pa", "Pa", 4),
       [["20", "0.1000"], BOS]),
    VK("formula-pa-allowance-mbar", "typical",
       ["equality-sufficient", "formula-pa-allowance-mbar", "integer-exponents"],
       GP([["10", "20", "3"], ["5", "10", "1.28"], ["2", "100", "0.5"]], "5000000", "2", "5",
          ["20", "25", "32", "40"], "Pa", "mbar", 4),
       [["32", "2.9802"], ["25", "1.2800"], ["40", "0.1953"]]),
    VK("fractional-pa-allowance-mbar", "typical",
       ["formula-pa-allowance-mbar", "fractional-exponents", "no-sufficient-diameter"],
       GP([["3", "12", "1"], ["12.5", "60", "2.5"], ["0.35", "8", "0.04"], ["40", "100", "3"]], "750000", "1.75",
          "4.75", ["15", "22", "28", "35"], "Pa", "mbar", 5),
       [["22", "0.25864"], ["35", "1.73174"], ["15", "0.02476"], BOS]),
    # sınırlar
    VK("decimals-zero", "boundary", ["decimals-range", "half-up-tie", "same-unit"],
       GP([["1", "1", "3"], ["1", "3", "10"], ["1", "0.2", "1"], ["1", "0.1", "1"]], "2.5", "1", "1", ["1"], "Pa",
          "Pa", 0),
       [["1", "3"], ["1", "8"], ["1", "1"], ["1", "0"]]),
    VK("decimals-eight", "boundary", ["decimals-range", "fraction-digits-max"],
       GP([["1", "1", "0.5"], ["1", "2", "0.5"], ["0.00000001", "0.00000001", "0.5"]], "1", "1", "1", ["3", "7"],
          "mbar", "mbar", 8),
       [["3", "0.33333333"], ["7", "0.28571429"], ["3", "0.00000000"]]),
    VK("decimals-nine", "invalid", ["decimals-range"],
       GP([["1", "1", "1"]], "1", "1", "1", ["10"], "mbar", "mbar", 9)),
    VK("exponent-max", "boundary", ["exponent-range", "integer-exponents"],
       GP([["2", "1", "1"], ["1.5", "1", "1"]], "1", "10", "10", ["1", "2"], "mbar", "mbar", 2),
       [["2", "1.00"], ["2", "0.06"]]),
    VK("exponent-min", "boundary", ["exponent-range", "fractional-exponents"],
       GP([["1", "0.5", "0.5"], ["1", "0.5", "0.49999999"], ["1", "0.5", "0.4"]], "1", "0.00000001", "0.00000001",
          ["1", "2", "100000000"], "mbar", "mbar", 4),
       [["1", "0.5000"], ["100000000", "0.5000"], BOS]),
    VK("a-zero", "invalid", ["exponent-range"], GP([["1", "1", "1"]], "1", "0", "1", ["10"], "mbar", "mbar", 2)),
    VK("b-over-max", "invalid", ["exponent-range"],
       GP([["1", "1", "1"]], "1", "1", "10.00000001", ["10"], "mbar", "mbar", 2)),
    VK("positive-floor", "boundary", ["fraction-digits-max", "positive-values", "tiny-loss-zero"],
       GP([["0.00000001", "0.00000001", "0.00000001"], ["1", "1", "0.00000001"]], "0.00000001", "1", "10", ["10"],
          "mbar", "mbar", 8),
       [["10", "0.00000000"], ["10", "0.00000000"]]),
    VK("allowance-floor-pa", "boundary", ["equality-sufficient", "formula-mbar-allowance-pa", "positive-values"],
       GP([["1", "1", "0.00000001"], ["2", "1", "0.00000001"]], "1", "1", "10", ["10"], "mbar", "Pa", 8),
       [["10", "0.00000001"], BOS]),
    VK("flow-zero", "invalid", ["positive-values"], BASIT([["1", "1", "1"], ["0", "1", "1"]])),
    VK("allowed-loss-negative-zero", "invalid", ["positive-values"], BASIT([["1", "1", "-0"]])),
    VK("diameter-zero", "invalid", ["positive-values"],
       GP([["1", "1", "1"]], "1", "1", "1", ["0", "10"], "mbar", "mbar", 2)),
    VK("diameters-hundred", "boundary", ["diameters-count"],
       GP([["1", "1", "0.01"], ["1", "1", "0.0102"], ["1", "1", "1"], ["1", "1", "0.00999999"]], "1", "1", "1",
          [str(i) for i in range(1, 101)], "mbar", "mbar", 4),
       [["100", "0.0100"], ["99", "0.0101"], ["1", "1.0000"], BOS]),
    VK("diameters-single", "boundary", ["diameter-canonical", "diameters-count"],
       GP([["1", "1", "0.02"], ["1", "1", "0.01"]], "1", "1", "1", ["050.00"], "mbar", "mbar", 3),
       [["50", "0.020"], BOS]),
    VK("diameters-over-max", "invalid", ["diameters-count"],
       GP([["1", "1", "1"]], "1", "1", "1", [str(i) for i in range(1, 102)], "mbar", "mbar", 2)),
    VK("diameters-empty", "invalid", ["diameters-count"], GP([["1", "1", "1"]], "1", "1", "1", [], "mbar", "mbar", 2)),
    VK("diameters-adjacent", "boundary", ["diameters-order", "formula-mbar-allowance-pa", "fraction-digits-max"],
       GP([["1", "20", "99.99999996"], ["1", "20", "100"]], "1", "1", "1", ["20", "20.00000001"], "mbar", "Pa", 8),
       [["20.00000001", "99.99999995"], ["20", "100.00000000"]]),
    VK("diameters-equal-values", "invalid", ["diameters-order"],
       GP([["1", "1", "1"]], "1", "1", "1", ["20", "20.0"], "mbar", "mbar", 2)),
    VK("diameters-decreasing", "invalid", ["diameters-order"],
       GP([["1", "1", "1"]], "1", "1", "1", ["25", "20"], "mbar", "mbar", 2)),
    VK("thirty-digit-equality", "boundary", ["thirty-digit-equality"],
       GP([["1" + "0" * 30 + "1", "0.00000001", "1"], ["1" + "0" * 30 + "6", "0.00000001", "1"],
           ["9" * 31, "0.00000001", "1"]], "0.001", "1", "10", ["100", "1000"], "mbar", "mbar", 4),
       [["100", "1.0000"], ["1000", "0.0000"], ["100", "1.0000"]]),
    VK("integer-digits-max", "boundary", ["integer-digits-max"],
       GP([["1", "1", N + ".5"]], N + ".5", "1", "1", ["1"], "Pa", "Pa", 1), [["1", N + ".5"]]),
    VK("integer-digits-over", "invalid", ["integer-digits-max"],
       GP([["1", "1", N + ".5"]], N + ".5", "1", "1", ["1"], "Pa", "Pa", 0)),
    VK("fraction-digits-over", "invalid", ["fraction-digits-max"], BASIT([["1.000000001", "1", "1"]])),
    VK("no-rows", "boundary", ["no-rows"], GP([], "50000", "2", "5", D4, "mbar", "Pa", 4), []),
    VK("no-rows-decreasing-diameters", "invalid", ["diameters-order", "no-rows"],
       GP([], "50000", "2", "5", ["40", "32"], "mbar", "Pa", 4)),
    # uçlar
    VK("huge-unselected-loss", "edge", ["huge-unselected-loss"],
       GP([["1", "1", "1"], ["1", "1", "0.0009765"]], "1", "2", "10", ["0.00000001", "2"], "mbar", "mbar", 8),
       [["2", "0.00097656"], BOS]),
    VK("column-name-exactness", "edge", ["column-name-exactness"],
       GP([["2", "4", "2", "x", ""]], "1", "1", "1", ["4", "8"], "mbar", "mbar", 2,
          sutunlar=[" ", "q", "izin", "Q", "Pressure_Loss"], q=" ", l="q"),
       [["4", "2.00"]]),
    VK("decimal-forms-untouched", "edge", ["decimal-forms", "untouched-columns"],
       GP([["A", "010", "20.000", "0300", ""], ["A", "010", "20.000", "0300", " x "]], "50000", "2", "5", D4, "mbar",
          "Pa", 4, sutunlar=["hat", "Q", "L", "izin", "not"]),
       [["32", "298.0232"], ["32", "298.0232"]]),
    # geçersiz
    VK("unknown-column", "invalid", [], BASIT([["1", "1", "1"]], q="q")),
    VK("output-column-exists", "invalid", [],
       BASIT([["1", "1", "1", "x"]], sutunlar=["Q", "L", "izin", "pressure_loss"])),
    VK("same-column-names", "invalid", [], BASIT([["1", "1", "1"]], l="Q")),
    VK("unit-lowercase", "invalid", [], GP([["1", "1", "1"]], "1", "1", "1", ["10"], "mbar", "pa", 2)),
    VK("allowed-loss-leading-space", "invalid", [], BASIT([["1", "1", " 3"]])),
    VK("extra-field", "invalid", [], {**BASIT([]), "gas": "natural"}),
    VK("missing-formula-unit", "invalid", [],
       {k: v for k, v in BASIT([["1", "1", "1"]]).items() if k != "formula_unit"}),
]
