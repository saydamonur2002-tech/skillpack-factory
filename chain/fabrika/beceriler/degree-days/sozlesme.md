# degree-days 0.1.0 sözleşmesi

Görev: her satırda (bir gün) günlük ortalama sıcaklıktan ya da günlük en düşük ve en yüksek sıcaklığın ortalamasından, istekte verilen baz sıcaklığa göre ısıtma derece-gün (HDD) ve istenirse soğutma derece-gün (CDD) değerini hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: NOAA National Weather Service, Climate Prediction Center derece-gün tanımı (ABD hükümeti belgesi, kamu malı): günlük ortalama sıcaklık = (en yüksek + en düşük) / 2; ısıtma derece-gün = baz − ortalama (pozitifse, değilse 0); soğutma derece-gün = ortalama − baz (pozitifse, değilse 0). NOAA'nın 65 °F sabit bazı ve tam dereceye yuvarlama uygulaması alınmaz: baz istekte verilir, ortalama yuvarlanmaz. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "temperature": T, "heating_base": ondalık metin, "cooling_base": ondalık metin, "decimals": 0–8 tam sayı}`; burada T = `{"mean_column": ad} | {"min_column": ad, "max_column": ad}` (tam olarak bu iki biçimden biri); `table`, `temperature`, `heating_base`, `decimals` zorunludur, `cooling_base` isteğe bağlıdır; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir günün sıcaklığından o günün HDD ve (istenirse) CDD değeri. Dönem ya da ay toplamı (table-group-sum), tarihten dönem çıkarma (date-to-period), tüketimle regresyon (linear-regression-baseline), saatlik veriden günlük ortalama ya da en düşük/en yüksek çıkarma, eksik gün doldurma kapsam dışıdır.
- Bir satır bir gündür; beceri tarih sütunu istemez, tarih denetlemez, eksik ya da yinelenen günü aramaz. Aynı tarih birden çok satırda gelirse her satır ayrı hesaplanır; toplama, birleştirme ya da teklik denetimi yoktur.
- Birim °C beklenir; sıcaklıklar ve bazlar aynı birimde olmalıdır. Beceri birim dönüşümü yapmaz ve birimi denetleyemez (°F verilirse sonuç °F-gün olur; sütun adları yine `hdd`, `cdd`). Fiziksel olasılık denetimi (ör. −90 … +60 °C) yapılmaz.
- Varsayılan baz yoktur (18 °C, 15.5 °C, 65 °F gibi değerler gömülü değildir); ısıtma bazı her istekte verilir, soğutma bazı yalnız CDD isteniyorsa verilir.
- `temperature` biçimi yalnız ortalamanın nereden alındığını seçer; iki biçimde de hesaplanan derece-gün tanımı aynıdır. En düşük/en yüksek biçiminde hesaplanan ortalama sütun olarak yazılmaz.
- 019-02 zincirinde çıkış doğrudan table-xlsx-write'a gider; 019-07 zincirinde `hdd` (ya da `cdd`) sütunu linear-regression-baseline'ın x sütunu olur; sonraki beceri yazılmış (yuvarlanmış) değeri kullanır.

## Girdi değerleri

- `temperature`:
  - `{"mean_column": ad}`: o sütundaki değer günlük ortalama sıcaklık t_ort'tur.
  - `{"min_column": ad, "max_column": ad}`: t_ort = (t_min + t_max) / 2. İki ad birbirinden farklıdır. Her satırda t_min ≤ t_max olmalıdır (eşitlik geçerlidir; t_min > t_max geçersizdir).
  - Başka her biçim geçersizdir: boş nesne, `{"min_column": ad}` tek başına, `{"mean_column": ad, "min_column": ad}` gibi karışık nesne, fazladan alan, ad yerine metin olmayan değer.
- Sıcaklık hücreleri ondalık metindir; eksi değer serbesttir (`-12.5` geçerli; `-0` sıfırdır).
- `heating_base` B_ısıtma: JSON metni olarak ondalık metin (`18` sayı tipi geçersiz); eksi ya da sıfır serbesttir. Satır olmasa da doğrulanır.
- `cooling_base` B_soğutma: verilmişse JSON metni olarak ondalık metin; eksi ya da sıfır serbesttir. Satır olmasa da doğrulanır. İki baz arasında ilişki koşulu yoktur: B_soğutma, B_ısıtma'dan büyük, eşit ya da küçük olabilir (küçükse aynı gün hem HDD hem CDD pozitif çıkabilir; bu sözleşmeye uygundur). `cooling_base: null` geçersizdir (alan ya verilmez ya metin verilir).
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`1.0`, `"1"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. HDD ve CDD aynı `decimals` ile yazılır.

## Hesap

Her satır için:

1. t_ort: `mean_column` biçiminde hücre değeri; `min_column`/`max_column` biçiminde (t_min + t_max) / 2 (kesin; en çok 9 kesir basamağı olabilir, yuvarlanmaz).
2. HDD = max(0, B_ısıtma − t_ort).
3. Yalnız `cooling_base` verilmişse: CDD = max(0, t_ort − B_soğutma).

- t_ort = B_ısıtma ise HDD = 0; t_ort = B_soğutma ise CDD = 0.
- HDD ve CDD, t_ort'un kesin (yuvarlanmamış) değerinden hesaplanır. Hesap kesindir (Fraction ya da kesin Decimal); kayan nokta ve ara yuvarlama yoktur.
- Her sonuç kesin değerinden bir kez, birbirinden bağımsız olarak `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `21.25` → 1 basamakta `21.3`, `0.05` → 1 basamakta `0.1`; `half_even` olsaydı `21.2` ve `0.0` olurdu) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sıfır sonuç `0`, `0.0`, `0.00` gibi yazılır; `-0` yazılmaz (sonuçlar ≥ 0 olduğundan eksi değer çıkmaz).
- 32 tam basamak sınırı: yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. baz ve sıcaklık zıt işaretli ve çok büyük) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`18.0` yine `18.0`, `-0` yine `-0`), ardından sabit adlı `hdd` ve yalnız `cooling_base` verilmişse `cdd`. Satır sayısı ve sırası değişmez.
- `cooling_base` yoksa `cdd` sütunu yazılmaz; bu durumda girdi tablosunda `cdd` adlı sütun bulunması serbesttir ve sütun aynen taşınır.
- Yazılacak sabit adlardan biri (`cdd` yalnız `cooling_base` verilmişse) girdi tablosunda varsa girdi geçersizdir (harf duyarlı: `HDD` sorun değildir ve aynen taşınır).
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır. `temperature` biçimi ve adlarının tablodaki varlığı, `heating_base`, `cooling_base`, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Tmin` ile `tmin` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen adlar (`mean_column` ya da `min_column` ve `max_column`) tabloda vardır; `min_column` ile `max_column` birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem `heating_base` ve `cooling_base` buna uyar. Adı geçen sıcaklık sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 5"`), `+5`, `.5`, `5.`, `5,5`, `1e1`, `NaN` desene uymaz ve geçersizdir; eksik güne varsayılan değer verilmez (eksik günler zincirde önceden ayıklanır, ör. table-filter-rows).
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (ortalama sütunu, yalnız HDD, B_ısıtma = 18, `decimals` 1):

Girdi: `{"table":{"columns":["tarih","ort"],"rows":[["2026-01-01","5.2"],["2026-01-02","18"],["2026-01-03","20.5"],["2026-01-04","-3.25"],["2026-01-05","17.95"]]},"temperature":{"mean_column":"ort"},"heating_base":"18","decimals":1}`

Hesap:
- 18 − 5.2 = 12.8 → `12.8`.
- 18 − 18 = 0 (baza eşit) → `0.0`.
- 18 − 20.5 = −2.5 < 0 → 0 → `0.0`.
- 18 − (−3.25) = 21.25 (tam yarı) → `21.3`.
- 18 − 17.95 = 0.05 (tam yarı) → `0.1`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["tarih","ort","hdd"],"rows":[["2026-01-01","5.2","12.8"],["2026-01-02","18","0.0"],["2026-01-03","20.5","0.0"],["2026-01-04","-3.25","21.3"],["2026-01-05","17.95","0.1"]]}}}`, çıkış 0.

Örnek 2 (en düşük/en yüksek, HDD ve CDD, B_ısıtma = 18, B_soğutma = 22, `decimals` 2):

Girdi: `{"table":{"columns":["gun","tmin","tmax"],"rows":[["1","10","15"],["2","18.3","30.4"],["3","14.75","15"],["4","-5","-5"],["5","16","20"]]},"temperature":{"min_column":"tmin","max_column":"tmax"},"heating_base":"18","cooling_base":"22","decimals":2}`

Hesap:
- Gün 1: t_ort = (10 + 15) / 2 = 12.5; HDD = 5.5 → `5.50`; CDD = max(0, −9.5) = 0 → `0.00`.
- Gün 2: t_ort = (18.3 + 30.4) / 2 = 24.35; HDD = 0 → `0.00`; CDD = 2.35 → `2.35`.
- Gün 3: t_ort = (14.75 + 15) / 2 = 14.875 (yuvarlanmaz); HDD = 3.125 (tam yarı) → `3.13` (`half_even` olsaydı `3.12`); CDD = 0 → `0.00`.
- Gün 4: t_min = t_max (geçerli); t_ort = −5; HDD = 23 → `23.00`; CDD = 0 → `0.00`.
- Gün 5: t_ort = 18 (ısıtma bazına eşit); HDD = 0 → `0.00`; CDD = 0 → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","tmin","tmax","hdd","cdd"],"rows":[["1","10","15","5.50","0.00"],["2","18.3","30.4","0.00","2.35"],["3","14.75","15","3.13","0.00"],["4","-5","-5","23.00","0.00"],["5","16","20","0.00","0.00"]]}}}`, çıkış 0.

Örnek 3 (soğutma bazı ısıtma bazından küçük, `decimals` 0; `-0` sıcaklık; adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["ort","istasyon"],"rows":[["16.5",""],["-0","X"]]},"temperature":{"mean_column":"ort"},"heating_base":"18","cooling_base":"15","decimals":0}`

Hesap:
- 16.5: HDD = 1.5 → `2`; CDD = 1.5 → `2` (aynı gün ikisi de pozitif).
- −0 = 0: HDD = 18 → `18`; CDD = max(0, −15) = 0 → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ort","istasyon","hdd","cdd"],"rows":[["16.5","","2","2"],["-0","X","18","0"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["gun","tmin","tmax","hdd","cdd"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `heating_base` `18` (sayı tipi), `cooling_base` `"yirmi"`, `min_column` tabloda olmayan ad ya da `decimals` `9` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): bir satırda t_min `"20"`, t_max `"19.9"` (t_min > t_max); sıcaklık hücresi `""`, `" 5"`, `"5,5"`, `"1e1"`; `temperature` `{}`, `{"min_column":"tmin"}`, `{"mean_column":"ort","min_column":"tmin"}`, `{"min_column":"t","max_column":"t"}`; `heating_base` eksik ya da `18` (sayı tipi); `cooling_base` `null`; `mean_column` tabloda yok (ör. `"Ort"` verilip tabloda `ort` var); tabloda `hdd` adlı sütun var; `cooling_base` verilmiş ve tabloda `cdd` var; `decimals` `-1`, `9` ya da `1.0`; fazladan alan (ör. `"cdd_only":true`); `heating_base` `"99999999999999999999999999999999"` ile t_ort `"-1"` (HDD = 10^32, 32 tam basamağı aşar).
