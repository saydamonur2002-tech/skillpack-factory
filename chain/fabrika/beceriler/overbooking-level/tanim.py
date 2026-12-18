from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "overbooking-level"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute expected empty rooms, expected denied guests and expected cost for every overbooking level "
            "0..max from an empirical no-show distribution, exactly, and flag the cheapest level in a new table.")
GOVDE = (
    "Geçmiş günlerin gelmeyen (no-show) sayılarından kurulan eşit ağırlıklı ampirik dağılım ve iki birim "
    "maliyetle, 0'dan `max_overbook`'a kadar her fazla rezervasyon sayısı b için beklenen boş oda, beklenen geri "
    "çevrilen misafir ve beklenen maliyeti hesaplar; beklenen maliyeti en küçük b'yi işaretler. Model: tek "
    "dönemli statik fazla rezervasyon (newsvendor biçimi). Çıktı modelin aritmetik sonucudur; ticari karar ya da "
    "tavsiye değildir.\n\n"
    "Girdi: `table`, `no_show_column`, `empty_room_cost`, `denied_guest_cost` (ondalık metin), `max_overbook` "
    "(0–1000), `decimals` (0–8), `output_columns` (tam olarak `overbook`, `expected_empty_rooms`, "
    "`expected_denied_guests`, `expected_cost`, `best`) ve `flag_labels` (tam olarak `best`, `other`); sekizi de "
    "zorunlu, başka alan yoktur.\n\n"
    "- Her satır bir gündür; m satır varsa her gün 1/m ağırlık alır. Aynı içerikli satırlar ayrı gözlemdir.\n"
    "- E_bos(b) = (1/m) Σ max(Ni − b, 0); E_geri(b) = (1/m) Σ max(b − Ni, 0); "
    "C(b) = boş oda maliyeti × E_bos(b) + geri çevirme maliyeti × E_geri(b).\n"
    "- En iyi b kesin C(b) değeri en küçük olandır; eşitlikte en küçük b. Karşılaştırma kesin kesirle yapılır.\n"
    "- Üç değer kendi kesin değerinden ayrı ayrı `decimals` basamağına `half_up` yuvarlanır ve tam o kadar kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok); C yuvarlanmış E'lerden yeniden hesaplanmaz. `overbook` "
    "sütunu b'yi ondalıksız tam sayı metni olarak yazar.\n"
    "- Çıktı yeni ortak tablodur: sütunlar `output_columns` sırasıyla (overbook, expected_empty_rooms, "
    "expected_denied_guests, expected_cost, best), satırlar b = 0…`max_overbook` artan; en iyi satıra "
    "`flag_labels.best`, diğerlerine `flag_labels.other` birebir yazılır.\n\n"
    "Önkoşullar: tablo en az bir satır taşır; `no_show_column` tabloda birebir (harf duyarlı, kırpmasız) bulunur; "
    "gelmeyen hücresi `^[0-9]{1,32}$` (baştaki sıfır kabul, boşluk, işaret, nokta yok); maliyetler "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` desenine uyar ve > 0; çıktı sütun adları ve etiketler boş değil, yalnız "
    "boşluktan (U+0020, U+0009, U+000A, U+000D) oluşmaz ve kendi aralarında birbirinden farklıdır. Adı geçmeyen "
    "sütunlar denetlenmez ve çıktıya taşınmaz. Yuvarlanmış herhangi bir değerin tam kısmı 32 basamağı aşarsa "
    "bütün girdi geçersizdir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
_CIKTI_ADLARI = ["overbook", "expected_empty_rooms", "expected_denied_guests", "expected_cost", "best"]
_ETIKET = {"type": "string", "minLength": 1}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "no_show_column", "empty_room_cost", "denied_guest_cost", "max_overbook", "decimals",
                 "output_columns", "flag_labels"],
    "description": "Gün tablosu, gelmeyen sütununun adı, iki birim maliyet, en büyük fazla rezervasyon, kesir "
                   "basamağı, beş çıktı sütununun adı ve iki işaret etiketi.",
    "properties": {
        "table": TABLO, "no_show_column": SUTUN_ADI,
        "empty_room_cost": _ONDALIK, "denied_guest_cost": _ONDALIK,
        "max_overbook": {"type": "integer", "minimum": 0, "maximum": 1000},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "output_columns": {"type": "object", "additionalProperties": False, "required": _CIKTI_ADLARI,
                           "properties": {ad: SUTUN_ADI for ad in _CIKTI_ADLARI}},
        "flag_labels": {"type": "object", "additionalProperties": False, "required": ["best", "other"],
                        "properties": {"best": _ETIKET, "other": _ETIKET}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["best-at-max-overbook", "best-at-zero", "interior-best"]
SINIRLAR = ["cost-digits", "decimals-range", "integer-digits-max", "max-overbook-range", "no-show-digits",
            "positive-costs", "rows-required"]
UCLAR = ["duplicate-rows", "exact-comparison", "exact-names", "half-up-tie", "independent-rounding",
         "leading-zeros", "no-show-above-max", "tie-smallest-b", "unchecked-columns"]
KAPSAM = {
    "interior-best": "En iyi b aday aralığının içinde: sözleşme Örnek 4 (5 gün, ondalıklı maliyet) ve 8 günlük "
                     "dağılım (en iyi b = 3).",
    "best-at-zero": "Boş oda maliyeti geri çevirmeye göre düşük: en iyi b = 0 (sözleşme Örnek 1); "
                    "`max_overbook` 0 iken tek satır en iyidir.",
    "best-at-max-overbook": "C aday aralığında hep azalır: en iyi b = `max_overbook` (Örnek 3 ve b = 1000).",
    "max-overbook-range": "`max_overbook` 0 (1 satır) ve 1000 (1001 satır) geçerli; -1 ve 1001 INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "positive-costs": "İki maliyet de 0.00000001 geçerli; `0` ve `-0` INVALID_INPUT.",
    "cost-digits": "32 tam ve 8 kesir basamaklı maliyet geçerli; 33 tam ya da 9 kesir basamağı INVALID_INPUT.",
    "no-show-digits": "32 basamaklı gelmeyen sayısı geçerli; 33 basamak INVALID_INPUT.",
    "integer-digits-max": "Yuvarlanmış tam kısmı 32 basamaklı maliyet geçerli; yuvarlamayla 10^32'ye çıkan ya da "
                          "en iyi olmayan bir satırda 10^32'ye ulaşan maliyet bütün girdiyi INVALID_INPUT yapar.",
    "rows-required": "Tek satırlı tablo geçerli; satırsız tablo INVALID_INPUT.",
    "tie-smallest-b": "Kesin C değeri eşit adaylardan en küçük b işaretlenir (sözleşme Örnek 2; bütün adaylar eşit).",
    "exact-comparison": "Yuvarlanmış C'leri aynı yazılan iki adaydan kesin değeri küçük olan seçilir.",
    "independent-rounding": "C kesin değerden yuvarlanır; yuvarlanmış E_bos ve E_geri'den yeniden hesaplanmaz.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 1.625 → 1.63, 0.125 → 0.13, 2.125 → 2.13, 0.5 → 1.",
    "leading-zeros": "`007`, `00`, `0003` gelmeyen ve `080.50`, `0240` maliyet sayısal değeriyle okunur.",
    "duplicate-rows": "Aynı içerikli ve aynı gün kimlikli iki satır iki ayrı gözlemdir (her biri 1/m).",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `-1` hücreler denetlenmez; çıktı adıyla aynı adlı "
                         "girdi sütunu sorun değildir.",
    "exact-names": "`b`, ` b`, `B`, `b ` ve U+00A0 ayrı adlardır; etiketler ` X ` ve `x` birebir yazılır; "
                   "`Gelmeyen` ile `gelmeyen` sütunlarından birebir eşleşen seçilir.",
    "no-show-above-max": "`max_overbook`'tan büyük gelmeyen sayısı geçerlidir.",
}
ORNEK_GECERLI = "interior-best"
ORNEK_GECERSIZ = "no-rows"
OGRETI = ("Her geçmiş gün 1/m ağırlıklı bir gözlemdir. Her aday b için beklenen boş oda ve beklenen geri çevrilen "
          "misafir kesin kesirle bulunur, maliyet bu kesin değerlerden hesaplanır. En iyi b kesin maliyeti en küçük "
          "olandır; eşitlikte en küçük b. Yuvarlama yalnız yazımda, her değer için ayrı ayrı yapılır. Kritik oran "
          "kuralı (F(b) ≥ r koşulunu sağlayan en küçük b, `max_overbook` ile sınırlı) aynı b'yi verir ve çapraz "
          "denetimdir.")
KAYNAK = ("Model: gelir yönetiminde yaygın tek dönemli statik fazla rezervasyon modeli (newsvendor biçimi; "
          "Beckmann 1958, Econometrica — atıf sözleşmeden, doğrulanmadı); beklenen değer tanımı temel olasılık "
          "hesabıdır. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı, her vektörde kritik oran kuralıyla "
          "çapraz denetlendi ve yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

N32 = "3" + "0" * 31              # 3·10^31, 32 basamak
N32_EKSI1 = "2" + "9" * 31        # 3·10^31 − 1
N33 = "3" + "0" * 32              # 3·10^32, 33 basamak
D32 = "9" * 32                    # 10^32 − 1
BES32 = "5" + "0" * 31            # 5·10^31
ALTI32 = "6" + "0" * 31           # 6·10^31

BEKLENEN_MD = f"""# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her vektörde m satır sayısı, N gelmeyen sayıları, e boş oda maliyeti, d geri çevirme maliyeti.
E_bos(b) = Σ max(N − b, 0) / m, E_geri(b) = Σ max(b − N, 0) / m, C(b) = e × E_bos(b) + d × E_geri(b), hepsi kesin
kesir. Her değer ayrı ayrı `half_up` yuvarlanır. En iyi b kesin C'si en küçük olan, eşitlikte en küçük b.
Çapraz denetim: r = e / (e + d), F(k) = P(N ≤ k); en iyi b = min(F(b) ≥ r olan en küçük b, max_overbook).
Ayrıca E_bos(b) − E_geri(b) = ortalama N − b özdeşliğiyle her satır denetlendi.

Aksi yazılmadıkça `output_columns` = b, bos_oda, geri_cevrilen, maliyet, en_iyi; `flag_labels` = `EN IYI`, `-`.

Varsayımlar ve notlar (sözleşmenin açık söylediklerinin dışında hiçbir kural eklenmedi):
- Sonuç `{{"table": {{...}}}}` biçimindedir (sözleşmenin Çıktı bölümü).
- `max_overbook` ve `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazılır,
  `2.0` orada `2` olur ve girdi geçerli hâle gelir. Sözleşmedeki "`2.0` geçersiz" maddesi bu yüzden vektörle
  sınanmaz.
- Büyük sayı sınırları 3·10^31, 5·10^31, 6·10^31, 10^32 − 1 gibi değerlerle sınandı.

## interior-best
Sözleşme Örnek 4 (girdi ve sonuç yeniden hesaplandı). m = 5, N = 2, 0, 4, 1, 1; e = 132.6, d = 210, decimals 2.
`not` sütunundaki boş hücreler denetlenmez.
b0: E_bos 8/5 = 1.6, E_geri 0, C = 132.6 × 1.6 = 212.16.
b1: E_bos 4/5, E_geri 1/5; C = 106.08 + 42 = 148.08.
b2: E_bos 2/5, E_geri 4/5; C = 53.04 + 168 = 221.04.
b3: E_bos 1/5, E_geri 8/5; C = 26.52 + 336 = 362.52. En iyi b1.
r = 132.6 / 342.6 ≈ 0.387; F(0) = 0.2 < r, F(1) = 0.6 ≥ r → 1.

## interior-best-eight-days
m = 8, N = 3, 5, 2, 4, 6, 1, 4, 3 (sıralı 1, 2, 3, 3, 4, 4, 5, 6; toplam 28); e = 150, d = 350, max 6, decimals 2.
b0: 28/8 = 3.5; 0; C = 525.
b1: 20/8 = 2.5; 0; C = 375.
b2: 13/8 = 1.625 → 1.63 (tam yarı, yukarı); 1/8 = 0.125 → 0.13; C = (1950 + 350)/8 = 287.5.
b3: 7/8 = 0.875 → 0.88; 3/8 = 0.375 → 0.38; C = (1050 + 1050)/8 = 262.5.
b4: 3/8 → 0.38; 7/8 → 0.88; C = (450 + 2450)/8 = 362.5.
b5: 1/8 → 0.13; 13/8 → 1.63; C = (150 + 4550)/8 = 587.5.
b6: 0; 20/8 = 2.5; C = 875. En iyi b3.
r = 150/500 = 0.3; F(2) = 2/8 < 0.3, F(3) = 4/8 ≥ 0.3 → 3.

## best-at-zero
Sözleşme Örnek 1 (yeniden hesaplandı). m = 3, N = 0, 1, 3; e = 80, d = 240, max 2, decimals 2.
b0: E_bos 4/3 → 1.33; 0; C = 320/3 = 106.666… → 106.67.
b1: 2/3 → 0.67; 1/3 → 0.33; C = 160/3 + 80 = 400/3 → 133.33.
b2: 1/3 → 0.33; 3/3 = 1 → 1.00; C = 80/3 + 240 = 800/3 → 266.67. En iyi b0.
r = 1/4; F(0) = 1/3 ≥ 1/4 → 0.

## best-at-max-overbook
Sözleşme Örnek 3 (yeniden hesaplandı). m = 3, N = 2, 3, 4 (hepsi max 2'den büyük ya da eşit); e = 300, d = 100,
decimals 1. b0: 3, 0, 900. b1: 2, 0, 600. b2: 1, 0, 300. En iyi b2.
r = 3/4; F(2) = 1/3, F(3) = 2/3, F(4) = 1 → sınırsız 4, min(4, 2) = 2.

## max-overbook-zero
m = 2, N = 2, 5; e = d = 10; max 0; decimals 1. Tek satır b0: E_bos 7/2 = 3.5, E_geri 0, C = 35 → `3.5`, `0.0`,
`35.0`, en iyi.

## max-overbook-thousand
m = 1, N = 1000; e = 1, d = 3; max 1000; decimals 0. b ≤ 1000 için E_bos = 1000 − b, E_geri = 0,
C = 1000 − b. 1001 satır: b, 1000 − b, 0, 1000 − b. C kesin azalır; en iyi b = 1000 (C = 0), son satır.
r = 1/4; F(k) = 0 (k < 1000), F(1000) = 1 → 1000.
max 1001 ve -1 → INVALID_INPUT.

## decimals-eight
m = 3, N = 1, 0, 0; e = 1, d = 2; max 1; decimals 8.
b0: E_bos 1/3 → 0.33333333; 0 → 0.00000000; C = 1/3 → 0.33333333.
b1: 0; E_geri 2/3 = 0.666666666… → 0.66666667; C = 4/3 → 1.33333333. En iyi b0.
r = 1/3; F(0) = 2/3 ≥ 1/3 → 0. decimals 9 ve -1 → INVALID_INPUT.

## tiny-costs
m = 2, N = 2, 0; e = d = 0.00000001; max 2; decimals 8.
b0: E_bos 1, E_geri 0, C = 0.00000001. b1: 1/2, 1/2, C = 0.00000001 × 1 = 0.00000001.
b2: 0, 1, C = 0.00000001. Üç kesin C eşit → en küçük b0.
r = 1/2; F(0) = 1/2 ≥ 1/2 → 0. Maliyet `0` (d) ve `-0` (e) → INVALID_INPUT.

## cost-max-digits
m = 2, N = 1, 0; e = {N32}.00000001 (32 tam ve 8 kesir basamağı, 3·10^31 + 10^-8); d = {ALTI32} (6·10^31);
max 1; decimals 8.
b0: E_bos 1/2 → `0.50000000`; E_geri 0; C = e/2 = 1.5·10^31 + 0.000000005 → 9. basamakta tam yarı, half_up →
`15{"0" * 30}.00000001` (tam kısım 32 basamak).
b1: E_bos 0; E_geri 1/2 → `0.50000000`; C = d/2 = 3·10^31 → `{N32}.00000000`. En iyi b0 (1.5·10^31 + 10^-8 < 3·10^31).
r = e/(e + d) ≈ 1/3; F(0) = 1/2 ≥ r → 0.
e 33 tam basamak ({N33}) ve 9 kesir basamağı (`80.000000001`) → INVALID_INPUT.

## no-show-max-digits
m = 1, N = {N32} (3·10^31, 32 basamak); e = d = 1; max 1; decimals 0.
b0: E_bos = C = 3·10^31 → `{N32}`. b1: E_bos = C = 3·10^31 − 1 → `{N32_EKSI1}`; E_geri 0. En iyi b1.
r = 1/2; F(1) = 0 → sınırsız en iyi 3·10^31, min(…, 1) = 1. 33 basamaklı gelmeyen ({N33}) → INVALID_INPUT.

## result-max-digits
m = 1, N = 1; e = {D32}.5; d = 1; max 0; decimals 1. b0: E_bos 1 → `1.0`, E_geri `0.0`, C = e → `{D32}.5`
(tam kısım 32 basamak). Aynı girdi decimals 0 ile: C = 10^32 − 0.5 → half_up → 10^32 (33 basamak) →
INVALID_INPUT. Ayrıca m = 1, N = 2, e = {BES32}, d = 1, max 1, decimals 0: b1'de C = 5·10^31 (geçerli, en iyi)
ama b0'da C = 2 × 5·10^31 = 10^32 → "herhangi bir değer" kuralı → INVALID_INPUT.

## exact-comparison
m = 3, N = 0, 1, 1; e = 3, d = 5.9; max 2; decimals 0.
b0: E_bos 2/3 → 1; E_geri 0; C = 3 × 2/3 = 2 → `2`.
b1: E_bos 0; E_geri 1/3 → 0; C = 5.9/3 = 1.9666… → `2`. Yuvarlanmış iki C de `2`; kesin 1.9666… < 2 → en iyi b1
(yuvarlanmış değerle karşılaştırılsa eşitlik kuralı b0'ı seçerdi). Yuvarlanmış E'lerden C(1) = 0 çıkardı.
b2: E_bos 0; E_geri 4/3 → 1; C = 23.6/3 = 7.8666… → `8`.
r = 3/8.9 ≈ 0.337; F(0) = 1/3 < r, F(1) = 1 → 1.

## tie-smallest-b
Sözleşme Örnek 2 (yeniden hesaplandı). m = 4, N = 1, 1, 3, 3; e = d = 70; max 4; decimals 0.
b0: 2, 0, 140. b1: 1, 0, 70. b2: 1/2 → 1, 1/2 → 1, C = 35 + 35 = 70 (yuvarlanmış E'lerden 140 olurdu).
b3: 0, 1, 70. b4: 0, 2, 140. b1, b2, b3 kesin 70 → en küçük b1. r = 1/2; F(1) = 1/2 ≥ 1/2 → 1.

## half-up-tie-cost
m = 8, N = 1 ve yedi kez 0; e = 17, d = 100; max 1; decimals 2.
b0: E_bos 1/8 = 0.125 → 0.13; 0; C = 17/8 = 2.125 → 2.13. b1: 0; 7/8 = 0.875 → 0.88; C = 87.5 → 87.50.
En iyi b0. r = 17/117; F(0) = 7/8 ≥ r → 0.

## leading-zeros
m = 3, N `007`, `00`, `0003` = 7, 0, 3; e `080.50` = 80.5; d `0240` = 240; max 2; decimals 2.
b0: 10/3 → 3.33; 0; C = 805/3 = 268.333… → 268.33.
b1: 8/3 → 2.67; 1/3 → 0.33; C = (644 + 240)/3 = 884/3 = 294.666… → 294.67.
b2: 6/3 = 2 → 2.00; 2/3 → 0.67; C = 161 + 160 = 321 → 321.00. En iyi b0.
r = 80.5/320.5 ≈ 0.251; F(0) = 1/3 ≥ r → 0.

## duplicate-rows
Satırlar (G1, 2), (G1, 2), (G2, 0): m = 3, N = 2, 2, 0 (tekilleştirilseydi m = 2). e = 10, d = 30; max 2;
decimals 2.
b0: 4/3 → 1.33; 0; C = 40/3 → 13.33. b1: 2/3 → 0.67; 1/3 → 0.33; C = 20/3 + 10 = 50/3 → 16.67.
b2: 0; 2/3 → 0.67; C = 20 → 20.00. En iyi b0. r = 1/4; F(0) = 1/3 ≥ 1/4 → 0.

## unchecked-columns
Sütunlar maliyet, not, gelmeyen; denetlenmeyen hücreler ``, `abc`, `-1`. m = 2, N = 1, 3; e = d = 50; max 2;
decimals 0. b0: 2, 0, 100. b1: 1, 0, 50. b2: E_bos 1/2 → 1, E_geri 1/2 → 1, C = 25 + 25 = 50.
b1 ve b2 kesin eşit → b1. r = 1/2; F(1) = 1/2 ≥ 1/2 → 1. Girdideki `maliyet` sütunu çıktıya taşınmaz.

## exact-names
Sütunlar `Gelmeyen`, `gelmeyen`; satır (9, 1); `no_show_column` `gelmeyen` → N = 1 (m = 1). e = d = 1; max 1;
decimals 0. `output_columns`: overbook `b`, expected_empty_rooms ` b`, expected_denied_guests `B`, expected_cost
U+00A0 (sözleşmenin boşluk listesinde değil), best `b `; etiketler best ` X `, other `x`.
b0: 1, 0, C = 1 → `x`. b1: 0, 0, C = 0 → ` X `. En iyi b1. r = 1/2; F(1) = 1 → 1.

## geçersiz vektörler
Taban sözleşme Örnek 1 girdisidir; her vektörde yalnız adı geçen değişiklik vardır: satırsız tablo; gelmeyen hücresi
`1.0`, ``, ` 1`, `+1`, `1` ve satır sonu, 33 basamak; `no_show_column` `Gelmeyen`; maliyet `0`, `-0`, 33 tam
basamak, 9 kesir basamağı; `max_overbook` 1001 ve -1; `decimals` 9 ve -1; tam kısmı 10^32'ye ulaşan sonuç (iki
biçim); `output_columns.best` = `maliyet` (yinelenen ad); yalnız sekme, satır sonu, satır başı ve boşluktan oluşan
ad; iki etiket aynı; fazladan `mode` alanı.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
OC = {"overbook": "b", "expected_empty_rooms": "bos_oda", "expected_denied_guests": "geri_cevrilen",
      "expected_cost": "maliyet", "best": "en_iyi"}
FL = {"best": "EN IYI", "other": "-"}
CIK = ["b", "bos_oda", "geri_cevrilen", "maliyet", "en_iyi"]
GG = ["gun", "gelmeyen"]


def OB(tablo, e, d, mx, ondalik, sutun="gelmeyen", oc=OC, fl=FL):
    return {"table": tablo, "no_show_column": sutun, "empty_room_cost": e, "denied_guest_cost": d,
            "max_overbook": mx, "decimals": ondalik, "output_columns": oc, "flag_labels": fl}


def GUNLER(*nler, onek="GN"):
    return [[f"{onek}-{i + 1:02d}", n] for i, n in enumerate(nler)]


def SONUC(satirlar, sutunlar=CIK):
    return {"table": T(sutunlar, satirlar)}


def TABAN(**degisen):
    girdi = OB(T(GG, [["GN-11", "0"], ["GN-12", "1"], ["GN-13", "3"]]), "80", "240", 2, 2)
    girdi.update(degisen)
    return girdi


def HUCRE(deger):
    return TABAN(table=T(GG, [["GN-11", "0"], ["GN-12", deger], ["GN-13", "3"]]))


BIN = [[str(b), str(1000 - b), "0", str(1000 - b), "EN IYI" if b == 1000 else "-"] for b in range(1001)]

VEKTORLER = [
    # bölümler
    {"id": "interior-best", "case": "typical", "covers": ["interior-best", "unchecked-columns"],
     "oracle": "interior-best",
     "input": OB(T(["gun", "gelmeyen", "not"], [["GN-44", "2", ""], ["GN-41", "0", "yagmur"], ["GN-43", "4", ""],
                                                ["GN-42", "1", ""], ["GN-45", "1", "kongre"]]),
                 "132.6", "210", 3, 2),
     "expected": SONUC([["0", "1.60", "0.00", "212.16", "-"], ["1", "0.80", "0.20", "148.08", "EN IYI"],
                        ["2", "0.40", "0.80", "221.04", "-"], ["3", "0.20", "1.60", "362.52", "-"]])},
    {"id": "interior-best-eight-days", "case": "typical", "covers": ["half-up-tie", "interior-best"],
     "oracle": "interior-best-eight-days",
     "input": OB(T(GG, GUNLER("3", "5", "2", "4", "6", "1", "4", "3")), "150", "350", 6, 2),
     "expected": SONUC([["0", "3.50", "0.00", "525.00", "-"], ["1", "2.50", "0.00", "375.00", "-"],
                        ["2", "1.63", "0.13", "287.50", "-"], ["3", "0.88", "0.38", "262.50", "EN IYI"],
                        ["4", "0.38", "0.88", "362.50", "-"], ["5", "0.13", "1.63", "587.50", "-"],
                        ["6", "0.00", "2.50", "875.00", "-"]])},
    {"id": "best-at-zero", "case": "typical", "covers": ["best-at-zero"], "oracle": "best-at-zero",
     "input": TABAN(),
     "expected": SONUC([["0", "1.33", "0.00", "106.67", "EN IYI"], ["1", "0.67", "0.33", "133.33", "-"],
                        ["2", "0.33", "1.00", "266.67", "-"]])},
    {"id": "best-at-max-overbook", "case": "typical", "covers": ["best-at-max-overbook", "no-show-above-max"],
     "oracle": "best-at-max-overbook",
     "input": OB(T(GG, [["GN-31", "2"], ["GN-32", "3"], ["GN-33", "4"]]), "300", "100", 2, 1),
     "expected": SONUC([["0", "3.0", "0.0", "900.0", "-"], ["1", "2.0", "0.0", "600.0", "-"],
                        ["2", "1.0", "0.0", "300.0", "EN IYI"]])},
    # sınırlar
    {"id": "max-overbook-zero", "case": "boundary", "covers": ["best-at-zero", "max-overbook-range"],
     "oracle": "max-overbook-zero",
     "input": OB(T(GG, GUNLER("2", "5")), "10", "10", 0, 1),
     "expected": SONUC([["0", "3.5", "0.0", "35.0", "EN IYI"]])},
    {"id": "max-overbook-thousand", "case": "boundary",
     "covers": ["best-at-max-overbook", "max-overbook-range", "rows-required"], "oracle": "max-overbook-thousand",
     "input": OB(T(GG, GUNLER("1000")), "1", "3", 1000, 0), "expected": SONUC(BIN)},
    {"id": "max-overbook-over", "case": "invalid", "covers": ["max-overbook-range"], "oracle": "sozlesme",
     "input": TABAN(max_overbook=1001)},
    {"id": "max-overbook-negative", "case": "invalid", "covers": ["max-overbook-range"], "oracle": "sozlesme",
     "input": TABAN(max_overbook=-1)},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": OB(T(GG, GUNLER("1", "0", "0")), "1", "2", 1, 8),
     "expected": SONUC([["0", "0.33333333", "0.00000000", "0.33333333", "EN IYI"],
                        ["1", "0.00000000", "0.66666667", "1.33333333", "-"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TABAN(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TABAN(decimals=-1)},
    {"id": "tiny-costs", "case": "boundary", "covers": ["cost-digits", "positive-costs", "tie-smallest-b"],
     "oracle": "tiny-costs",
     "input": OB(T(GG, GUNLER("2", "0")), "0.00000001", "0.00000001", 2, 8),
     "expected": SONUC([["0", "1.00000000", "0.00000000", "0.00000001", "EN IYI"],
                        ["1", "0.50000000", "0.50000000", "0.00000001", "-"],
                        ["2", "0.00000000", "1.00000000", "0.00000001", "-"]])},
    {"id": "cost-zero", "case": "invalid", "covers": ["positive-costs"], "oracle": "sozlesme",
     "input": TABAN(denied_guest_cost="0")},
    {"id": "cost-negative-zero", "case": "invalid", "covers": ["positive-costs"], "oracle": "sozlesme",
     "input": TABAN(empty_room_cost="-0")},
    {"id": "cost-max-digits", "case": "boundary", "covers": ["cost-digits", "half-up-tie"],
     "oracle": "cost-max-digits",
     "input": OB(T(GG, GUNLER("1", "0")), N32 + ".00000001", ALTI32, 1, 8),
     "expected": SONUC([["0", "0.50000000", "0.00000000", "15" + "0" * 30 + ".00000001", "EN IYI"],
                        ["1", "0.00000000", "0.50000000", N32 + ".00000000", "-"]])},
    {"id": "cost-integer-digits-over", "case": "invalid", "covers": ["cost-digits"], "oracle": "sozlesme",
     "input": TABAN(empty_room_cost=N33)},
    {"id": "cost-fraction-digits-over", "case": "invalid", "covers": ["cost-digits"], "oracle": "sozlesme",
     "input": TABAN(empty_room_cost="80.000000001")},
    {"id": "no-show-max-digits", "case": "boundary", "covers": ["no-show-above-max", "no-show-digits",
                                                                "rows-required"],
     "oracle": "no-show-max-digits",
     "input": OB(T(GG, GUNLER(N32)), "1", "1", 1, 0),
     "expected": SONUC([["0", N32, "0", N32, "-"], ["1", N32_EKSI1, "0", N32_EKSI1, "EN IYI"]])},
    {"id": "no-show-digits-over", "case": "invalid", "covers": ["no-show-digits"], "oracle": "sozlesme",
     "input": HUCRE(N33)},
    {"id": "result-max-digits", "case": "boundary", "covers": ["integer-digits-max", "rows-required"],
     "oracle": "result-max-digits",
     "input": OB(T(GG, GUNLER("1")), D32 + ".5", "1", 0, 1),
     "expected": SONUC([["0", "1.0", "0.0", D32 + ".5", "EN IYI"]])},
    {"id": "result-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": OB(T(GG, GUNLER("1")), D32 + ".5", "1", 0, 0)},
    {"id": "result-over-non-best-row", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": OB(T(GG, GUNLER("2")), BES32, "1", 1, 0)},
    {"id": "no-rows", "case": "invalid", "covers": ["rows-required"], "oracle": "sozlesme",
     "input": TABAN(table=T(GG, []))},
    # uçlar
    {"id": "exact-comparison", "case": "edge", "covers": ["exact-comparison", "independent-rounding"],
     "oracle": "exact-comparison",
     "input": OB(T(GG, GUNLER("0", "1", "1")), "3", "5.9", 2, 0),
     "expected": SONUC([["0", "1", "0", "2", "-"], ["1", "0", "0", "2", "EN IYI"], ["2", "0", "1", "8", "-"]])},
    {"id": "tie-smallest-b", "case": "edge", "covers": ["decimals-range", "half-up-tie", "independent-rounding",
                                                        "tie-smallest-b"],
     "oracle": "tie-smallest-b",
     "input": OB(T(GG, [["GN-21", "1"], ["GN-22", "1"], ["GN-23", "3"], ["GN-24", "3"]]), "70", "70", 4, 0),
     "expected": SONUC([["0", "2", "0", "140", "-"], ["1", "1", "0", "70", "EN IYI"], ["2", "1", "1", "70", "-"],
                        ["3", "0", "1", "70", "-"], ["4", "0", "2", "140", "-"]])},
    {"id": "half-up-tie-cost", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie-cost",
     "input": OB(T(GG, GUNLER("1", "0", "0", "0", "0", "0", "0", "0")), "17", "100", 1, 2),
     "expected": SONUC([["0", "0.13", "0.00", "2.13", "EN IYI"], ["1", "0.00", "0.88", "87.50", "-"]])},
    {"id": "leading-zeros", "case": "edge", "covers": ["leading-zeros"], "oracle": "leading-zeros",
     "input": OB(T(GG, GUNLER("007", "00", "0003")), "080.50", "0240", 2, 2),
     "expected": SONUC([["0", "3.33", "0.00", "268.33", "EN IYI"], ["1", "2.67", "0.33", "294.67", "-"],
                        ["2", "2.00", "0.67", "321.00", "-"]])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": OB(T(GG, [["G1", "2"], ["G1", "2"], ["G2", "0"]]), "10", "30", 2, 2),
     "expected": SONUC([["0", "1.33", "0.00", "13.33", "EN IYI"], ["1", "0.67", "0.33", "16.67", "-"],
                        ["2", "0.00", "0.67", "20.00", "-"]])},
    {"id": "unchecked-columns", "case": "edge", "covers": ["independent-rounding", "tie-smallest-b",
                                                           "unchecked-columns"],
     "oracle": "unchecked-columns",
     "input": OB(T(["maliyet", "not", "gelmeyen"], [["", "-1", "1"], ["abc", "", "3"]]), "50", "50", 2, 0),
     "expected": SONUC([["0", "2", "0", "100", "-"], ["1", "1", "0", "50", "EN IYI"], ["2", "1", "1", "50", "-"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": OB(T(["Gelmeyen", "gelmeyen"], [["9", "1"]]), "1", "1", 1, 0,
                 oc={"overbook": "b", "expected_empty_rooms": " b", "expected_denied_guests": "B",
                     "expected_cost": "\u00a0", "best": "b "},
                 fl={"best": " X ", "other": "x"}),
     "expected": SONUC([["0", "1", "0", "1", "x"], ["1", "0", "0", "0", " X "]],
                       sutunlar=["b", " b", "B", "\u00a0", "b "])},
    # önkoşullar ve şema
    {"id": "no-show-cell-decimal", "case": "invalid", "oracle": "sozlesme", "input": HUCRE("1.0")},
    {"id": "no-show-cell-empty", "case": "invalid", "oracle": "sozlesme", "input": HUCRE("")},
    {"id": "no-show-cell-space", "case": "invalid", "oracle": "sozlesme", "input": HUCRE(" 1")},
    {"id": "no-show-cell-plus", "case": "invalid", "oracle": "sozlesme", "input": HUCRE("+1")},
    {"id": "no-show-cell-newline", "case": "invalid", "oracle": "sozlesme", "input": HUCRE("1\n")},
    {"id": "no-show-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": TABAN(no_show_column="Gelmeyen")},
    {"id": "output-columns-duplicate", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": TABAN(output_columns={**OC, "best": "maliyet"})},
    {"id": "output-column-whitespace", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": TABAN(output_columns={**OC, "overbook": "\t\n\r "})},
    {"id": "flag-labels-equal", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": TABAN(flag_labels={"best": "-", "other": "-"})},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**TABAN(), "mode": "static"}},
]
