# truck-cycle-count 0.1.0 sözleşmesi

Görev: her satırda (bir döküm ya da sevkiyat planı) döküm hızı, araç kapasitesi, mesafe, hız ve yükleme, boşaltma, bekleme sürelerinden araç çevrim süresini ve sürekli döküm için gereken transmikser sayısını hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: taşıma aracı çevrim süresinin tanımı (sabit süreler + gidiş ve dönüş yol süresi), US Army Field Manual FM 5-434, Earthmoving Operations (ABD hükümeti yayını, kamu malı), ve üretim dengesi: bir araç her çevrimde bir kapasite taşır, gereken araç sayısı = ⌈döküm hızı × çevrim süresi / araç kapasitesi⌉. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "placement_rate_column": ad, "truck_capacity_column": ad, "distance_column": ad, "speed_column": ad, "loading_time_column": ad, "unloading_time_column": ad, "waiting_time_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir planın çevrim süresi ve araç sayısı. Yükleyici ile kamyon eşleştirmesi (truck-shovel-match), santral üretim kapasitesi denetimi, trafik ya da hız profili, yedek araç payı, araçların kuyruklanması (bunching), vardiya ve toplam sefer sayısı, döküm süresi takvimi kapsam dışıdır. Sonuca yedek araç eklenmez.
- Bir satır bir plandır. Anahtar sütunu yoktur: aynı değerli satırlar ayrı ayrı hesaplanır, yinelenen satır hata değildir.
- Birimler: döküm hızı m³/saat, araç kapasitesi m³, mesafe km (santralden şantiyeye tek yön), hız km/saat (gidiş ve dönüş için aynı ortalama hız), yükleme, boşaltma ve bekleme süreleri saat. Çevrim süresi saat çıkar. Beceri birim dönüşümü yapmaz ve birimi denetleyemez: süreler dakika olarak verilecekse zincirde önceden table-column-divide ile saate çevrilir. Tutarlı başka birimler (ör. hepsi mil ve saat) aynı formülle doğru sonuç verir.
- Araç kapasitesi ve hız gibi kurum değerleri gömülü değildir; her satırda girdidir.
- 025-06 zincirinde girdi csv-table-read'den gelir, çıkış doğrudan table-xlsx-write'a gider.

## Girdi değerleri

Her satır için (sütunlardan):

- Q = `placement_rate_column`: istenen döküm hızı. Q > 0.
- K = `truck_capacity_column`: bir aracın taşıdığı beton hacmi. K > 0.
- D = `distance_column`: tek yön mesafe. D ≥ 0 (0: santral şantiyede).
- V = `speed_column`: ortalama hız. V > 0.
- t_y = `loading_time_column`, t_b = `unloading_time_column`, t_k = `waiting_time_column`: santralde yükleme, şantiyede boşaltma ve toplam bekleme (yıkama, kuyruk vb.) süreleri. Her biri ≥ 0.

İstek düzeyinde:

- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`1.0`, `"1"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. Yalnız `cycle_time` yazımına uygulanır.
- Yedi sütun adı alanı JSON metnidir (`null` geçersiz), tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez; bekleme yoksa tabloda `0` değerli bir sütun verilir).

## Hesap

Her satır için:

1. Çevrim süresi: T_ç = t_y + t_b + t_k + 2 × D / V.
2. T_ç > 0 olmalıdır; T_ç = 0 (D = 0 ve üç süre de 0) olan tek satır bütün girdiyi geçersiz yapar.
3. Gereken araç sayısı: N = ⌈Q × T_ç / K⌉ (tavana yuvarlama; Q × T_ç / K tam sayıysa değişmez, değilse bir üst tam sayı). T_ç > 0 olduğundan N ≥ 1'dir.

- Hesap kesindir (Fraction ya da kesin Decimal); kayan nokta ve ara yuvarlama yoktur. N, T_ç'nin kesin (yuvarlanmamış) değerinden hesaplanır; yazılan yuvarlanmış `cycle_time` kullanılmaz.
- `cycle_time` kesin T_ç'den bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.125` → 2 basamakta `1.13`; `half_even` olsaydı `1.12`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1.5` → 2 basamakta `1.50`).
- `truck_count` ondalıksız tam sayı metnidir (`10`; nokta, işaret ya da baştaki sıfır yok).
- Sonuçlar > 0'dır; `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış `cycle_time`'ın ya da `truck_count`'un tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`0.250` yine `0.250`), ardından sırasıyla sabit adlı `cycle_time` ve `truck_count`. Satır sayısı ve sırası değişmez.
- Bu iki addan biri girdi tablosunda varsa girdi geçersizdir (harf duyarlı: `Truck_count` sorun değildir ve aynen taşınır).
- Satırsız tablo: yalnız iki sütun adı eklenir, `rows` boş kalır. Sütun adlarının varlığı ve farklılığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Hiz` ile `hiz` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); adı geçen yedi sütunun hücreleri buna uyar. Bu hücrelerde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 9"`), `+9`, `.5`, `5.`, `0,25`, `1e1`, `NaN`, süre biçimi (`0:15`) desene uymaz ve geçersizdir; varsayılan değer verilmez. Desene uyan ama aralık koşulunu sağlamayan değer (`0` kapasite, `-0` hız, `-1` mesafe) de geçersizdir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.
- Kurala uymayan tek bir hücre, alan ya da T_ç = 0 olan tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Değerler yalnız örnektir.

Örnek 1 (`decimals` 2):

Girdi: `{"table":{"columns":["santiye","q","kap","mesafe","hiz","yukle","bosalt","bekle"],"rows":[["A","60","9","15","40","0.25","0.25","0.25"],["B","45","8","12","36","0.2","0.3","0.1"]]},"placement_rate_column":"q","truck_capacity_column":"kap","distance_column":"mesafe","speed_column":"hiz","loading_time_column":"yukle","unloading_time_column":"bosalt","waiting_time_column":"bekle","decimals":2}`

Hesap:
- A: T_ç = 0.25 + 0.25 + 0.25 + 2 × 15 / 40 = 0.75 + 0.75 = 1.5 → `1.50`. Q × T_ç / K = 60 × 1.5 / 9 = 10 (tam sayı, yukarı yuvarlama değiştirmez) → `10`.
- B: T_ç = 0.2 + 0.3 + 0.1 + 2 × 12 / 36 = 0.6 + 2/3 = 19/15 = 1.2666… → `1.27`. Q × T_ç / K = 45 × 19/15 / 8 = 57/8 = 7.125 → ⌈7.125⌉ = `8`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["santiye","q","kap","mesafe","hiz","yukle","bosalt","bekle","cycle_time","truck_count"],"rows":[["A","60","9","15","40","0.25","0.25","0.25","1.50","10"],["B","45","8","12","36","0.2","0.3","0.1","1.27","8"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 2; tam yarı; mesafe 0; bekleme 0; adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["plan","not","Q","K","D","V","ty","tb","tk"],"rows":[["C","","40","10","10","40","0.125","0.25","0.25"],["D","santralde","30","7","0","25","0.1","0.15","0"]]},"placement_rate_column":"Q","truck_capacity_column":"K","distance_column":"D","speed_column":"V","loading_time_column":"ty","unloading_time_column":"tb","waiting_time_column":"tk","decimals":2}`

Hesap:
- C: T_ç = 0.125 + 0.25 + 0.25 + 2 × 10 / 40 = 0.625 + 0.5 = 1.125 (tam yarı) → `1.13`. 40 × 1.125 / 10 = 4.5 → ⌈4.5⌉ = `5` (N kesin 1.125'ten; yuvarlanmış 1.13 kullanılmaz).
- D: T_ç = 0.1 + 0.15 + 0 + 2 × 0 / 25 = 0.25 → `0.25`. 30 × 0.25 / 7 = 15/14 = 1.0714… → `2`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["plan","not","Q","K","D","V","ty","tb","tk","cycle_time","truck_count"],"rows":[["C","","40","10","10","40","0.125","0.25","0.25","1.13","5"],["D","santralde","30","7","0","25","0.1","0.15","0","0.25","2"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["santiye","q","kap","mesafe","hiz","yukle","bosalt","bekle","cycle_time","truck_count"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9`, tabloda olmayan bir sütun adı ya da iki parametreye aynı sütun INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): satır `["E","30","7","0","25","0","0","0"]` (Örnek 1 sütunlarıyla; T_ç = 0); kapasite `"0"`; hız `"0"` ya da `"-0"`; mesafe `"-1"`; döküm hızı `"0"`; bekleme `"-0.1"`; süre hücresi `"0:15"`, `""`, `" 0.25"`; mesafe `"1e1"`; `decimals` `-1`, `9` ya da `2.0`; `waiting_time_column` eksik ya da `null`; `loading_time_column` ile `unloading_time_column` aynı ad; `speed_column` `"Hiz"` verilip tabloda `hiz` var; tabloda `cycle_time` adlı sütun var; fazladan alan (ör. `"spare_trucks":1`).
