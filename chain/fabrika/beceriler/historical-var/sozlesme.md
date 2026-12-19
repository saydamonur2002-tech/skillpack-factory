# historical-var 0.1.0 sözleşmesi

Görev: bir getiri serisinden, istenen her güven düzeyi için tarihsel (ampirik, enterpolasyonsuz) yöntemle riske maruz değeri (VaR) ve beklenen kaybı (CVaR) getiri ve tutar olarak hesaplar ve güven düzeyi başına bir satırlık yeni tablo döndürür. Kaynak: riske maruz değer kavramı, belirli bir güven düzeyinde belirli bir dönemde aşılmaması beklenen kayıp eşiği olarak, ABD piyasa riski sermaye kuralı 12 CFR Part 3 Subpart F'de (OCC düzenlemesi, ABD hükümeti metni, kamu malı) tanımlıdır; eşik burada ampirik dağılımın alt yüzdeliği olarak, ampirik dağılım fonksiyonunun tersi (sıra istatistiği, enterpolasyonsuz) genel olasılık tanımıyla alınır; beklenen kayıp, kuyruktaki gözlemlerin ortalaması olarak bu sözleşmede tanımlanır. Hiçbir metin, tablo ya da kod kopyalanmamıştır; tanımlar bu sözleşmenin kendi sözleriyledir.

Bu beceri yatırım tavsiyesi, alım-satım emri, SPK lisanslı yatırım danışmanlığı ya da yasal sermaye yeterliliği hesabı değildir; yalnız verilen seriyle aritmetik yapar.

Girdi: `{"table": ortak tablo, "return_column": ad, "confidence_levels": [ondalık metin, ...], "portfolio_value": ondalık metin, "confidence_column": ad, "var_return_column": ad, "var_amount_column": ad, "cvar_return_column": ad, "cvar_amount_column": ad, "observations_column": ad, "decimals": tam sayı}`; on bir alanın hepsi zorunludur, başka alan yok.

## Kapsam

- Bir satır bir dönem getirisidir, kesir olarak (`0.012` = %1,2; yüzde değil). Getirilerin dönemi (gün, hafta, ay) kullanıcının seçimidir; VaR aynı dönem için yazılır.
- Zaman sırası önemsizdir: sonuç satır sırasından bağımsızdır.
- Kayıp artı sayı olarak yazılır: VaR getirisi 0.031 ise eşik kayıp %3,1'dir.
- Kapsam dışı: parametrik (varyans-kovaryans) ve Monte Carlo yöntemleri, getiri hesaplama (fiyattan getiriye geçiş zincirde başka becerinin işidir), ağırlıklandırılmış ya da filtrelenmiş tarihsel benzetim, yüzdelikte enterpolasyon, zaman ölçekleme (√t kuralı ya da başka), çok varlıklı portföy toplulaştırması, geriye dönük test ve yasal çarpanlar.

## Girdi kuralları

- Ortak tablo: `{"columns": [ad, ...], "rows": [[hücre, ...], ...]}`. Sütun adları boş olmayan, birbirinden farklı JSON metinleridir; her satır başlık genişliğindedir; bütün hücreler (adı geçmeyen sütunlarda da) JSON metnidir. Metin olmayan hücre (sayı, `null`, `true`) girdiyi geçersiz yapar.
- Adlar birebir dizgidir: kırpma ve Unicode normalleştirmesi yok, harf duyarlı (`Getiri` ≠ `getiri`); yalnız `""` boş sayılır ve geçersizdir; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve birebir eşleşir.
- `return_column` tabloda vardır. Adı geçmeyen sütunların içeriği denetlenmez ve çıkışa aktarılmaz.
- Tablo en az 1 satırdır. Satırsız tablo geçersizdir (gözlem olmadan yüzdelik tanımlanmaz).
- Getiri hücresi ondalık metindir; eksi, sıfır ve artı değerler geçerlidir. Alt sınır denetlenmez: −1'den küçük getiri (kaldıraçlı ya da açığa satış pozisyonu) de hesaba girer. Boş hücre (`""`) ve boşluk içeren hücre geçersizdir. Aynı getiri değerinin birden çok kez geçmesi geçerlidir (her biri ayrı gözlemdir).
- `confidence_levels`: JSON dizisi, 1–5 öğe; her öğe ondalık metin ve 1/2 ≤ c ≤ 0.9999 (iki uç dahil; `"1"`, `"0.99999"`, `"0.4"`, `"95"`, `"95%"` ve JSON sayısı geçersiz). Öğeler sayısal değerce birbirinden farklıdır: `"0.95"` ile `"0.950"` aynı düzeydir ve birlikte verilirse girdi geçersizdir.
- `portfolio_value`: ondalık metin ve > 0.
- Altı yeni sütun adı (`confidence_column`, `var_return_column`, `var_amount_column`, `cvar_return_column`, `cvar_amount_column`, `observations_column`) boş olmayan ve birbirinden farklı metinlerdir. Çıkış yeni tablodur: bu adların girdi tablosunda bulunması sorun değildir.
- `decimals` JSON tam sayısıdır, 0–8 (`2.0`, `"2"`, `true` geçersiz). Dört hesaplanan değerin hepsi bu basamakla yazılır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, boşluk, `+` ve üs yok; `-0` sıfırdır). Hem getiri hücreleri hem `confidence_levels` öğeleri hem `portfolio_value` buna uyar.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta ve yaklaşık Decimal hesabı kullanılmaz.

- n gözlem sayısı; getiriler sayısal değere göre küçükten büyüğe sıralanır: r_(1) ≤ r_(2) ≤ … ≤ r_(n). Eşit değerlerin sırası sonucu değiştirmez.
- Her güven düzeyi c için k = ⌈n × (1 − c)⌉, kesin kesirle (kayan nokta kullanılırsa 20 × (1 − 0.95) tam 1 yerine 1'den biraz büyük çıkıp k = 2 verebilir; doğrusu k = 1'dir). c ≤ 0.9999 < 1 ve n ≥ 1 olduğundan k ≥ 1; c ≥ 1/2 olduğundan k ≤ n.
- VaR getirisi = −r_(k). En kötü k'ıncı getiri artıysa (serinin alt kuyruğunda bile kazanç varsa) VaR getirisi eksi yazılır; bu bir hata değildir.
- VaR tutarı = VaR getirisi × `portfolio_value`.
- CVaR getirisi (beklenen kayıp) = −(r_(1) + … + r_(k)) / k, yani en küçük k getirinin ortalamasının eksisi. CVaR getirisi ≥ VaR getirisidir.
- CVaR tutarı = CVaR getirisi × `portfolio_value`.
- Tutarlar yuvarlanmış getiriden değil kesin getiriden hesaplanır.

Yazım:

- VaR getirisi, VaR tutarı, CVaR getirisi ve CVaR tutarı ayrı ayrı kesin değerlerinden `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `-0.015`→`-0.02`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Negatif sıfır yazılmaz (`0.0000`).
- Güven düzeyi hücresi istekteki metnin bayt bayt aynısıdır (`"0.950"` yine `"0.950"`).
- Gözlem hücresi n'nin başında sıfır olmayan ondalıksız tam sayı metnidir (`"10"`).
- 32 tam basamak sınırı: yuvarlanmış dört değerden biri ondalık metin desenine sığmazsa (ör. büyük getiri × büyük portföy değeri) bütün girdi geçersizdir.
- Belirlenimli: saat, yerel ayar ya da ortam kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası sabittir: `confidence_column`, `var_return_column`, `var_amount_column`, `cvar_return_column`, `cvar_amount_column`, `observations_column`. Girdi tablosunun sütunları çıkışa aktarılmaz.
- Satır sırası: `confidence_levels` istek sırasıyla, güven düzeyi başına bir satır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Zincir: getiri tablosu `csv-table-read` ile okunur (gerekirse fiyattan getiri `table-column-divide`, `table-column-subtract` ile üretilir); sonuç `table-threshold-flag`, `table-xlsx-write` gibi ortak tablo becerilerine aynen verilebilir.

## Örnekler (elle hesaplanmış)

### Örnek 1: 10 gözlem, üç güven düzeyi, `decimals` 4

Girdi:

```json
{"table":{"columns":["ay","getiri"],"rows":[["1","0.012"],["2","-0.031"],["3","0.004"],["4","-0.018"],["5","0.021"],["6","-0.047"],["7","0.009"],["8","-0.002"],["9","0.015"],["10","-0.026"]]},"return_column":"getiri","confidence_levels":["0.95","0.8","0.75"],"portfolio_value":"1000000","confidence_column":"guven","var_return_column":"var","var_amount_column":"var_tutar","cvar_return_column":"cvar","cvar_amount_column":"cvar_tutar","observations_column":"gozlem","decimals":4}
```

Elle hesap: sıralı getiriler −0.047, −0.031, −0.026, −0.018, −0.002, 0.004, 0.009, 0.012, 0.015, 0.021; n = 10.

- c = 0.95: k = ⌈10 × (1 − 0.95)⌉ = ⌈1/2⌉ = 1. VaR = 0.047 → `0.0470`; tutar 47000 → `47000.0000`. CVaR = 0.047 → `0.0470`; tutar `47000.0000`.
- c = 0.8: k = ⌈2⌉ = 2. VaR = 0.031 → `0.0310`, tutar `31000.0000`. CVaR = (0.047 + 0.031) / 2 = 0.039 → `0.0390`, tutar `39000.0000`.
- c = 0.75: k = ⌈2.5⌉ = 3. VaR = 0.026 → `0.0260`, tutar `26000.0000`. CVaR = (0.047 + 0.031 + 0.026) / 3 = 0.104 / 3 = 0.0346666… → `0.0347`; tutar 0.104 / 3 × 1000000 = 34666.666… → `34666.6667` (yuvarlanmış getiriden hesaplansaydı 34700 çıkardı; yanlıştır).
- "ay" sütunu çıkışa aktarılmaz.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["guven","var","var_tutar","cvar","cvar_tutar","gozlem"],"rows":[["0.95","0.0470","47000.0000","0.0470","47000.0000","10"],["0.8","0.0310","31000.0000","0.0390","39000.0000","10"],["0.75","0.0260","26000.0000","0.0347","34666.6667","10"]]}}}
```

### Örnek 2: bütün getiriler artı (eksi VaR), tam yarıda yuvarlama, `decimals` 2

Girdi:

```json
{"table":{"columns":["getiri","not"],"rows":[["0.01","a"],["0.03",""],["0.02","b"],["0.04",""]]},"return_column":"getiri","confidence_levels":["0.75","0.6"],"portfolio_value":"250","confidence_column":"c","var_return_column":"vr","var_amount_column":"vt","cvar_return_column":"cr","cvar_amount_column":"ct","observations_column":"n","decimals":2}
```

Elle hesap: sıralı 0.01, 0.02, 0.03, 0.04; n = 4.

- c = 0.75: k = ⌈4 × 0.25⌉ = 1. VaR = −0.01 → `-0.01`; tutar −0.01 × 250 = −2.5 → `-2.50`. CVaR = −0.01 → `-0.01`; tutar `-2.50`.
- c = 0.6: k = ⌈4 × 0.4⌉ = ⌈1.6⌉ = 2. VaR = −0.02 → `-0.02`; tutar −5 → `-5.00`. CVaR = −(0.01 + 0.02) / 2 = −0.015, tam yarıda sıfırdan uzağa → `-0.02`; tutar −0.015 × 250 = −3.75 → `-3.75`.

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["c","vr","vt","cr","ct","n"],"rows":[["0.75","-0.01","-2.50","-0.01","-2.50","4"],["0.6","-0.02","-5.00","-0.02","-3.75","4"]]}}}
```

### Geçersiz örnekler

Hepsi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2:

- Satırsız tablo; getiri hücresi `""` ya da `"1,2"`; `return_column` tabloda yok (`"Getiri"` ≠ `"getiri"`).
- `confidence_levels` boş dizi ya da 6 öğe; öğe `"1"`, `"0.4"`, `"95"`; `["0.95","0.950"]` (yinelenen düzey).
- `portfolio_value` `"0"` ya da `"-100"`; `decimals` `9`; altı yeni sütun adından ikisi aynı; fazla alan (`"method"`).
