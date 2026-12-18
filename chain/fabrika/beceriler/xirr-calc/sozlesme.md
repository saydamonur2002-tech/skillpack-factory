# xirr-calc 0.1.0 sözleşmesi

Görev: tarihli nakit akışları tablosundan, verilen arama aralığında, düzensiz aralıklı iç verim oranını (yıllık, para ağırlıklı getiri) bulup akış sayısı, en erken tarih ve en geç tarihle birlikte tek satırlık özet tablo olarak yazar. Kaynak: NIST Handbook 135, "Life-Cycle Costing Manual for the Federal Energy Management Program" (Fuller ve Petersen, 1995) ve OMB Circular A-94 (ABD hükümeti belgeleri, kamu malı): bugünkü değer iskonto çarpanı (1 + r)^−t ve iç verim oranının "bugünkü değerler toplamını sıfırlayan oran" tanımı; üssün yıl kesri olarak gün sayısı / 365 alınması bu sözleşmenin kendi seçimidir. Metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir. Bu sözleşme, herhangi bir hesap tablosu yazılımının (Excel, LibreOffice ya da başka) XIRR işleviyle aynı tanımı ya da aynı sonucu verdiğini iddia etmez.

Girdi: `{"table": ortak tablo, "date_column": ad, "amount_column": ad, "lower_rate": ondalık metin, "upper_rate": ondalık metin, "output_column": ad, "decimals": tam sayı}`; yedi alan da zorunludur, başka alan yok.

Sonuç: `{"table": {"columns": ["flow_count", "first_date", "last_date", output_column], "rows": [[akış sayısı, en erken tarih, en geç tarih, oran]]}}`; her zaman tam bir satır. Çıkış yeni tablodur: girdi tablosunun sütunları çıkışa aktarılmaz; `flow_count`, `first_date`, `last_date` adlarının girdi tablosunda bulunması sorun değildir.

## Kapsam

- Bir satır = bir nakit akışı. Tutar eksi ise portföye yatırılan (yatırımcıdan çıkan), artı ise portföyden geri dönen (yatırımcıya giren) paradır. Kalan portföy değeri hesaba katılacaksa, kullanıcı onu son tarihte artı bir akış satırı olarak verir; beceri bunu kendisi eklemez.
- t_i = (tarih_i − en erken tarih) / 365 yıl; gün farkı takvim günüdür, gün tabanı sabit 365'tir (artık yıl ayrımı yapılmaz, 366 kullanılmaz).
- f(r) = Σ a_i × (1 + r)^(−t_i), r > −1. Sonuç f(r) = 0 denkleminin `lower_rate` ile `upper_rate` arasındaki bir köküdür (yıllık oran, kesir olarak; `0.1000` = %10).
- Aralıkta birden çok kök olabilir. Beceri kök sayısını saptamaz, uyarmaz; aşağıdaki ikiye bölme yönteminin bulduğu kökü yazar. Bu kök en küçük ya da en büyük kök olmak zorunda değildir; hangi kökün bulunacağı yalnız aralık uçlarına ve yönteme bağlıdır ve belirlenimlidir. İki uçta f'nin işareti aynıysa (arada çift sayıda kök olsa bile) girdi geçersizdir.
- Kapsam dışı: başka gün tabanları (360, gerçek/gerçek), dönemlik (aylık) oran, zaman ağırlıklı getiri, vergi ve ücret düşümü, kök aralığının otomatik bulunması, Newton yöntemi ve başlangıç tahmini.
- Beceri yatırım tavsiyesi, alım-satım emri ya da SPK lisanslı yatırım danışmanlığı değildir; yalnız verilen akışlardan aritmetik hesap yapar.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yoktur, harf duyarlıdır (`Tarih` ≠ `tarih`); yalnız `""` boş sayılır; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız tam o adla eşleşir.
- `date_column` ve `amount_column` tabloda vardır ve birbirinden farklıdır. `output_column` boş olmayan bir addır ve `flow_count`, `first_date`, `last_date` adlarından biri olamaz (çıkış sütunları birbirinden farklıdır); girdi tablosunda bulunması sorun değildir.
- Tablo en az 2, en çok 1000 satırdır. Satırsız tablo ve tek satırlı tablo geçersizdir (işaret koşulu sağlanamaz). Üst sınır, her denemede satır başına bir üstel hesap gerektiren aramanın süre sınırı içinde bitmesi içindir.
- Tarih hücresi tam olarak `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` desenine uyar ve geçerli bir takvim günüdür (önceden uzatılmış Gregoryen takvim, yıl 0001–9999; artık yıl: 4'e bölünen, 100'e bölünüp 400'e bölünmeyenler hariç). `2023-02-29`, `2024-13-01`, `2024-1-5`, `20240101`, `0000-01-01`, boşluklu ya da saatli yazım (`2024-01-01T00:00`) ve `""` geçersizdir.
- Tarihlerin tablo sırasıyla artması gerekmez; en erken tarih tablonun herhangi bir satırında olabilir. Aynı tarih birden çok satırda geçebilir; satırlar birleştirilmez, her biri ayrı akış olarak sayılır ve toplama girer.
- Tutar hücresi ondalık metindir; sıfır olabilir. Sıfır tutarlı satır f'yi değiştirmez ama `flow_count`'a, en erken ve en geç tarihe dahildir.
- Tutarlar arasında en az bir artı (> 0) ve en az bir eksi (< 0) değer bulunmalıdır; yoksa girdi geçersizdir.
- `lower_rate` ve `upper_rate` ondalık metindir; `lower_rate` > −1, `upper_rate` ≤ 100 ve `lower_rate` < `upper_rate` (kesin; eşitlik geçersiz) olmalıdır. Yüzde değil kesir olarak verilir (`"0.1"` = %10; `"10%"` geçersiz).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır). Boş hücre, boşluk içeren hücre, `+5`, `5.`, `.5`, `1e3`, virgüllü yazım geçersizdir.
- `decimals` JSON tam sayısıdır, 1 ≤ `decimals` ≤ 8 (`0`, `9`, `2.0`, `"2"`, `true`, `null` geçersiz).
- Adı geçmeyen sütunların içeriği denetlenmez ve çıkışa aktarılmaz.

## Hesap

Kesin hesap mümkün değildir (kesirli üs, irrasyonel sonuç). Bu yüzden f'nin işareti, açıkça kurulan yerel bir Python `decimal` bağlamında hesaplanır ve sonuç bu bağlamın işlem sırasına bağlanır:

C = `Context(prec=60, rounding=ROUND_HALF_EVEN, Emin=-999999999, Emax=999999999, traps=[InvalidOperation, DivisionByZero, Overflow])`.

İç hesap bu bağlamdadır (60 anlamlı basamak, ROUND_HALF_EVEN); küresel bağlam (`getcontext()`) kullanılmaz ve değiştirilmez. `C.ln`, `C.exp`, `C.add`, `C.multiply`, `C.divide`, `C.minus` doğru yuvarlanmış (correctly rounded) işlemlerdir; bu yüzden işlem sırası aynı olan her uyumlu uygulama aynı 60 basamaklı değerleri verir. `C.power`/`**` ile kesirli üs, `math` modülü ve kayan nokta YASAKTIR.

İşaret işlevi g(x) (x kesin bir Decimal; ondalık metinden ya da aşağıdaki yarım noktadan yuvarlamasız kurulur):

1. D_i = tarih_i ile en erken tarih arasındaki gün sayısı (tam sayı, ≥ 0).
2. u = `C.add(Decimal(1), x)`; L = `C.ln(u)`.
3. S = `Decimal(0)`; tablo satır sırasıyla her satır için: t_i = `C.divide(Decimal(D_i), Decimal(365))`; y_i = `C.multiply(t_i, L)`; e_i = `C.exp(C.minus(y_i))`; S = `C.add(S, C.multiply(Decimal(a_i), e_i))`. Tutar metni Decimal'e kesin çevrilir.
4. g(x) = S'nin işareti: artı, eksi ya da sıfır (S tam sıfırsa).

Arama (s = 10^(−decimals); n'ler tam sayıdır; half_up(v) = v'nin `decimals` basamağa yarımda sıfırdan uzağa yuvarlanmış değerinin 1/s katı):

1. σ_lo = g(`lower_rate`), σ_hi = g(`upper_rate`).
2. σ_lo sıfırsa sonuç n = half_up(`lower_rate`); değilse σ_hi sıfırsa n = half_up(`upper_rate`); arama yapılmaz.
3. σ_lo = σ_hi ise (ikisi de sıfırdan farklı ve aynı işaretli) bütün girdi geçersizdir.
4. lo = half_up(`lower_rate`), hi = half_up(`upper_rate`). hi − lo ≥ 1 oldukça: mid = ⌊(lo + hi) / 2⌋ (aşağı yuvarlayan tam bölme, eksi sayılarda da); yarım nokta h = (mid + ½) × s, kesin Decimal olarak `(10·mid + 5) × 10^−(decimals+1)`; σ = g(h).
   - σ sıfırsa: sonuç h'nin half_up'ıdır (h ≥ 0 ise n = mid + 1, h < 0 ise n = mid) ve arama biter.
   - σ = σ_lo ise kök h'nin sağındadır: lo = mid + 1.
   - σ = σ_hi ise kök h'nin solundadır: hi = mid.
5. Döngü sıfır bulmadan biterse n = lo (= hi).

Sınanan her yarım nokta [`lower_rate`, `upper_rate`] içindedir (dolayısıyla > −1'dir), çünkü lo ≤ mid < hi'dir ve yuvarlama tekdüzedir. Sonuç n × s, `decimals` kesir basamağıyla yazılır; |sonuç| ≤ 100 olduğundan 32 tam basamak sınırı aşılamaz. Negatif sıfır yazılmaz.

Anlam: hesaplanan işaretler gerçek işaretlerle aynıysa, yazılan değer aralıktaki bir gerçek kökün `decimals` basamağa `half_up` yuvarlanmış hâlidir: son ızgara hücresinin iki yarım noktasında (ya da aralık ucunda) f'nin işareti değişir. Izgara hücresi içinde iki kök birden varsa (işaret iki kez değişip geri dönerse) yöntem onları göremez.

Teorik risk notu: g'nin her adımı 60 basamakla yuvarlanır. Bir yarım noktada (ya da aralık ucunda) gerçek f değeri, terimlerin büyüklüğüne göre yaklaşık 10^−58 kat küçüklükte ise, yani gerçek kök bir yarım noktaya (`decimals`+1'inci basamağı 5 olan sayıya) ya da bir aralık ucuna çok yakın ya da tam üzerindeyse, hesaplanan işaret gerçek işaretten farklı ya da sıfır çıkabilir. O durumda yazılan değer gerçek kökün yuvarlanmışından bir son basamak farklı olabilir; kök tam bir aralık ucundaysa uç sıfır yerine artı ya da eksi değerlendirilebilir ve girdi geçersiz sayılabilir (kökü aralığın içine alacak uçlar seçilmelidir). Her durumda bağlayıcı sonuç bu bölümde tanımlı işlemin sonucudur ve bayt bayt belirlenimlidir.

Kayan nokta kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":["flow_count","first_date","last_date",output_column],"rows":[[...]]}}}`.
- `flow_count`: satır sayısı (sıfır tutarlılar dahil), ondalıksız tam sayı metni. `first_date` en erken, `last_date` en geç tarihtir (tablo sırasından bağımsız), `YYYY-MM-DD` olarak girdideki gibi yazılır. Son sütun bulunan oran, tam `decimals` kesir basamağıyla.

## Hata

- Kurala uymayan tek bir hücre ya da alan, işaret koşulunun sağlanmaması ya da aralık uçlarında aynı işaret bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Bozuk JSON ve yinelenen JSON anahtarı protokol gereği `INVALID_JSON`'dur.

## Örnekler (elle hesaplanmış)

Örnek 1 (tam bir yıl, rasyonel kök; ilk satır en erken tarih değil):

Girdi:

```json
{"table":{"columns":["tarih","tutar","aciklama"],"rows":[["2024-12-31","1100","geri donus"],["2024-01-01","-1000","yatirim"]]},"date_column":"tarih","amount_column":"tutar","lower_rate":"-0.9","upper_rate":"1","output_column":"xirr","decimals":4}
```

Elle hesap: 2024 artık yıldır; 2024-01-01'den 2024-12-31'e 365 gün → t = 1. f(r) = −1000 + 1100 / (1 + r) → kök r = 0.1 (tam). f(−0.9) = −1000 + 11000 = 10000 > 0, f(1) = −1000 + 550 = −450 < 0, işaret değişir. Kök tam 0.1'dir; çevresindeki iki ızgara yarım noktası ondan ½ × 10^−4 uzaktadır, kök bir yarım noktanın üzerinde değildir → `0.1000`. Akış sayısı 2, en erken 2024-01-01, en geç 2024-12-31.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["flow_count","first_date","last_date","xirr"],"rows":[["2","2024-01-01","2024-12-31","0.1000"]]}}}
```

Örnek 2 (düzensiz aralık, kesirli üs, `decimals` 6):

Girdi:

```json
{"table":{"columns":["t","a"],"rows":[["2023-01-01","-1000"],["2023-07-01","-500"],["2024-01-01","1700"]]},"date_column":"t","amount_column":"a","lower_rate":"-0.9","upper_rate":"1","output_column":"getiri","decimals":6}
```

Elle hesap: gün farkları 0, 181, 365 → t = 0, 181/365, 1. f(r) = −1000 − 500 × (1 + r)^(−181/365) + 1700 / (1 + r). f(−0.9) ≈ 14433.75 > 0, f(1) ≈ −504.56 < 0. Yüksek kesinlikle: f(0.1609355) ≈ +0.000372 > 0 ve f(0.1609365) ≈ −0.000691 < 0; kök ≈ 0.16093585, iki yarım noktanın arasındadır → `0.160936`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["flow_count","first_date","last_date","getiri"],"rows":[["3","2023-01-01","2024-01-01","0.160936"]]}}}
```

Örnek 3 (iki kök; hangi kökün bulunacağını aralık belirler, `decimals` 2): akışlar 2021-01-01 `-100`, 2022-01-01 `230`, 2023-01-01 `-132` (gün farkları 0, 365, 730 → t = 0, 1, 2). f(r) = −100 + 230/(1 + r) − 132/(1 + r)²; kökler tam 0.1 ve 0.2.

- `lower_rate` `"-0.4"`, `upper_rate` `"0.15"`: f(−0.4) ≈ −83.33 < 0, f(0.15) ≈ +0.189 > 0 → kök 0.1 → satır `["3","2021-01-01","2023-01-01","0.10"]`.
- `lower_rate` `"0.15"`, `upper_rate` `"1"`: f(0.15) > 0, f(1) = −100 + 115 − 33 = −18 < 0 → kök 0.2 → satır `["3","2021-01-01","2023-01-01","0.20"]`.
- `lower_rate` `"0"`, `upper_rate` `"1"`: f(0) = −2 < 0, f(1) = −18 < 0, uçlarda aynı işaret (arada iki kök olduğu hâlde) → INVALID_INPUT, çıkış 2.

Geçersiz örnekler (hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2): bütün tutarlar artı ya da bütün tutarlar eksi (ya da hepsi sıfır); tek satırlı ya da satırsız tablo; tarih `2023-02-29` ya da `2024-1-5`; tutar `""`; `lower_rate` `"-1"`; `upper_rate` `"101"`; `lower_rate` = `upper_rate`; `decimals` `0` ya da `9`; `output_column` `"last_date"`; `date_column` ile `amount_column` aynı ad; 1001 satır.
