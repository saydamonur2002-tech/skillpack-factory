from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "weight-based-dose"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute single and daily dose per row from body weight in kg and a user-given mg/kg dose, exactly, and "
            "flag rows whose single dose exceeds the given maximum. A calculator only, not medical advice.")
GOVDE = (
    "**Uyarı (bağlayıcı):** Bu beceri bir hesap makinesidir, tıbbi öneri değildir. Kilo başına doz, günlük doz "
    "sayısı ve tek doz üst sınırı hekim reçetesinden ya da ürün etiketinden kullanıcı tarafından satır satır "
    "verilir. Beceri ilaç verisi, ilaç adı, doz tablosu ya da varsayılan doz içermez; eksik değeri tamamlamaz. "
    "Sonucu bir sağlık profesyoneli denetlemelidir.\n\n"
    "Her satırda vücut ağırlığı ile kilo başına dozdan tek dozu ve günlük dozu kesin hesaplar, tek dozu verilen "
    "üst sınırla karşılaştırıp işaretler ve üç yeni sütun olarak tablonun sonuna ekler. Doz kırpılmaz, yalnız "
    "işaretlenir.\n\n"
    "Girdi: `table`, `weight_column`, `dose_per_kg_column`, `doses_per_day_column`, `max_single_column`, "
    "`single_dose_column`, `daily_dose_column`, `flag_column`, `decimals` (0–8 JSON tam sayısı); dokuz alanın "
    "hepsi zorunludur, başka alan yoktur.\n\n"
    "Birimler: kilo kg, kilo başına doz mg/kg, günlük doz sayısı günde kaç kez, üst sınır mg; tek doz mg, günlük "
    "doz mg/gün. Beceri birimi denetleyemez.\n\n"
    "Değerler: kilo w ondalık metin ve 0 < w ≤ 500; kilo başına doz k ondalık metin ve k ≥ 0 (`0`, `-0` "
    "sıfırdır); günlük doz sayısı n tam olarak `1` … `24` metinlerinden biri (desen `^[1-9][0-9]?$`); üst sınır M "
    "ondalık metin ve M > 0. Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç, baştaki "
    "sıfırlar geçerli).\n\n"
    "Hesap (kayan nokta yok): S = w × k; D = S × n (yuvarlanmamış S'den); S > M ise `over`, değilse `ok` "
    "(kesin karşılaştırma, eşitlik `ok`). Yalnız sonda S ve D ayrı ayrı `decimals` basamağına `half_up` (tam "
    "yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); "
    "`-0` ve üslü biçim yazılmaz. Yuvarlanmış tek ya da günlük dozun tam kısmı 32 basamağı aşarsa (≥ 10^32) "
    "girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `single_dose_column`, `daily_dose_column`, "
    "`flag_column`. Satır sayısı ve sırası değişmez; satırlar bağımsızdır. Satırsız tablo: yalnız üç sütun adı "
    "eklenir, alanlar yine denetlenir.\n\n"
    "Önkoşullar: adlar birebir ve harf duyarlı eşlenir; adı geçen dört girdi sütunu tabloda vardır ve birbirinden "
    "farklıdır; üç yeni ad tabloda yoktur ve birbirinden farklıdır; her satır başlık genişliğindedir; adı "
    "geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "weight_column", "dose_per_kg_column", "doses_per_day_column", "max_single_column",
                 "single_dose_column", "daily_dose_column", "flag_column", "decimals"],
    "description": "Tablo, kilo, kilo başına doz, günlük doz sayısı ve tek doz üst sınırı sütunlarının adları, üç "
                   "yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "weight_column": SUTUN_ADI, "dose_per_kg_column": SUTUN_ADI,
        "doses_per_day_column": SUTUN_ADI, "max_single_column": SUTUN_ADI, "single_dose_column": SUTUN_ADI,
        "daily_dose_column": SUTUN_ADI, "flag_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["dose-table", "extra-columns"]
SINIRLAR = ["decimals-range", "doses-per-day-range", "fraction-digits-max", "integer-digits-max", "max-equal",
            "max-positive", "no-rows", "weight-range", "zero-dose"]
UCLAR = ["daily-from-exact-single", "decimal-forms", "duplicate-rows", "half-up-tie", "name-matching", "not-a-tie",
         "rounded-vs-exact-max"]
KAPSAM = {
    "dose-table": "Beş satır, `decimals` 2: `ok` ve `over` karışık; aşan doz kırpılmaz.",
    "extra-columns": "Adı geçmeyen sütunlar (boş, sayı olmayan) denetlenmez ve aynen taşınır; girdi sütunları "
                     "farklı sırada, eşleme addan.",
    "weight-range": "Kilo `0.00000001`, `500` ve `500.00000000` geçerli; `0`, `500.00000001` ve boş hücre "
                    "INVALID_INPUT.",
    "doses-per-day-range": "Günlük sayı `1` ve `24` geçerli; `0`, `25`, `02` ve `2.0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; `-1`, `9` ve satırsızken `true` INVALID_INPUT.",
    "max-equal": "S = M `ok`; S, M'yi 0.00000001 aşınca `over`, 0.00000001 altındayken `ok`.",
    "max-positive": "Üst sınır `0.00000001` geçerli; `0` INVALID_INPUT.",
    "zero-dose": "Kilo başına doz `0`, `-0`, `0.00000000` geçerli ve doz sıfır; `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı tek ve günlük doz geçerli; tek dozda, günlük dozda ya da yuvarlamayla "
                          "10^32'ye ulaşınca INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin çarpılır; kilo hücresinde 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç yeni sütun adı eklenir; `decimals` `true` yine INVALID_INPUT.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: `0.125` → `0.13`, `4.9995` → `5.00`, `0.005` → `0.01`.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan değerler en yakına: `0.12499999` → `0.12`, `0.12500001` → "
                 "`0.13`.",
    "daily-from-exact-single": "Günlük doz yuvarlanmamış S'den: S 2.5, n 3 → `8` (9 değil); S 0.4, n 2 → `1`.",
    "rounded-vs-exact-max": "İşaret kesin değerle: yazılan tek doz sınıra eşit görünse de S > M `over`; "
                            "yazılan sınırın üstünde görünse de S ≤ M `ok`.",
    "decimal-forms": "`007`, `2.50000000`, `0100`, `-0.0`, `18.50`, `000.5`, `04` sayısal değeriyle hesaplanır; "
                     "hücreler olduğu gibi kalır.",
    "duplicate-rows": "Birebir aynı satırlar ve aynı ürün kodu ayrı ayrı hesaplanır; sıra korunur.",
    "name-matching": "Adlar harf duyarlı: tabloda `Kilo` ve `kilo` ayrı; yalnız boşluk ad `\" \"` geçerli; "
                     "tabloda `Tek_doz` varken `tek_doz` yazılabilir; tabloda olmayan `Kilo` adı INVALID_INPUT.",
}
ORNEK_GECERLI = "dose-table"
ORNEK_GECERSIZ = "weight-zero"
OGRETI = ("Tek doz kilo ile kilo başına dozun kesin çarpımıdır; günlük doz yuvarlanmamış tek dozdan hesaplanır ve "
          "üst sınır karşılaştırması kesin değerle yapılır. Yuvarlama yalnız sonda, `half_up` ile bir kez yapılır. "
          "Beceri dozu kırpmaz, yalnız işaretler; tıbbi öneri değildir.")
KAYNAK = ("Tanım: ilaç hesaplarında kilo başına doz (mg/kg), tek doz = kilo × mg/kg, günlük doz = tek doz × günlük "
          "doz sayısı; sözleşmenin kendi sözleriyle, ilaç verisi içermeden. Beklenen sonuçlar beceri koşusundan önce "
          "elle çarpma ve basamak yuvarlamasıyla hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile "
          "kesin çarpım ve yarım farkı karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda S = w × k ve D = S × n kesin ondalık çarpımdır (kesir basamakları toplanır); işaret
kesin S ile kesin M karşılaştırılarak (S > M → `over`, değilse `ok`) bulunur; yalnız sonda S ve D ayrı ayrı
`decimals` basamağına yuvarlanır: kesilen kısım yarıdan büyük ya da yarıya eşitse son basamak bir artar (`half_up`,
değerler ≥ 0). Sonuçlar tam `decimals` kesir basamağıyla yazılır. Yeni sütunlar en sona `single_dose_column`,
`daily_dose_column`, `flag_column` sırasıyla eklenir; girdi hücreleri değişmez.

N = 99999999999999999999999999999999 (32 dokuz). H = 49999999999999999999999999999999 (4 ve 31 dokuz),
H + 1 = 50000000000000000000000000000000 (5 ve 31 sıfır).

Notlar:
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazılır, `2.0` orada `2`
  olur ve girdi geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız burada not edilir.
- Sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı (aşağıda).

Sözleşmenin sessiz kaldığı noktalar (vektör yok):
- Hücre sonunda satır sonu (`"20\\n"`): sözleşme "başı/sonu boşluklu" hücreyi örnekle (`" 20"`) geçersiz sayar ama
  boşluk dışı beyaz karakterleri (satır sonu, sekme) açıkça saymaz; `$` çapasının satır sonundan önce eşleşip
  eşleşmediği de söylenmez.
- Üst sınır M ve kilo başına doz k için desenin 32 tam basamağından başka üst sınır yoktur; çok büyük M ile çok
  küçük S birlikte ayrıca bir kural doğurmaz.
- Birden çok hata aynı girdide olduğunda hangisinin önce denetlendiği söylenmez; hepsi aynı INVALID_INPUT
  zarfını verdiğinden çıktıda fark yoktur.

## dose-table
decimals 2.
A-1: 10 × 5 = 50 → 50.00; D = 50 × 3 = 150 → 150.00; 50 ≤ 60 → ok.
A-2: 42.5 × 4 = 170 → 170.00; D = 340 → 340.00; 170 > 150 → over (170'e yazılır, 150'ye kırpılmaz).
A-3: 8.2 × 12.5 = 102.5 → 102.50; D = 102.5 × 4 = 410 → 410.00; 102.5 > 100 → over.
A-4: 65 × 1.25 = 81.25 → 81.25; D = 81.25 × 1 = 81.25 → 81.25; 81.25 ≤ 100 → ok.
A-5: 3.7 × 2.1 = 7.77 → 7.77; D = 7.77 × 6 = 46.62 → 46.62; 7.77 ≤ 10 → ok.

## extra-columns
Sütunlar `kod, doz, not, sinir, kg, kez, tarih`; kilo `kg`, doz `doz`, sayı `kez`, sınır `sinir`; decimals 1.
`not` (`abc`, boş, `?`) ve `tarih` (`-`, `x`, boş) denetlenmez, aynen taşınır.
B-1: 25 × 20 = 500 → 500.0; D = 500 × 2 = 1000 → 1000.0; 500 > 400 → over.
B-2: 12.3 × 10 = 123 → 123.0; D = 369 → 369.0; 123 ≤ 150 → ok.
B-3: 7 × 0.7 = 4.9 → 4.9; D = 4.9 × 4 = 19.6 → 19.6; 4.9 ≤ 6 → ok.

## weight-range
decimals 8.
w 0.00000001, k 1, n 1, M 1: S = 0.00000001 → 0.00000001; D = 0.00000001; ok.
w 500, k 2, n 1, M 1000: S = 1000 → 1000.00000000; D = 1000.00000000; S = M → ok.
w 500.00000000 (= 500, sınırın içi), k 0.5, n 2, M 250: S = 250 → 250.00000000; D = 500 → 500.00000000; S = M → ok.
Geçersiz (her biri ikinci satırda, ilk satır geçerli): w `0`; w `500.00000001`; w boş `""`.

## doses-per-day-range
decimals 0.
w 4, k 2.5, n 24, M 10: S = 10 → 10; D = 240 → 240; S = M → ok.
w 3, k 3, n 1, M 8: S = 9 → 9; D = 9 → 9; 9 > 8 → over.
Geçersiz: n `0`, `25`, `02`, `2.0`.

## decimals-range
decimals 0 doses-per-day-range bölümünde (nokta yazılmaz), decimals 8 weight-range ve fraction-digits-max
bölümlerinde. decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT. Satırsız tabloda decimals `true` → INVALID_INPUT.

## max-equal
decimals 2.
w 20, k 12.5, n 4, M 250: S = 250 → 250.00; D = 1000 → 1000.00; S = M → ok.
w 1, k 10.00000001, n 1, M 10: S = 10.00000001 → 10.00 (kesilen 0.00000001 < 0.005); D = 10.00; S > M → over.
w 1, k 9.99999999, n 3, M 10: S = 9.99999999 → 10.00 (kesilen 0.00999999 ≥ 0.005, artar); D = 29.99999997 → 30.00;
S < M → ok.

## max-positive
decimals 0.
w 0.00000001, k 1, n 1, M 0.00000001: S = 0.00000001 → 0; D → 0; S = M → ok.
w 1, k 1, n 1, M 0.00000001: S = 1 → 1; D = 1 → 1; 1 > 0.00000001 → over.
Geçersiz: M `0`.

## zero-dose
decimals 2.
w 70, k 0, n 3, M 1: S = 0 → 0.00; D = 0 → 0.00; ok.
w 70, k -0, n 2, M 1: S = 0 → 0.00 (`-0.00` değil); D → 0.00; ok. Hücre `-0` olduğu gibi kalır.
w 70, k 0.00000000, n 24, M 0.00000001: S = 0 → 0.00; D → 0.00; 0 ≤ 0.00000001 → ok.
Geçersiz: k `-0.00000001`.

## integer-digits-max
decimals 0.
w 1, k N, n 1, M N: S = N → N; D = N → N; S = M → ok.
w 1, k H.5, n 2, M 1: S = H.5 → half_up → H + 1 (32 basamak, sınırın içi); D = 2 × H.5 = 2H + 1 = N (kesin, 32 basamak);
H.5 > 1 → over.
w 1, k N.4, n 1, M N: S = N.4 → N (0.4 < 0.5); D = N.4 → N; N.4 > N → over (yazılan S = M görünür).
Geçersiz: w 500, k N → S = 500N ≈ 5 × 10^34; w 1, k N, n 2 → S = N sığar, D = 2N ≈ 2 × 10^32 sığmaz;
w 1, k N.5, n 1, decimals 0 → S = N.5 → half_up → 10^32 (33 basamak).

## fraction-digits-max
decimals 8.
w 0.12345678, k 1.00000001, n 1, M 1: S = 0.12345678 + 0.0000000012345678 = 0.1234567812345678 → 9. basamak 1 →
0.12345678; D aynı → 0.12345678; ok.
w 0.00000001, k 0.00000001, n 24, M 0.00000001: S = 0.0000000000000001 → 0.00000000; D = 0.0000000000000024 →
0.00000000; S < M → ok.
Geçersiz: kilo `1.000000001` (9 kesir basamağı).

## no-rows
Sütunlar `urun, kilo, mgkg, gunluk, ust`, rows [] → sütunlar + `tek_doz, gunluk_doz, isaret`, rows [].
Satırsızken decimals `true` → INVALID_INPUT.

## half-up-tie
decimals 2.
w 0.5, k 0.25, n 3, M 1: S = 0.125 → 0.13; D = 0.375 → 0.38; ok.
w 3.333, k 1.5, n 1, M 10: S = 4.9995 → 5.00; D = 4.9995 → 5.00; ok.
w 1, k 0.005, n 2, M 1: S = 0.005 → 0.01; D = 0.01 → 0.01; ok.
w 2.5, k 0.01, n 1, M 1: S = 0.025 → 0.03; D → 0.03; ok.

## not-a-tie
decimals 2.
w 1, k 0.12499999, n 1, M 1: S = 0.12499999 → 0.12; D → 0.12; ok.
w 1, k 0.12500001, n 1, M 1: S = 0.12500001 → 0.13; D → 0.13; ok.
w 3, k 0.33333333, n 3, M 1: S = 0.99999999 → 1.00; D = 2.99999997 → 3.00; 0.99999999 ≤ 1 → ok.
w 0.3, k 0.0149, n 1, M 1: S = 0.00447 → 0.00; D → 0.00; ok.

## daily-from-exact-single
decimals 0.
w 2.5, k 1, n 3, M 3: S = 2.5 → 3 (tam yarı); D = 7.5 → 8 (yuvarlanmış 3 × 3 = 9 değil); ok.
w 1, k 1.4, n 3, M 2: S = 1.4 → 1; D = 4.2 → 4 (1 × 3 = 3 değil); ok.
w 1, k 0.4, n 2, M 1: S = 0.4 → 0; D = 0.8 → 1 (0 × 2 = 0 değil); ok.

## rounded-vs-exact-max
decimals 0.
w 500, k 0.0101, n 2, M 5: S = 5.05 → 5; D = 10.1 → 10; 5.05 > 5 → over.
w 1, k 9.999, n 1, M 9.9995: S = 9.999 → 10; D → 10; 9.999 ≤ 9.9995 → ok (yazılan 10 sınırın üstünde görünür).
w 6.25, k 0.33, n 3, M 2: S = 2.0625 → 2; D = 6.1875 → 6; 2.0625 > 2 → over.

## decimal-forms
decimals 1.
w `007` = 7, k `2.50000000` = 2.5, n 2, M `0100` = 100: S = 17.5 → 17.5; D = 35 → 35.0; ok.
w `18.50` = 18.5, k `-0.0` = 0, n 3, M `0.5`: S = 0 → 0.0; D → 0.0; ok.
w `000.5` = 0.5, k `04` = 4, n 1, M 2: S = 2 → 2.0; D → 2.0; S = M → ok.
Hücreler olduğu gibi kalır.

## duplicate-rows
decimals 0.
U-1 (iki kez, birebir aynı): 20 × 2 = 40 → 40; D = 80 → 80; 40 ≤ 50 → ok (her biri).
U-1 (üçüncü, aynı kod): 30 × 2 = 60 → 60; D = 120 → 120; 60 > 50 → over.

## name-matching
Sütunlar `Kilo, kilo, " ", Tek_doz, kez, sinir`; kilo `kilo` (küçük harf), doz `" "`, sayı `kez`, sınır `sinir`;
yeni adlar `tek_doz`, `Gunluk`, `durum`; decimals 0. `Kilo` ve `Tek_doz` denetlenmez.
Satır 1: 10 × 3 = 30 → 30; D = 60 → 60; 30 > 25 → over.
Satır 2: 4.5 × 2 = 9 → 9; D = 27 → 27; S = M → ok.
Geçersiz: `weight_column` `Kilo` olan tabloda `KILO` aranır, yok → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
YENI = ["tek_doz", "gunluk_doz", "isaret"]


def B(tablo, ondalik, w="kilo", k="mgkg", n="gunluk", m="ust", tek="tek_doz", gun="gunluk_doz", isaret="isaret"):
    return {"table": tablo, "weight_column": w, "dose_per_kg_column": k, "doses_per_day_column": n,
            "max_single_column": m, "single_dose_column": tek, "daily_dose_column": gun, "flag_column": isaret,
            "decimals": ondalik}


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + r for s, r in zip(satirlar, sonuclar)]  # noqa: E731
DORT = ["kilo", "mgkg", "gunluk", "ust"]
BES = ["urun", "kilo", "mgkg", "gunluk", "ust"]
N = "9" * 32
H = "4" + "9" * 31
H1 = "5" + "0" * 31
IYI = ["U-1", "20", "2", "2", "50"]
BOZUK = lambda satir: B(T(BES, [IYI, satir]), 2)  # noqa: E731

DOZ = [["A-1", "10", "5", "3", "60"], ["A-2", "42.5", "4", "2", "150"], ["A-3", "8.2", "12.5", "4", "100"],
       ["A-4", "65", "1.25", "1", "100"], ["A-5", "3.7", "2.1", "6", "10"]]
EKSUT = ["kod", "doz", "not", "sinir", "kg", "kez", "tarih"]
EKSAT = [["B-1", "20", "abc", "400", "25", "2", "-"], ["B-2", "10", "", "150", "12.3", "3", "x"],
         ["B-3", "0.7", "?", "6", "7", "4", ""]]
KILO = [["0.00000001", "1", "1", "1"], ["500", "2", "1", "1000"], ["500.00000000", "0.5", "2", "250"]]
SAYI = [["4", "2.5", "24", "10"], ["3", "3", "1", "8"]]
ESIT = [["20", "12.5", "4", "250"], ["1", "10.00000001", "1", "10"], ["1", "9.99999999", "3", "10"]]
POZ = [["0.00000001", "1", "1", "0.00000001"], ["1", "1", "1", "0.00000001"]]
SIFIR = [["70", "0", "3", "1"], ["70", "-0", "2", "1"], ["70", "0.00000000", "24", "0.00000001"]]
TAM = [["1", N, "1", N], ["1", H + ".5", "2", "1"], ["1", N + ".4", "1", N]]
KESIR = [["0.12345678", "1.00000001", "1", "1"], ["0.00000001", "0.00000001", "24", "0.00000001"]]
YARI = [["0.5", "0.25", "3", "1"], ["3.333", "1.5", "1", "10"], ["1", "0.005", "2", "1"], ["2.5", "0.01", "1", "1"]]
YAKIN = [["1", "0.12499999", "1", "1"], ["1", "0.12500001", "1", "1"], ["3", "0.33333333", "3", "1"],
         ["0.3", "0.0149", "1", "1"]]
GUNLUK = [["2.5", "1", "3", "3"], ["1", "1.4", "3", "2"], ["1", "0.4", "2", "1"]]
KESIN = [["500", "0.0101", "2", "5"], ["1", "9.999", "1", "9.9995"], ["6.25", "0.33", "3", "2"]]
BICIM = [["007", "2.50000000", "2", "0100"], ["18.50", "-0.0", "3", "0.5"], ["000.5", "04", "1", "2"]]
AYNI = [["U-1", "20", "2", "2", "50"], ["U-1", "20", "2", "2", "50"], ["U-1", "30", "2", "2", "50"]]
ADSUT = ["Kilo", "kilo", " ", "Tek_doz", "kez", "sinir"]
ADSAT = [["abc", "10", "3", "x", "2", "25"], ["", "4.5", "2", "", "3", "9"]]

VEKTORLER = [
    {"id": "dose-table", "case": "typical", "covers": ["dose-table"], "oracle": "dose-table",
     "input": B(T(BES, DOZ), 2),
     "expected": SONUC(BES + YENI, EK(DOZ, [["50.00", "150.00", "ok"], ["170.00", "340.00", "over"],
                                            ["102.50", "410.00", "over"], ["81.25", "81.25", "ok"],
                                            ["7.77", "46.62", "ok"]]))},
    {"id": "extra-columns", "case": "typical", "covers": ["extra-columns"], "oracle": "extra-columns",
     "input": B(T(EKSUT, EKSAT), 1, "kg", "doz", "kez", "sinir", "tek", "gunluk", "durum"),
     "expected": SONUC(EKSUT + ["tek", "gunluk", "durum"],
                       EK(EKSAT, [["500.0", "1000.0", "over"], ["123.0", "369.0", "ok"], ["4.9", "19.6", "ok"]]))},
    # sınırlar
    {"id": "weight-range-edges", "case": "boundary", "covers": ["decimals-range", "weight-range"],
     "oracle": "weight-range", "input": B(T(DORT, KILO), 8),
     "expected": SONUC(DORT + YENI, EK(KILO, [["0.00000001", "0.00000001", "ok"],
                                              ["1000.00000000", "1000.00000000", "ok"],
                                              ["250.00000000", "500.00000000", "ok"]]))},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "0", "2", "2", "50"])},
    {"id": "weight-over", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "500.00000001", "1", "1", "1000"])},
    {"id": "weight-empty", "case": "invalid", "covers": ["weight-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "", "2", "2", "50"])},
    {"id": "per-day-edges", "case": "boundary", "covers": ["decimals-range", "doses-per-day-range"],
     "oracle": "doses-per-day-range", "input": B(T(DORT, SAYI), 0),
     "expected": SONUC(DORT + YENI, EK(SAYI, [["10", "240", "ok"], ["9", "9", "over"]]))},
    {"id": "per-day-zero", "case": "invalid", "covers": ["doses-per-day-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "2", "0", "50"])},
    {"id": "per-day-25", "case": "invalid", "covers": ["doses-per-day-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "2", "25", "50"])},
    {"id": "per-day-leading-zero", "case": "invalid", "covers": ["doses-per-day-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "2", "02", "50"])},
    {"id": "per-day-decimal", "case": "invalid", "covers": ["doses-per-day-range"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "2", "2.0", "50"])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(BES, [IYI]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(BES, [IYI]), -1)},
    {"id": "max-equal", "case": "boundary", "covers": ["max-equal"], "oracle": "max-equal",
     "input": B(T(DORT, ESIT), 2),
     "expected": SONUC(DORT + YENI, EK(ESIT, [["250.00", "1000.00", "ok"], ["10.00", "10.00", "over"],
                                              ["10.00", "30.00", "ok"]]))},
    {"id": "max-positive", "case": "boundary", "covers": ["max-positive"], "oracle": "max-positive",
     "input": B(T(DORT, POZ), 0),
     "expected": SONUC(DORT + YENI, EK(POZ, [["0", "0", "ok"], ["1", "1", "over"]]))},
    {"id": "max-zero", "case": "invalid", "covers": ["max-positive"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "2", "2", "0"])},
    {"id": "zero-dose", "case": "boundary", "covers": ["zero-dose"], "oracle": "zero-dose",
     "input": B(T(DORT, SIFIR), 2),
     "expected": SONUC(DORT + YENI, EK(SIFIR, [["0.00", "0.00", "ok"]] * 3))},
    {"id": "dose-negative", "case": "invalid", "covers": ["zero-dose"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "-0.00000001", "2", "50"])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(DORT, TAM), 0),
     "expected": SONUC(DORT + YENI, EK(TAM, [[N, N, "ok"], [H1, N, "over"], [N, N, "over"]]))},
    {"id": "single-over-32", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "500", N, "1", N])},
    {"id": "daily-over-32", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "1", N, "2", N])},
    {"id": "rounding-to-10e32", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(BES, [IYI, ["U-2", "1", N + ".5", "1", N]]), 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(DORT, KESIR), 8),
     "expected": SONUC(DORT + YENI, EK(KESIR, [["0.12345678", "0.12345678", "ok"],
                                               ["0.00000000", "0.00000000", "ok"]]))},
    {"id": "weight-nine-fraction", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": BOZUK(["U-2", "1.000000001", "2", "2", "50"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(BES, []), 2), "expected": SONUC(BES + YENI, [])},
    {"id": "no-rows-decimals-true", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(BES, []), True)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(DORT, YARI), 2),
     "expected": SONUC(DORT + YENI, EK(YARI, [["0.13", "0.38", "ok"], ["5.00", "5.00", "ok"],
                                              ["0.01", "0.01", "ok"], ["0.03", "0.03", "ok"]]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(DORT, YAKIN), 2),
     "expected": SONUC(DORT + YENI, EK(YAKIN, [["0.12", "0.12", "ok"], ["0.13", "0.13", "ok"],
                                               ["1.00", "3.00", "ok"], ["0.00", "0.00", "ok"]]))},
    {"id": "daily-from-exact-single", "case": "edge", "covers": ["daily-from-exact-single", "half-up-tie"],
     "oracle": "daily-from-exact-single", "input": B(T(DORT, GUNLUK), 0),
     "expected": SONUC(DORT + YENI, EK(GUNLUK, [["3", "8", "ok"], ["1", "4", "ok"], ["0", "1", "ok"]]))},
    {"id": "rounded-vs-exact-max", "case": "edge", "covers": ["rounded-vs-exact-max"],
     "oracle": "rounded-vs-exact-max", "input": B(T(DORT, KESIN), 0),
     "expected": SONUC(DORT + YENI, EK(KESIN, [["5", "10", "over"], ["10", "10", "ok"], ["2", "6", "over"]]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(DORT, BICIM), 1),
     "expected": SONUC(DORT + YENI, EK(BICIM, [["17.5", "35.0", "ok"], ["0.0", "0.0", "ok"], ["2.0", "2.0", "ok"]]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": B(T(BES, AYNI), 0),
     "expected": SONUC(BES + YENI, EK(AYNI, [["40", "80", "ok"], ["40", "80", "ok"], ["60", "120", "over"]]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(ADSUT, ADSAT), 0, "kilo", " ", "kez", "sinir", "tek_doz", "Gunluk", "durum"),
     "expected": SONUC(ADSUT + ["tek_doz", "Gunluk", "durum"], EK(ADSAT, [["30", "60", "over"], ["9", "27", "ok"]]))},
    # önkoşullar ve şema
    {"id": "name-case-mismatch", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T(ADSUT, ADSAT), 0, "KILO", " ", "kez", "sinir", "tek_doz", "Gunluk", "durum")},
    {"id": "same-input-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(BES, [IYI]), 2, k="kilo")},
    {"id": "new-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(BES, [IYI]), 2, tek="kilo")},
    {"id": "new-columns-equal", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(BES, [IYI]), 2, isaret="gunluk_doz")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": BOZUK(["U-2", "20", "2", "2"])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(BES, [IYI]), 2), "clip": True}},
    {"id": "missing-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": {a: d for a, d in B(T(BES, [IYI]), 2).items() if a != "decimals"}},
]
