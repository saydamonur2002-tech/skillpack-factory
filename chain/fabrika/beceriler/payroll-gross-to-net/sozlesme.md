# payroll-gross-to-net 0.1.0 sözleşmesi

Görev: her satırda (bir çalışanın bir ayı) brüt ücrete istekte verilen kesinti oranlarını, kümülatif matraha göre artan oranlı gelir vergisi dilimlerini ve damga vergisi oranını uygulayıp kesintileri, vergi matrahını, yeni kümülatif matrahı, gelir vergisini, damga vergisini ve net ücreti yeni sütunlar olarak en sona ekler. Kaynak: genel bordro aritmetiği (net = brüt − çalışan kesintileri − vergiler); tavanlı oran kesintisi (kesinti = oran × min(ücret, tavan)) ve dilimli artan oranlı tarifenin uygulanışı için kamu malı başvuru olarak ABD Gelir İdaresi (IRS) Publication 15 (Circular E, Employer's Tax Guide; sosyal güvenlik vergisinin ücret tabanına kadar oranla kesilmesi) ve Publication 15-T (Federal Income Tax Withholding Methods; yüzde yöntemiyle dilimli kesinti) belgeleri (ABD hükümeti eserleri). Kümülatif matrah farkıyla aylık vergi bulma, artan oranlı tarifenin genel matematiğidir. Tanımlar bu sözleşmenin kendi sözleriyledir; hiçbir kanun, genelge, bordro yazılımı ya da muhasebe yayınından metin, tablo ya da kod kopyalanmamıştır.

Zincirdeki yeri: `csv-table-read` → `payroll-gross-to-net` → (`table-group-sum`) → `table-xlsx-write` (059-01, 059-08, 059-10). Yalnız bir ayın brütten nete hesap adımını tanımlar; okuma, birleştirme, toplama, sıralama, eşik ve yazma başka becerilerin işidir.

Girdi: `{"table": ortak tablo, "id_column": ad, "gross_column": ad, "prior_base_column": ad, "deductions": [kesinti, ...], "brackets": [dilim, ...], "stamp_rate": ondalık metin, "base_column": ad, "cum_base_column": ad, "income_tax_column": ad, "stamp_column": ad, "net_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunludur, başka alan yok.

## Kapsam

- Bütün oranlar, tavanlar ve dilim sınırları istekte verilir; becerinin içinde hiçbir ülkenin ya da yılın oranı, tavanı, dilimi ya da damga oranı yoktur (değerler yıl yıl değişir).
- Kapsam dışı: asgari ücret istisnası, engellilik indirimi, asgari geçim indirimi (AGİ), teşvikler ve prim destekleri, SGK prim günü hesabı, kısmi ay ve eksik gün hesabı, işveren payları ve işveren maliyeti, kümülatif matrahın önceki aylardan türetilmesi, ay sırası. Bunlar ya başka becerilerin işidir ya da hiç modellenmez.
- Beceri hukuki, vergi ya da SGK görüşü vermez; yalnız verilen değerlerle aritmetik yapar. Sonuç resmî bir bordro beyanı değildir.

## İstek alanları

- `deductions`: JSON dizisi, 1–5 öğe. Her öğe tam olarak üç anahtarlı nesnedir: `{"name": ad, "rate": ondalık metin, "ceiling": ondalık metin | null}`. `ceiling` anahtarı her zaman yazılır; `null` tavansız demektir. Eksik ya da fazla anahtar geçersizdir.
  - `name` yeni sütunun adıdır (bkz. Adlar).
  - `rate` kesir olarak oran (`"0.14"` = %14; `"14"` 1'den büyük olduğu için geçersizdir; yüzde dönüşümü yoktur), 0 ≤ rate ≤ 1.
  - `ceiling` ondalık metin, ≥ 0 (`"0"` geçerlidir ve kesintiyi 0 yapar).
- `brackets`: JSON dizisi, 1–10 öğe. Her öğe tam olarak iki anahtarlı nesnedir: `{"upto": ondalık metin | null, "rate": ondalık metin}`.
  - Son öğenin `upto` değeri `null`'dır (üst sınırsız dilim); son öğe dışındakilerin `upto` değeri ondalık metindir. Son öğede metin ya da önceki bir öğede `null` geçersizdir. Tek öğeli dizi düz oranlı tarifedir ve `upto` değeri `null`'dır.
  - `upto` değerleri sayısal değerce kesin artandır ve ilki > 0'dır (`"100"` ile `"100.0"` eşittir → geçersiz).
  - `rate` 0 ≤ rate ≤ 1. Dilim oranlarının artan olması gerekmez.
- `stamp_rate`: ondalık metin, 0 ≤ oran ≤ 1; brüt üzerinden uygulanır.
- Ondalık metin istek alanlarında JSON dizgisidir (`0.14` sayısı geçersiz, `"0.14"` geçerli).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8.
- `deductions`, `brackets`, `stamp_rate`, `decimals` ve bütün adlar satır olmasa da doğrulanır.

## Adlar

- Her ad boş olmayan JSON dizgisidir. Ad kırpılmaz ve harf duyarlıdır (`Brut` ≠ `brut`); eşleşme birebir dizgi eşitliğiyle yapılır. Yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve yalnız birebir aynı başlıkla eşleşir.
- Girdi sütunları (`id_column`, `gross_column`, `prior_base_column`) tabloda bulunur ve birbirinden farklıdır.
- Yeni sütunlar (her kesintinin `name` değeri ve `base_column`, `cum_base_column`, `income_tax_column`, `stamp_column`, `net_column`) tabloda bulunmaz ve hepsi birbirinden farklıdır (iki kesinti aynı adı taşıyamaz; kesinti adı beş sabit çıkış adından biriyle aynı olamaz).

## Hücreler

- Ortak tablo: sütun adları boş değil ve benzersiz, her satır başlık genişliğinde, her hücre (adı geçmeyen sütunlarda da) JSON dizgisi.
- Kimlik hücresi boş olamaz (`""` geçersiz); kırpılmaz, harf duyarlıdır, yalnız boşluktan oluşan hücre geçerli bir kimliktir. Kimlik yinelenebilir (aynı çalışanın farklı ayları ayrı satırlardır); her satır ötekilerden bağımsız hesaplanır. Kimlik hesaba katılmaz.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Boş hücre, boşluk, `+`, virgül, yüzde işareti ve üs gösterimi geçersizdir.
- Brüt ücret B: ondalık metin, B ≥ 0 ve değerce 10^−`decimals` katı (`decimals` 2 iken `"1000.25"` ve `"1000.250"` geçerli, `"1000.255"` geçersiz; `decimals` 0 iken `"1000.5"` geçersiz).
- Önceki kümülatif matrah P: ondalık metin, P ≥ 0, değerce 10^−`decimals` katı. Yılın ilk ayında `"0"`'dır. P çoğunlukla önceki ayın `cum_base_column` çıktısıdır; beceri bunu başka satırdan bulmaz.
- Bu iki kural, matrah, kümülatif matrah ve netin yuvarlamasız ve tam `decimals` basamakla yazılabilmesini sağlar.
- Adı geçmeyen sütunların hücreleri denetlenmez (dizgi olmaları dışında) ve olduğu gibi kopyalanır.

## Hesap

Bütün aritmetik kesin kesirle (Fraction) yapılır; kayan nokta yoktur. `y(x)`: x'in `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `140.035`→`140.04`) yuvarlanmışı.

- Kesinti i: Kᵢ = y(rateᵢ × min(B, ceilingᵢ)); `ceiling` `null` ise Kᵢ = y(rateᵢ × B). Her kesinti ayrı ayrı, kesin değerinden tek adımda yuvarlanır.
- Bu ayın vergi matrahı: M = B − ΣKᵢ, yuvarlanmış kesintilerden, kesin. M < 0 ise (kesintiler brütü aşıyor) bütün girdi geçersizdir. Örnek: iki kesinti `"0.6"` ve `"0.6"`, tavansız, B = 100 → ΣK = 120 > 100 → geçersiz.
- Yeni kümülatif matrah: KM = P + M.
- Vergi fonksiyonu V(x), x ≥ 0: k dilim için alt sınırlar A₁ = 0, Aⱼ = `upto`ⱼ₋₁, üst sınırlar Üⱼ = `upto`ⱼ (son dilimde sonsuz). V(x) = Σⱼ rateⱼ × max(0, min(x, Üⱼ) − Aⱼ). Dilimler kümülatif matraha uygulanır; bir dilimin tam sınırındaki değer o dilimdedir, fonksiyon süreklidir.
- Gelir vergisi: GV = y(V(KM) − V(P)). Fark kesin hesaplanır ve bir kez yuvarlanır; V(KM) ve V(P) ayrı ayrı yuvarlanmaz. Böylece bir ay dilim sınırını geçtiğinde matrahın sınırın altındaki kısmı eski, üstündeki kısmı yeni dilim oranıyla vergilenir (Örnek 1, C2 ve C3).
- Damga vergisi: DV = y(B × `stamp_rate`).
- Net ücret: N = B − ΣKᵢ − GV − DV, yuvarlanmış kalemlerden, kesin; N ayrıca yuvarlanmaz. Bu yüzden bordroda görünen kalemlerin toplamı brütü tam verir. N, yuvarlanmamış kalemlerle hesaplanan kesin netin yuvarlanmışından 10^−`decimals` kadar ya da daha fazla farklı olabilir (Örnek 1, C5); bu hata değildir ve düzeltilmez.
- N negatif olabilir (ör. kesintiler brütün tamamını alır, damga > 0; Örnek 2, D1); eksi işaretle yazılır. Diğer yeni değerler ≥ 0'dır.
- Yazım: bütün yeni değerler her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (`-0`, `-0.00` çıkmaz).
- Sonuç sınırı: yazılacak herhangi bir değerin tam kısmı 32 basamağı aşarsa (değeri ≥ 10^32 ya da ≤ −10^32) bütün girdi geçersizdir.

## Çıkış

- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Sütun sırası: girdi sütunları aynı sırayla; sonra kesinti sütunları `deductions` sırasıyla; sonra `base_column`, `cum_base_column`, `income_tax_column`, `stamp_column`, `net_column`.
- Satır sırası girdiyle aynıdır; girdi hücreleri bayt bayt değişmeden kopyalanır (`"30000"` `"30000"` kalır, `"30000.00"` olmaz).
- Satırsız tablo: yalnız yeni sütun adları eklenir, `rows` boş kalır; istek alanları ve adlar yine doğrulanır.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; saat, yerel ayar ve ortam kullanılmaz.

## Hata

- Kurala uymayan tek bir alan ya da hücre bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Bozuk JSON, BOM, yinelenen JSON anahtarı ve boyut sınırı ortak çağrı katmanının kurallarıdır; bu sözleşme onları değiştirmez.

## Örnekler (elle hesaplanmış)

Örneklerdeki oranlar, tavanlar ve dilimler yalnız örnektir; hiçbir ülkenin ya da yılın gerçek değerlerini yansıtmaz.

### Örnek 1: iki tavanlı kesinti, üç dilim, dilim geçişi, tam yarı, kalem yuvarlaması

Girdi:

```json
{"table":{"columns":["calisan","ay","brut","onceki_matrah"],"rows":[["C1","2026-01","30000","0"],["C2","2026-04","30000","90000"],["C3","2026-01","150000","0"],["C4","2026-01","1000.25","0"],["C5","2026-01","1000.02","0"]]},"id_column":"calisan","gross_column":"brut","prior_base_column":"onceki_matrah","deductions":[{"name":"sgk_isci","rate":"0.14","ceiling":"120000"},{"name":"issizlik_isci","rate":"0.01","ceiling":"120000"}],"brackets":[{"upto":"100000","rate":"0.15"},{"upto":"250000","rate":"0.20"},{"upto":null,"rate":"0.27"}],"stamp_rate":"0.0075","base_column":"gv_matrahi","cum_base_column":"kumulatif_matrah","income_tax_column":"gelir_vergisi","stamp_column":"damga_vergisi","net_column":"net","decimals":2}
```

V(x) = 0.15 × min(x, 100000) + 0.20 × max(0, min(x, 250000) − 100000) + 0.27 × max(0, x − 250000).

Hesap:

- C1: K₁ = 0.14 × 30000 = 4200 → `4200.00`; K₂ = 0.01 × 30000 = 300 → `300.00`; M = 30000 − 4500 = 25500; KM = 0 + 25500 = 25500; GV = V(25500) − V(0) = 3825 → `3825.00`; DV = 30000 × 0.0075 = 225 → `225.00`; N = 30000 − 4200 − 300 − 3825 − 225 = `21450.00`.
- C2 (dilim geçişi): M = 25500 (C1 gibi); KM = 90000 + 25500 = 115500; V(115500) = 15000 + 0.20 × 15500 = 18100; V(90000) = 13500; GV = 4600 → `4600.00` (10000'i %15, 15500'ü %20); DV = `225.00`; N = 30000 − 4500 − 4600 − 225 = `20675.00`.
- C3 (tavan ve ay içinde dilim geçişi): min(150000, 120000) = 120000; K₁ = 16800, K₂ = 1200; M = 150000 − 18000 = 132000; KM = 132000; GV = 15000 + 0.20 × 32000 = 21400; DV = 150000 × 0.0075 = 1125; N = 150000 − 18000 − 21400 − 1125 = `109475.00`.
- C4 (tam yarı): K₁ = 0.14 × 1000.25 = 140.035 → `140.04`; K₂ = 10.0025 → `10.00`; M = 1000.25 − 150.04 = 850.21; GV = 0.15 × 850.21 = 127.5315 → `127.53`; DV = 7.501875 → `7.50`; N = 1000.25 − 140.04 − 10.00 − 127.53 − 7.50 = `715.18`.
- C5 (kalem yuvarlaması): K₁ = 140.0028 → `140.00`; K₂ = 10.0002 → `10.00`; M = 850.02; GV = 127.503 → `127.50`; DV = 7.50015 → `7.50`; N = 1000.02 − 140.00 − 10.00 − 127.50 − 7.50 = `715.02`. Kalemler yuvarlanmadan hesaplansaydı: matrah 850.017, vergi 127.50255, net 1000.02 − 150.003 − 127.50255 − 7.50015 = 715.0143 → 715.01 olurdu; sözleşme `715.02` yazar.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["calisan","ay","brut","onceki_matrah","sgk_isci","issizlik_isci","gv_matrahi","kumulatif_matrah","gelir_vergisi","damga_vergisi","net"],"rows":[["C1","2026-01","30000","0","4200.00","300.00","25500.00","25500.00","3825.00","225.00","21450.00"],["C2","2026-04","30000","90000","4200.00","300.00","25500.00","115500.00","4600.00","225.00","20675.00"],["C3","2026-01","150000","0","16800.00","1200.00","132000.00","132000.00","21400.00","1125.00","109475.00"],["C4","2026-01","1000.25","0","140.04","10.00","850.21","850.21","127.53","7.50","715.18"],["C5","2026-01","1000.02","0","140.00","10.00","850.02","850.02","127.50","7.50","715.02"]]}}}
```

### Örnek 2: `decimals` 0, oranı 1 olan tavanlı kesinti, düz tarife, negatif net, damgada tam yarı

Girdi:

```json
{"table":{"columns":["sicil","brut","onceki"],"rows":[["D1","400","0"],["D2","1050","7000"],["D3","0","0"]]},"id_column":"sicil","gross_column":"brut","prior_base_column":"onceki","deductions":[{"name":"kesinti","rate":"1","ceiling":"500"}],"brackets":[{"upto":null,"rate":"0.1"}],"stamp_rate":"0.01","base_column":"matrah","cum_base_column":"kum_matrah","income_tax_column":"gv","stamp_column":"dv","net_column":"net","decimals":0}
```

Hesap:

- D1: K = 1 × min(400, 500) = 400; M = 0; KM = 0; GV = 0; DV = 4; N = 400 − 400 − 0 − 4 = `-4`.
- D2: K = 1 × min(1050, 500) = 500; M = 550; KM = 7550; GV = 0.1 × 7550 − 0.1 × 7000 = 55; DV = 10.5 (tam yarı) → `11`; N = 1050 − 500 − 55 − 11 = `484`.
- D3: bütün değerler `0`.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["sicil","brut","onceki","kesinti","matrah","kum_matrah","gv","dv","net"],"rows":[["D1","400","0","400","0","0","0","4","-4"],["D2","1050","7000","500","550","7550","55","11","484"],["D3","0","0","0","0","0","0","0","0"]]}}}
```

### Örnek 3: satırsız tablo

Girdi: Örnek 2'nin isteği, `"rows":[]` ile. Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["sicil","brut","onceki","kesinti","matrah","kum_matrah","gv","dv","net"],"rows":[]}}}
```

### Örnek 4: geçersiz girdiler

Aşağıdakilerin her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}` ve çıkış 2 verir:

- Örnek 1'de brüt hücresi `"1000.255"`, `"-1"`, `""` ya da `"30,000"`; önceki matrah `"0.005"`.
- Örnek 2'de brüt `"1000.5"` (`decimals` 0).
- İki tavansız kesinti `"0.6"` ve `"0.6"` ile brüt `"100"` (matrah negatif).
- Bir kesintide `ceiling` anahtarı yok; `rate` `"1.01"` ya da `0.14` (dizgi değil); 6 kesinti; boş `deductions`.
- `brackets` son öğesinde `upto` `"500000"`; ilk öğede `null` ve ardından başka öğe; `upto` değerleri `"100000"`, `"100000.0"`; ilk `upto` `"0"`; 11 dilim.
- `stamp_rate` `"1.5"`; `decimals` `9` ya da `2.0`; satır olmasa da.
- Kesinti adı `"net"` (çıkış adıyla aynı) ya da tabloda zaten var olan `"ay"`; iki kesinti aynı adı taşıyor.
- `gross_column` ile `prior_base_column` aynı ad; `id_column` tabloda yok; kimlik hücresi `""`.
- Yazılacak bir değerin tam kısmı 32 basamağı aşıyor.
