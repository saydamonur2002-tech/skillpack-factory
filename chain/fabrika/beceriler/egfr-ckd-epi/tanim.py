from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "egfr-ckd-epi"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute eGFR per row from serum creatinine, age and sex with the race-free CKD-EPI 2021 creatinine "
            "equation in fixed 50-digit decimal arithmetic and append it as a new column. Arithmetic only, not a "
            "diagnosis.")
GOVDE = (
    "**Uyarı (bağlayıcı):** Bu beceri tıbbi tanı, klinik karar, hasta sonucu onayı, böbrek hastalığı evrelemesi, "
    "ilaç dozu ya da tedavi önerisi değildir; yalnız verilen sayılara yayımlanmış formülün aritmetiğini uygular. "
    "Katsayılar bellekten yazılmıştır ve yayımlanmış makaleyle karşılaştırılmamıştır; kullanım öncesi asıl "
    "kaynaktan doğrulanması kullanıcıya aittir.\n\n"
    "Her satırda serum kreatinin (Scr, mg/dL), yaş ve cinsiyetten CKD-EPI 2021 kreatinin denklemiyle (ırk "
    "katsayısız) eGFR'yi (mL/dk/1.73 m²) hesaplar ve `output_column` adıyla tablonun sonuna ekler. Girdi "
    "sütunları, hücreleri, satır sırası ve sayısı değişmez; satırlar bağımsızdır, yinelenen satır ayrı hesaplanır.\n\n"
    "Girdi: `table`, `creatinine_column`, `age_column`, `sex_column`, `female_label`, `male_label`, "
    "`output_column`, `decimals` (0–4 JSON tam sayısı); sekiz alanın hepsi zorunludur, başka alan yoktur.\n\n"
    "Değerler: Scr ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, baştaki sıfırlar geçerli) ve "
    "Scr > 0; üst sınır ve birim dönüşümü yoktur. Yaş `^[0-9]{1,3}$` desenine uyan tam sayı metni ve 18 ≤ yaş ≤ "
    "120 (`018` = 18). Cinsiyet hücresi `female_label` ya da `male_label` ile birebir eşittir (harf duyarlı, "
    "kırpma yok). Etiketler boş olmayan ve birbirinden farklı metinlerdir; yalnız boşluktan oluşan etiket geçerlidir.\n\n"
    "Formül: eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^(−1.200) × 0.9938^yaş × (kadında 1.012); kadında "
    "κ = 0.7, α = −0.241; erkekte κ = 0.9, α = −0.302 ve cinsiyet çarpanı yok.\n\n"
    "Hesap yolu (sabit, kayan nokta yok): `decimal` bağlamı prec=50, ROUND_HALF_EVEN, Emin=−999999, Emax=999999. "
    "r = Scr/κ; A = min(r, 1), B = max(r, 1); P1 = exp(α × ln A); P2 = exp(−1.200 × ln B); P3 = exp(yaş × "
    "ln 0.9938); E = ((142 × P1) × P2) × P3, kadında ardından × 1.012. Yalnız sonda E, `decimals` kesir "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok); sıfıra yuvarlanan değer `0`, `0.00` gibi pozitif yazılır. Yazılacak değer 32 "
    "tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: adlar birebir ve harf duyarlı eşlenir (yalnız boşluktan oluşan ad geçerlidir); "
    "`creatinine_column`, `age_column`, `sex_column` tabloda vardır ve birbirinden farklıdır; `output_column` "
    "tabloda yoktur; her satır başlık genişliğindedir; adı geçmeyen sütunlar denetlenmez ve aynen taşınır. Satırsız "
    "tablo: yalnız `output_column` adı eklenir, etiketler ve `decimals` yine denetlenir. Kurala uymayan tek bir "
    "hücre ya da alan bütün girdiyi INVALID_INPUT yapar.\n\n"
    "Kapsam dışı: çocuk denklemleri, sistatin C'li denklemler, 2009 denklemi ve ırk katsayısı, birim dönüşümü "
    "(µmol/L verilirse sonuç anlamsızdır), vücut yüzeyi düzeltmesi, KBH evrelemesi ve eşik işaretleme.")
ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "creatinine_column", "age_column", "sex_column", "female_label", "male_label",
                 "output_column", "decimals"],
    "description": "Tablo, kreatinin, yaş ve cinsiyet sütunlarının adları, kadın ve erkek etiketleri, yeni sütun "
                   "adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "creatinine_column": SUTUN_ADI, "age_column": SUTUN_ADI, "sex_column": SUTUN_ADI,
        "female_label": ETIKET, "male_label": ETIKET, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 4},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["female", "male"]
SINIRLAR = ["age-range", "creatinine-positive", "decimals-range", "fraction-digits-max", "integer-digits-max",
            "kappa-knee", "no-rows"]
UCLAR = ["decimal-forms", "duplicate-rows", "label-matching", "name-matching", "rounded-zero", "sex-specific-kappa",
         "untouched-columns"]
KAPSAM = {
    "female": "Kadın satırları: κ 0.7, α −0.241, çarpan 1.012; Scr κ'nın altında ve üstünde.",
    "male": "Erkek satırları: κ 0.9, α −0.302, cinsiyet çarpanı yok; Scr κ'nın altında ve üstünde.",
    "age-range": "Yaş 18 ve 120 iki cinsiyette geçerli; 17 ve 121 INVALID_INPUT.",
    "creatinine-positive": "Scr `0.00000001` geçerli (en büyük eGFR); `0`, `-0` ve `-1.0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 4 geçerli; 5 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı Scr geçerli; 9 kesir basamağı INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı Scr geçerli (eGFR sıfıra yuvarlanır); 33 basamak INVALID_INPUT.",
    "kappa-knee": "Scr = κ (r = 1 tam, P1 = P2 = 1) ve hemen altı/üstü (0.69999999, 0.70000001, 0.89999999, "
                  "0.90000001); `decimals` 4.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adı eklenir; aynı etiketler satırsızken de INVALID_INPUT.",
    "decimal-forms": "`000.70`, `0.900`, `01.0` Scr ve `018`, `060`, `050`, `099` yaş sayısal değeriyle "
                     "hesaplanır; hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı hesaplanır, tekilleştirme yoktur.",
    "label-matching": "Yalnız boşluktan oluşan etiketler (` ` ve iki boşluk) birebir eşleşir.",
    "name-matching": "Yalnız boşluk adlı sütun, büyük harfli ad ve tablodaki `egfr` varken `eGFR` yeni sütunu "
                     "birebir ve harf duyarlı eşlenir.",
    "rounded-zero": "Çok büyük Scr ile sıfıra yuvarlanan eGFR `0`, `0.00`, `0.0000` yazılır, eksi işaretsiz.",
    "sex-specific-kappa": "Aynı Scr kadında κ 0.7'nin üstünde, erkekte κ 0.9'un altında kalır (0.8); dal "
                          "cinsiyete göre seçilir.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş ve sayı olmayan hücreler denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "contract-example"
ORNEK_GECERSIZ = "age-below-min"
OGRETI = ("CKD-EPI 2021 kreatinin denkleminde Scr cinsiyete özgü κ'ya bölünür; κ'nın altındaki kısım α üssüyle, "
          "üstündeki kısım −1.200 üssüyle katılır, yaş 0.9938^yaş ile, kadında 1.012 çarpanıyla. Üsler sabit 50 "
          "basamaklı ondalık bağlamda exp(y × ln x) olarak hesaplanır ve yalnız sonda bir kez `half_up` ile "
          "yuvarlanır. Bu bir aritmetik aracıdır; tanı ya da klinik karar değildir.")
KAYNAK = ("Formül: Inker ve ark., \"New Creatinine- and Cystatin C-Based Equations to Estimate GFR without Race\", "
          "N Engl J Med, 2021; katsayılar sözleşmede bellekten verilmiştir ve bu test yazımında da yayımlanmış "
          "makaleyle karşılaştırılmamıştır. Beklenen değerler beceri koşusundan önce, sözleşmenin sabit hesap "
          "yoluyla (prec 50) ayrı küçük bir aritmetik betiğinde hesaplandı; ayrıca aynı değerler 120 basamaklı ayrı "
          "bir bağlamda ve kayan noktalı doğrudan üs alma ile karşılaştırıldı, yuvarlama kararı `fractions.Fraction` "
          "ile yarıya uzaklığa bakılarak denetlendi (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı, sözleşmedeki sabit yol: r = Scr/κ; A = min(r, 1), B = max(r, 1); P1 = A^α, P2 = B^(−1.200),
P3 = 0.9938^yaş (hepsi exp(y × ln x), prec 50); E = 142 × P1 × P2 × P3 (kadında × 1.012); sonda `half_up`.
Kadın κ 0.7, α −0.241; erkek κ 0.9, α −0.302. Aşağıdaki ara değerler 6, E 8 kesir basamağıyla yaklaşıktır;
yazılan sonuç 50 basamaklı E'den yuvarlanır. Her satırda 50 ve 120 basamaklı hesaplar aynı yuvarlanmış değeri
verdi ve hiçbir E, yuvarlama basamağında yarıya 10^-20'den yakın değil (en yakını 97.77501448, 2 kesirde
`97.78`; yarıdan 0.0000145 uzak).

Sık kullanılan P3 değerleri: 0.9938^18 ≈ 0.894091, ^25 ≈ 0.856002, ^30 ≈ 0.829793, ^33 ≈ 0.814454,
^35 ≈ 0.804386, ^40 ≈ 0.779758, ^45 ≈ 0.755883, ^47 ≈ 0.746539, ^50 ≈ 0.732740, ^55 ≈ 0.710305,
^60 ≈ 0.688556, ^65 ≈ 0.667474, ^70 ≈ 0.647038, ^72 ≈ 0.639039, ^80 ≈ 0.608022, ^88 ≈ 0.578511,
^90 ≈ 0.571359, ^99 ≈ 0.540257, ^120 ≈ 0.474110.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri
  `2` olur; bu yüzden `2.0` vektörü yazılmadı, yalnız `"2"` metni sınandı.
- "Yazılacak değer 32 tam basamağı aşarsa geçersiz" kuralı geçerli girdiyle oluşamaz: en büyük E en küçük Scr
  (`0.00000001`) ile erkekte 18 yaşta 32051.7278'dir; bu kural için vektör yok.
- Tam yarı (`half_up` kararı) geçerli girdiyle kurulamaz (E aşkın sayılardan oluşur); yarı vektörü yok.

## contract-example
Sözleşme Örnek 1'in satırları, yeniden hesaplandı. Sütunlar id, scr, age, sex; F/M; decimals 1.
N-11 F 1.0/50: r = 1.428571 > 1, P1 = 1, P2 = 0.651805, E = 142 × 0.651805 × 0.732740 × 1.012 = 68.63349666 → 68.6.
N-12 M 1.0/50: r = 1.111111, P2 = 0.881234, E = 142 × 0.881234 × 0.732740 = 91.69147861 → 91.7.
N-13 F 0.6/30: r = 0.857143 < 1, P1 = 1.037849, P2 = 1, E = 123.75786412 → 123.8.
N-14 M 0.9/60: r = 1 tam, P1 = P2 = 1, E = 142 × 0.688556 = 97.77501448 → 97.8.
N-16 F 2.4/72: r = 3.428571, P2 = 0.227963, E = 20.93439760 → 20.9.
Sözleşmedeki yaklaşık değerlerle (68.6335, 91.6915, 123.7579, 97.7750, 20.9344) tutarlı.

## female
Yalnız kadın, decimals 2. 0.5/25: r = 0.714286, P1 = 1.084468, P3 = 0.856002, E = 133.40144188 → 133.40.
0.8/40: r = 1.142857, P2 = 0.851941, E = 95.46368990 → 95.46. 1.5/65: r = 2.142857, P2 = 0.400690,
E = 38.43363848 → 38.43. 4.0/80: r = 5.714286, P2 = 0.123494, E = 10.79030966 → 10.79.

## male
Yalnız erkek, decimals 2. 0.7/35: r = 0.777778, P1 = 1.078851, E = 123.22950628 → 123.23.
1.2/55: r = 1.333333, P2 = 0.708066, E = 71.41779592 → 71.42. 2.0/70: r = 2.222222, P2 = 0.383579,
E = 35.24299673 → 35.24. 5.5/90: r = 6.111111, P2 = 0.113935, E = 9.24386183 → 9.24.

## age-range
Scr 1.0, decimals 2. F 18: 142 × 0.651805 × 0.894091 × 1.012 = 83.74682831 → 83.75.
F 120: × 0.474110 → 44.40844784 → 44.41. M 18: 142 × 0.881234 × 0.894091 = 111.88225707 → 111.88.
M 120: 59.32782743 → 59.33. Yaş 17 ve 121 → INVALID_INPUT.

## kappa-knee
Yaş 50, decimals 4. Kadın: 0.69999999 (r ≈ 0.9999999857 < 1, P1 = r^−0.241 ≈ 1.0000000034) → E = 105.29760151;
0.7 (r = 1 tam) → E = 142 × 0.732740 × 1.012 = 105.29760115; 0.70000001 (r ≈ 1.0000000143 > 1, P2 = r^−1.2 ≈ 0.9999999829) →
E = 105.29759934; üçü de 105.2976. Erkek: 0.89999999 → 104.04901334; 0.9 → 104.04901299;
0.90000001 → 104.04901161; üçü de 104.0490 (sondaki sıfır yazılır).

## creatinine-positive
Scr 0.00000001, decimals 4. F 18: r = 1.4285714e-8, P1 = r^−0.241 = 77.744313, E = 142 × 77.744313 × 0.894091 ×
1.012 = 9988.93869857 → 9988.9387. M 18: r = 1.1111e-8, P1 = r^−0.302 = 252.453408, E = 32051.72778345 →
32051.7278. M 120: E = 142 × 252.453408 × 0.474110 = 16996.07627213 → 16996.0763.
Scr `0`, `-0`, `-1.0` → INVALID_INPUT (Scr > 0).

## fraction-digits-max
decimals 3. F 1.12345678/33: r = 1.604938, P2 = 0.566826, E = 66.34154952 → 66.342.
M 0.00000009/47: r = 1e-7, P1 = 130.016958, E = 13782.91213699 → 13782.912.
Scr `1.123456789` (9 kesir) → INVALID_INPUT.

## integer-digits-max
Scr = 32 dokuz (≈ 10^32), decimals 4. M 120: r ≈ 1.1111e32, P2 = r^−1.2 ≈ 3.508e-39, E ≈ 2.362e-37 → 0.0000.
F 18: r ≈ 1.4286e32, P2 ≈ 2.595e-39, E ≈ 3.334e-37 → 0.0000. Pozitif yazılır. 33 dokuz → desen dışı → INVALID_INPUT.

## decimals-range
decimals 0, etiketler kadin/erkek (sözleşme Örnek 2 satırları, yeniden hesaplandı, ve bir satır daha):
0.7/18 kadin: r = 1, E = 142 × 0.894091 × 1.012 = 128.48449452 → 128. 0.62/45 erkek: r = 0.688889,
P1 = 1.119126, E = 120.12183293 → 120. 3/88 erkek: r = 3.333333, P2 = 0.235801, E = 19.37069407 → 19.
1.25/120 erkek: r = 1.388889, P2 = 0.674216, E = 45.39065285 → 45. 1000/120 erkek: r = 1111.111111,
P2 = 0.000221, E = 0.01490248 → 0. Ondalık nokta yazılmaz. decimals 4: kappa-knee bölümü.
decimals 5 ve -1 → INVALID_INPUT; `"2"` metni → INVALID_INPUT.

## no-rows
columns [scr, age, sex], rows [] → columns [scr, age, sex, egfr], rows []. Satırsızken female_label =
male_label = `F` → INVALID_INPUT.

## rounded-zero
decimals 2. F 5000/120: r = 7142.857143, P2 = 0.000024, E = 0.00161697 → 0.00.
M 1000/120: E = 0.01490248 → 0.01 (üçüncü kesir basamağı 4, aşağı). Eksi işaret yazılmaz.

## sex-specific-kappa
Yaş 40, decimals 2. 0.8 F: r = 1.142857 > 1 → P2 = 0.851941, E = 95.46368990 → 95.46.
0.8 M: r = 0.888889 < 1 → P1 = 1.036211, E = 142 × 1.036211 × 0.779758 = 114.73504823 → 114.74.
0.7 M: r = 0.777778 → P1 = 1.078851, E = 119.45646823 → 119.46. 0.9 F: r = 1.285714 → P2 = 0.739651,
E = 82.88103961 → 82.88.

## decimal-forms
decimals 2. `000.70`/`018` F = 0.7/18 → 128.48449452 → 128.48. `0.900`/`060` M = 0.9/60, r = 1 →
97.77501448 → 97.78. `01.0`/`050` F = 1.0/50 → 68.63349666 → 68.63. `1.0`/`099` M: P3 = 0.540257,
E = 142 × 0.881234 × 0.540257 = 67.60512253 → 67.61.

## duplicate-rows
decimals 2. M 1.0/50 → 91.69147861 → 91.69 (üç kez, her satırda); F 1.0/50 → 68.63349666 → 68.63.

## name-matching
Sütunlar not, cins, ` ` (bir boşluk), yas, Kreatinin, egfr; sex_column ` `, creatinine_column `Kreatinin`,
age_column `yas`, output_column `eGFR` (tablodaki `egfr`'den farklı ad). decimals 2.
F 0.8/40 → 95.46; M 0.7/40 → 119.46 (sex-specific-kappa hesabı). `not`, `cins`, `egfr` hücreleri ("", "X",
"ilk", "eski") denetlenmez ve aynen kalır.

## label-matching
female_label ` ` (bir boşluk), male_label `  ` (iki boşluk). decimals 2. 0.8/40 ` ` → kadın → 95.46;
0.8/40 `  ` → erkek → 114.74.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, ondalik=2, scr="scr", yas="age", cins="sex", kadin="F", erkek="M", cikti="egfr"):
    return {"table": tablo, "creatinine_column": scr, "age_column": yas, "sex_column": cins, "female_label": kadin,
            "male_label": erkek, "output_column": cikti, "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
S3 = ["scr", "age", "sex"]
S4 = S3 + ["egfr"]
N32 = "9" * 32
TEK = lambda scr="1.0", yas="50", cins="F": T(S3, [[scr, yas, cins]])  # noqa: E731

ORNEK1 = [["N-11", "1.0", "50", "F"], ["N-12", "1.0", "50", "M"], ["N-13", "0.6", "30", "F"],
          ["N-14", "0.9", "60", "M"], ["N-16", "2.4", "72", "F"]]
KADIN = [["0.5", "25", "F"], ["0.8", "40", "F"], ["1.5", "65", "F"], ["4.0", "80", "F"]]
ERKEK = [["0.7", "35", "M"], ["1.2", "55", "M"], ["2.0", "70", "M"], ["5.5", "90", "M"]]
YASLAR = [["1.0", "18", "F"], ["1.0", "120", "F"], ["1.0", "18", "M"], ["1.0", "120", "M"]]
DIZ_K = [["0.69999999", "50", "F"], ["0.7", "50", "F"], ["0.70000001", "50", "F"]]
DIZ_E = [["0.89999999", "50", "M"], ["0.9", "50", "M"], ["0.90000001", "50", "M"]]
EN_KUCUK = [["0.00000001", "18", "F"], ["0.00000001", "18", "M"], ["0.00000001", "120", "M"]]
KESIR = [["1.12345678", "33", "F"], ["0.00000009", "47", "M"]]
TAM = [[N32, "120", "M"], [N32, "18", "F"]]
ONDALIK0 = [["0.7", "18", "kadin"], ["0.62", "45", "erkek"], ["3", "88", "erkek"], ["1.25", "120", "erkek"],
            ["1000", "120", "erkek"]]
SIFIR = [["5000", "120", "F"], ["1000", "120", "M"]]
KAPPA = [["0.8", "40", "F"], ["0.8", "40", "M"], ["0.7", "40", "M"], ["0.9", "40", "F"]]
BICIM = [["000.70", "018", "F"], ["0.900", "060", "M"], ["01.0", "050", "F"], ["1.0", "099", "M"]]
YINELENEN = [["1.0", "50", "M"], ["1.0", "50", "M"], ["1.0", "50", "F"], ["1.0", "50", "M"]]
ADLAR = ["not", "cins", " ", "yas", "Kreatinin", "egfr"]
AD_SATIR = [["", "X", "F", "40", "0.8", ""], ["ilk", "", "M", "40", "0.7", "eski"]]
ETIKETLER = [["0.8", "40", " "], ["0.8", "40", "  "]]
VEKTORLER = [
    {"id": "contract-example", "case": "typical", "covers": ["female", "male"], "oracle": "contract-example",
     "input": B(T(["id", "scr", "age", "sex"], ORNEK1), 1),
     "expected": SONUC(["id", "scr", "age", "sex", "egfr"], EK(ORNEK1, ["68.6", "91.7", "123.8", "97.8", "20.9"]))},
    {"id": "female-panel", "case": "typical", "covers": ["female"], "oracle": "female",
     "input": B(T(S3, KADIN)), "expected": SONUC(S4, EK(KADIN, ["133.40", "95.46", "38.43", "10.79"]))},
    {"id": "male-panel", "case": "typical", "covers": ["male"], "oracle": "male",
     "input": B(T(S3, ERKEK)), "expected": SONUC(S4, EK(ERKEK, ["123.23", "71.42", "35.24", "9.24"]))},
    # sınırlar
    {"id": "age-bounds", "case": "boundary", "covers": ["age-range"], "oracle": "age-range",
     "input": B(T(S3, YASLAR)), "expected": SONUC(S4, EK(YASLAR, ["83.75", "44.41", "111.88", "59.33"]))},
    {"id": "age-below-min", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": B(TEK(yas="17"))},
    {"id": "age-above-max", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": B(TEK(yas="121", cins="M"))},
    {"id": "kappa-knee-female", "case": "boundary", "covers": ["decimals-range", "female", "kappa-knee"],
     "oracle": "kappa-knee", "input": B(T(S3, DIZ_K), 4),
     "expected": SONUC(S4, EK(DIZ_K, ["105.2976", "105.2976", "105.2976"]))},
    {"id": "kappa-knee-male", "case": "boundary", "covers": ["decimals-range", "kappa-knee", "male"],
     "oracle": "kappa-knee", "input": B(T(S3, DIZ_E), 4),
     "expected": SONUC(S4, EK(DIZ_E, ["104.0490", "104.0490", "104.0490"]))},
    {"id": "creatinine-min", "case": "boundary", "covers": ["creatinine-positive", "decimals-range"],
     "oracle": "creatinine-positive", "input": B(T(S3, EN_KUCUK), 4),
     "expected": SONUC(S4, EK(EN_KUCUK, ["9988.9387", "32051.7278", "16996.0763"]))},
    {"id": "creatinine-zero", "case": "invalid", "covers": ["creatinine-positive"], "oracle": "sozlesme",
     "input": B(TEK(scr="0"))},
    {"id": "creatinine-negative-zero", "case": "invalid", "covers": ["creatinine-positive"], "oracle": "sozlesme",
     "input": B(TEK(scr="-0", cins="M"))},
    {"id": "creatinine-negative", "case": "invalid", "covers": ["creatinine-positive"], "oracle": "sozlesme",
     "input": B(TEK(scr="-1.0"))},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(S3, KESIR), 3),
     "expected": SONUC(S4, EK(KESIR, ["66.342", "13782.912"]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(TEK(scr="1.123456789"), 3)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "rounded-zero"],
     "oracle": "integer-digits-max", "input": B(T(S3, TAM), 4),
     "expected": SONUC(S4, EK(TAM, ["0.0000", "0.0000"]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(TEK(scr="9" * 33, cins="M"), 4)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "rounded-zero"],
     "oracle": "decimals-range", "input": B(T(S3, ONDALIK0), 0, kadin="kadin", erkek="erkek"),
     "expected": SONUC(S4, EK(ONDALIK0, ["128", "120", "19", "45", "0"]))},
    {"id": "decimals-five", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK(), 5)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK(), -1)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(S3, [])), "expected": SONUC(S4, [])},
    {"id": "no-rows-same-labels", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(S3, []), kadin="F", erkek="F")},
    # uçlar
    {"id": "rounded-zero", "case": "edge", "covers": ["rounded-zero"], "oracle": "rounded-zero",
     "input": B(T(S3, SIFIR)), "expected": SONUC(S4, EK(SIFIR, ["0.00", "0.01"]))},
    {"id": "sex-specific-kappa", "case": "edge", "covers": ["sex-specific-kappa"], "oracle": "sex-specific-kappa",
     "input": B(T(S3, KAPPA)), "expected": SONUC(S4, EK(KAPPA, ["95.46", "114.74", "119.46", "82.88"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(S3, BICIM)), "expected": SONUC(S4, EK(BICIM, ["128.48", "97.78", "68.63", "67.61"]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(S3, YINELENEN)), "expected": SONUC(S4, EK(YINELENEN, ["91.69", "91.69", "68.63", "91.69"]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "untouched-columns"],
     "oracle": "name-matching", "input": B(T(ADLAR, AD_SATIR), scr="Kreatinin", yas="yas", cins=" ", cikti="eGFR"),
     "expected": SONUC(ADLAR + ["eGFR"], EK(AD_SATIR, ["95.46", "119.46"]))},
    {"id": "label-matching", "case": "edge", "covers": ["label-matching"], "oracle": "label-matching",
     "input": B(T(S3, ETIKETLER), kadin=" ", erkek="  "),
     "expected": SONUC(S4, EK(ETIKETLER, ["95.46", "114.74"]))},
    # önkoşullar ve şema
    {"id": "age-decimal-form", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(yas="45.0"))},
    {"id": "age-four-digits", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(yas="0018"))},
    {"id": "creatinine-leading-dot", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(scr=".5"))},
    {"id": "creatinine-leading-space", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(scr=" 1.0"))},
    {"id": "sex-case-mismatch", "case": "invalid", "covers": ["label-matching"], "oracle": "sozlesme",
     "input": B(TEK(cins="f"))},
    {"id": "sex-empty", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(cins=""))},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": B(TEK(), cikti="sex")},
    {"id": "role-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK(), scr="age", yas="age")},
    {"id": "column-name-case", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(TEK(), scr="SCR")},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK(), "2")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(TEK()), "unit": "mg/dL"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(TEK()).items() if k != "output_column"}},
    {"id": "number-cell", "case": "invalid", "oracle": "sozlesme", "input": B(T(S3, [["1.0", 50, "F"]]))},
]
