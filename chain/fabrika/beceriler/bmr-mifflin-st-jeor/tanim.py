from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "bmr-mifflin-st-jeor"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute resting energy expenditure in kcal per day per row from weight, height, age and sex with "
            "the Mifflin-St Jeor equation in exact arithmetic and append it as a new column. Arithmetic only, "
            "not a diet or medical advice.")
GOVDE = (
    "**Kapsam (bağlayıcı):** Bu beceri tıbbi tanı, diyet reçetesi, kilo verme ya da kalori kısıtlama hedefi, "
    "tedavi önerisi değildir. Çıktı yalnız denklemin verdiği sayıdır; hedef kalori, kalori açığı ya da "
    "olması gereken değer üretilmez. Aktivite katsayısıyla çarpma bu becerinin işi değildir (zincirde "
    "`table-column-multiply`). Harris-Benedict, Katch-McArdle ve diğer denklemler kapsam dışıdır.\n\n"
    "Her satırda kilo (kg), boy (cm), yaş (tam yıl) ve cinsiyetten Mifflin-St Jeor denklemiyle bazal enerji "
    "ihtiyacını (kcal/gün) hesaplar ve `output_column` adıyla tablonun sonuna ekler. Girdi sütunları, hücreleri "
    "ve satır sırası değişmez; satırlar bağımsızdır, yinelenen satır ayrı hesaplanır.\n\n"
    "Girdi: `table`, `weight_column`, `height_column`, `age_column`, `sex_column`, `female_label`, "
    "`male_label`, `output_column`, `decimals` (0–4 JSON tam sayısı); sekiz alanın hepsi zorunludur, başka alan "
    "yoktur.\n\n"
    "Değerler: kilo ve boy ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `+`, üs, binlik "
    "ayraç, boşluk yok) ve > 0 (`0`, `-0`, negatif geçersiz); boy santimetredir, birim dönüşümü ve fizyolojik "
    "akla yatkınlık denetimi yoktur. Yaş `^[0-9]{1,32}$` desenine uyan tam sayı metni ve 18 ≤ yaş ≤ 120 "
    "(`030` = 30). Cinsiyet hücresi `female_label` ya da `male_label` ile birebir eşittir (harf duyarlı, "
    "kırpma yok). Etiketler boş olamaz, yalnız boşluk karakterlerinden oluşamaz ve birbirinden farklıdır.\n\n"
    "Hesap: BMR = 10 × kilo + 6.25 × boy − 5 × yaş + s; erkekte s = +5, kadında s = −161. Kesin kesirle "
    "hesaplanır (kayan nokta yok). Kesin BMR ≤ 0 ise girdi geçersizdir; kesin değer > 0 ise yuvarlanmış yazım "
    "`0` olsa da geçerlidir. Yazılan değer `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Yazılan değerin tam "
    "kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: istekteki beş sütun adı boş olamaz ve yalnız boşluk karakterlerinden oluşamaz; adlar birebir "
    "ve harf duyarlı eşlenir. Dört girdi sütunu tabloda vardır ve birbirinden farklıdır; `output_column` "
    "tabloda yoktur; her satır başlık genişliğindedir. Adı geçen sütunda boş hücre geçersizdir; adı geçmeyen "
    "sütunlar denetlenmez ve aynen taşınır. Satırsız tablo: yalnız `output_column` adı eklenir, etiketler ve "
    "`decimals` yine denetlenir. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "height_column", "age_column", "sex_column", "female_label",
                 "male_label", "output_column", "decimals"],
    "description": "Tablo, kilo, boy, yaş ve cinsiyet sütunlarının adları, kadın ve erkek etiketleri, yeni sütun "
                   "adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "height_column": SUTUN_ADI, "age_column": SUTUN_ADI,
        "sex_column": SUTUN_ADI, "female_label": ETIKET, "male_label": ETIKET, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 4},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["female", "male"]
SINIRLAR = ["age-pattern-length", "age-range", "bmr-positive", "decimals-range", "fraction-digits-max",
            "integer-digits-max", "no-rows", "weight-height-positive"]
UCLAR = ["decimal-forms", "duplicate-rows", "half-up-tie", "label-matching", "name-matching", "not-a-tie",
         "rounded-zero", "untouched-columns"]
KAPSAM = {
    "female": "Kadın satırları: s = −161; sözleşme örneklerindeki kadın satırları yeniden hesaplandı.",
    "male": "Erkek satırları: s = +5; tam ve kesirli kilo ve boy.",
    "age-range": "Yaş 18 ve 120 iki cinsiyette geçerli; 17 ve 121 INVALID_INPUT.",
    "age-pattern-length": "32 karakterlik yaş metni (30 sıfır ve `18`) ve `030` geçerli; 33 karakterlik metin "
                          "INVALID_INPUT.",
    "bmr-positive": "Kesin BMR 0.00001, 0.00005 ve 0.4 geçerli; kesin 0 ve −0.00001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 4 geçerli; 5, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kilo ve boy kesin hesaplanır; 9 kesir basamaklı kilo INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yazım geçerli (31 basamaklı kilo, 32 basamaklı boy); yuvarlamayla "
                          "ya da 32 basamaklı kiloyla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adı eklenir; yalnız boşluk etiket satırsızken de INVALID_INPUT.",
    "weight-height-positive": "Kilo ve boy `0.00000001` geçerli; kilo `0` ve boy `-0.0` INVALID_INPUT.",
    "decimal-forms": "`080.0`, `0180`, `030` gibi yazımlar sayısal değeriyle hesaplanır; hücreler olduğu gibi "
                     "kalır.",
    "duplicate-rows": "Aynı değerli satırlar ayrı ayrı hesaplanır, tekilleştirme yoktur.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1289.5 → `1290`, 1515.075 → `1515.08`, 1271.125 → `1271.13`, "
                   "0.00005 → `0.0001`, 32 dokuz ve .5 → `.5` (decimals 1).",
    "label-matching": "Başında boşluk olan (yalnız boşluk olmayan) ` K`, ` E` etiketleri birebir eşleşir; `K ` "
                      "hücresi `K` etiketine eşleşmez; yalnız boşluk etiket INVALID_INPUT.",
    "name-matching": "Sonunda boşluk olan ad ve büyük harfli ad birebir eşlenir; `BMR` varken `bmr` yeni ad; "
                     "yalnız boşluk istek adı, tabloda olsa da, INVALID_INPUT.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değer (1289.4999999, decimals 0) en yakına: `1289`.",
    "rounded-zero": "Kesin değeri pozitif ama yuvarlanınca sıfır olan BMR: 0.4, decimals 0 → `0`; 0.00001, "
                    "decimals 4 → `0.0000`.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, sayı olmayan ve `-0` hücreler denetlenmez ve aynen "
                         "taşınır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "age-below-min"
OGRETI = ("Mifflin-St Jeor denkleminde BMR = 10 × kilo + 6.25 × boy − 5 × yaş, erkekte +5, kadında −161 "
          "eklenir. Değer kesin kesirle hesaplanır ve yalnız sonda bir kez `half_up` ile yuvarlanır. Kesin değer "
          "sıfırdan büyük olmalıdır; karar yuvarlanmamış değerle verilir. Bu bir aritmetik aracıdır; diyet ya da "
          "tıbbi öneri değildir.")
KAYNAK = ("Denklem: Mifflin MD, St Jeor ST ve ark., \"A new predictive equation for resting energy expenditure "
          "in healthy individuals\", Am J Clin Nutr, 1990; katsayılar sözleşmede olgu olarak verilmiştir (atıf "
          "bellekten, bu test yazımında da yayımlanmış makaleyle karşılaştırılmadı). Beklenen değerler beceri "
          "koşusundan önce elle hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin "
          "değer ve yarıya uzaklık ayrı küçük bir betikte karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: BMR = 10 × kilo + 6.25 × boy − 5 × yaş + s (erkek s = +5, kadın s = −161), kesin kesir;
sonda `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa), tam `decimals` kesir basamağıyla yazım.
6.25 = 25/4 olduğundan 6.25 × boy, boyun kesir basamağından en çok iki fazla kesir basamağı taşır.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- `decimals` için JSON `2.0` sözleşmede geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı, yalnız `"2"`, `true`, 5 ve -1 sınandı.
- İstekte yinelenen anahtar (`INVALID_JSON`) JSON nesnesi olarak vektöre yazılamaz; vektör yok.
- Geçerli girdide kesin BMR > 0 olduğundan eksi sıfır yazımı oluşamaz; vektör yok.
- Etiketlerin "birbirinden farklı" olması harf duyarlı mı (`E` ile `e`) sözleşmede açık değil; vektör yok.
- Tablo sütun adları için yalnız boş olmama ve benzersizlik yazılı; adı geçmeyen yalnız boşluk adlı tablo
  sütununun durumu açıkça söylenmiyor; vektör yok.
- 32 basamaklı kilo her zaman 10 × kilo ≥ 10^32 verir (33 tam basamak); bu yüzden 32 basamaklı kilo yalnız
  geçersiz vektörde.

## contract-example-1
Sözleşme Örnek 1, yeniden hesaplandı, decimals 2.
D-011 E 80/180/30: 800 + 1125 − 150 + 5 = 1780 → 1780.00.
D-012 K 62.4/165.3/45: 624 + 1033.125 − 225 − 161 = 1271.125 → tam yarı → 1271.13.

## contract-example-2
Sözleşme Örnek 2, decimals 0. D-021 female 55/160/18: 550 + 1000 − 90 − 161 = 1299 → 1299.
D-022 male 72.4/171.2/120: 724 + 1070 − 600 + 5 = 1199 → 1199. D-023 female 62.4/165.3/45: 1271.125 → 1271.

## female
Yalnız kadın (F/M), decimals 1.
55/160/25: 550 + 1000 − 125 − 161 = 1264 → 1264.0.
68.5/172.4/52: 685 + 1077.5 − 260 − 161 = 1341.5 → 1341.5.
90.2/158/67: 902 + 987.5 − 335 − 161 = 1393.5 → 1393.5.
47.35/151.7/33: 473.5 + 948.125 − 165 − 161 = 1095.625 → 2. kesir 2 < 5 → 1095.6.

## male
Yalnız erkek (F/M), decimals 2.
75/178/40: 750 + 1112.5 − 200 + 5 = 1667.5 → 1667.50.
102.6/190.4/28: 1026 + 1190 − 140 + 5 = 2081 → 2081.00.
64.3/168.2/71: 643 + 1051.25 − 355 + 5 = 1344.25 → 1344.25.
58.07/163.9/19: 580.7 + 1024.375 − 95 + 5 = 1515.075 → 3. kesir 5, tam yarı → 1515.08.

## age-range
Kilo 70, boy 175 (700 + 1093.75 = 1793.75), decimals 2.
F 18: 1793.75 − 90 − 161 = 1542.75. F 120: 1793.75 − 600 − 161 = 1032.75.
M 18: 1793.75 − 90 + 5 = 1708.75. M 120: 1793.75 − 600 + 5 = 1198.75.
Yaş 17 ve 121 → INVALID_INPUT.

## age-pattern-length
Yaş metni 30 sıfır + `18` (32 karakter) = 18; kilo 70, boy 175, erkek: 1708.75, decimals 2 → 1708.75.
Yaş `030` = 30: 1793.75 − 150 + 5 = 1648.75. 31 sıfır + `18` (33 karakter) → INVALID_INPUT.

## bmr-positive
Kadın, yaş 120, boy 100 (6.25 × 100 = 625), −5 × 120 − 161 = −761; BMR = 10 × kilo + 625 − 761 = 10 × kilo − 136.
Kilo 13.600001 → 0.00001; decimals 4 → 0.0000|1 → 0.0000 (geçerli, kesin > 0). Kilo 13.600005 → 0.00005;
decimals 4 → tam yarı → 0.0001. Kilo 13.64 → 0.4 (rounded-zero vektöründe decimals 0).
Kilo 13.6 → tam 0 → INVALID_INPUT (ilk satır 80/180/30 E geçerli olsa da bütün girdi). Kilo 13.599999 →
−0.00001 → INVALID_INPUT.

## rounded-zero
Aynı düzen. Kilo 13.64 → kesin 0.4; decimals 0 → 0 (eksi işaretsiz, noktasız). Kilo 13.600001 → 0.00001;
decimals 4 → 0.0000.

## weight-height-positive
Erkek, yaş 18, decimals 4. Kilo 0.00000001, boy 200: 0.0000001 + 1250 − 90 + 5 = 1165.0000001 → 1165.0000.
Kilo 70, boy 0.00000001: 700 + 0.0000000625 − 90 + 5 = 615.0000000625 → 615.0000.
Kilo `0` ve boy `-0.0` (−0 = 0, > 0 değil) → INVALID_INPUT.

## decimals-range
decimals 0: contract-example-2 (1299, 1199, 1271; noktasız). decimals 4: 80/180/30 erkek = 1780 → 1780.0000;
62.4/165.3/45 kadın = 1271.125 → 1271.1250. decimals 5, -1, `"2"` → INVALID_INPUT.

## fraction-digits-max
Erkek, yaş 35, decimals 4. Kilo 70.12345678 → 701.2345678; boy 175.12345678 → 6.25 × 175.12345678 =
1094.521604875. Toplam 1795.756172675 − 175 + 5 = 1625.756172675 → 5. kesir 1 → 1625.7562.
Kilo `70.123456789` (9 kesir) → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Kilo 31 dokuz → 10 × kilo = N − 9; boy 15.12 → 94.5; yaş 18 → −90; erkek +5: BMR = N − 9 + 9.5 =
N + 0.5. decimals 1 → `N.5` (32 tam basamak, geçerli). decimals 0 → tam yarı → N + 1 = 10^32 (33 basamak) →
INVALID_INPUT.
Boy 10^31 (`1` ve 31 sıfır, 32 basamak) → 6.25 × 10^31 = 625 ve 29 sıfır; kilo 70, yaş 30, erkek:
700 − 150 + 5 = 555 → 625, 26 sıfır, 555 (32 basamak), decimals 0. Kilo 10^31 (32 basamak) → 10 × kilo =
10^32 → 33 basamak → INVALID_INPUT.

## no-rows
columns [kilo, boy, yas, cinsiyet], rows [], decimals 1 → columns + bmr, rows [] (sözleşme Örnek 3).
Satırsızken `male_label` ` ` (yalnız boşluk) → INVALID_INPUT.

## half-up-tie
Kadın, decimals 0: 60/160.08/30: 600 + 1000.5 − 150 − 161 = 1289.5 → 1290.
Öteki yarılar başka vektörlerde: 1271.125 → 1271.13 (contract-example-1), 1515.075 → 1515.08 (male-rows),
0.00005 → 0.0001 (bmr-positive-small), 32 dokuz ve .5, decimals 1 → aynen (integer-digits-max).

## not-a-tie
Kadın 59.99999999/160.08/30: 599.9999999 + 1000.5 − 311 = 1289.4999999. decimals 0 → 1289 (yarının
0.0000001 altında).

## decimal-forms
`080.0`/`0180`/`030` erkek = 80/180/30 → 1780 → decimals 2 → 1780.00. `62.40`/`165.30`/`045` kadın →
1271.125 → 1271.13. `0070`/`175.000`/`18` erkek → 1708.75. Hücreler olduğu gibi kalır.

## duplicate-rows
Aynı satır (80/180/30 erkek) iki kez: ikisi de 1780.0 (decimals 1). Aynı danışan kodu iki satırda denetlenmez.

## label-matching
Etiketler ` K` ve ` E` (başında boşluk, yalnız boşluk değil), decimals 0: 55/160/18 ` K` → 550 + 1000 − 90 −
161 = 1299; 80/180/30 ` E` → 1780. `K` etiketiyle ikinci satır hücresi `K ` → INVALID_INPUT.
Etiket ` ` → INVALID_INPUT (no-rows-space-label).

## name-matching
Sütunlar `kilo ` (sonunda boşluk), `Boy`, `yas`, `cinsiyet`, `BMR`; weight_column `kilo `, height_column `Boy`,
output_column `bmr` (tablodaki `BMR` değil): 80/180/30 E → 1780.00 (decimals 2); `BMR` hücresi aynen kalır.
Tabloda ` ` adlı sütun varken weight_column ` ` (yalnız boşluk istek adı) → INVALID_INPUT.
Ayrıca: output_column `yas` tabloda var → INVALID_INPUT; age_column = weight_column (`kilo`) → INVALID_INPUT;
fazladan `activity` alanı → INVALID_INPUT.

## untouched-columns
Sütun not: ``, `abc`, `-0` hücreleri denetlenmez. 80/180/30 E → 1780; 62.4/165.3/45 K → 1271.125; decimals 1 →
1780.0, 1271.1 (0.025 < 0.05). Hücreler aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
C4 = ["kilo", "boy", "yas", "cinsiyet"]
C4B = C4 + ["bmr"]


def B(tablo, ondalik, kadin="K", erkek="E", kilo="kilo", boy="boy", yas="yas", cins="cinsiyet", cikti="bmr"):
    return {"table": tablo, "weight_column": kilo, "height_column": boy, "age_column": yas, "sex_column": cins,
            "female_label": kadin, "male_label": erkek, "output_column": cikti, "decimals": ondalik}


def TEK(kg, cm, yas, cins, ondalik=2, **k):
    return B(T(C4, [[kg, cm, yas, cins]]), ondalik, **k)


def GEC(satirlar, sonuclar, ondalik, **k):
    return B(T(C4, satirlar), ondalik, **k), SONUC(C4B, EK(satirlar, sonuclar))


N31 = "9" * 31
N32 = "9" * 32
ON31 = "1" + "0" * 31
ORN1 = [["D-011", "80", "180", "30", "E"], ["D-012", "62.4", "165.3", "45", "K"]]
ORN2 = [["D-021", "female", "55", "160", "18"], ["D-022", "male", "72.4", "171.2", "120"],
        ["D-023", "female", "62.4", "165.3", "45"]]
KADIN = [["55", "160", "25", "F"], ["68.5", "172.4", "52", "F"], ["90.2", "158", "67", "F"],
         ["47.35", "151.7", "33", "F"]]
ERKEK = [["75", "178", "40", "M"], ["102.6", "190.4", "28", "M"], ["64.3", "168.2", "71", "M"],
         ["58.07", "163.9", "19", "M"]]
YAS = [["70", "175", "18", "K"], ["70", "175", "120", "K"], ["70", "175", "18", "E"], ["70", "175", "120", "E"]]
YAS_DESEN = [["70", "175", "0" * 30 + "18", "E"], ["70", "175", "030", "E"]]
POZ = [["13.64", "100", "120", "K"], ["13.600001", "100", "120", "K"], ["13.600005", "100", "120", "K"]]
KUCUK = [["0.00000001", "200", "18", "E"], ["70", "0.00000001", "18", "E"]]
IKI = [["80", "180", "30", "E"], ["62.4", "165.3", "45", "K"]]
YARI = [["60", "160.08", "30", "K"]]
YAKIN = [["59.99999999", "160.08", "30", "K"]]
BICIM = [["080.0", "0180", "030", "E"], ["62.40", "165.30", "045", "K"], ["0070", "175.000", "18", "E"]]
CIFT = [["D-1", "80", "180", "30", "E"], ["D-1", "80", "180", "30", "E"]]
ETK2 = [["55", "160", "18", " K"], ["80", "180", "30", " E"]]
ADLAR = ["kilo ", "Boy", "yas", "cinsiyet", "BMR"]
DOKUNMA = [["80", "", "180", "30", "E"], ["62.4", "abc", "165.3", "45", "K"], ["80", "-0", "180", "30", "E"]]

_k, _b = GEC(KADIN, ["1264.0", "1341.5", "1393.5", "1095.6"], 1, kadin="F", erkek="M")
_e, _eb = GEC(ERKEK, ["1667.50", "2081.00", "1344.25", "1515.08"], 2, kadin="F", erkek="M")
_y, _yb = GEC(YAS, ["1542.75", "1032.75", "1708.75", "1198.75"], 2)
_yd, _ydb = GEC(YAS_DESEN, ["1708.75", "1648.75"], 2)
_p4, _p4b = GEC(POZ[1:], ["0.0000", "0.0001"], 4)
_r, _rb = GEC(POZ[:1], ["0"], 0)
_wh, _whb = GEC(KUCUK, ["1165.0000", "615.0000"], 4)
_d4, _d4b = GEC(IKI, ["1780.0000", "1271.1250"], 4)
_fd, _fdb = GEC([["70.12345678", "175.12345678", "35", "E"]], ["1625.7562"], 4)
_im, _imb = GEC([[N31, "15.12", "18", "E"]], [N32 + ".5"], 1)
_ih, _ihb = GEC([["70", ON31, "30", "E"]], ["625" + "0" * 26 + "555"], 0)
_h0, _h0b = GEC(YARI, ["1290"], 0)
_n0, _n0b = GEC(YAKIN, ["1289"], 0)
_bc, _bcb = GEC(BICIM, ["1780.00", "1271.13", "1708.75"], 2)
_l2, _l2b = GEC(ETK2, ["1299", "1780"], 0, kadin=" K", erkek=" E")

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["female", "half-up-tie", "male"],
     "oracle": "contract-example-1",
     "input": B(T(["danisan", "kilo", "boy", "yas", "cinsiyet"], ORN1), 2),
     "expected": SONUC(["danisan", "kilo", "boy", "yas", "cinsiyet", "bmr"], EK(ORN1, ["1780.00", "1271.13"]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["age-range", "decimals-range", "female", "male"],
     "oracle": "contract-example-2",
     "input": B(T(["kod", "sex", "kg", "cm", "age"], ORN2), 0, kadin="female", erkek="male", kilo="kg", boy="cm",
                yas="age", cins="sex", cikti="bmr_kcal"),
     "expected": SONUC(["kod", "sex", "kg", "cm", "age", "bmr_kcal"], EK(ORN2, ["1299", "1199", "1271"]))},
    {"id": "female-rows", "case": "typical", "covers": ["female"], "oracle": "female", "input": _k, "expected": _b},
    {"id": "male-rows", "case": "typical", "covers": ["half-up-tie", "male"], "oracle": "male", "input": _e,
     "expected": _eb},
    # sınırlar
    {"id": "age-range-ends", "case": "boundary", "covers": ["age-range"], "oracle": "age-range", "input": _y,
     "expected": _yb},
    {"id": "age-below-min", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": TEK("70", "175", "17", "K")},
    {"id": "age-above-max", "case": "invalid", "covers": ["age-range"], "oracle": "sozlesme",
     "input": TEK("70", "175", "121", "E")},
    {"id": "age-pattern-32", "case": "boundary", "covers": ["age-pattern-length", "decimal-forms"],
     "oracle": "age-pattern-length", "input": _yd, "expected": _ydb},
    {"id": "age-pattern-33", "case": "invalid", "covers": ["age-pattern-length"], "oracle": "sozlesme",
     "input": TEK("70", "175", "0" * 31 + "18", "E")},
    {"id": "bmr-positive-small", "case": "boundary", "covers": ["bmr-positive", "half-up-tie", "rounded-zero"],
     "oracle": "bmr-positive", "input": _p4, "expected": _p4b},
    {"id": "bmr-exact-zero", "case": "invalid", "covers": ["bmr-positive"], "oracle": "sozlesme",
     "input": B(T(C4, [["80", "180", "30", "E"], ["13.6", "100", "120", "K"]]), 2)},
    {"id": "bmr-just-negative", "case": "invalid", "covers": ["bmr-positive"], "oracle": "sozlesme",
     "input": TEK("13.599999", "100", "120", "K", 4)},
    {"id": "weight-height-tiny", "case": "boundary", "covers": ["weight-height-positive"],
     "oracle": "weight-height-positive", "input": _wh, "expected": _whb},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-height-positive"], "oracle": "sozlesme",
     "input": TEK("0", "175", "30", "E")},
    {"id": "height-negative-zero", "case": "invalid", "covers": ["weight-height-positive"], "oracle": "sozlesme",
     "input": TEK("70", "-0.0", "30", "K")},
    {"id": "decimals-four", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": _d4, "expected": _d4b},
    {"id": "decimals-five", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(C4, IKI), 5)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(C4, IKI), -1)},
    {"id": "decimals-text", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(C4, IKI), "2")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": _fd, "expected": _fdb},
    {"id": "weight-fraction-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK("70.123456789", "175", "35", "E", 4)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": _im, "expected": _imb},
    {"id": "integer-digits-height", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": _ih, "expected": _ihb},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": TEK(N31, "15.12", "18", "E", 0)},
    {"id": "integer-digits-over-weight", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": TEK(ON31, "175", "30", "E", 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C4, []), 1), "expected": SONUC(C4B, [])},
    {"id": "no-rows-space-label", "case": "invalid", "covers": ["label-matching", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C4, []), 1, erkek=" ")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": _h0, "expected": _h0b},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": _n0, "expected": _n0b},
    {"id": "rounded-zero", "case": "edge", "covers": ["bmr-positive", "rounded-zero"], "oracle": "rounded-zero",
     "input": _r, "expected": _rb},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": _bc, "expected": _bcb},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(["kod"] + C4, CIFT), 1),
     "expected": SONUC(["kod"] + C4B, EK(CIFT, ["1780.0", "1780.0"]))},
    {"id": "label-leading-space", "case": "edge", "covers": ["label-matching"], "oracle": "label-matching",
     "input": _l2, "expected": _l2b},
    {"id": "sex-trailing-space", "case": "invalid", "covers": ["label-matching"], "oracle": "sozlesme",
     "input": B(T(C4, [["80", "180", "30", "E"], ["62.4", "165.3", "45", "K "]]), 2)},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(ADLAR, [["80", "180", "30", "E", "x"]]), 2, kilo="kilo ", boy="Boy"),
     "expected": SONUC(ADLAR + ["bmr"], [["80", "180", "30", "E", "x", "1780.00"]])},
    {"id": "name-space-only-column", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T([" ", "boy", "yas", "cinsiyet"], [["80", "180", "30", "E"]]), 2, kilo=" ")},
    {"id": "untouched-columns", "case": "edge", "covers": ["untouched-columns"], "oracle": "untouched-columns",
     "input": B(T(["kilo", "not", "boy", "yas", "cinsiyet"], DOKUNMA), 1),
     "expected": SONUC(["kilo", "not", "boy", "yas", "cinsiyet", "bmr"],
                       EK(DOKUNMA, ["1780.0", "1271.1", "1780.0"]))},
    # önkoşullar ve şema
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": B(T(C4, IKI), 2, cikti="yas")},
    {"id": "age-equals-weight", "case": "invalid", "oracle": "sozlesme", "input": B(T(C4, IKI), 2, yas="kilo")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(C4, IKI), 2), "activity": "1.2"}},
]
