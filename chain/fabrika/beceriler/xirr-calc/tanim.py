from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "xirr-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find the annual internal rate of return of dated irregular cash flows inside a given search interval "
            "by a fixed decimal bisection, and write it with the flow count and first and last date as a one-row "
            "table. Use it for money-weighted returns.")
GOVDE = (
    "Tarihli nakit akışları tablosundan, verilen arama aralığında, düzensiz aralıklı iç verim oranını (yıllık, "
    "para ağırlıklı getiri) bulur ve akış sayısı, en erken tarih ve en geç tarihle birlikte tek satırlık yeni bir "
    "tablo olarak yazar: sütunlar `flow_count`, `first_date`, `last_date`, `output_column`. Girdi tablosunun "
    "sütunları çıkışa aktarılmaz.\n\n"
    "Girdi: `table`, `date_column`, `amount_column`, `lower_rate`, `upper_rate` (ondalık metin), `output_column`, "
    "`decimals` (1–8 JSON tam sayısı); yedi alan zorunlu, başka alan yok.\n\n"
    "- Bir satır = bir nakit akışı; eksi tutar yatırılan, artı tutar geri dönen paradır. Kalan portföy değeri "
    "kullanıcının vereceği bir satırdır; beceri eklemez.\n"
    "- t_i = (tarih_i − en erken tarih) / 365 yıl; takvim günü, gün tabanı sabit 365 (366 kullanılmaz). "
    "f(r) = Σ a_i × (1 + r)^(−t_i), r > −1. Sonuç f(r) = 0'ın `lower_rate` ile `upper_rate` arasındaki, aşağıdaki "
    "ikiye bölme yönteminin bulduğu köküdür (kesir; `0.1000` = %10). Kök sayısı saptanmaz, uyarılmaz.\n"
    "- İşaret işlevi g(x), yerel `Context(prec=60, rounding=ROUND_HALF_EVEN, Emin=-999999999, Emax=999999999, "
    "traps=[InvalidOperation, DivisionByZero, Overflow])` bağlamında: u = 1 + x, L = ln(u); tablo sırasıyla "
    "t_i = D_i / 365, y_i = t_i × L, e_i = exp(−y_i), S = S + a_i × e_i (S başta 0); g = S'nin işareti. Kesirli "
    "üs ile `power`, `math` ve kayan nokta kullanılmaz.\n"
    "- Arama (s = 10^−decimals, half_up = `decimals` basamağa yarımda sıfırdan uzağa, 1/s katı): σ_lo = "
    "g(lower_rate), σ_hi = g(upper_rate). σ_lo sıfırsa n = half_up(lower_rate); değilse σ_hi sıfırsa n = "
    "half_up(upper_rate). İkisi aynı işaretliyse girdi geçersiz. Yoksa lo = half_up(lower_rate), hi = "
    "half_up(upper_rate); hi − lo ≥ 1 oldukça mid = ⌊(lo + hi)/2⌋ (eksi sayılarda da aşağı), h = (10·mid + 5) × "
    "10^−(decimals+1); g(h) sıfırsa n = h'nin half_up'ı ve bitir; σ_lo ise lo = mid + 1; σ_hi ise hi = mid. "
    "Döngü biterse n = lo. Sonuç n × s, tam `decimals` kesir basamağıyla; negatif sıfır yazılmaz.\n"
    "- `flow_count` satır sayısı (sıfır tutarlılar dahil), ondalıksız tam sayı metni; `first_date` ve `last_date` "
    "tablo sırasından bağımsız en erken ve en geç tarih, girdideki gibi `YYYY-MM-DD`.\n\n"
    "Önkoşullar: ortak tablo, bütün hücreler metin, her satır başlık genişliğinde; adlar birebir dizgi (kırpma ve "
    "normalleştirme yok, harf duyarlı; `\" \"` geçerli ad). `date_column` ve `amount_column` tabloda var ve farklı; "
    "`output_column` boş değil ve `flow_count`, `first_date`, `last_date` olamaz (tabloda bulunması sorun değil). "
    "2–1000 satır. Tarih `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` ve geçerli Gregoryen gün (0001–9999). Tutar ondalık metin "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, `-0` sıfır), sıfır olabilir; en az bir artı ve en az bir eksi tutar "
    "gerekir. Aynı tarih birden çok satırda geçebilir, satırlar birleştirilmez. `lower_rate` > −1, `upper_rate` "
    "≤ 100, `lower_rate` < `upper_rate` (kesin). Adı geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre "
    "ya da alan, işaret koşulunun sağlanmaması ya da aralık uçlarında aynı işaret bütün girdiyi INVALID_INPUT "
    "yapar.\n\n"
    "Kapsam dışı: başka gün tabanları, dönemlik oran, zaman ağırlıklı getiri, vergi ve ücret, kök aralığının "
    "otomatik bulunması, Newton yöntemi. Beceri yatırım tavsiyesi değildir; yalnız verilen akışlardan aritmetik "
    "hesap yapar ve bir hesap tablosu yazılımının XIRR işleviyle aynı sonucu verdiğini iddia etmez.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "date_column", "amount_column", "lower_rate", "upper_rate", "output_column", "decimals"],
    "description": "Akış tablosu, tarih ve tutar sütunları, arama aralığının iki ucu (kesir), sonuç sütunu adı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "date_column": SUTUN_ADI, "amount_column": SUTUN_ADI,
        "lower_rate": _ONDALIK, "upper_rate": _ONDALIK, "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 1, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irregular-flows", "loss-negative-rate", "one-year-exact"]
SINIRLAR = ["calendar-validity", "date-range", "decimal-digits", "decimals-range", "lower-rate-min", "rate-order",
            "row-count", "sign-condition", "upper-rate-max"]
UCLAR = ["duplicate-dates", "endpoint-rounding", "exact-names", "floor-midpoint", "leap-day-count",
         "multiple-roots", "narrow-grid", "negative-zero", "unsorted-dates", "zero-amounts", "zero-sign-at-bound"]
KAPSAM = {
    "one-year-exact": "Tam 365 günlük tek dönem, rasyonel kök (sözleşme Örnek 1): 2024 artık yılında "
                      "2024-01-01 → 2024-12-31 = 365 gün, t = 1, kök tam 0.1.",
    "irregular-flows": "Düzensiz aralıklı, kesirli üslü akışlar (sözleşme Örnek 2 ve beş akışlı sırasız tablo).",
    "loss-negative-rate": "Zarar: kök eksi (−0.1491, −0.6).",
    "row-count": "2 ve 1000 satır geçerli; 1 ve 1001 satır INVALID_INPUT.",
    "decimals-range": "`decimals` 1 ve 8 geçerli; 0 ve 9 INVALID_INPUT.",
    "lower-rate-min": "`lower_rate` `-0.99999999` geçerli; `-1` INVALID_INPUT.",
    "upper-rate-max": "`upper_rate` `100` geçerli; `100.00000001` INVALID_INPUT.",
    "rate-order": "Uçlar arası 0.00000002 olan aralık geçerli; eşit uçlar (`0.1`, `0.1`) INVALID_INPUT.",
    "sign-condition": "Bir eksi ve bir artı tutar yeterli; eksi olarak yalnız `-0` varsa INVALID_INPUT.",
    "decimal-digits": "32 tam basamaklı ve 8 kesir basamaklı tutar geçerli; 33 tam ya da 9 kesir basamağı "
                      "INVALID_INPUT.",
    "date-range": "0001-01-01 ve 9999-12-31 geçerli (3652058 gün); `0000-01-01` INVALID_INPUT.",
    "calendar-validity": "2024-02-29 ve 2000-02-29 geçerli, 1900 artık değil; `2023-02-29` INVALID_INPUT.",
    "multiple-roots": "İki ya da üç kökte aralık ve ikiye bölme yolu hangi kökün bulunacağını belirler; uçlarda "
                      "aynı işaret (arada iki kök olsa da) INVALID_INPUT.",
    "floor-midpoint": "Eksi ızgarada mid = ⌊(lo + hi)/2⌋ aşağı yuvarlanır (⌊−4.5⌋ = −5); üç kökten −0.6 bulunur.",
    "unsorted-dates": "En erken tarih ilk satırda, en geç tarih son satırda değil.",
    "duplicate-dates": "Aynı tarihli satırlar birleştirilmez, her biri sayılır.",
    "zero-amounts": "Sıfır tutarlı satırlar f'yi değiştirmez ama sayıya ve en erken/en geç tarihe girer.",
    "zero-sign-at-bound": "Uçta g tam sıfır: σ_lo sıfırsa half_up(lower_rate), değilse σ_hi sıfırsa "
                          "half_up(upper_rate); f özdeş sıfırken de.",
    "leap-day-count": "366 günlük dönem t = 366/365 verir (kök 0.0997, 0.1000 değil); 1900 artık yıl değildir.",
    "narrow-grid": "Aralık ızgaradan dar: half_up(lower_rate) = half_up(upper_rate), döngü çalışmaz, n = lo.",
    "endpoint-rounding": "Aralık uçları `decimals` basamağa half_up yuvarlanır: kök −0.98 → `-1.0`, kök 99.99 → "
                         "`100.0`, uçta sıfırda `-0.55` → `-0.6`.",
    "negative-zero": "Sıfıra yuvarlanan eksi kök ve `-0` alt uç `0.0000`/`0.00` yazılır, `-0...` değil.",
    "exact-names": "Ad `\" \"` geçerli; `Tutar` ≠ `tutar`; `output_column` girdideki bir adla aynı olabilir, "
                   "`flow_count` girdide bulunabilir; `output_column` `last_date` INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "two-roots-same-sign"
OGRETI = ("İç verim oranı, akışların bugünkü değerler toplamını sıfırlayan yıllık orandır; üs en erken tarihten "
          "gün sayısı / 365'tir. Beceri kökü kendisi aramaz: kullanıcının verdiği iki uçta toplamın işareti farklı "
          "olmalıdır, sonra `decimals` ızgarasının yarım noktalarında işarete bakarak ikiye böler. İşaret 60 "
          "basamaklı sabit bir ondalık bağlamda hesaplandığından sonuç her ortamda aynıdır. Aralıkta birden çok "
          "kök varsa hangisinin bulunacağını yalnız uçlar ve yöntem belirler.")
KAYNAK = ("Tanım: NIST Handbook 135 (Fuller ve Petersen, 1995) ve OMB Circular A-94: iskonto çarpanı (1 + r)^−t, "
          "iç verim oranı bugünkü değerler toplamını sıfırlayan orandır; gün/365 yıl kesri sözleşmenin seçimidir. "
          "Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: t tam sayı olan vektörlerde kökler "
          "polinomun kesin kökleridir ve ızgara yarım noktalarındaki işaretler kesin kesirle denetlendi; kesirli "
          "üslü vektörlerde kök ayrı bir 110 basamaklı ondalık hesapla (beceri kodu değil) bulunup en yakın yarım "
          "noktaya uzaklığı denetlendi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Gün farkları önceden uzatılmış Gregoryen takvimle sayıldı (2024, 2000 artık; 1900, 2023 değil).
t = gün / 365. Kök tek (ya da aralıkta tek) olduğunda ikiye bölme, son ızgara hücresinin iki yarım noktasında
(ya da uçta) işaret değiştirdiğinden yazılan değer kökün `decimals` basamağa half_up (yarımda sıfırdan uzağa)
yuvarlanmışıdır; bu yüzden her vektörde kökün en yakın yarım noktaya uzaklığı ayrıca denetlendi (hepsi ≥ 3·10^−9,
yani sözleşmenin 10^−58 göreli risk bölgesinden çok uzak). Birden çok kökte arama yolu elle izlendi.

Varsayımlar (sözleşme açıkça söylemiyor):
- `lower_rate` ile `upper_rate` yazımca farklı ama sayısal değerce eşit olduğunda (`0.1`, `0.10`) karşılaştırmanın
  sayısal mı yazımsal mı olduğu açıkça yazılmamıştır; bu nokta için vektör yazılmadı.
- `decimals` için JSON `2.0` değeri sözleşmede geçersiz sayılıyor; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olur ve girdi geçerli hâle gelir. Bu yüzden `2.0` için vektör yazılmadı; bu not yalnız burada.
- Çıkış tablosu `{"table": {"columns": [...], "rows": [[...]]}}` biçimindedir, bütün hücreler metindir.

## one-year-exact
Sözleşme Örnek 1, ayrıca hesaplandı. 2024-01-01 → 2024-12-31: 2024 artık yıl, 31+29+31+30+31+30+31+31+30+31+30+30
= 365 gün → t = 1. f(r) = −1000 + 1100/(1 + r) → kök tam 0.1. f(−0.9) = −1000 + 11000 = 10000 > 0, f(1) = −1000 +
550 = −450 < 0. Yarım noktalar 0.09995 ve 0.10005: f(0.09995) > 0, f(0.10005) < 0 → `0.1000`. Akış 2, en erken
2024-01-01 (ikinci satır), en geç 2024-12-31 (ilk satır). `aciklama` sütunu çıkışa aktarılmaz.

## irregular-flows
Sözleşme Örnek 2: gün 0, 181 (2023-01-01 → 2023-07-01: 31+28+31+30+31+30), 365. f(r) = −1000 − 500 v^(181/365)
+ 1700 v, v = 1/(1 + r). Tek işaret değişimi (−, −, +) → r > −1'de tek kök. 110 basamakla kök
0.1609358496426356…; 6 basamakta yarım noktalar 0.1609355 ve 0.1609365 (f ≈ +0.000372 ve −0.000691) arasında →
`0.160936`.

Beş akış (sırasız): 2022-03-15 −5000 (gün 0), 2022-09-30 −2500 (199), 2023-06-10 +1200 (452), 2024-02-29 +3000
(716; geçerli artık gün), 2024-11-05 +4800 (966). Zamana göre işaret dizisi −, −, +, +, + → tek kök. f(−0.9) ≈
+2.41·10^6, f(1) ≈ −4667.8. Kök 0.0934644831669428…; 4 basamakta en yakın yarım nokta 0.09345, uzaklık 1.45·10^−5
→ `0.0935`. Akış 5, en erken 2022-03-15 (dördüncü satır), en geç 2024-11-05 (üçüncü satır).

## loss-negative-rate
2023-03-01 −2000 (gün 0), 2023-08-15 +500 (167), 2024-05-20 +1200 (446; 2024-02-29 aradadır). Toplam geri dönüş
1700 < 2000 → kök eksi, tek kök (−, +, +). Aralık [−0.5, 0.5]: f(−0.5) > 0, f(0.5) < 0. Kök −0.1490771533740…;
4 basamakta: −0.14907… half_up → `-0.1491` (en yakın yarım nokta −0.14905, uzaklık 2.7·10^−5).

## row-count
1000 satır: 999 satır 2023-01-01 `-1` ve 501. satırda 2024-01-01 `1098.9` (365 gün, t = 1). f(r) = −999 +
1098.9/(1 + r) → 1 + r = 1098.9/999 = 1.1 → kök tam 0.1 → `0.1000`. Akış `1000`, en erken 2023-01-01, en geç
2024-01-01. Aynı tarihli 999 satır ayrı sayılır.
1001 satır (1000 × `-1` ve bir `1100`) → INVALID_INPUT. Tek satır → INVALID_INPUT (işaret koşulu da sağlanamaz).
Bu iki girdi ortak tablo şemasından geçer (şemada satır sayısı sınırı yok); 2–1000 satır kuralı sözleşmenin kendi
kuralıdır, beceri reddeder (INVALID_INPUT).

## lower-rate-min
2023-01-01 `-1`, 2024-01-01 `0.02` (t = 1): kök r = 0.02 − 1 = −0.98. `lower_rate` `-0.99999999`: u = 10^−8,
f = −1 + 0.02·10^8 = 1999999 > 0; `upper_rate` `1`: f = −1 + 0.01 < 0. decimals 1: lo = half_up(−0.99999999) =
−1.0 → −10, hi = 10. Yol: mid 0 (h 0.05, f < 0 → hi 0), mid −5 (h −0.45, f = −1 + 0.02/0.55 < 0 → hi −5), mid
⌊−7.5⌋ = −8 (h −0.75, −1 + 0.08 < 0 → hi −8), mid ⌊−9⌋ = −9 (h −0.85, −1 + 0.1333 < 0 → hi −9), mid ⌊−9.5⌋ = −10
(h −0.95 ≥ lower_rate, −1 + 0.4 < 0 → hi −10). lo = hi = −10 → `-1.0` (= half_up(−0.98)).
`lower_rate` `-1` → INVALID_INPUT.

## upper-rate-max
2023-01-01 `-1`, 2024-01-01 `100.99`: kök 99.99. `lower_rate` `-0.5` (f = −1 + 201.98 > 0), `upper_rate` `100`
(f = −1 + 100.99/101 < 0). decimals 1: lo = −5, hi = 1000. Son yarım nokta 99.95'te f = −1 + 100.99/100.95 =
+0.000396 > 0 → kök sağda → n = 1000 → `100.0` (= half_up(99.99)).
`upper_rate` `100.00000001` → INVALID_INPUT.

## rate-order
Örnek 1 akışları (kök tam 0.1), `lower_rate` `0.09999999`, `upper_rate` `0.10000001`, decimals 8: lo = 9999999,
hi = 10000001. mid 10000000, h = 0.100000005 > kök → f ≈ −4.5·10^−6 < 0 = σ_hi → hi = 10000000. mid 9999999,
h = 0.099999995 < kök → f > 0 = σ_lo → lo = 10000000. n = 10000000 → `0.10000000`.
`lower_rate` `0.1`, `upper_rate` `0.1` (eşit) → INVALID_INPUT.

## sign-condition
2023-01-01 `-0.00000010`, 2024-01-01 `0.00000020` (8 kesir basamağı): f = −10^−7 + 2·10^−7/(1 + r) → kök tam 1.
Aralık [0, 2], decimals 2: f(0) = +10^−7 > 0, f(2) = −10^−7/3 < 0. Yarım noktalar 0.995 ve 1.005 → `1.00`.
Tutarlar `-0` ve `5` (eksi tutar yok, `-0` sıfırdır) → INVALID_INPUT.

## decimal-digits
2023-01-01 `-30000000000000000000000000000000` (32 basamak, 3·10^31), 2024-01-01
`33000000000000000000000000000000` (3.3·10^31): 1 + r = 1.1 → kök tam 0.1, decimals 2 → `0.10`. 60 basamaklı bağlam
32 basamaklı tutarı kesin taşır.
33 basamaklı tutar (3·10^32) → INVALID_INPUT. 9 kesir basamaklı tutar `1100.000000001` → INVALID_INPUT.

## date-range
0001-01-01 `-1`, 9999-12-31 `2`: gün 3652058 (Python `date` ile denetlendi), t = 3652058/365 ≈ 10005.638.
Kök 2^(365/3652058) − 1 = 0.0000692780575864…; decimals 8: en yakın yarım nokta 0.000069275, uzaklık 3.06·10^−9 →
`0.00006928`. f(−0.9) ≈ +8.7·10^10005 (Emax içinde), f(1) ≈ −1.
`0000-01-01` → INVALID_INPUT.

## calendar-validity
`2023-02-29` (2023 artık değil) → INVALID_INPUT. Geçerli artık günler beş akışlı vektörde (2024-02-29) ve
leap-day-count vektöründe (2000-02-29) kullanıldı; 1900 için century vektörü.

## multiple-roots
Sözleşme Örnek 3, ayrıca hesaplandı: 2021-01-01 −100, 2022-01-01 +230, 2023-01-01 −132 (gün 0, 365, 730; 2021,
2022 artık değil). v = 1/(1 + r): −132v² + 230v − 100 = −100(1.1v − 1)(1.2v − 1) → kökler r = 0.1 ve 0.2.
f < 0 (r < 0.1), f > 0 (0.1 < r < 0.2), f < 0 (r > 0.2).
- [−0.4, 0.15]: f(−0.4) = −100 + 383.33 − 366.67 = −83.33, f(0.15) = −100 + 200 − 99.81 = +0.19; aralıkta yalnız
  0.1; yarım noktalar 0.095 (f < 0) ve 0.105 (f > 0) → `0.10`.
- [0.15, 1]: f(1) = −100 + 115 − 33 = −18; aralıkta yalnız 0.2; 0.195 (f > 0), 0.205 (f < 0) → `0.20`.
- [0, 1]: f(0) = −2, f(1) = −18, aynı işaret → INVALID_INPUT.
Üç kök: 2021-01-01 −1000, 2022-01-01 +3600, 2023-01-01 −4310, 2024-01-01 +1716 (gün 0, 365, 730, 1095).
1716v³ − 4310v² + 3600v − 1000 = 1000(1.1v − 1)(1.2v − 1)(1.3v − 1) → kökler 0.1, 0.2, 0.3. f(0) = Σ = 6 > 0,
f(1) = −1000 + 1800 − 1077.5 + 214.5 = −63 < 0. decimals 2, lo 0, hi 100. Yol: mid 50 (h 0.505 > 0.3, f < 0 →
hi 50), mid 25 (h 0.255 ∈ (0.2, 0.3), f > 0 → lo 26), mid 38 (h 0.385, f < 0 → hi 38), mid 32 (h 0.325, f < 0 →
hi 32), mid 29 (h 0.295, f > 0 → lo 30), mid 31 (h 0.315, f < 0 → hi 31), mid 30 (h 0.305, f < 0 → hi 30). n = 30
→ `0.30`. İşaretler kesin kesirle (t tam sayı) denetlendi.

## floor-midpoint
2021-01-01 −125, 2022-01-01 +225, 2023-01-01 −130, 2024-01-01 +24: 24v³ − 130v² + 225v − 125 =
(2v − 5)(3v − 5)(4v − 5) → v = 2.5, 5/3, 1.25 → r = −0.6, −0.4, −0.2. f(−0.9) (v = 10) = 13125 > 0, f(0) = Σ = −6
< 0. decimals 1: lo = −9, hi = 0. mid = ⌊−4.5⌋ = −5, h = −0.45 (v = 1.818…, f ≈ −1.41 < 0 = σ_hi) → hi = −5; mid
= ⌊−7⌋ = −7, h = −0.65 (v = 2.857…, f ≈ +16.4 > 0) → lo = −6; mid = ⌊−5.5⌋ = −6, h = −0.55 (v = 2.222…, f ≈ −3.6
< 0) → hi = −6. n = −6 → `-0.6`. (Sıfıra doğru bölme mid = −4, h = −0.35 ile başka köke giderdi; sözleşme aşağı
yuvarlamayı şart koşar.)

## duplicate-dates
2023-01-01 −600, 2023-01-01 −400, 2024-01-01 +1100: satırlar birleştirilmez, toplam −1000 + 1100/(1 + r) → kök
0.1 → `0.1000`, akış `3`.

## zero-amounts
Sırasız: 2024-06-30 `0.00`, 2023-01-01 `-1000`, 2022-06-01 `0`, 2024-01-01 `1100`. En erken 2022-06-01 (sıfır
tutarlı) olduğundan gün 214 (2022-06-01 → 2023-01-01: 30+31+31+30+31+30+31) ve 579; f(r) = (1 + r)^(−214/365) ×
(−1000 + 1100/(1 + r)), çarpan > 0 → kök yine tam 0.1 → `0.1000`. Akış `4`, en erken 2022-06-01, en geç
2024-06-30.

## zero-sign-at-bound
x = 0'da u = 1, L = ln 1 = 0, her e_i = exp(0) = 1 → g(0) = Σ a_i'nin işareti, kesin. Akışlar 2023-01-01 −100,
2024-01-01 +100 (Σ = 0, kök tam 0).
- `lower_rate` `-0`, `upper_rate` `1`, decimals 2: u = 1 + (−0) = 1 → σ_lo sıfır → n = half_up(−0) = 0 → `0.00`
  (negatif sıfır yazılmaz).
- `lower_rate` `-0.5` (f = −100 + 200 = 100 > 0), `upper_rate` `0` (σ_hi sıfır) → `0.00`.
f özdeş sıfır: 2023-01-01 `0`, 2024-01-01 `5`, 2024-01-01 `-5`. Satır sırasıyla S = 0 + 0·1 = 0, S = 5e, S = 5e +
(−5)e; C.multiply yuvarlaması işarete göre simetrik olduğundan (−5)e = −(5e) → S tam 0 her x'te. `lower_rate`
`-0.55`, `upper_rate` `0.5`, decimals 1 → σ_lo sıfır → n = half_up(−0.55) = −0.6 (yarımda sıfırdan uzağa) →
`-0.6`. Akış 3.

## leap-day-count
2000-02-29 `-1000` (2000 artık: 400'e bölünür), 2001-03-01 `1100`: 366 gün → t = 366/365. Kök 1.1^(365/366) − 1
= 0.0997135859341412…; 4 basamakta en yakın yarım nokta 0.09975, uzaklık 3.6·10^−5 → `0.0997` (gerçek/gerçek
tabanı 0.1000 verirdi).
1900-01-01 `-1000`, 1901-01-01 `1100`: 1900 artık değil (100'e bölünür, 400'e bölünmez) → 365 gün, t = 1 → kök
tam 0.1 → `0.1000`.

## narrow-grid
2023-01-01 −1000, 2024-01-01 +1115: kök 0.115. `lower_rate` `0.11` (f = −1000 + 1004.5 > 0), `upper_rate` `0.12`
(f = −1000 + 995.54 < 0), decimals 1: lo = half_up(0.11) = 1, hi = half_up(0.12) = 1 → döngü yok → n = 1 → `0.1`
(= half_up(0.115)).

## endpoint-rounding
lower-rate-min (`-1.0`), upper-rate-max (`100.0`) ve f özdeş sıfır (`-0.6`) vektörlerine bakınız.

## negative-zero
2023-01-01 −1000, 2024-01-01 +999.96: kök −0.00004. Aralık [−0.9, 1], decimals 4: yarım noktalar −0.00005
(f > 0) ve 0.00005 (f < 0) → n = 0 → `0.0000`, `-0.0000` değil. Ayrıca zero-sign-at-bound'da `lower_rate` `-0` →
`0.00`.

## exact-names
Sütunlar `" "`, `Tutar`, `tutar`, `flow_count`; `date_column` `" "`, `amount_column` `tutar`, `output_column`
`Tutar`. 2024-01-01 1100, 2023-01-01 −1000 → kök 0.1 → `0.1000`. `Tutar` ve `flow_count` sütunlarındaki `x`, `""`,
`abc` denetlenmez; çıkış sütunları `flow_count`, `first_date`, `last_date`, `Tutar`.
`output_column` `last_date` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def X(satirlar, alt="-0.9", ust="1", ondalik=4, cikis="xirr", sutunlar=("tarih", "tutar"), tarih="tarih",
      tutar="tutar"):
    return {"table": T(list(sutunlar), satirlar), "date_column": tarih, "amount_column": tutar,
            "lower_rate": alt, "upper_rate": ust, "output_column": cikis, "decimals": ondalik}


def SONUC(sayi, ilk, son, oran, cikis="xirr"):
    return {"table": T(["flow_count", "first_date", "last_date", cikis], [[sayi, ilk, son, oran]])}


def V(kimlik, durum, kapsam, kehanet, girdi, beklenen=None):
    v = {"id": kimlik, "case": durum, "covers": kapsam, "oracle": kehanet, "input": girdi}
    if beklenen is not None:
        v["expected"] = beklenen
    return v


def GEC(kimlik, kapsam, girdi):
    return V(kimlik, "invalid", kapsam, "sozlesme", girdi)


YIL = [["2023-01-01", "-1000"], ["2024-01-01", "1100"]]
ORNEK2 = [["2023-01-01", "-1000"], ["2023-07-01", "-500"], ["2024-01-01", "1700"]]
IKI_KOK = [["2021-01-01", "-100"], ["2022-01-01", "230"], ["2023-01-01", "-132"]]
UC_KOK = [["2021-01-01", "-1000"], ["2022-01-01", "3600"], ["2023-01-01", "-4310"], ["2024-01-01", "1716"]]
TABAN = [["2021-01-01", "-125"], ["2022-01-01", "225"], ["2023-01-01", "-130"], ["2024-01-01", "24"]]
BIN = [["2023-01-01", "-1"]] * 500 + [["2024-01-01", "1098.9"]] + [["2023-01-01", "-1"]] * 499
BINBIR = [["2023-01-01", "-1"]] * 1000 + [["2024-01-01", "1100"]]
SIFIR_TOPLAM = [["2023-01-01", "-100"], ["2024-01-01", "100"]]
N32 = "30000000000000000000000000000000"
P32 = "33000000000000000000000000000000"

VEKTORLER = [
    # bölümler
    V("contract-example-1", "typical", ["one-year-exact", "row-count", "unsorted-dates"], "one-year-exact",
      X([["2024-12-31", "1100", "geri donus"], ["2024-01-01", "-1000", "yatirim"]],
        sutunlar=("tarih", "tutar", "aciklama")),
      SONUC("2", "2024-01-01", "2024-12-31", "0.1000")),
    V("contract-example-2", "typical", ["irregular-flows"], "irregular-flows",
      X(ORNEK2, ondalik=6, cikis="getiri", sutunlar=("t", "a"), tarih="t", tutar="a"),
      SONUC("3", "2023-01-01", "2024-01-01", "0.160936", "getiri")),
    V("irregular-five-flows", "typical", ["calendar-validity", "irregular-flows", "unsorted-dates"],
      "irregular-flows",
      X([["2024-02-29", "3000"], ["2022-09-30", "-2500"], ["2024-11-05", "4800"], ["2022-03-15", "-5000"],
         ["2023-06-10", "1200"]]),
      SONUC("5", "2022-03-15", "2024-11-05", "0.0935")),
    V("loss-irregular", "typical", ["loss-negative-rate"], "loss-negative-rate",
      X([["2023-03-01", "-2000"], ["2023-08-15", "500"], ["2024-05-20", "1200"]], alt="-0.5", ust="0.5"),
      SONUC("3", "2023-03-01", "2024-05-20", "-0.1491")),
    # sınırlar
    V("rows-1000", "boundary", ["duplicate-dates", "row-count"], "row-count", X(BIN),
      SONUC("1000", "2023-01-01", "2024-01-01", "0.1000")),
    GEC("rows-1001", ["row-count"], X(BINBIR)),
    GEC("rows-one", ["row-count"], X([["2023-01-01", "-1000"]])),
    GEC("decimals-zero", ["decimals-range"], X(YIL, ondalik=0)),
    GEC("decimals-nine", ["decimals-range"], X(YIL, ondalik=9)),
    V("lower-rate-near-minus-one", "boundary", ["decimals-range", "endpoint-rounding", "lower-rate-min"],
      "lower-rate-min", X([["2023-01-01", "-1"], ["2024-01-01", "0.02"]], alt="-0.99999999", ondalik=1),
      SONUC("2", "2023-01-01", "2024-01-01", "-1.0")),
    GEC("lower-rate-minus-one", ["lower-rate-min"], X(YIL, alt="-1")),
    V("upper-rate-100", "boundary", ["endpoint-rounding", "upper-rate-max"], "upper-rate-max",
      X([["2023-01-01", "-1"], ["2024-01-01", "100.99"]], alt="-0.5", ust="100", ondalik=1),
      SONUC("2", "2023-01-01", "2024-01-01", "100.0")),
    GEC("upper-rate-over", ["upper-rate-max"], X(YIL, ust="100.00000001")),
    V("narrow-interval", "boundary", ["decimals-range", "rate-order"], "rate-order",
      X(YIL, alt="0.09999999", ust="0.10000001", ondalik=8),
      SONUC("2", "2023-01-01", "2024-01-01", "0.10000000")),
    GEC("rates-equal", ["rate-order"], X(YIL, alt="0.1", ust="0.1")),
    V("sign-minimal", "boundary", ["decimal-digits", "sign-condition"], "sign-condition",
      X([["2023-01-01", "-0.00000010"], ["2024-01-01", "0.00000020"]], alt="0", ust="2", ondalik=2),
      SONUC("2", "2023-01-01", "2024-01-01", "1.00")),
    GEC("negative-zero-not-negative", ["sign-condition"], X([["2023-01-01", "-0"], ["2024-01-01", "5"]])),
    V("amount-32-digits", "boundary", ["decimal-digits"], "decimal-digits",
      X([["2023-01-01", "-" + N32], ["2024-01-01", P32]], ondalik=2),
      SONUC("2", "2023-01-01", "2024-01-01", "0.10")),
    GEC("amount-33-digits", ["decimal-digits"], X([["2023-01-01", "-" + N32 + "0"], ["2024-01-01", P32 + "0"]])),
    GEC("amount-9-fraction-digits", ["decimal-digits"],
        X([["2023-01-01", "-1000"], ["2024-01-01", "1100.000000001"]])),
    V("date-range-extremes", "boundary", ["date-range", "decimals-range"], "date-range",
      X([["0001-01-01", "-1"], ["9999-12-31", "2"]], ondalik=8),
      SONUC("2", "0001-01-01", "9999-12-31", "0.00006928")),
    GEC("date-year-zero", ["date-range"], X([["0000-01-01", "-1000"], ["2024-01-01", "1100"]])),
    GEC("date-not-leap", ["calendar-validity"], X([["2023-02-29", "-1000"], ["2024-01-01", "1100"]])),
    # uçlar
    V("two-roots-low", "edge", ["multiple-roots"], "multiple-roots", X(IKI_KOK, alt="-0.4", ust="0.15", ondalik=2),
      SONUC("3", "2021-01-01", "2023-01-01", "0.10")),
    V("two-roots-high", "edge", ["multiple-roots"], "multiple-roots", X(IKI_KOK, alt="0.15", ust="1", ondalik=2),
      SONUC("3", "2021-01-01", "2023-01-01", "0.20")),
    GEC("two-roots-same-sign", ["multiple-roots"], X(IKI_KOK, alt="0", ust="1", ondalik=2)),
    V("three-roots", "edge", ["multiple-roots"], "multiple-roots", X(UC_KOK, alt="0", ust="1", ondalik=2),
      SONUC("4", "2021-01-01", "2024-01-01", "0.30")),
    V("floor-midpoint", "edge", ["floor-midpoint", "loss-negative-rate", "multiple-roots"], "floor-midpoint",
      X(TABAN, alt="-0.9", ust="0", ondalik=1),
      SONUC("4", "2021-01-01", "2024-01-01", "-0.6")),
    V("duplicate-dates", "edge", ["duplicate-dates"], "duplicate-dates",
      X([["2023-01-01", "-600"], ["2023-01-01", "-400"], ["2024-01-01", "1100"]]),
      SONUC("3", "2023-01-01", "2024-01-01", "0.1000")),
    V("zero-amounts", "edge", ["unsorted-dates", "zero-amounts"], "zero-amounts",
      X([["2024-06-30", "0.00"], ["2023-01-01", "-1000"], ["2022-06-01", "0"], ["2024-01-01", "1100"]]),
      SONUC("4", "2022-06-01", "2024-06-30", "0.1000")),
    V("zero-at-lower-negative-zero", "edge", ["negative-zero", "zero-sign-at-bound"], "zero-sign-at-bound",
      X(SIFIR_TOPLAM, alt="-0", ust="1", ondalik=2),
      SONUC("2", "2023-01-01", "2024-01-01", "0.00")),
    V("zero-at-upper", "edge", ["zero-sign-at-bound"], "zero-sign-at-bound",
      X(SIFIR_TOPLAM, alt="-0.5", ust="0", ondalik=2),
      SONUC("2", "2023-01-01", "2024-01-01", "0.00")),
    V("identically-zero", "edge", ["duplicate-dates", "endpoint-rounding", "zero-amounts", "zero-sign-at-bound"],
      "zero-sign-at-bound",
      X([["2023-01-01", "0"], ["2024-01-01", "5"], ["2024-01-01", "-5"]], alt="-0.55", ust="0.5", ondalik=1),
      SONUC("3", "2023-01-01", "2024-01-01", "-0.6")),
    V("leap-day-366", "edge", ["calendar-validity", "leap-day-count"], "leap-day-count",
      X([["2000-02-29", "-1000"], ["2001-03-01", "1100"]]),
      SONUC("2", "2000-02-29", "2001-03-01", "0.0997")),
    V("century-not-leap", "edge", ["calendar-validity", "leap-day-count"], "leap-day-count",
      X([["1900-01-01", "-1000"], ["1901-01-01", "1100"]]),
      SONUC("2", "1900-01-01", "1901-01-01", "0.1000")),
    V("narrow-grid-no-loop", "edge", ["narrow-grid"], "narrow-grid",
      X([["2023-01-01", "-1000"], ["2024-01-01", "1115"]], alt="0.11", ust="0.12", ondalik=1),
      SONUC("2", "2023-01-01", "2024-01-01", "0.1")),
    V("negative-zero-result", "edge", ["negative-zero"], "negative-zero",
      X([["2023-01-01", "-1000"], ["2024-01-01", "999.96"]]),
      SONUC("2", "2023-01-01", "2024-01-01", "0.0000")),
    V("exact-names", "edge", ["exact-names"], "exact-names",
      X([["2024-01-01", "x", "1100", "abc"], ["2023-01-01", "", "-1000", ""]], cikis="Tutar",
        sutunlar=(" ", "Tutar", "tutar", "flow_count"), tarih=" ", tutar="tutar"),
      SONUC("2", "2023-01-01", "2024-01-01", "0.1000", "Tutar")),
    GEC("output-reserved-name", ["exact-names"], X(YIL, cikis="last_date")),
    GEC("extra-field", [], {**X(YIL), "guess": "0.1"}),
]
