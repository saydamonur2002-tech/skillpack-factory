# air-density-correction 0.1.0 sözleşmesi

Görev: her satırda hava sıcaklığı (°C) ve basıncından (hPa) kuru hava yoğunluğunu (kg/m³), hız sütunu verilmişse yoğunluk düzeltmeli (normalleştirilmiş) rüzgâr hızını da hesaplar ve yeni sütunlar olarak en sona ekler. Kaynak: ideal gaz yasası ρ = p / (R·T) (genel fizik tanımı); kuru havanın özgül gaz sabiti ve deniz seviyesi standart yoğunluğu için U.S. Standard Atmosphere, 1976 (NOAA/NASA/USAF ortak yayını, ABD hükümeti belgesi, kamu malı; R = R*/M0 ≈ 287.053 J/(kg·K), ρ0 = 1.225 kg/m³). Bu sözleşme R'yi 287.05 olarak sabitler. Normalleştirilmiş hız V_n = V·(ρ/ρ0)^(1/3), rüzgâr gücü tanımı P = ½·ρ·A·V³'ten türetilir: ½·ρ0·A·V_n³ = ½·ρ·A·V³. Bu, IEC 61400-12 ailesindeki güç eğrisi yoğunluk normalleştirmesine karşılık gelir; IEC metni, tablosu ya da madde numarası kaynak alınmaz. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "temperature_column": ad, "pressure_column": ad, "speed_column": ad, "reference_density": ondalık metin, "decimals": 0–8 tam sayı}`; `table`, `temperature_column`, `pressure_column`, `decimals` zorunludur; `speed_column` ve `reference_density` ya ikisi birlikte verilir ya da ikisi de verilmez (yalnız biri verilirse girdi geçersizdir); başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın sıcaklık ve basıncından o satırın hava yoğunluğu ve (hız verilmişse) yoğunluk düzeltmeli hızı. Güç eğrisinden güç ya da enerji (power-curve-energy), yükseklikle basınç ya da hız dönüşümü (wind-shear-extrapolate), ortalama yoğunluk (table-column-stats) kapsam dışıdır.
- Kuru hava varsayılır: nem (bağıl nem, buhar basıncı) yok sayılır ve girdi olarak alınmaz. Nemli hava aynı sıcaklık ve basınçta kuru havadan biraz daha hafiftir; bu fark modellenmez.
- Güç düzeltmesi (P_n = P·ρ0/ρ, stall kontrollü türbin yöntemi) bu becerinin işi değildir; yalnız hız normalleştirmesi yapılır.
- Birimler sabittir: sıcaklık °C, basınç hPa (= mbar; 1 hPa = 100 Pa), yoğunluk kg/m³, hız girdideki birimde (genelde m/s; V_n aynı birimdedir). Kelvin, Pa ya da kPa girdisi dönüştürülmez ve denetlenemez (yanlış birim yanlış sonuç verir).
- 018-08 zincirinde `speed_normalized` sütunu doğrudan power-curve-energy'nin `speed_column` girdisi olabilir.

## Girdi değerleri

- `temperature_column` t: hava sıcaklığı, °C, ondalık metin; T = t + 273.15 > 0 olmalıdır (t > −273.15; `-273.15` ve altı geçersiz). Fiziksel olasılık denetimi (ör. −60 … +60 °C) yapılmaz.
- `pressure_column` p: mutlak hava basıncı, hPa, ondalık metin, p > 0 (`0` ve `-0` geçersiz).
- `speed_column` V: rüzgâr hızı, ondalık metin, V ≥ 0 (`-0` sıfırdır ve geçerlidir).
- `reference_density` ρ0: kg/m³, JSON metni olarak ondalık metin (`1.225` sayı tipi geçersiz), ρ0 > 0; varsayılan değer yoktur (genelde `"1.225"` verilir). Satır olmasa da doğrulanır.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. Yoğunluk ve düzeltilmiş hız aynı `decimals` ile yazılır.

## Hesap

Her satır için:

1. T = t + 273.15 (K), p_Pa = p × 100 (Pa), R = 287.05 J/(kg·K) (kesin ondalık değişmez).
2. ρ = p_Pa / (R × T) = 100·p / (287.05·(t + 273.15)). ρ kesin kesirdir (rasyonel).
3. Yalnız `speed_column` verilmişse: V_n = V × (ρ / ρ0)^(1/3); burada ρ kesin kesir değeridir (yazılan `air_density` değeri değil) ve küp kök pozitif gerçel küp köktür. V = 0 ise V_n = 0.

Sayısal kesinlik ve yuvarlama:

- `air_density`: ρ kesin kesirdir; kayan nokta ve ara yuvarlama yoktur. Kesin değerinden bir kez `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) ile yuvarlanır. Bu değere aşağıdaki iki adımlı kural UYGULANMAZ (kesin rasyonel değer doğrudan yuvarlanır).
- `speed_normalized` (irrasyonel olabilir): tanım olarak çıkış değeri, matematiksel (sonsuz kesinlikli) değer v* = V·(ρ/ρ0)^(1/3)'ün `decimals` kesir basamağına `half_up` yuvarlanmışıdır. Hesap: Decimal aritmetiğiyle, en az 50 anlamlı basamakla, mutlak hatası |v − v*| < 1e-40 olan bir v yaklaşığı bulunur (mutlak hata koşulu bağlayıcıdır; gerekirse daha çok basamak kullanılır; küp kök yöntemi — Newton yinelemesi vb. — serbesttir). Yazım: v önce 30 kesir basamağına `half_even` ile yuvarlanır (ara değer), ara değer `decimals` basamağına `half_up` ile yuvarlanır. Bu iki adım, v* 30 basamaklı ızgarada bir değerse (tam yarı dahil; ör. ρ/ρ0 tam küp olduğunda) ya da hedef yarım noktalardan en az 1e-30 uzaktaysa half_up(v*)'ı verir; test vektörleri yalnız bu iki türden girdi kullanır.
- Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.
- Her değer tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Sonuçlar ≥ 0 olduğundan eksi değer çıkmaz; `-0` yazılmaz (V = 0 → `0.0000`).
- 32 tam basamak sınırı: yuvarlanmış sonuçlardan birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil; ör. T çok küçük, p çok büyük) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`15.0` yine `15.0`), ardından sabit adlı `air_density` ve yalnız `speed_column` verilmişse `speed_normalized`. Satır sayısı ve sırası değişmez.
- `speed_column` yoksa `speed_normalized` sütunu yazılmaz; bu durumda girdi tablosunda `speed_normalized` adlı sütun bulunması serbesttir ve sütun aynen taşınır.
- Yazılacak sabit adlardan biri (`speed_normalized` yalnız `speed_column` verilmişse) girdi tablosunda varsa girdi geçersizdir (harf duyarlı: `Air_Density` sorun değildir).
- Satırlar bağımsızdır: aynı zaman damgası ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır. `reference_density`, `speed_column`/`reference_density` birlikteliği, adı geçen sütunların varlığı, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Sicaklik` ile `sicaklik` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen adlar (`temperature_column`, `pressure_column` ve verilmişse `speed_column`) tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem `reference_density` buna uyar. Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 15"`), `+15`, `.5`, `15.`, `15,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik ve sabit kesinlik kuralı; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler (ara değerler kısaltılmıştır)

Örnek 1 (hız sütunuyla, ρ0 = 1.225, `decimals` 4):

Girdi: `{"table":{"columns":["zaman","t","p","v"],"rows":[["00:00","15","1013.25","8"],["00:10","-10","950","10"],["00:20","35","1000","12.5"],["00:30","0","1000","0"]]},"temperature_column":"t","pressure_column":"p","speed_column":"v","reference_density":"1.225","decimals":4}`

Hesap:
- 00:00: T = 288.15; ρ = 101325 / (287.05 × 288.15) = 101325 / 82713.4575 = 1.2250122659906944… → `1.2250`; ρ/ρ0 = 1.0000100130536281…; V_n = 8 × 1.0000033376734026… = 8.0000267013872210… → `8.0000`.
- 00:10: T = 263.15; ρ = 95000 / 75537.2075 = 1.2576583533353413… → `1.2577`; ρ/ρ0 = 1.0266598802737480…; V_n = 10.0880880389211720… → `10.0881`.
- 00:20: T = 308.15; ρ = 100000 / 88454.4575 = 1.1305252762417315… → `1.1305`; ρ/ρ0 = 0.9228777765238624…; V_n = 12.1700232807377560… → `12.1700`.
- 00:30: T = 273.15; ρ = 100000 / 78407.7075 = 1.2753848210649444… → `1.2754`; V = 0 → V_n = 0 → `0.0000`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["zaman","t","p","v","air_density","speed_normalized"],"rows":[["00:00","15","1013.25","8","1.2250","8.0000"],["00:10","-10","950","10","1.2577","10.0881"],["00:20","35","1000","12.5","1.1305","12.1700"],["00:30","0","1000","0","1.2754","0.0000"]]}}}`, çıkış 0.

Örnek 2 (ızgarada değerler ve tam yarı; ρ0 = 0.125, `decimals` 1):

Girdi: `{"table":{"columns":["t","p","v"],"rows":[["-173.15","287.05","5"],["-173.15","358.8125","4"]]},"temperature_column":"t","pressure_column":"p","speed_column":"v","reference_density":"0.125","decimals":1}`

Hesap:
- Satır 1: T = 100; ρ = 28705 / (287.05 × 100) = 1 → `1.0`; ρ/ρ0 = 8, küp kök tam 2; V_n = 10 (ızgarada) → `10.0`.
- Satır 2: T = 100; ρ = 35881.25 / 28705 = 1.25 (tam yarı) → `1.3` (sıfırdan uzağa); ρ/ρ0 = 10; V_n = 4 × 10^(1/3) = 8.6177387601275348… → `8.6`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["t","p","v","air_density","speed_normalized"],"rows":[["-173.15","287.05","5","1.0","10.0"],["-173.15","358.8125","4","1.3","8.6"]]}}}`, çıkış 0.

Örnek 3 (hız yok; yalnız yoğunluk, `decimals` 3; tabloda `speed_normalized` adlı sütun serbestçe taşınır):

Girdi: `{"table":{"columns":["t","p","speed_normalized"],"rows":[["15","1013.25",""]]},"temperature_column":"t","pressure_column":"p","decimals":3}`

Hesap: ρ = 1.2250122659… → `1.225`. `speed_normalized` adı geçmeyen sütundur; boş hücresi denetlenmez.

Çıktı: `{"ok":true,"result":{"table":{"columns":["t","p","speed_normalized","air_density"],"rows":[["15","1013.25","","1.225"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["zaman","t","p","v","air_density","speed_normalized"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `reference_density` `"0"` ya da `speed_column` verilip `reference_density` verilmemesi INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): sıcaklık hücresi `"-273.15"`, `"-300"`, `""`, `" 15"`, `"15,0"`; basınç hücresi `"0"`, `"-0"` ya da `"-1013"`; hız hücresi `"-0.1"`; `reference_density` `"0"`, `"-1.225"` ya da sayı tipi `1.225`; yalnız `speed_column` ya da yalnız `reference_density` verilmiş; `temperature_column` ile `pressure_column` aynı ad; tabloda `air_density` adlı sütun var; `speed_column` verilmiş ve tabloda `speed_normalized` var; `decimals` `9`, `-1` ya da `2.0`; fazladan alan (ör. `"humidity_column":"rh"`); t `"-273.14999999"` ile p `"99999999999999999999999999999999"` (ρ ≈ 3.5·10^39, 32 tam basamağı aşar).
