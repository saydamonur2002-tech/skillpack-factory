# severance-pay 0.1.0 sözleşmesi

Görev: her satırda (bir çalışan) hizmet günü, son brüt ücret, istekte verilen tavan, asgari hizmet günü, yıl gün tabanı ve damga oranından kıdem tazminatı hakkını, esas ücreti, brüt tazminatı, damga vergisini ve net tazminatı hesaplar ve beş yeni sütun olarak en sona ekler. Kaynak: hizmet süresine ve ücret düzeyine bağlı işten ayrılma ödentisinin genel tanımı (her tam hizmet yılı için bir aylık ücret, yıl kesri gün oranıyla); kavram için kamuya açık başvuru ILO 158 sayılı Hizmet İlişkisine Son Verilmesi Sözleşmesi md. 12 (ödentinin hizmet süresi ve ücret düzeyine dayanması), kamu malı yapısal eşdeğer olarak 5 U.S.C. § 5595 (ABD federal çalışanlarına hizmet yılı ve ücret esaslı, sınırlı ödenti; ABD hükümeti metni). Bu becerinin formülü o metinlerin formülü değildir; tanımlar bu sözleşmenin kendi sözleriyledir ve hiçbir kanun, genelge, bordro yazılımı ya da muhasebe yayınından metin, tablo ya da kod kopyalanmamıştır.

Zincirdeki yeri: `csv-table-read` → `date-diff-days` → `severance-pay` → `table-xlsx-write` (059-03). Yalnız tazminat hesap adımını tanımlar; hizmet gününü tarihlerden önceki adım hesaplar (başlangıç ya da bitiş gününün sayılıp sayılmadığı o adımın işidir), okuma ve yazma başka becerilerin işidir.

Girdi: `{"table": ortak tablo, "id_column": ad, "days_column": ad, "wage_column": ad, "ceiling": ondalık metin | null, "min_days": tam sayı, "days_per_year": 360 | 365, "stamp_rate": ondalık metin, "eligible_column": ad, "capped_wage_column": ad, "gross_column": ad, "stamp_column": ad, "net_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur (`ceiling` anahtarı `null` değerle de olsa yazılır), başka alan yok.

## Kapsam

- Varsayım: bir yıllık hizmet için bir aylık ücret ödenir; yıl kesri gün / `days_per_year` oranıyla hesaplanır. Yıllar ayrıca tam yıl ve artık gün diye ayrılmaz ya da yuvarlanmaz.
- Son brüt ücret, aylık giydirilmiş brüt ücrettir ve kullanıcıdan gelir; beceri ücrete ek ödeme katmaz, ortalama almaz.
- Tavan, asgari hizmet günü, gün tabanı ve damga oranı istekte verilir; becerinin içinde hiçbir ülkenin ya da dönemin tavanı ya da oranı yoktur (değerler dönem dönem değişir).
- Gelir vergisi istisnası varsayılır; gelir vergisi hesaplanmaz ve sütunu yoktur.
- Kapsam dışı: fesih nedeni ve hak kazanma koşullarının hukuki değerlendirmesi (beceri hakkı yalnız gün eşiğiyle belirler), ihbar tazminatı, gecikme faizi, kısmi süreli ve aralıklı çalışmanın birleştirilmesi, tarihlerden gün sayımı, SGK ve işveren maliyeti.
- Beceri hukuki, vergi ya da SGK görüşü vermez; "hak" sütunu yalnız verilen gün eşiğinin aritmetik sonucudur, yasal bir hak tespiti değildir.

## İstek alanları

- `ceiling`: JSON dizgisi olarak ondalık metin, ≥ 0; ya da `null` (tavansız). Anahtar yoksa girdi geçersizdir.
- `min_days`: JSON tam sayısı, 0–3650 (`365.0`, `"365"`, `true` geçersiz). 0 ise her satır hak kazanır.
- `days_per_year`: JSON tam sayısı, yalnız `360` ya da `365` (`365.0`, `"365"`, `366` geçersiz).
- `stamp_rate`: JSON dizgisi olarak ondalık metin, 0 ≤ oran ≤ 1 (`0.0075` sayısı geçersiz).
- `decimals`: JSON tam sayısı (`2.0`, `"2"`, `true` geçersiz), 0–8.
- Bütün istek alanları ve adlar satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`Gun` ≠ `gun`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`id_column`, `days_column`, `wage_column`) tabloda bulunur ve birbirinden farklıdır.
- Yeni sütunlar (`eligible_column`, `capped_wage_column`, `gross_column`, `stamp_column`, `net_column`) tabloda bulunmaz ve birbirinden farklıdır.

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre (adı geçmeyen sütunlarda da) JSON dizgisi.
- Kimlik hücresi boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır, yalnız boşluktan oluşan hücre geçerli bir kimliktir. Her satır bir çalışandır: kimlikler birbirinden farklıdır (birebir dizgi eşitliği); yinelenen kimlik girdiyi geçersiz yapar. Kimlik hesaba katılmaz.
- Hizmet günü g: tam sayı metni, desen `^(0|[1-9][0-9]{0,4})$`, 0 ≤ g ≤ 36600 (`36600` geçerli; `36601`, `365.0`, `0365`, `-0`, `+5`, `""` geçersiz).
- Son brüt ücret Ü: ondalık metin, Ü ≥ 0; kesir basamağı `decimals`'tan fazla olabilir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre, boşluk, `+`, virgül, yüzde işareti ve üs gösterimi geçersizdir.
- Hak kazanmayan satırların gün ve ücret hücreleri de aynı kurallarla denetlenir.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta yoktur. `y(x)`: x'in `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `500.5`→`501`) yuvarlanmışı. Y = `days_per_year`.

- Hak: g ≥ `min_days` ise `"true"`, g < `min_days` ise `"false"` (küçük harf). g = `min_days` hak kazanır.
- Hak varsa:
  - Esas ücret E = min(Ü, `ceiling`); `ceiling` `null` ise E = Ü. Yazılan esas ücret y(E)'dir.
  - Brüt tazminat BT = y(E × g / Y). Hesap kesin E'den yapılır, yazılan (yuvarlanmış) esas ücretten değil (Örnek 2, S3).
  - Damga DV = y(BT × `stamp_rate`), yuvarlanmış brüt tazminattan.
  - Net tazminat NT = BT − DV, yuvarlanmış kalemlerden, kesin; ayrıca yuvarlanmaz. Böylece görünen brüt − damga = net tam tutar.
  - g = 0 (yalnız `min_days` 0 iken hak kazanır) ise BT = DV = NT = 0; esas ücret yine yazılır.
- Hak yoksa: `eligible_column` `"false"`; `capped_wage_column`, `gross_column`, `stamp_column`, `net_column` değerleri 0'dır ve `decimals` basamağıyla yazılır (`decimals` 2 → `0.00`).
- Yazım: bütün sayısal yeni değerler her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Bütün değerler ≥ 0'dır; negatif sıfır yazılmaz.
- Sonuç sınırı: yazılacak herhangi bir değerin tam kısmı 32 basamağı aşarsa (değer ≥ 10^32) bütün girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla, sonra `eligible_column`, `capped_wage_column`, `gross_column`, `stamp_column`, `net_column`.
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır.
- Satırsız tablo: yalnız beş sütun adı eklenir, `rows` boş kalır; istek alanları ve adlar yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, yinelenen JSON anahtarı ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

Örneklerdeki tavan, gün eşiği ve oranlar yalnız örnektir; hiçbir ülkenin ya da dönemin gerçek değerlerini yansıtmaz.

### Örnek 1: tavan, gün eşiği, 365 gün tabanı

Girdi:

```json
{"table":{"columns":["personel","gun","son_brut","birim"],"rows":[["K1","3650","30000","uretim"],["K2","1000","50000","satis"],["K3","364","25000","depo"],["K4","365","12345.678","idari"]]},"id_column":"personel","days_column":"gun","wage_column":"son_brut","ceiling":"40000","min_days":365,"days_per_year":365,"stamp_rate":"0.0075","eligible_column":"hak","capped_wage_column":"esas_ucret","gross_column":"brut_tazminat","stamp_column":"damga","net_column":"net_tazminat","decimals":2}
```

Hesap:

- K1: 3650 ≥ 365 → `true`; E = min(30000, 40000) = 30000; BT = 30000 × 3650 / 365 = 300000 → `300000.00`; DV = 300000 × 0.0075 = 2250 → `2250.00`; NT = `297750.00`.
- K2: E = min(50000, 40000) = 40000 (tavan); BT = 40000 × 1000 / 365 = 109589.0410958… → `109589.04`; DV = 109589.04 × 0.0075 = 821.9178 → `821.92`; NT = 109589.04 − 821.92 = `108767.12`.
- K3: 364 < 365 → `false`; dört sayısal sütun `0.00`.
- K4: 365 = 365 → `true`; E = 12345.678, yazılan `12345.68`; BT = 12345.678 × 365 / 365 = 12345.678 → `12345.68`; DV = 12345.68 × 0.0075 = 92.5926 → `92.59`; NT = `12253.09`. "birim" sütunu denetlenmeden kopyalanır.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["personel","gun","son_brut","birim","hak","esas_ucret","brut_tazminat","damga","net_tazminat"],"rows":[["K1","3650","30000","uretim","true","30000.00","300000.00","2250.00","297750.00"],["K2","1000","50000","satis","true","40000.00","109589.04","821.92","108767.12"],["K3","364","25000","depo","false","0.00","0.00","0.00","0.00"],["K4","365","12345.678","idari","true","12345.68","12345.68","92.59","12253.09"]]}}}
```

### Örnek 2: tavansız, gün eşiği 0, 360 gün tabanı, `decimals` 0, tam yarı

Girdi:

```json
{"table":{"columns":["no","gun","ucret"],"rows":[["S1","180","1001"],["S2","0","5000"],["S3","7300","2500.4"]]},"id_column":"no","days_column":"gun","wage_column":"ucret","ceiling":null,"min_days":0,"days_per_year":360,"stamp_rate":"0.01","eligible_column":"hak","capped_wage_column":"esas","gross_column":"brut","stamp_column":"damga","net_column":"net","decimals":0}
```

Hesap:

- S1: E = 1001; BT = 1001 × 180 / 360 = 500.5 (tam yarı) → `501`; DV = 501 × 0.01 = 5.01 → `5`; NT = `496`.
- S2: g = 0, `min_days` 0 → `true`; esas `5000`; BT = DV = NT = `0`.
- S3: E = 2500.4, yazılan `2500`; BT = 2500.4 × 7300 / 360 = 50702.555… → `50703` (yazılan 2500'den hesaplansaydı 50694.44… → 50694 olurdu; sözleşme kesin E'yi kullanır); DV = 50703 × 0.01 = 507.03 → `507`; NT = `50196`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["no","gun","ucret","hak","esas","brut","damga","net"],"rows":[["S1","180","1001","true","1001","501","5","496"],["S2","0","5000","true","5000","0","0","0"],["S3","7300","2500.4","true","2500","50703","507","50196"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 2'nin isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["no","gun","ucret","hak","esas","brut","damga","net"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Gün hücresi `"36601"`, `"365.0"`, `"0365"` ya da `""`; ücret hücresi `"-1"` ya da `"30,000"` (hak kazanmayan satırda da).
- `ceiling` anahtarı yok, `"-1"` ya da `40000` (dizgi değil).
- `min_days` `3651` ya da `"365"`; `days_per_year` `366`; `stamp_rate` `"1.01"`; `decimals` `9`; satır olmasa da.
- İki satırda aynı kimlik `"K1"`; kimlik hücresi `""`.
- `net_column` tabloda zaten var, ya da `gross_column` ile aynı ad; `days_column` ile `wage_column` aynı ad.
- Yazılacak bir değerin tam kısmı 32 basamağı aşıyor.
