# uncertainty-budget 0.1.0 sözleşmesi

Görev: her satırı bir belirsizlik bileşeni olan ortak tablodan, grup (ölçüm sonucu) başına bileşenlerin standart belirsizliklerini dağılım bölenleri ve duyarlılık katsayılarıyla birleştirip birleşik standart belirsizliği u_c ve genişletilmiş belirsizliği U = k·u_c hesaplar. Kaynak: JCGM 100:2008, "Evaluation of measurement data — Guide to the expression of uncertainty in measurement" (GUM; BIPM'de serbestçe dağıtılan JCGM belgesi) ve kamu malı eşdeğeri B. N. Taylor, C. E. Kuyatt, NIST Technical Note 1297 (1994 baskısı, ABD hükümeti yayını, kamu malı). Kullanılan tanımlar: B türü değerlendirmede sertifikadaki genişletilmiş belirsizliğin kapsam çarpanına bölünmesi (U_i / k_i), sınırları ±a olan dikdörtgen dağılımda a/√3, üçgen dağılımda a/√6; ilintisiz girdiler için birleşik standart belirsizlik u_c = √(Σ (c_i·u(x_i))²) ve U = k·u_c. U biçimli (arksinüs) dağılımın a/√2 böleni GUM/TN 1297 ana metninde ayrı madde olarak yer almıyor olabilir; ±a arasındaki arksinüs dağılımının (yoğunluk 1/(π√(a² − x²))) varyansının a²/2 olmasından matematiksel olarak doğrudur ve kalibrasyon rehberlerinde yaygın kullanılır. Ağ erişimi olmadığından GUM ve TN 1297 madde numaraları kaynaktan doğrulanamamıştır. Katkı yüzdesinin varyans payı olarak tanımı (aşağıda) bu sözleşmenin kararıdır. Kod kopyalanmamıştır; yalnız tanım ve formül kullanılır.

Girdi: `{"table": ortak tablo, "value_column": ad, "distribution_column": ad, "coverage_factor_column": ad, "sensitivity_column": ad, "group_column": ad, "coverage_factor": ondalık metin, "per_component": JSON boolean, "decimals": 0–8 tam sayı}`. Zorunlu: `table`, `value_column`, `distribution_column`, `decimals`. İsteğe bağlı: `coverage_factor_column` (normal dağılımlı satır varsa zorunlu), `sensitivity_column` (yoksa her satırda c = 1), `group_column` (yoksa bütün tablo tek gruptur), `coverage_factor` (yoksa `"2"`), `per_component` (yoksa `false`). İsteğe bağlı alanın değeri `null` olamaz (alan ya hiç yazılmaz ya geçerli değer taşır). Başka alan yok. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`, çıkış 0.

## Kapsam

- Tek işlev: bir belirsizlik bütçesini birleştirmek. Serbestlik derecesi, etkin serbestlik derecesi (Welch-Satterthwaite) ve ona dayalı k seçimi, ilintili girdiler (kovaryans terimleri), A türü değerlendirme (tekrar ölçümlerinden standart sapma hesabı), duyarlılık katsayısının model denkleminden türetilmesi ve Monte Carlo yöntemi KAPSAM DIŞIDIR. Bunlar gerekiyorsa değerler tabloya hazır verilir (ör. A türü standart belirsizlik `normal`, k_i = 1 satırı olarak).
- Uygulama 014-06 (ölçüm belirsizliği hesabı) varsayılan özet çıkışı, 014-09 (belirsizlik bütçesi) `per_component: true` çıkışını kullanır. İki çıkış aynı hesabın iki ayrıntı düzeyidir (standart §3: aynı dönüşümün belgelenmiş parametresi); bağımsız işler arasında seçim yapmaz.

## Birimler

- Beceri birim dönüşümü yapmaz ve birimi denetleyemez. Her satırda c·a, ölçülen büyüklüğün biriminde olmalıdır (ör. a °C ve c mm/°C → c·a mm). u_i, u_c ve U bu birimdedir. Bir grubun bütün satırları aynı ölçülen büyüklüğe aittir.

## Satır değerleri

- Bir satır = bir bileşen. Birden çok bileşen aynı değerleri taşıyabilir; her satır ayrı bileşendir (bileşen adı sütunu yoktur, yinelenen satır hata değildir).
- a (`value_column`): ondalık metin, a ≥ 0 (`0` ve `-0` geçerlidir ve u_i = 0 verir). Anlamı dağılıma göredir: `normal` için sertifikadaki genişletilmiş belirsizlik U_i (k_i = 1 ise doğrudan standart belirsizlik); diğer üç dağılım için yarı genişlik a (sınırlar ±a).
- Dağılım (`distribution_column`): hücre tam olarak `normal`, `rectangular`, `triangular` ya da `u-shaped` metnidir; harf duyarlı, kırpmasız (`Normal`, `rect`, `dikdörtgen`, `" normal"`, `""` geçersizdir).
- Bölen d_i: `normal` → hücredeki k_i; `rectangular` → √3; `triangular` → √6; `u-shaped` → √2.
- k_i (`coverage_factor_column`): `normal` satırında ondalık metin ve 1 ≤ k_i ≤ 10 (`2`, `2.0`, `1.96`, `1` geçerli; `0.5`, `0`, `""` geçersiz). `normal` olmayan satırda hücre boş metin (`""`) olmalıdır; başka her değer (`"1.732"` dahil) geçersizdir. Tabloda en az bir `normal` satırı varken `coverage_factor_column` verilmemişse girdi geçersizdir; `normal` satırı yoksa bu alan verilebilir de verilmeyebilir de.
- c (`sensitivity_column`): ondalık metin; negatif ve sıfır geçerlidir (yalnız |c| kullanılır; c = 0 ise u_i = 0).
- `coverage_factor` (k): JSON metni olarak ondalık metin (`{"coverage_factor": 2}` geçersiz), 1 ≤ k ≤ 10. Satır olmasa da doğrulanır.
- `per_component`: JSON `true` ya da `false` (`"true"`, `1`, `null` geçersiz). `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz). İkisi de satır olmasa da doğrulanır.

## Hesap yolu (bağlayıcıdır)

Python `decimal` bağlamı C = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, traps=[InvalidOperation, DivisionByZero, Overflow])`. Girdi metinleri `Decimal(metin)` kurucusuyla kesin çevrilir (kurucu yuvarlamaz); tam sayılar `Decimal(tam sayı)` ile kesindir. Aşağıdaki her işlem C'nin doğru yuvarlanmış işlemidir (`C.multiply`, `C.divide`, `C.add`, `C.sqrt`). Kayan nokta, `math` modülü ve `power`/`**` YASAKTIR. Adımların sırası ve işlenenleri değiştirilemez (toplama sırası dahil).

1. Kökler (bir kez): `R3 = C.sqrt(Decimal(3))` = 1.7320508075688772935274463415058723669428052538104; `R6 = C.sqrt(Decimal(6))` = 2.4494897427831780981972840747058913919659474806567; `R2 = C.sqrt(Decimal(2))` = 1.4142135623730950488016887242096980785696718753769.
2. Her satır için: d_i = `Decimal(k_i hücresi)` (normal) ya da R3 / R6 / R2; `p_i = C.multiply(c_i.copy_abs(), a_i)` (`copy_abs` kesindir; `sensitivity_column` yoksa c_i = `Decimal(1)`); `u_i = C.divide(p_i, d_i)`; `q_i = C.multiply(u_i, u_i)`.
3. Grup başına, `Decimal(0)`dan başlayarak grubun satırları tablo sırasıyla: `S = C.add(S, q_i)`.
4. S = 0 ise (grubun bütün bileşenleri sıfır) girdi geçersizdir: birleşik belirsizliği sıfır olan bütçe ve tanımsız katkı yüzdesi kabul edilmez.
5. `uc = C.sqrt(S)`; `U = C.multiply(k, uc)` (k = `Decimal(coverage_factor)`).
6. Yalnız `per_component: true` ise her satır için: `pct_i = C.divide(C.multiply(Decimal(100), q_i), S)` (katkı yüzdesi = bileşenin varyans payı × 100; payda S'dir, uc'nin karesi değildir).
7. Yazım (yalnız son adım): `standard_u` (u_i), `contribution_pct` (pct_i), `combined_u` (uc), `expanded_u` (U) 50 basamaklı değerlerden ayrı ayrı `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) tek adımda yuvarlanır; yuvarlama en az 100 basamaklı bir bağlamda `quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)` ile yapılır. Ara adımlarda C'nin bağlam yuvarlaması dışında yuvarlama yoktur. Her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz); üs gösterimi yazılmaz; negatif sıfır yazılmaz (u_i = 0 → `0.000`). Küçük bir u_i yuvarlanınca `0.000` yazılabilir; geçerlidir. Yuvarlanmış katkı yüzdelerinin toplamı 100'den son basamakta sapabilir; düzeltme yapılmaz.
- `k` sütunu (yalnız özet çıkışta) kullanılan k'nın sayısal değerini en kısa biçimde yazar: baştaki gereksiz sıfırlar, sondaki kesir sıfırları ve boş kalan nokta atılır (`"2"` ve `"2.00"` → `2`; `"1.960"` → `1.96`; `"02.5"` → `2.5`). `components` ondalıksız tam sayı metnidir.
- Bağlam tuzaklarından biri oluşursa ya da yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa (yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir (INVALID_INPUT).

## Çıkış

- `per_component: false` (varsayılan; özet): çıkış yeni tablodur. Sütunlar: `group_column` (verilmişse), `components`, `combined_u`, `k`, `expanded_u`. Satırlar: grup başına bir satır, gruplar ilk görüldükleri sırayla; `group_column` yoksa tek satır. Girdi tablosunun diğer sütunları çıkışa geçmez. Sabit adların girdi tablosunda bulunması sorun değildir, ama `group_column` bu dört addan biriyse girdi geçersizdir.
- `per_component: true` (bütçe tablosu): çıkış, girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden, ardından `standard_u`, `contribution_pct`, `combined_u`, `expanded_u`. Satır sayısı ve sırası değişmez; her satırda `combined_u` ve `expanded_u` o satırın grubunun değeridir (grubun bütün satırlarında aynı). Bu dört ad girdi tablosunda bulunamaz (bulunursa girdi geçersizdir). k bu çıkışta sütun olarak yazılmaz.
- Satırsız tablo: özet çıkışta satırsız sonuç (yalnız başlık; `group_column` verilmiş olsun olmasın); bütçe çıkışında girdi sütunları + dört ad, `rows` boş. `coverage_factor`, `per_component`, `decimals`, sütun varlığı ve ad çakışmaları yine denetlenir; satır olmadığından `coverage_factor_column` gerekliliği doğmaz.
- Grup anahtarı birebir dizgi eşitliğidir (harf duyarlı, kırpmasız: `A`, `a`, `A ` üç ayrı gruptur); boş hücre (`""`) ve yalnız boşluk (`" "`) geçerli ve birbirinden farklı grup adlarıdır. Aynı anahtarın dağınık satırlarda geçmesi olağandır; satırlar o grupta toplanır.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Verilen bütün sütun adları (`value_column`, `distribution_column`, `coverage_factor_column`, `sensitivity_column`, `group_column`) tabloda vardır (satır olmasa da) ve birbirinden farklıdır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz); a, c, k_i hücreleri ve `coverage_factor` buna uyar. Bu sütunlarda boş hücre (yalnız `normal` olmayan satırın k_i hücresinde `""` zorunludur), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+2`, `.5`, `2.`, `2,5`, `1e-3` geçersizdir; varsayılan değer yoktur.
- Adı geçmeyen sütunların hücreleri denetlenmez ve (bütçe çıkışında) aynen taşınır; grup sütunu hücreleri herhangi bir metin olabilir.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da sıfır toplamlı tek bir grup bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Değerler yukarıdaki adımlarla, C bağlamında 50 anlamlı basamakla hesaplanmıştır.

Örnek 1 (014-06 düzeni: grup yok, özet, k verilmemiş → 2, `decimals` 6; bütün dağılımlar, negatif c):

Girdi: `{"table":{"columns":["bilesen","a","dagilim","k_i","c"],"rows":[["kalibrasyon","0.010","normal","2","1"],["cozunurluk","0.0005","rectangular","","1"],["sicaklik","2","rectangular","","0.00115"],["tekrarlanabilirlik","0.003","normal","1","1"],["referans","0.002","u-shaped","","-1"],["hizalama","0.004","triangular","","0.5"]]},"value_column":"a","distribution_column":"dagilim","coverage_factor_column":"k_i","sensitivity_column":"c","decimals":6}`

| bileşen | p_i = \|c\|·a | d_i | u_i | q_i = u_i² |
| --- | --- | --- | --- | --- |
| kalibrasyon | 0.010 | 2 | 0.005 | 0.000025 |
| cozunurluk | 0.0005 | R3 | 0.00028867513459481288225457439025097872782380087563506 | 8.3333333333333333333333333333333333333333333333331E-8 |
| sicaklik | 0.00230 | R3 | 0.0013279056191361392583710421951545021479894840279213 | 0.0000017633333333333333333333333333333333333333333333334 |
| tekrarlanabilirlik | 0.003 | 1 | 0.003 | 0.000009 |
| referans | 0.002 | R2 | 0.0014142135623730950488016887242096980785696718753770 | 0.0000020000000000000000000000000000000000000000000000001 |
| hizalama | 0.0020 | R6 | 0.00081649658092772603273242802490196379732198249355221 | 6.6666666666666666666666666666666666666666666666664E-7 |

- S = 0.000038513333333333333333333333333333333333333333333333.
- uc = 0.0062059111606059374311898926025567152576495337698961 → `0.006206`.
- U = 2·uc = 0.012411822321211874862379785205113430515299067539792 → `0.012412`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["components","combined_u","k","expanded_u"],"rows":[["6","0.006206","2","0.012412"]]}}}`

Aynı girdi `"per_component":true` ve `"decimals":4` ile katkı yüzdeleri (pct_i, 50 basamak → 4 basamak): kalibrasyon 64.912584386359702267612947896832265881945646529341 → `64.9126`; cozunurluk 0.21637528128786567422537649298944088627315215509780 → `0.2164`; sicaklik 4.5785009520512376666089665916565691535398996018697 → `4.5785`; tekrarlanabilirlik 23.368530379089492816340661242859615717500432750563 → `23.3685`; referans 5.1930067509087761814090358317465812705556517223475 → `5.1930`; hizalama 1.7310022503029253938030119439155270901852172407824 → `1.7310`. `standard_u`: `0.0050`, `0.0003`, `0.0013`, `0.0030`, `0.0014`, `0.0008`; her satırda `combined_u` `0.0062`, `expanded_u` `0.0124`.

Örnek 2 (014-09 düzeni: iki grup, dağınık satırlar, c sütunu yok → c = 1, k `"1.96"`, bütçe çıkışı, `decimals` 3; sıfır bileşen):

Girdi: `{"table":{"columns":["grup","bilesen","a","dagilim","k_i"],"rows":[["X","X1","0.8","normal","2"],["Y","Y1","1.2","u-shaped",""],["X","X2","0.5","rectangular",""],["Y","Y2","0.30","normal","1.0"],["X","X3","0","triangular",""]]},"value_column":"a","distribution_column":"dagilim","coverage_factor_column":"k_i","group_column":"grup","coverage_factor":"1.96","per_component":true,"decimals":3}`

- X: u = 0.4, 0.28867513459481288225457439025097872782380087563506, 0 (`0E+49`); q = 0.16, 0.083333333333333333333333333333333333333333333333331, 0; S = 0.24333333333333333333333333333333333333333333333333; uc = 0.49328828623162473523614476764619459240736581123384 → `0.493`; U = 0.96684504101398448106284374458654140111843699001833 → `0.967`; pct = 65.753424657534246575342465753424657534246575342467 → `65.753`, 34.246575342465753424657534246575342465753424657534 → `34.247`, 0 → `0.000`.
- Y: u = 0.84852813742385702928101323452581884714180312522620, 0.3; q = 0.72000000000000000000000000000000000000000000000005, 0.09; S = 0.81000000000000000000000000000000000000000000000005; uc = 0.90000000000000000000000000000000000000000000000003 → `0.900`; U = 1.7640000000000000000000000000000000000000000000001 → `1.764`; pct = 88.888888888888888888888888888888888888888888888890 → `88.889`, 11.111111111111111111111111111111111111111111111110 → `11.111`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["grup","bilesen","a","dagilim","k_i","standard_u","contribution_pct","combined_u","expanded_u"],"rows":[["X","X1","0.8","normal","2","0.400","65.753","0.493","0.967"],["Y","Y1","1.2","u-shaped","","0.849","88.889","0.900","1.764"],["X","X2","0.5","rectangular","","0.289","34.247","0.493","0.967"],["Y","Y2","0.30","normal","1.0","0.300","11.111","0.900","1.764"],["X","X3","0","triangular","","0.000","0.000","0.493","0.967"]]}}}`

Aynı girdi `per_component` olmadan (özet): `{"ok":true,"result":{"table":{"columns":["grup","components","combined_u","k","expanded_u"],"rows":[["X","3","0.493","1.96","0.967"],["Y","2","0.900","1.96","1.764"]]}}}`

Örnek 3 (satırsız tablo, grup var, özet): `{"table":{"columns":["g","a","d"],"rows":[]},"value_column":"a","distribution_column":"d","group_column":"g","decimals":2}` → `{"ok":true,"result":{"table":{"columns":["g","components","combined_u","k","expanded_u"],"rows":[]}}}`.

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): a `"-0.1"`, `""` ya da `"0,5"`; dağılım `"Normal"` ya da `"gauss"`; `normal` satırında k_i `""`, `"0.5"` ya da `"11"`; `rectangular` satırında k_i `"1.732"`; `normal` satırı varken `coverage_factor_column` yok; bir grubun bütün a değerleri `0` (ya da bütün c değerleri `0`); `coverage_factor` `"0.9"`, `"11"` ya da `2` (JSON sayısı); `per_component` `"true"`; `decimals` `9`; `group_column` `"k"` (özet çıkış); `per_component: true` iken tabloda `standard_u` sütunu var; `value_column` ile `distribution_column` aynı ad; fazla alan (ör. `"degrees_of_freedom"`).
