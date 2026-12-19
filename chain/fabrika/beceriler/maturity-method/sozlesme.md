# maturity-method 0.1.0 sözleşmesi

Görev: numune başına zaman sıralı sıcaklık okumalarından, istekte verilen datum sıcaklığına göre Nurse-Saul sıcaklık-zaman faktörünü (olgunluk indeksi) her okuma anına kadar kümülatif olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: Nurse-Saul olgunluk fonksiyonunun tanımı, M(t) = Σ (T_a − T_0) × Δt, T_a aralıktaki ortalama beton sıcaklığı, T_0 datum sıcaklığı, T_a < T_0 olan aralığın katkısı 0; N. J. Carino ve H. S. Lew, "The Maturity Method: From Theory to Application" (NIST, ABD hükümeti yayını, kamu malı) ve FHWA, Integrated Materials and Construction Practices for Concrete Pavement (FHWA-HIF-07-004, ABD hükümeti yayını) olgunluk bölümü. ASTM C1074 metni ve tabloları alınmaz; datum sıcaklığı gömülü değildir (−10 °C, 0 °C gibi değerler girdidir). Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "specimen_column": ad, "time_column": ad, "temperature_column": ad, "datum_temperature": ondalık metin, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: okumalardan kümülatif Nurse-Saul olgunluğu. Olgunluk-dayanım ilişkisinin kurulması ya da dayanım tahmini (linear-regression-baseline vb.), eşdeğer yaş (Arrhenius / Freiesleben-Hansen-Pedersen fonksiyonu), datum sıcaklığının deneyle bulunması, eksik okuma doldurma, enterpolasyon ve okumaların sıralanması (table-sort-rows) kapsam dışıdır.
- Bir satır bir okumadır: bir numunenin (sensörün) bir andaki sıcaklığı.
- Birimler girdideki birimlerdir: sıcaklık ve datum aynı birimde (°C beklenir), zaman herhangi bir birimde (saat beklenir); sonuç sıcaklık birimi × zaman birimidir (°C·saat). Beceri birim dönüşümü yapmaz ve birimi denetleyemez. Fiziksel olasılık denetimi (ör. −50 … +100 °C) yapılmaz.
- 025-09 zincirinde girdi csv-table-read'den gelir, çıkış doğrudan table-xlsx-write'a gider.

## Girdi değerleri

- `specimen_column`: numune kimliği. Hücre herhangi bir JSON metnidir, ondalık metin olması gerekmez; yalnız boş metin (`""`) geçersizdir. Kimlik eşitliği birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`A` ile `a` iki numunedir; `" A"` ile `A` iki numunedir; yalnız boşluktan oluşan `" "` geçerli bir kimliktir). `1` ile `1.0` iki ayrı numunedir (sayısal karşılaştırma yapılmaz).
- `time_column`: okuma anı t (geçen süre). Ondalık metin; eksi değer serbesttir (başlangıç noktası seçimi girdiye aittir).
- `temperature_column`: okuma anındaki beton sıcaklığı T. Ondalık metin; eksi değer serbesttir.
- `datum_temperature` T_0: JSON metni olarak ondalık metin (`-10` sayı tipi geçersiz); eksi ya da sıfır serbesttir. Satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`1.0`, `"1"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.
- Üç sütun adı alanı JSON metnidir (`null` geçersiz), tabloda vardır ve birbirinden farklıdır.

## Zaman sırası ve gruplama

- Bir numunenin okumaları, o numuneye ait satırların tablodaki sırasıdır. Farklı numunelerin satırları iç içe (karışık sırada) gelebilir; her numune kendi satırlarıyla ayrı hesaplanır.
- Her numunede zaman, tablo sırasına göre kesin artan olmalıdır: aynı numunenin bir sonraki satırındaki t bir öncekinden sayısal değerce büyük olmalıdır. Eşit zaman (`2` ile `2.0` dahil) ya da geri giden zaman bütün girdiyi geçersiz yapar. Beceri satırları sıralamaz; sırasız veri zincirde önceden table-sort-rows ile sıralanır.
- Numune başına tek okuma geçerlidir (olgunluğu 0'dır).

## Hesap

Her numune için, okumalar tablo sırasıyla (t_1, T_1), (t_2, T_2), …, (t_n, T_n) olsun:

1. İlk okumada M_1 = 0.
2. k ≥ 2 için aralık [t_(k−1), t_k]: Δt = t_k − t_(k−1); aralığın ortalama sıcaklığı ardışık iki okumanın aritmetik ortalamasıdır, T_a = (T_(k−1) + T_k) / 2 (yamuk kuralı; okumanın kendisi değil).
3. Aralık katkısı = max(0, T_a − T_0) × Δt. Sıfıra kırpma okuma sıcaklığına değil aralık ortalamasına uygulanır: tek okuma T_0'ın altında olsa da T_a ≥ T_0 ise katkı yazılır; T_a < T_0 ise katkı 0'dır (T_a = T_0 da 0 verir). Olgunluk azalmaz.
4. M_k = M_(k−1) + aralık katkısı.

- Hesap kesindir (Fraction ya da kesin Decimal); T_a yuvarlanmaz, kayan nokta ve ara yuvarlama yoktur.
- Her satırın M_k değeri kesin kümülatif değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.75` → 1 basamakta `0.8`, `26.025` → 2 basamakta `26.03`; `half_even` olsaydı `0.8` ve `26.02` olurdu) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; ilk okuma `0`, `0.0`, `0.00` …). Yuvarlanmış önceki değerler toplanmaz.
- Sonuçlar ≥ 0'dır; `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`2.0` yine `2.0`, `-0` yine `-0`), ardından sabit adlı `maturity`. Satır sayısı ve sırası girdiyle aynıdır (numunelere göre yeniden dizilmez); her satırdaki değer o numunenin o okuma anına kadarki kümülatif olgunluğudur, numunenin son satırı toplam olgunluğudur.
- `maturity` adı girdi tablosunda varsa girdi geçersizdir (harf duyarlı: `Maturity` sorun değildir ve aynen taşınır).
- Satırsız tablo: yalnız `maturity` sütun adı eklenir, `rows` boş kalır. Üç sütun adının varlığı ve farklılığı, ad çakışması, `datum_temperature` ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); zaman ve sıcaklık hücreleri ile `datum_temperature` buna uyar. Bu hücrelerde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 20"`), `+20`, `.5`, `5.`, `20,5`, `1e1`, `NaN`, saat biçimi (`12:30`) ya da tarih desene uymaz ve geçersizdir; eksik okumaya varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.
- Kurala uymayan tek bir hücre ya da alan, ya da zaman sırası bozuk tek bir numune bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (iki numune iç içe; T_0 = −10; `decimals` 1):

Girdi: `{"table":{"columns":["numune","saat","sicaklik"],"rows":[["A","0","20"],["A","2","24"],["B","0","-15"],["A","4","18"],["B","1.5","-11"],["A","6","-12"],["B","3","-8"]]},"specimen_column":"numune","time_column":"saat","temperature_column":"sicaklik","datum_temperature":"-10","decimals":1}`

Hesap:
- A, t = 0: ilk okuma → 0 → `0.0`.
- A, t = 2: T_a = (20 + 24) / 2 = 22; (22 − (−10)) × 2 = 64 → M = 64 → `64.0`.
- B, t = 0: ilk okuma → `0.0`.
- A, t = 4: T_a = (24 + 18) / 2 = 21; 31 × 2 = 62 → M = 126 → `126.0`.
- B, t = 1.5: T_a = (−15 + −11) / 2 = −13 < −10 → katkı 0 → M = 0 → `0.0`.
- A, t = 6: T_a = (18 + (−12)) / 2 = 3; okuma −12 datumun altında olsa da kırpma ortalamaya uygulanır: 13 × 2 = 26 → M = 152 → `152.0`.
- B, t = 3: T_a = (−11 + −8) / 2 = −9.5; 0.5 × 1.5 = 0.75 → M = 0.75 (tam yarı) → `0.8`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["numune","saat","sicaklik","maturity"],"rows":[["A","0","20","0.0"],["A","2","24","64.0"],["B","0","-15","0.0"],["A","4","18","126.0"],["B","1.5","-11","0.0"],["A","6","-12","152.0"],["B","3","-8","0.8"]]}}}`, çıkış 0.

Örnek 2 (tek numune, düzensiz aralık; T_0 = 0; `decimals` 2; adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["not","sensor","t","T"],"rows":[["","K1","0","15.5"],["","K1","0.25","16"],["ara","K1","1","14.3"],["","K1","2.5","0"]]},"specimen_column":"sensor","time_column":"t","temperature_column":"T","datum_temperature":"0","decimals":2}`

Hesap:
- t = 0: `0.00`.
- t = 0.25: T_a = 15.75; 15.75 × 0.25 = 3.9375 → M = 3.9375 → `3.94`.
- t = 1: T_a = (16 + 14.3) / 2 = 15.15; 15.15 × 0.75 = 11.3625 → M = 15.3 → `15.30`.
- t = 2.5: T_a = (14.3 + 0) / 2 = 7.15; 7.15 × 1.5 = 10.725 → M = 26.025 (tam yarı, kesin değerden) → `26.03`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["not","sensor","t","T","maturity"],"rows":[["","K1","0","15.5","0.00"],["","K1","0.25","16","3.94"],["ara","K1","1","14.3","15.30"],["","K1","2.5","0","26.03"]]}}}`, çıkış 0.

Aynı girdi T_0 = −10 ve `decimals` 0 ile: katkılar 25.75 × 0.25 = 6.4375, 25.15 × 0.75 = 18.8625, 17.15 × 1.5 = 25.725; kümülatif 0, 6.4375, 25.3, 51.025 → `0`, `6`, `25`, `51`.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["numune","saat","sicaklik","maturity"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `datum_temperature` `-10` (sayı tipi), `decimals` `9` ya da tabloda olmayan sütun adı INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): A numunesinin saatleri tablo sırasıyla `0`, `2`, `2.0` (eşit zaman) ya da `0`, `4`, `2` (geri giden zaman); numune hücresi `""`; zaman hücresi `""`, `" 2"`, `"12:30"`; sıcaklık hücresi `"20,5"`, `"1e1"`; `datum_temperature` eksik ya da `"eksi on"`; `decimals` `-1`, `9` ya da `1.0`; `time_column` ile `temperature_column` aynı ad; `specimen_column` `null`; tabloda `maturity` adlı sütun var; fazladan alan (ör. `"function":"arrhenius"`).
