# deposit-interest-net 0.1.0 sözleşmesi

Görev: her satırda vadeli mevduatın anapara, yıllık oran, gün sayısı, gün tabanı ve stopaj oranından basit faizle brüt faizi, stopajı ve net faizi hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: genel finans matematiğinin basit faiz tanımı (faiz = anapara × yıllık oran × süre, süre = gün / gün tabanı; 360 ve 365 tabanları "Actual/360" ve "Actual/365 Fixed" gün sayım geleneklerine karşılık gelir); kamu malı başvuru olarak 12 CFR Part 1030 (Regulation DD, Truth in Savings) Ek A'daki faiz hesap tanımları (ABD federal düzenlemesi). Formüller kendi sözlerimizle yazılmıştır; metin, tablo ya da kod kopyalanmamıştır. Stopaj yalnız verilen oranla çarpmadır; hiçbir ülkenin vergi tarifesi, oranı ya da istisnası becerinin içinde yoktur. Beceri yatırım, vergi ya da hukuki görüş vermez; yalnız verilen değerlerle aritmetik yapar.

Zincirdeki yeri: `csv-table-read` → `deposit-interest-net` → `table-xlsx-write` (057-01). Yalnız bu hesap adımını tanımlar; okuma, toplama, sıralama, eşik ve yazma başka becerilerin işidir.

Girdi: `{"table": ortak tablo, "id_column": ad, "principal_column": ad, "rate_column": ad, "days_column": ad, "day_basis": 360 | 365, "withholding_rate": ondalık metin | "withholding_column": ad, "gross_column": ad, "tax_column": ad, "net_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok.

- Zorunlu alanlar: `table`, `id_column`, `principal_column`, `rate_column`, `days_column`, `day_basis`, `gross_column`, `tax_column`, `net_column`, `decimals`.
- Stopaj oranı için `withholding_rate` ve `withholding_column` alanlarından tam olarak biri bulunur; ikisi birden ya da hiçbiri yoksa girdi geçersizdir. Bir alanın anahtarı yazılmışsa verilmiş sayılır; `null` değer geçersizdir.
- `day_basis` JSON tam sayısıdır ve yalnız `360` ya da `365` olabilir (`365.0`, `"365"`, `366` geçersiz).
- `withholding_rate` JSON dizgisi olarak ondalık metindir (`0.15` sayısı geçersiz, `"0.15"` geçerli), 0 ≤ w ≤ 1.
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8.
- `day_basis`, `withholding_rate` ve `decimals` satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`Gun` ≠ `gun`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`id_column`, `principal_column`, `rate_column`, `days_column` ve verilmişse `withholding_column`) tabloda bulunur ve birbirinden farklıdır.
- Yeni sütunlar (`gross_column`, `tax_column`, `net_column`) tabloda bulunmaz ve birbirinden farklıdır.

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre JSON dizgisi.
- Kimlik hücresi boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır, yalnız boşluktan oluşan hücre geçerli bir kimliktir. Kimlikler birbirinden farklıdır (birebir dizgi eşitliği); yinelenen kimlik girdiyi geçersiz yapar. Kimlik hesaba katılmaz.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boşluk, `+`, virgül, yüzde işareti, üs gösterimi ve boş hücre geçersizdir.
- Anapara P: ondalık metin, P ≥ 0.
- Yıllık oran r: ondalık metin, kesir olarak (`0.45` = %45; `45` yüzde değil 45 katı sayılır, dönüşüm yoktur), r ≥ 0.
- Gün d: tam sayı metni, desen `^(0|[1-9][0-9]{0,3})$`, 0 ≤ d ≤ 3660 (`32.0`, `032`, `-0`, `+5` geçersiz). Gün sayısı girdidir; tarihten gün hesaplanmaz.
- Stopaj oranı w (sütundan verilirse): ondalık metin, 0 ≤ w ≤ 1; satırdan satıra değişebilir.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta yoktur. B = `day_basis`.

- Brüt faiz: G = P × r × d / B (basit faiz; d = 0 ise G = 0).
- Stopaj: T = G × w, G'nin kesin değerinden.
- Net faiz: N = G − T = G × (1 − w), kesin değerlerden.
- Yuvarlama: G, T ve N ayrı ayrı, kesin değerden tek adımda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `10.005`→`10.01`) yuvarlanır. Ara yuvarlama yoktur; T ve N yuvarlanmış G'den hesaplanmaz.
- Bu yüzden yuvarlanmış G − yuvarlanmış T, yuvarlanmış N'den 10^−`decimals` kadar (2 basamakta 0.01) farklı olabilir (Örnek 1 V1, Örnek 2 T1). Bu fark hatası değildir ve düzeltilmez.
- Yazım: her zaman tam `decimals` kesir basamağıyla; `decimals` 0 ise nokta yazılmaz. Bütün değerler ≥ 0 olduğundan negatif sıfır çıkmaz (`-0` girdisi 0 sayılır).
- Sonuç sınırı: yuvarlanmış bir sonucun tam kısmı 32 basamağı aşarsa (değer ≥ 10^32) bütün girdi geçersizdir.
- Kapsam dışı: bileşik faiz (bkz. `compound-interest`), vade bozma ve erken çekim, kur farkı, vergi istisnaları, gerçek ya da kademeli stopaj tarifesi, fon/masraf kesintileri ve tarihten gün sayımı. Stopaj oranı her zaman istekte ya da sütunda verilir; kodda sabit değer yoktur.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `gross_column`, `tax_column`, `net_column`.
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır (`0.40` `0.40` kalır).
- Satırsız tablo: yalnız üç sütun adı eklenir, `rows` boş kalır; istek alanları ve sütun adları yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, çift anahtar ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

Örneklerdeki oranlar yalnız örnektir; hiçbir gerçek faiz ya da stopaj oranını yansıtmaz.

### Örnek 1: istekte stopaj oranı, 365 gün tabanı

Girdi:

```json
{"table":{"columns":["mevduat","anapara","oran","gun"],"rows":[["V1","100000","0.45","32"],["V2","250000","0.40","92"],["V3","50000","0.38","0"]]},"id_column":"mevduat","principal_column":"anapara","rate_column":"oran","days_column":"gun","day_basis":365,"withholding_rate":"0.15","gross_column":"brut","tax_column":"stopaj","net_column":"net","decimals":2}
```

Hesap:

- V1: G = 100000 × 0.45 × 32 / 365 = 1440000 / 365 = 3945.20547945… → `3945.21`; T = G × 0.15 = 591.78082191… → `591.78`; N = G × 0.85 = 3353.42465753… → `3353.42`. Yuvarlanmış değerlerden 3945.21 − 591.78 = 3353.43 bulunurdu; sözleşme `3353.42` yazar (0.01 fark).
- V2: G = 250000 × 0.40 × 92 / 365 = 9200000 / 365 = 25205.47945205… → `25205.48`; T = 3780.82191780… → `3780.82`; N = 21424.65753424… → `21424.66`.
- V3: d = 0 → G = T = N = 0 → `0.00`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["mevduat","anapara","oran","gun","brut","stopaj","net"],"rows":[["V1","100000","0.45","32","3945.21","591.78","3353.42"],["V2","250000","0.40","92","25205.48","3780.82","21424.66"],["V3","50000","0.38","0","0.00","0.00","0.00"]]}}}
```

### Örnek 2: sütundan stopaj oranı, 360 gün tabanı, tam yarı

Girdi:

```json
{"table":{"columns":["no","tutar","faiz_orani","vade_gun","stopaj_orani"],"rows":[["T1","1000.5","0.12","30","0.15"],["T2","20000","0.42","181","0.10"],["T3","20000","0.42","181","0"]]},"id_column":"no","principal_column":"tutar","rate_column":"faiz_orani","days_column":"vade_gun","day_basis":360,"withholding_column":"stopaj_orani","gross_column":"brut","tax_column":"stopaj","net_column":"net","decimals":2}
```

Hesap:

- T1: G = 1000.5 × 0.12 × 30 / 360 = 3601.8 / 360 = 10.005 (tam yarı) → `10.01`; T = 10.005 × 0.15 = 1.50075 → `1.50`; N = 10.005 × 0.85 = 8.50425 → `8.50`. Yuvarlanmış değerlerden 10.01 − 1.50 = 8.51 bulunurdu; sözleşme `8.50` yazar (0.01 fark).
- T2: G = 20000 × 0.42 × 181 / 360 = 1520400 / 360 = 4223.333… → `4223.33`; T = 422.333… → `422.33`; N = 3801 → `3801.00`.
- T3: w = 0 → G = 4223.333… → `4223.33`; T = 0 → `0.00`; N = 4223.333… → `4223.33`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["no","tutar","faiz_orani","vade_gun","stopaj_orani","brut","stopaj","net"],"rows":[["T1","1000.5","0.12","30","0.15","10.01","1.50","8.50"],["T2","20000","0.42","181","0.10","4223.33","422.33","3801.00"],["T3","20000","0.42","181","0","4223.33","0.00","4223.33"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 1'in isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["mevduat","anapara","oran","gun","brut","stopaj","net"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Örnek 1'de gün hücresi `"3661"`, `"32.0"` ya da `""`.
- Oran `"-0.01"` ya da anapara `"-1"`.
- `day_basis` `366` ya da `"365"`.
- `withholding_rate` `"1.01"` ya da `0.15` (dizgi değil); ya da hem `withholding_rate` hem `withholding_column` verilmiş; ya da ikisi de yok.
- Örnek 2'de stopaj oranı hücresi `"1.5"`.
- İki satırda aynı kimlik `"V1"`.
- `net_column` tabloda zaten var, ya da `gross_column` ile aynı ad.
- `decimals` `9` ya da `2.0`; satır olmasa da.
- Yuvarlanmış brüt faizin tam kısmı 32 basamağı aşıyor.
