from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "imposition-layout"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Count how many jobs of one net size fit on a print sheet in a single-orientation grid, with bleed, gutter, "
            "gripper and margins, pick straight or rotated, and append count and sheet utilization to the shared table.")
GOVDE = (
    "Her satırda tabaka (W × H) ve iş (w × h, net ebat) ölçülerinden, kesim payı, iş arası boşluk ve kenar "
    "paylarıyla tek yönlü ızgara yerleşimde tabakaya sığan adedi, seçilen yönü ve kullanım oranını hesaplar; beş "
    "yeni sütunu bu sırayla en sona ekler: `output_columns.columns`, `rows`, `count`, `orientation`, "
    "`utilization`. Tabaka ihtiyacı, fire, forma, kesim planı ya da maliyet hesaplanmaz; sonuç fiyat teklifi, prova "
    "onayı ya da makineye özgü (lif yönü, tutucu tarafı) karar değildir.\n\n"
    "Girdi: `table`, dört sütun adı (`sheet_width_column`, `sheet_height_column`, `job_width_column`, "
    "`job_height_column`; birbirinden farklı), `bleed`, `gutter`, `gripper`, `margin` (ondalık metin), `labels` "
    "(`straight`, `rotated`), `output_columns` (`columns`, `rows`, `count`, `orientation`, `utilization`), "
    "`decimals` (0–8 JSON tam sayısı). Hepsi zorunlu, başka alan yok.\n\n"
    "Birimler ve tanımlar: bütün uzunluklar milimetredir. W, H, w, h > 0; dört pay ≥ 0 (`-0` sıfırdır) ve satır "
    "olmasa da doğrulanır. Kullanılabilir en U_x = W − 2·margin, boy U_y = H − gripper − margin (tutucu payı bir en "
    "kenarından). Parça uzunluğu P = iş kenarı + 2·bleed. Bir eksende adet: U < P ise 0, değilse "
    "⌊(U + gutter) / (P + gutter)⌋ (kesin kesir; tam eşitlikte parça sayılır; U ≤ 0 ise 0). Düz yön: iş eni tabaka "
    "enine; döndürülmüş yön: 90°. Adet = sütun × satır. Daha çok adet veren yön seçilir; eşitlikte düz. İki yönde "
    "de adet 0 ise satır korunur: `0`, `0`, `0`, düz etiketi, kullanım 0. Tabaka döndürülmez; karışık yön kapsam "
    "dışıdır.\n\n"
    "Kullanım = w × h × adet / (W × H) (net iş alanının bütün tabaka alanına oranı, yüzde değil); kesin kesirden "
    "`decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0: noktasız). `columns`, `rows`, `count` baştaki sıfırsız tam sayı metnidir; `orientation` "
    "etiketin birebir kendisidir.\n\n"
    "Önkoşullar: hücreler ve paylar `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` desenine uyar (baştaki sıfır kabul, sayısal "
    "değer kullanılır); adı geçen dört sütunda boş hücre geçersizdir, diğer sütunlar denetlenmez ve aynen kalır. "
    "Etiketler boş değil, yalnız boşluk değil ve birbirinden farklı (harf duyarlı). Beş çıktı adı birbirinden farklı "
    "ve tabloda yok. İstekteki adlar boş ya da yalnız boşluk olamaz; eşleme birebir, kırpmasız. Her satır başlık "
    "genişliğinde. Yazılan bir sayı 32 tam basamağı aşarsa ya da kurala uymayan tek bir hücre varsa bütün girdi "
    "INVALID_INPUT olur. Satırsız tablo: yalnız beş sütun adı eklenir.")
_ETIKET = ["straight", "rotated"]
_CIKTI = ["columns", "rows", "count", "orientation", "utilization"]
_PAYLAR = ["bleed", "gutter", "gripper", "margin"]
_SUTUNLAR = ["sheet_width_column", "sheet_height_column", "job_width_column", "job_height_column"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table"] + _SUTUNLAR + _PAYLAR + ["labels", "output_columns", "decimals"],
    "description": "Tablo, tabaka ve iş ölçü sütunları, dört pay (mm), yön etiketleri, beş çıktı sütunu adı ve "
                   "kullanım oranının kesir basamağı.",
    "properties": {
        "table": TABLO,
        **{ad: SUTUN_ADI for ad in _SUTUNLAR},
        **{ad: {"type": "string", "pattern": ONDALIK} for ad in _PAYLAR},
        "labels": {"type": "object", "additionalProperties": False, "required": _ETIKET,
                   "properties": {ad: {"type": "string", "minLength": 1} for ad in _ETIKET}},
        "output_columns": {"type": "object", "additionalProperties": False, "required": _CIKTI,
                           "properties": {ad: SUTUN_ADI for ad in _CIKTI}},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["rotated-chosen", "straight-chosen"]
SINIRLAR = ["allowance-range", "decimals-range", "dimension-positive", "exact-fit", "integer-digits-max", "no-rows",
            "usable-nonpositive"]
UCLAR = ["allowance-axes", "bleed-gutter", "duplicate-rows", "equal-decimal-forms", "half-up-utilization",
         "labels-exact", "no-fit", "orientation-tie", "unwritten-values"]
KAPSAM = {
    "rotated-chosen": "Döndürülmüş yön daha çok adet verir (60 × 100 iş: 84 > 72) ya da yalnız döndürülmüş yön sığar.",
    "straight-chosen": "Düz yön daha çok adet verir ya da yalnız düz yön sığar.",
    "allowance-range": "Dört pay `-0`, `-0.0`, `-00` ile sıfır geçerli; `-1` ve hemen dışı `-0.00000001` "
                       "INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT; `\"4\"` metni geçersiz.",
    "dimension-positive": "En küçük ölçü `0.00000001` geçerli; `0` ve `-0` iş ölçüsü INVALID_INPUT.",
    "exact-fit": "n·P + (n − 1)·G = U tam eşitse n parça sayılır; U 0.00000001 küçükse n − 1; P = U tek parça, "
                 "P = U + 0.00000001 sığmaz.",
    "integer-digits-max": "32 tam basamaklı adet (10^31) geçerli; 33 basamak (10^32) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız beş sütun adı; paylar ve adlar yine doğrulanır.",
    "usable-nonpositive": "Kenar payları kullanılabilir eni ya da boyu 0 ya da eksi yaparsa adet 0 (geçersiz değil).",
    "allowance-axes": "Tutucu payı yalnız boy eksenini, kenar payı enden iki, boydan bir kez kısaltır.",
    "bleed-gutter": "Kesim payı işin dört kenarına ayrı ayrı eklenir; boşluk yalnız parçalar arasındadır.",
    "duplicate-rows": "Yinelenen satırlar ayrı ayrı hesaplanır; adı geçmeyen sütunlar (boş dizgi dahil) aynen kalır.",
    "equal-decimal-forms": "`0700`, `1000.00`, `03`, `4.000` gibi yazımlar sayısal değeriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "half-up-utilization": "Kullanım tam yarıda yukarı: 0.125 → `0.13`, 0.5 → `1`; yarının hemen altı aşağı.",
    "labels-exact": "Etiketler harf duyarlı farklıdır (`Duz` ve `duz` geçerli) ve birebir yazılır.",
    "no-fit": "İki yönde de adet 0: satır korunur, `0`, `0`, `0`, düz etiketi, kullanım 0.",
    "orientation-tie": "Adetler eşitse düz yön; kare iş her zaman düz.",
    "unwritten-values": "Yazılmayan yönün 33 basamaklı sütun sayısı girdiyi geçersiz kılmaz; yalnız yazılan sayılar "
                        "32 basamakla sınırlıdır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "job-width-zero"
OGRETI = ("Bir eksende sığan adet ⌊(U + G) / (P + G)⌋'dir: n parça ve n − 1 boşluk kullanılabilir uzunluğa sığar, "
          "kenara tam sığan parça sayılır. İş iki yönde denenir, daha çok adet veren yön seçilir, eşitlikte düz yön. "
          "Kullanım oranı net iş alanının bütün tabaka alanına oranıdır ve yalnız sonda bir kez yuvarlanır.")
KAYNAK = ("Dikdörtgen ızgara sayımının temel geometri tanımı (bir eksende ⌊(U + G) / (P + G)⌋); kamuya açık genel "
          "tanım, belirli bir standardın tablosu kullanılmaz. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile sözleşme tanımının kısa bir "
          "kesin yeniden hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her eksende: U < P ise 0, değilse ⌊(U + G) / (P + G)⌋; U_x = W − 2m, U_y = H − g − m;
düz P_x = w + 2b, P_y = h + 2b; döndürülmüş P_x = h + 2b, P_y = w + 2b. Kullanım w·h·adet / (W·H), half_up.
Çıkış sütunları her vektörde sırayla columns, rows, count, orientation, utilization.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için `2.0` geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi geçerli
  hâle gelir; bu yüzden vektör yazılmadı. `true` ve yinelenen JSON anahtarı da vektör olarak yazılmadı (yinelenen
  anahtar Python sözlüğüyle ifade edilemez).
- Etiketlerin çıktı sütun adlarıyla ya da hücre değerleriyle çakışması hakkında kural yok; sınanmadı.
- Sözleşme "yazılan her sayı" der: seçilmeyen yönün ya da sığmayan satırda düz yönün yazılmayan sayıları sınıra
  tabi değildir (`unwritten-values`).
- Kullanım oranı tanım gereği 0 ile 1 arasıdır; 32 basamak sınırı yalnız sütun, satır ve adet için anlamlıdır.

## contract-example-1
Sözleşme Örnek 1. b 3, G 4, g 12, m 6, decimals 4. U_x = 688, U_y = 982; U + G = 692, 986; alan 700000.
IS-41 60 × 100: düz ⌊692/70⌋ = 9, ⌊986/110⌋ = 8 → 72; döndürülmüş ⌊692/110⌋ = 6, ⌊986/70⌋ = 14 → 84 → donuk;
6000 × 84 / 700000 = 0.72 → 0.7200.
IS-42 120 × 90: düz ⌊692/130⌋ = 5, ⌊986/100⌋ = 9 → 45; döndürülmüş ⌊692/100⌋ = 6, ⌊986/130⌋ = 7 → 42 → duz;
486000 / 700000 = 0.6942857… → 0.6943.
IS-43 70 × 90: düz 8 × 9 = 72; döndürülmüş ⌊692/100⌋ = 6, ⌊986/80⌋ = 12 → 72; eşit → duz 8, 9;
453600 / 700000 = 0.648 → 0.6480.
IS-44 400 × 1100: düz P_y = 1106 > 982 → 0; döndürülmüş P_x = 1106 > 688 → 0 → 0, 0, 0, duz, 0.0000.
IS-45 90 × 48: düz ⌊692/100⌋ = 6; P_y = 54: 986/58 = 17 tam (17·54 + 16·4 = 982 = U_y) → 102; döndürülmüş
⌊692/58⌋ = 11, ⌊986/100⌋ = 9 → 99 → duz; 440640 / 700000 = 0.6294857… → 0.6295.

## contract-example-2
Sözleşme Örnek 2. Paylar 0, decimals 2. 640 × 900, iş 160 × 225: düz 640/160 = 4, 900/225 = 4 → 16;
döndürülmüş ⌊640/225⌋ = 2, ⌊900/160⌋ = 5 → 10 → D; 576000 / 576000 = 1 → 1.00.

## mixed-allowances
b 2, G 3, g 10, m 5, tabaka 500 × 700, decimals 3. U_x = 490, U_y = 685; U + G = 493, 688; alan 350000.
K-1 600 × 450: düz P_x = 604 > 490 → 0; döndürülmüş P_x = 454 → ⌊493/457⌋ = 1, P_y = 604 → ⌊688/607⌋ = 1 → 1,
donuk; 270000 / 350000 = 0.7714… → 0.771.
K-2 450 × 600: düz 1 × 1 = 1; döndürülmüş P_x = 604 > 490 → 0 → duz; 0.771.
K-3 85 × 55: düz P_x = 89 → ⌊493/92⌋ = 5, P_y = 59 → ⌊688/62⌋ = 11 → 55; döndürülmüş P_x = 59 → ⌊493/62⌋ = 7,
P_y = 89 → ⌊688/92⌋ = 7 → 49 → duz 5, 11; 4675 × 55 / 350000 = 257125 / 350000 = 0.7346428… → 0.735.
K-4 55 × 85: düz 7 × 7 = 49; döndürülmüş 5 × 11 = 55 → donuk 5, 11; 0.735.

## no-rows
Satırsız: columns is, W, H, w, h + beş ad; rows []. Satırsızken `bleed` `-1` → INVALID_INPUT.

## exact-fit-grid
Kare iş 30 × 30, b 1.5 → P = 33, G 2.5, g 12, m 5, decimals 4. Kare → düz.
A 185 × 121: U_x = 175 = 5·33 + 4·2.5 → (175 + 2.5)/35.5 = 5 tam; U_y = 104 = 3·33 + 2·2.5 → 106.5/35.5 = 3 tam
→ 15; 900·15 / (185·121) = 13500 / 22385 = 0.60308… → 0.6031.
B 184.99999999 × 121: U_x = 174.99999999 → 177.49999999/35.5 < 5 → 4; 3 → 12;
10800 / 22384.99999879 = 0.482465… → 0.4825.
C 185 × 120.99999999: 5; U_y = 103.99999999 → 106.49999999/35.5 < 3 → 2 → 10; 9000 / 22384.9999981 = 0.402054… →
0.4021.

## exact-fit-single
b 0, G 5, g 0, m 0, tabaka 100 × 50, decimals 2.
S-1 iş 100 × 50: düz P_x = 100 = U_x → 105/105 = 1, P_y = 50 → 55/55 = 1 → 1; döndürülmüş P_y = 100 > 50 → 0 → duz,
kullanım 1 → 1.00.
S-2 iş 100.00000001 × 50: düz P_x > 100 → 0; döndürülmüş P_y = 100.00000001 > 50 → 0 → sığmaz: 0, 0, 0, duz, 0.00.
S-3 iş 50 × 100: düz P_y = 100 > 50 → 0; döndürülmüş P_x = 100 → 1, P_y = 50 → 1 → donuk 1, 1, 1; 1.00.

## usable-nonpositive
b 0, G 0, g 0, m 50, iş 10 × 10, decimals 2. U_x = W − 100, U_y = H − 50.
100 × 200: U_x = 0 < 10 → 0 → 0, 0, 0, duz, 0.00. 120 × 100: U_x = 20 → 2, U_y = 50 → 5 → 10; 1000/12000 = 0.0833… →
0.08. 110 × 100: U_x = 10 = P → 1, 5 → 5; 500/11000 = 0.04545… → 0.05. 80 × 300: U_x = −20 → 0. 300 × 50: U_y = 0 → 0.
300 × 40: U_y = −10 → 0. Sıfır ve eksi U geçersiz değildir.

## dimension-min
Paylar 0, decimals 2. M-1 tabaka ve iş 0.00000001 × 0.00000001 → 1, 1, 1, duz, 1.00.
M-2 tabaka 0.00000002 × 0.00000001, iş 0.00000001 × 0.00000002: düz P_y = 0.00000002 > 0.00000001 → 0; döndürülmüş
P_x = 0.00000002 = U_x → 1, P_y = 0.00000001 → 1 → donuk 1, 1, 1; 1.00.
İş eni `0`, iş boyu `-0` → INVALID_INPUT (> 0 değil).

## allowance-negative-zero
Örnek 2 tablosu; bleed `-0`, gutter `-0.0`, gripper `-0.00000000`, margin `-00` → hepsi 0 → Örnek 2 çıktısı:
4, 4, 16, D, 1.00. bleed `-1`, gripper `-0.00000001` → INVALID_INPUT.

## decimals-zero
b 0, G 1, g 0, m 0, decimals 0.
T-1 200 × 100, iş 100 × 100: ⌊201/101⌋ = 1, ⌊101/101⌋ = 1 → 1, kare → duz; 10000/20000 = 0.5 tam yarı → 1.
T-2 200 × 100, iş 99.99999999 × 100: düz ⌊201/100.99999999⌋ = 1, 1 → 1; döndürülmüş ⌊201/101⌋ = 1,
⌊101/100.99999999⌋ = 1 → 1; eşit → duz; 9999.999999/20000 = 0.5 − 5·10^-11 < 0.5 → 0.
T-3 99 × 100, iş 99 × 100: düz 100/100 = 1, 101/101 = 1 → 1; döndürülmüş P_x = 100 > 99 → 0 → duz; 1 → 1.
T-4 50 × 50, iş 100 × 100: sığmaz → 0, 0, 0, duz, 0. Nokta yazılmaz.
`decimals` 9, -1 aralık dışı; `"4"` metin → INVALID_INPUT.

## decimals-eight
Paylar 0, decimals 8, tabaka boyu 1, iş boyu 1 (döndürülmüşte P_y = w > 1 → 0).
7 × 1, iş 3 × 1: ⌊7/3⌋ = 2 → 2; 6/7 = 0.85714285|714… → 0.85714286.
3 × 1, iş 2 × 1: 1; 2/3 = 0.66666666|66… → 0.66666667.
7 × 1, iş 4 × 1: 1; 4/7 = 0.57142857|142… → 0.57142857.
512 × 1, iş 257 × 1: 1; 257/512 = 0.501953125 tam yarı → 0.50195313.

## integer-digits-max
Paylar 0, decimals 2, iş 0.00000001 × 0.00000001 (kare → duz).
10^9 × 10^6: n_x = 10^9 / 10^-8 = 10^17, n_y = 10^14, adet 10^31 (32 basamak) → geçerli; kullanım 10^-16 · 10^31 /
10^15 = 1 → 1.00.
10^9 × 10^7: adet 10^17 · 10^15 = 10^32 (33 basamak) → INVALID_INPUT.

## allowance-axes
b 0, G 0, g 30, m 10, tabaka 100 × 100, decimals 2. U_x = 100 − 20 = 80, U_y = 100 − 30 − 10 = 60.
X-1 iş 40 × 30: düz ⌊80/40⌋ = 2, ⌊60/30⌋ = 2 → 4; döndürülmüş ⌊80/30⌋ = 2, ⌊60/40⌋ = 1 → 2 → duz;
1200·4/10000 = 0.48. (Tutucu en eksenine düşülseydi U_x = 60, U_y = 80: düz 1·2 = 2, döndürülmüş 2·2 = 4 olurdu.)
X-2 iş 30 × 40: düz ⌊80/30⌋ = 2, ⌊60/40⌋ = 1 → 2; döndürülmüş ⌊80/40⌋ = 2, ⌊60/30⌋ = 2 → 4 → donuk 2, 2, 4; 0.48.

## bleed-gutter
b 5, G 10, g 0, m 0, tabaka 100 × 100, decimals 2. U + G = 110.
B-1 iş 20 × 20: P = 30 → ⌊110/40⌋ = 2 (2·30 + 10 = 70 ≤ 100; 3·30 + 2·10 = 110 > 100) → 4; 1600/10000 = 0.16.
B-2 iş 20 × 25: düz P_x = 30 → 2, P_y = 35 → ⌊110/45⌋ = 2 → 4; döndürülmüş 2 × 2 = 4; eşit → duz; 2000/10000 = 0.20.
B-3 iş 40 × 40: P = 50 → ⌊110/60⌋ = 1 (2·50 + 10 = 110 > 100) → 1; 0.16. (Kesim payı tek kenara eklenseydi P = 45,
⌊110/55⌋ = 2 → 4 olurdu.)

## half-up-tie
b 0, G 150, g 0, m 0, tabaka 200 × 100, decimals 2. U + G = 350 ve 250.
H-1 iş 50 × 50: ⌊350/200⌋ = 1, ⌊250/200⌋ = 1 → 1, kare → duz; 2500/20000 = 0.125 tam yarı → 0.13.
H-2 iş 50 × 49.99999999: düz 1 × ⌊250/199.99999999⌋ = 1 → 1; döndürülmüş ⌊350/199.99999999⌋ = 1, ⌊250/200⌋ = 1 → 1;
eşit → duz; 2499.9999995/20000 = 0.124999999975 → 0.12.

## equal-decimal-forms
Örnek 1'in IS-41 satırı `0700`, `1000.00`, `060`, `100.0` yazımıyla; bleed `03`, gutter `4.000`, gripper `012`,
margin `6.0`. Değerler aynı → 6, 14, 84, donuk, 0.7200; hücreler olduğu gibi kalır.

## duplicate-rows
Paylar 0, decimals 1, etiketler `Duz` (düz) ve `duz` (döndürülmüş). Tabaka 640 × 900.
A ve A (yinelenen, `not` hücresi boş): iş 160 × 225 → 4, 4, 16, Duz, 1.0 (iki kez).
B (`not` = `abc`): iş 225 × 160: düz ⌊640/225⌋ = 2, ⌊900/160⌋ = 5 → 10; döndürülmüş ⌊640/160⌋ = 4, ⌊900/225⌋ = 4 →
16 → duz 4, 4, 16; 1.0.

## unwritten-values
Paylar 0, decimals 2. Tabaka W = 10^25, H = 0.00000001; iş w = 0.00000001, h = 1.
Düz: n_x = 10^25 / 10^-8 = 10^33 (34 basamak, yazılmaz), P_y = 1 > 0.00000001 → 0 → adet 0.
Döndürülmüş: P_x = 1 → n_x = 10^25, P_y = 0.00000001 = U_y → 1 → adet 10^25 → donuk 10^25, 1, 10^25 (26 basamak);
kullanım 10^-8 · 1 · 10^25 / (10^25 · 10^-8) = 1 → 1.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
LB = {"straight": "duz", "rotated": "donuk"}
OC = {"columns": "sutun", "rows": "sira", "count": "adet", "orientation": "yon", "utilization": "kullanim"}
OCAD = ["sutun", "sira", "adet", "yon", "kullanim"]
K5 = ["is", "W", "H", "w", "h"]


def IL(satirlar, b="0", gt="0", gr="0", m="0", d=2, sutunlar=K5, ad=("W", "H", "w", "h"), lb=LB, oc=OC):
    return {"table": T(sutunlar, satirlar), "sheet_width_column": ad[0], "sheet_height_column": ad[1],
            "job_width_column": ad[2], "job_height_column": ad[3], "bleed": b, "gutter": gt, "gripper": gr,
            "margin": m, "labels": lb, "output_columns": oc, "decimals": d}


def SONUC(satirlar, sonuclar, sutunlar=K5, ek=OCAD):
    return {"table": T(sutunlar + ek, [s + r for s, r in zip(satirlar, sonuclar)])}


def SIZ(girdi, **degis):
    return {**girdi, **degis}


def SIL(girdi, alan):
    return {k: v for k, v in girdi.items() if k != alan}


# Sözleşme Örnek 1
K1 = ["is", "tabaka_en", "tabaka_boy", "is_en", "is_boy"]
A1 = ("tabaka_en", "tabaka_boy", "is_en", "is_boy")
R1 = [["IS-41", "700", "1000", "60", "100"], ["IS-42", "700", "1000", "120", "90"],
      ["IS-43", "700", "1000", "70", "90"], ["IS-44", "700", "1000", "400", "1100"],
      ["IS-45", "700", "1000", "90", "48"]]
O1 = [["6", "14", "84", "donuk", "0.7200"], ["5", "9", "45", "duz", "0.6943"], ["8", "9", "72", "duz", "0.6480"],
      ["0", "0", "0", "duz", "0.0000"], ["6", "17", "102", "duz", "0.6295"]]
E1 = IL(R1, "3", "4", "12", "6", 4, K1, A1)
# Sözleşme Örnek 2
R2 = [["IS-46", "640", "900", "160", "225"]]
LB2 = {"straight": "D", "rotated": "R"}
OC2 = {"columns": "nx", "rows": "ny", "count": "n", "orientation": "yon", "utilization": "oran"}
OC2AD = ["nx", "ny", "n", "yon", "oran"]
E2 = IL(R2, lb=LB2, oc=OC2)
RK = [["K-1", "500", "700", "600", "450"], ["K-2", "500", "700", "450", "600"], ["K-3", "500", "700", "85", "55"],
      ["K-4", "500", "700", "55", "85"]]
RG = [["A", "185", "121", "30", "30"], ["B", "184.99999999", "121", "30", "30"], ["C", "185", "120.99999999", "30", "30"]]
RS = [["S-1", "100", "50", "100", "50"], ["S-2", "100", "50", "100.00000001", "50"], ["S-3", "100", "50", "50", "100"]]
RU = [["U-1", "100", "200", "10", "10"], ["U-2", "120", "100", "10", "10"], ["U-3", "110", "100", "10", "10"],
      ["U-4", "80", "300", "10", "10"], ["U-5", "300", "50", "10", "10"], ["U-6", "300", "40", "10", "10"]]
RM = [["M-1", "0.00000001", "0.00000001", "0.00000001", "0.00000001"],
      ["M-2", "0.00000002", "0.00000001", "0.00000001", "0.00000002"]]
R0 = [["T-1", "200", "100", "100", "100"], ["T-2", "200", "100", "99.99999999", "100"],
      ["T-3", "99", "100", "99", "100"], ["T-4", "50", "50", "100", "100"]]
R8 = [["E-1", "7", "1", "3", "1"], ["E-2", "3", "1", "2", "1"], ["E-3", "7", "1", "4", "1"],
      ["E-4", "512", "1", "257", "1"]]
E9 = "1000000000"
RB = [["Z-1", E9, "1000000", "0.00000001", "0.00000001"]]
RX = [["X-1", "100", "100", "40", "30"], ["X-2", "100", "100", "30", "40"]]
RBG = [["B-1", "100", "100", "20", "20"], ["B-2", "100", "100", "20", "25"], ["B-3", "100", "100", "40", "40"]]
RH = [["H-1", "200", "100", "50", "50"], ["H-2", "200", "100", "50", "49.99999999"]]
KD = ["is", "not", "W", "H", "w", "h"]
RD = [["A", "", "640", "900", "160", "225"], ["A", "", "640", "900", "160", "225"],
      ["B", "abc", "640", "900", "225", "160"]]
LBD = {"straight": "Duz", "rotated": "duz"}
W25 = "1" + "0" * 25
RW = [["W-1", W25, "0.00000001", "0.00000001", "1"]]
SIF = ["0", "0", "0", "duz"]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["exact-fit", "no-fit", "orientation-tie", "rotated-chosen", "straight-chosen"],
     "oracle": "contract-example-1", "input": E1, "expected": SONUC(R1, O1, K1)},
    {"id": "contract-example-2", "case": "typical", "covers": ["exact-fit", "straight-chosen"],
     "oracle": "contract-example-2", "input": E2,
     "expected": SONUC(R2, [["4", "4", "16", "D", "1.00"]], ek=OC2AD)},
    {"id": "mixed-allowances", "case": "typical", "covers": ["rotated-chosen", "straight-chosen"],
     "oracle": "mixed-allowances", "input": IL(RK, "2", "3", "10", "5", 3),
     "expected": SONUC(RK, [["1", "1", "1", "donuk", "0.771"], ["1", "1", "1", "duz", "0.771"],
                            ["5", "11", "55", "duz", "0.735"], ["5", "11", "55", "donuk", "0.735"]])},
    # sınırlar
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": IL([], lb=LB2, oc=OC2), "expected": SONUC([], [], ek=OC2AD)},
    {"id": "no-rows-negative-bleed", "case": "invalid", "covers": ["allowance-range", "no-rows"],
     "oracle": "sozlesme", "input": IL([], b="-1")},
    {"id": "exact-fit-grid", "case": "boundary", "covers": ["exact-fit", "orientation-tie"],
     "oracle": "exact-fit-grid", "input": IL(RG, "1.5", "2.5", "12", "5", 4),
     "expected": SONUC(RG, [["5", "3", "15", "duz", "0.6031"], ["4", "3", "12", "duz", "0.4825"],
                            ["5", "2", "10", "duz", "0.4021"]])},
    {"id": "exact-fit-single", "case": "boundary", "covers": ["exact-fit", "no-fit"], "oracle": "exact-fit-single",
     "input": IL(RS, gt="5"),
     "expected": SONUC(RS, [["1", "1", "1", "duz", "1.00"], SIF + ["0.00"], ["1", "1", "1", "donuk", "1.00"]])},
    {"id": "usable-nonpositive", "case": "boundary", "covers": ["no-fit", "usable-nonpositive"],
     "oracle": "usable-nonpositive", "input": IL(RU, m="50"),
     "expected": SONUC(RU, [SIF + ["0.00"], ["2", "5", "10", "duz", "0.08"], ["1", "5", "5", "duz", "0.05"],
                            SIF + ["0.00"], SIF + ["0.00"], SIF + ["0.00"]])},
    {"id": "dimension-min", "case": "boundary", "covers": ["dimension-positive"], "oracle": "dimension-min",
     "input": IL(RM), "expected": SONUC(RM, [["1", "1", "1", "duz", "1.00"], ["1", "1", "1", "donuk", "1.00"]])},
    {"id": "allowance-negative-zero", "case": "boundary", "covers": ["allowance-range"],
     "oracle": "allowance-negative-zero",
     "input": IL(R2, "-0", "-0.0", "-0.00000000", "-00", lb=LB2, oc=OC2),
     "expected": SONUC(R2, [["4", "4", "16", "D", "1.00"]], ek=OC2AD)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-utilization"],
     "oracle": "decimals-zero", "input": IL(R0, gt="1", d=0),
     "expected": SONUC(R0, [["1", "1", "1", "duz", "1"], ["1", "1", "1", "duz", "0"], ["1", "1", "1", "duz", "1"],
                            SIF + ["0"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "half-up-utilization"],
     "oracle": "decimals-eight", "input": IL(R8, d=8),
     "expected": SONUC(R8, [["2", "1", "2", "duz", "0.85714286"], ["1", "1", "1", "duz", "0.66666667"],
                            ["1", "1", "1", "duz", "0.57142857"], ["1", "1", "1", "duz", "0.50195313"]])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": IL(RB),
     "expected": SONUC(RB, [["1" + "0" * 17, "1" + "0" * 14, "1" + "0" * 31, "duz", "1.00"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": IL([["Z-2", E9, "10000000", "0.00000001", "0.00000001"]])},
    # uçlar
    {"id": "allowance-axes", "case": "edge", "covers": ["allowance-axes", "rotated-chosen", "straight-chosen"],
     "oracle": "allowance-axes", "input": IL(RX, gr="30", m="10"),
     "expected": SONUC(RX, [["2", "2", "4", "duz", "0.48"], ["2", "2", "4", "donuk", "0.48"]])},
    {"id": "bleed-gutter", "case": "edge", "covers": ["bleed-gutter", "orientation-tie"], "oracle": "bleed-gutter",
     "input": IL(RBG, "5", "10"),
     "expected": SONUC(RBG, [["2", "2", "4", "duz", "0.16"], ["2", "2", "4", "duz", "0.20"],
                             ["1", "1", "1", "duz", "0.16"]])},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-utilization", "orientation-tie"],
     "oracle": "half-up-tie", "input": IL(RH, gt="150"),
     "expected": SONUC(RH, [["1", "1", "1", "duz", "0.13"], ["1", "1", "1", "duz", "0.12"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "rotated-chosen"],
     "oracle": "equal-decimal-forms",
     "input": IL([["IS-41", "0700", "1000.00", "060", "100.0"]], "03", "4.000", "012", "6.0", 4, K1, A1),
     "expected": SONUC([["IS-41", "0700", "1000.00", "060", "100.0"]], [["6", "14", "84", "donuk", "0.7200"]], K1)},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows", "labels-exact"], "oracle": "duplicate-rows",
     "input": IL(RD, d=1, sutunlar=KD, lb=LBD),
     "expected": SONUC(RD, [["4", "4", "16", "Duz", "1.0"], ["4", "4", "16", "Duz", "1.0"],
                            ["4", "4", "16", "duz", "1.0"]], KD)},
    {"id": "unwritten-values", "case": "edge", "covers": ["unwritten-values"], "oracle": "unwritten-values",
     "input": IL(RW), "expected": SONUC(RW, [[W25, "1", W25, "donuk", "1.00"]])},
    # geçersiz: hücreler
    {"id": "job-width-zero", "case": "invalid", "covers": ["dimension-positive"], "oracle": "sozlesme",
     "input": IL([R2[0], ["IS-47", "640", "900", "0", "225"]], lb=LB2, oc=OC2)},
    {"id": "job-height-negative-zero", "case": "invalid", "covers": ["dimension-positive"], "oracle": "sozlesme",
     "input": IL([["IS-48", "640", "900", "160", "-0"]], lb=LB2, oc=OC2)},
    {"id": "sheet-height-empty", "case": "invalid", "oracle": "sozlesme",
     "input": IL([["IS-49", "640", "", "160", "225"]], lb=LB2, oc=OC2)},
    {"id": "cell-nine-fraction-digits", "case": "invalid", "oracle": "sozlesme",
     "input": IL([["IS-50", "640.000000001", "900", "160", "225"]], lb=LB2, oc=OC2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": IL([R2[0], ["IS-51", "640", "900", "160"]], lb=LB2, oc=OC2)},
    # geçersiz: paylar
    {"id": "bleed-negative", "case": "invalid", "covers": ["allowance-range"], "oracle": "sozlesme",
     "input": IL(R2, b="-1", lb=LB2, oc=OC2)},
    {"id": "gripper-just-negative", "case": "invalid", "covers": ["allowance-range"], "oracle": "sozlesme",
     "input": IL(R2, gr="-0.00000001", lb=LB2, oc=OC2)},
    {"id": "margin-missing", "case": "invalid", "oracle": "sozlesme", "input": SIL(E2, "margin")},
    # geçersiz: etiketler ve adlar
    {"id": "labels-same", "case": "invalid", "covers": ["labels-exact"], "oracle": "sozlesme",
     "input": SIZ(E2, labels={"straight": "duz", "rotated": "duz"})},
    {"id": "labels-whitespace", "case": "invalid", "covers": ["labels-exact"], "oracle": "sozlesme",
     "input": SIZ(E2, labels={"straight": "D", "rotated": " \t"})},
    {"id": "output-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": SIZ(E2, output_columns={**OC2, "rows": "nx"})},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": SIZ(E2, output_columns={**OC2, "utilization": "is"})},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": SIZ(E2, job_width_column="W")},
    {"id": "column-name-untrimmed", "case": "invalid", "oracle": "sozlesme",
     "input": SIZ(E2, sheet_width_column="w ")},
    # geçersiz: decimals ve alanlar
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SIZ(E2, decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SIZ(E2, decimals=-1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": SIZ(E2, decimals="4")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": SIZ(E2, mode="mixed")},
]
