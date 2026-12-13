# gas-sm3-to-kwh 0.1.0 sözleşmesi

Görev: her satırda standart koşuldaki gaz hacmini (Sm³) üst ısıl değerle çarparak enerjiyi kWh olarak hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: genel tanım enerji = hacim × hacimsel ısıl değer (E = V × H); birim bağıntıları NIST Special Publication 811 (Guide for the Use of the International System of Units, 2008), Ek B dönüşüm çarpanları (ABD hükümeti belgesi, kamu malı): 1 cal_IT = 4.1868 J ve 1 kWh = 3.6 MJ; bu sözleşme 1 kcal = 4.1868 kJ ve 1 kWh = 3600 kJ olarak sabitler. Isıl değer hesaplama standartlarının (ör. ISO 6976) metni ya da tablosu alınmaz; gerçek dağıtım şirketi ya da şebeke ısıl değeri gömülü değildir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "volume_column": ad, "calorific_value": C, "calorific_unit": "kWh/Sm3" | "kcal/Sm3", "decimals": 0–8 tam sayı}`; burada C = `{"column": ad} | {"constant": ondalık metin}` (tam olarak bir alan); bütün alanlar zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın hacmi ve ısıl değerinden o satırın enerjisi (kWh). Hacim düzeltmesi (ölçülen hacmin basınç, sıcaklık, sıkıştırılabilirlikle standart koşula çevrilmesi: gas-volume-correction), sayaç endeksinden tüketim (table-column-subtract), toplam enerji (table-group-sum), tarife ya da fatura (tiered-rate-apply) kapsam dışıdır.
- Hacim girdisi zaten standart koşuldaki hacimdir (Sm³). Standart koşulun hangi basınç ve sıcaklık olduğu (ör. 15 °C ya da 0 °C) denetlenmez ve hesaba girmez; hacim ve ısıl değerin aynı standart koşula ait olması kullanıcının sorumluluğudur.
- Isıl değer kullanıcının verdiği değerdir. Beceri üst (gross, superior) ile alt (net, inferior) ısıl değeri ayırt edemez ve denetlemez; görev tanımı üst ısıl değerdir. Varsayılan ısıl değer, şirket ya da bölge tablosu yoktur.
- Birimler: hacim Sm³; ısıl değer `calorific_unit` ile seçilen birimde (kWh/Sm³ ya da kcal/Sm³); sonuç her zaman kWh. Hacim birimi (m³, ft³) dönüştürülmez ve denetlenemez. MJ/Sm³ gibi başka ısıl değer birimleri desteklenmez (bu sürümde `calorific_unit` yalnız iki değer alır).
- 019-01 zincirinde `energy_kwh` sütunu table-group-sum'a gider; toplam, yazılmış (yuvarlanmış) satır değerlerinin toplamıdır. Toplamı yuvarlama farkı olmadan isteyen kullanıcı `decimals` değerini yeterince büyük seçer.

## Girdi değerleri

- `volume_column` V: hacim, Sm³, ondalık metin, V ≥ 0 (`0` ve `-0` geçerlidir, `-0` sıfırdır; eksi hacim geçersizdir).
- `calorific_value` H: ondalık metin, H > 0 (`0` ve `-0` geçersiz). `{"constant": ...}` ise değer JSON metnidir (`{"constant": 10.64}` sayı tipi geçersiz) ve satır olmasa da doğrulanır. `{"column": ...}` ise her satır ayrı doğrulanır ve satırdan satıra farklı olabilir. Nesnede iki alan birden (`column` ve `constant`), hiç alan ya da başka bir alan varsa girdi geçersizdir.
- `calorific_unit`: JSON metni ve birebir şu iki değerden biri: `"kWh/Sm3"` ya da `"kcal/Sm3"` (ASCII, harf duyarlı, kırpma yok). `"kwh/sm3"`, `"kWh/Sm³"` (üst simge ³), `"kWh/m3"`, `" kWh/Sm3"`, `"MJ/Sm3"`, boş metin geçersizdir. Satır olmasa da doğrulanır. Varsayılan yoktur.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.

## Hesap

Her satır için:

- `calorific_unit` `"kWh/Sm3"` ise: E = V × H.
- `calorific_unit` `"kcal/Sm3"` ise: E = V × H × 4.1868 / 3600 = V × H × 0.001163 (4.1868 / 3600 = 1163 / 1000000 tam olarak; çarpan kesin ondalıktır, yaklaşık değil).
- Hesap kesindir (Fraction ya da kesin Decimal çarpımı); kayan nokta ve ara yuvarlama yoktur.
- E kesin değerinden bir kez `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `1.365` → 2 basamakta `1.37`; `half_even` olsaydı `1.36` olurdu) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `1050`, 2 basamakta `1050.00`). Sıfır sonuç `0`, `0.00` gibi yazılır; `-0` yazılmaz (V ≥ 0 ve H > 0 olduğundan eksi sonuç çıkmaz).
- 32 tam basamak sınırı: yuvarlanmış sonucun tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`100.0` yine `100.0`, `-0` yine `-0`), ardından sabit adlı tek yeni sütun `energy_kwh`. Satır sayısı ve sırası değişmez.
- Girdi tablosunda `energy_kwh` adlı sütun varsa girdi geçersizdir (harf duyarlı: `Energy_kWh` sorun değildir ve aynen taşınır).
- Satırlar bağımsızdır: aynı abone, aynı sayaç, aynı dönem ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız `energy_kwh` sütun adı eklenir, `rows` boş kalır. `volume_column` ve verilmişse `calorific_value.column` sütunlarının varlığı, `calorific_value.constant`, `calorific_unit`, ad çakışmaları ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Hacim` ile `hacim` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen adlar (`volume_column` ve verilmişse `calorific_value.column`) tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem `calorific_value.constant` buna uyar. Adı geçen sayı sütunlarında boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 100"`), `+100`, `.5`, `100.`, `100,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer (0 gibi) verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (sabit ısıl değer, kWh/Sm³, `decimals` 2; tam yarı ve `-0`):

Girdi: `{"table":{"columns":["abone","donem","hacim_sm3"],"rows":[["A1","2026-01","100"],["A1","2026-02","12.345"],["B7","2026-01","0"],["B7","2026-02","0.13"],["C3","2026-01","-0"]]},"volume_column":"hacim_sm3","calorific_value":{"constant":"10.5"},"calorific_unit":"kWh/Sm3","decimals":2}`

Hesap:
- 100 × 10.5 = 1050 → `1050.00`.
- 12.345 × 10.5 = 129.6225 → `129.62`.
- 0 × 10.5 = 0 → `0.00`.
- 0.13 × 10.5 = 1.365 (tam yarı) → `1.37` (sıfırdan uzağa).
- −0 sıfırdır: 0 → `0.00` (`-0.00` yazılmaz; girdi hücresi `-0` aynen kalır).

Çıktı: `{"ok":true,"result":{"table":{"columns":["abone","donem","hacim_sm3","energy_kwh"],"rows":[["A1","2026-01","100","1050.00"],["A1","2026-02","12.345","129.62"],["B7","2026-01","0","0.00"],["B7","2026-02","0.13","1.37"],["C3","2026-01","-0","0.00"]]}}}`, çıkış 0.

Örnek 2 (sütundan ısıl değer, kcal/Sm³, `decimals` 2; adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["sayac","hacim","ust_isil_kcal","not"],"rows":[["S1","1000","9155",""],["S2","250.5","8250","tahmini"],["S3","1","9000.5","x"]]},"volume_column":"hacim","calorific_value":{"column":"ust_isil_kcal"},"calorific_unit":"kcal/Sm3","decimals":2}`

Hesap (çarpan 0.001163):
- S1: 1000 × 9155 = 9155000; × 0.001163 = 10647.265 (tam yarı) → `10647.27` (`half_even` olsaydı `10647.26`).
- S2: 250.5 × 8250 = 2066625; × 0.001163 = 2403.484875 → `2403.48`.
- S3: 1 × 9000.5 × 0.001163 = 10.4675815 → `10.47`.
- `not` sütunu adı geçmediği için boş hücresi denetlenmez.

Çıktı: `{"ok":true,"result":{"table":{"columns":["sayac","hacim","ust_isil_kcal","not","energy_kwh"],"rows":[["S1","1000","9155","","10647.27"],["S2","250.5","8250","tahmini","2403.48"],["S3","1","9000.5","x","10.47"]]}}}`, çıkış 0.

Örnek 3 (`decimals` 0, nokta yazılmaz; tam yarı):

Girdi: `{"table":{"columns":["v"],"rows":[["3"],["1"],["0.4"]]},"volume_column":"v","calorific_value":{"constant":"0.5"},"calorific_unit":"kWh/Sm3","decimals":0}`

Hesap: 3 × 0.5 = 1.5 → `2`; 1 × 0.5 = 0.5 → `1`; 0.4 × 0.5 = 0.2 → `0`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["v","energy_kwh"],"rows":[["3","2"],["1","1"],["0.4","0"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["sayac","hacim","ust_isil_kcal","not","energy_kwh"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `calorific_unit` `"MJ/Sm3"`, `calorific_value` `{"constant":"0"}`, `calorific_value.column` tabloda olmayan bir ad ya da `decimals` `9` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): hacim hücresi `"-1"`, `""`, `" 100"`, `"100,5"`, `"1e3"`; ısıl değer hücresi ya da sabiti `"0"`, `"-0"`, `"-10.5"`; `calorific_value` `{"constant":10.5}` (sayı tipi), `{"column":"h","constant":"10"}`, `{}`; `calorific_unit` `"kwh/sm3"`, `"kWh/Sm³"`, `"kcal/m3"`; `volume_column` ile `calorific_value.column` aynı ad; `volume_column` tabloda yok (ör. `"Hacim"` verilip tabloda `hacim` var); tabloda `energy_kwh` adlı sütun var; `decimals` `-1`, `9` ya da `2.0`; fazladan alan (ör. `"standard_temperature":"15"`); V `"99999999999999999999999999999999"` ile sabit H `"10"`, kWh/Sm3 (E ≈ 10^33, 32 tam basamağı aşar).
