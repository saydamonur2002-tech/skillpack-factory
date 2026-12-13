# sieve-analysis-fm 0.1.0 sözleşmesi

Görev: numune başına elek açıklığı ve elek üstünde kalan kütle satırlarından her elek için kalan yüzdeyi, kümülatif kalan yüzdeyi ve geçen yüzdeyi, istekte verilen elek listesinden de incelik modülünü hesaplar ve yeni bir tablo döndürür. Kaynak: elek analizi yüzdelerinin ve incelik modülünün tanımı; D. A. Abrams, "Design of Concrete Mixtures", Structural Materials Research Laboratory, Lewis Institute, Bulletin 1 (1918; telif süresi dolmuş, kamu malı) incelik modülü tanımı ve US Army Corps of Engineers, Handbook for Concrete and Cement, CRD-C 104 "Method of Calculation of the Fineness Modulus of Aggregate" (ABD hükümeti yayını, kamu malı): kümülatif kalan yüzde = bir elek ve ondan iri eleklerde kalan kütlelerin toplamı / toplam kütle × 100; geçen yüzde = 100 − kümülatif kalan yüzde; incelik modülü = belirtilen eleklerdeki kümülatif kalan yüzdelerin toplamı / 100. ASTM C136, TS EN 933-1 ve TS 706 metinleri ve elek serileri alınmaz; FM'e giren elek dizisi gömülü değildir, istekte verilir. Kod alınmamıştır; yalnız tanım ve formül.

Girdi: `{"table": ortak tablo, "specimen_column": ad, "sieve_column": ad, "mass_column": ad, "fm_sieves": [ondalık metin, ...], "percent_decimals": 0–8 tam sayı, "fm_decimals": 0–8 tam sayı}`; `specimen_column` isteğe bağlıdır (yoksa bütün tablo tek numunedir), diğerleri zorunludur; başka alan yok. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: elek üstü kütlelerden yüzdeler ve incelik modülü. Gradasyon sınır eğrileriyle (şartname zarfı) karşılaştırma (table-threshold-flag), yıkama kaybı ya da ilk kuru kütleyle uzlaştırma, agrega karıştırma oranı, grafik ve elek serisinin seçimi kapsam dışıdır.
- Bir satır, bir numunenin bir eleğidir (ya da tavasıdır). Kütle birimi herhangi biridir (g beklenir), bir numunede aynı birim olmalıdır; açıklık birimi herhangi biridir (mm beklenir) ve `fm_sieves` ile aynı birimde olmalıdır. Beceri birim dönüşümü yapmaz.
- Toplam kütle, numunenin bütün satırlarındaki (tava dahil) kalan kütlelerin toplamıdır; ayrı bir "ilk kütle" girdisi yoktur.
- 025-07 zincirinde girdi csv-table-read'den gelir, çıkış doğrudan table-xlsx-write'a gider.

## Girdi değerleri

- `specimen_column` (isteğe bağlı): numune kimliği. Hücre herhangi bir JSON metnidir, ondalık metin olması gerekmez; yalnız boş metin (`""`) geçersizdir. Kimlik eşitliği birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`S1` ile `s1` iki numunedir; yalnız boşluktan oluşan `" "` geçerli bir kimliktir; `1` ile `1.0` iki numunedir). Alan verilmezse bütün satırlar tek numunedir. `specimen_column: null` geçersizdir (alan ya hiç yazılmaz ya ad verir).
- `sieve_column`: elek açıklığı. Ondalık metin ve ≥ 0. Açıklık 0 (sayısal değerce: `0`, `0.0`, `-0`) tava satırıdır; tava dışındaki açıklıklar > 0'dır. Eksi açıklık geçersizdir.
- Tava: her numunede en çok bir tava satırı olabilir; isteğe bağlıdır. Tava verilmemişse en ince elekten geçen malzeme yok sayılır (toplam yalnız eleklerde kalanlardır; en ince elekte geçen yüzde 0 çıkar). Tava, eleklerin altında, en ince yerdir.
- Bir numunede iki satır sayısal değerce aynı açıklığı taşıyamaz (`9.5` ile `9.50` aynıdır → geçersiz; iki tava da geçersizdir). Farklı numuneler farklı elek takımı kullanabilir.
- `mass_column`: elek üstünde kalan kütle. Ondalık metin ve ≥ 0 (0 geçerlidir).
- Numune başına toplam kütle M > 0 olmalıdır (bütün kütleler 0 ise geçersiz).
- `fm_sieves`: incelik modülüne giren elek açıklıklarının listesi; en az 1 öğe; her öğe JSON metni olarak ondalık metin ve > 0 (tava FM'e girmez; `"0"` geçersiz); öğeler sayısal değerce birbirinden farklı (`"4.75"` ile `"4.750"` aynıdır → geçersiz); sıra önemsizdir. Satır olmasa da doğrulanır. Her `fm_sieves` açıklığı her numunede bir elek satırı olarak (sayısal eşitlikle) bulunmalıdır; bir numunede eksikse girdi geçersizdir (eksik eleğin kümülatif yüzdesi tahmin edilmez). Numunede `fm_sieves` dışında kalan elekler yüzdelere katılır ama FM'e girmez.
- `percent_decimals`, `fm_decimals`: JSON tam sayısı, 0 ≤ değer ≤ 8 (`1.0`, `"1"`, `true`, `null` geçersiz); satır olmasa da doğrulanır.
- Sütun adı alanları JSON metnidir, tabloda vardır ve verilenler birbirinden farklıdır.

## Hesap

Her numune için, satırlar açıklığa göre sayısal değerce azalan sıraya dizilir (en iri elek önce, tava en sonda); M bu numunenin kütleleri toplamıdır. Her satır (açıklık d, kütle m) için:

1. `retained_pct` = m / M × 100.
2. `cumulative_retained_pct` C(d) = (açıklığı ≥ d olan satırların kütleleri toplamı) / M × 100. Tava satırında C = 100.
3. `passing_pct` = 100 − C(d).
4. `fineness_modulus` FM = Σ C(d) (d ∈ `fm_sieves`) / 100; numunenin her satırına aynı değer yazılır.

- Hesap kesindir (Fraction ya da kesin Decimal); kayan nokta ve ara yuvarlama yoktur. FM yuvarlanmamış kesin C değerlerinden hesaplanır; geçen yüzde kesin C'den hesaplanır.
- Yüzdeler `percent_decimals`, FM `fm_decimals` kesir basamağına, her biri kesin değerinden bir kez ve birbirinden bağımsız olarak `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `25.25` → 1 basamakta `25.3`, `74.75` → `74.8`; `half_even` olsaydı `25.2` ve `74.8`) ve her zaman tam basamak sayısıyla yazılır (0 ise nokta yazılmaz). Bağımsız yuvarlama nedeniyle bir satırda yuvarlanmış kümülatif kalan ile geçenin toplamı 100'den, kalan yüzdelerin toplamı da 100'den biraz farklı olabilir (Örnek 2, S1 ilk satır: `25.3` + `74.8` = 100.1); bu sözleşmeye uygundur.
- Sonuçlar ≥ 0'dır; `-0` yazılmaz. Yüzdeler 0 … 100 aralığındadır; FM en çok `fm_sieves` öğe sayısı kadardır, bu yüzden 32 tam basamak sınırı aşılamaz.

## Çıkış

- Çıkış yeni tablodur. Sütunlar sırasıyla: `specimen_column` (yalnız verilmişse), `sieve_column`, `mass_column` (girdideki adlarıyla), ardından sabit adlı `retained_pct`, `cumulative_retained_pct`, `passing_pct`, `fineness_modulus`. Adı geçmeyen girdi sütunları çıkışa taşınmaz.
- Kimlik, açıklık ve kütle hücreleri girdiden aynen kopyalanır (`9.50` yine `9.50`, tava `-0` yine `-0`).
- Satır sırası: numuneler tabloda ilk görüldükleri sırayla; her numunenin satırları bitişik ve açıklığa göre sayısal azalan (tava en sonda). Açıklıklar numune içinde farklı olduğundan eşitlik bozma gerekmez. Satır sayısı girdi satır sayısına eşittir.
- Sabit dört addan biri verilen sütun adlarından (`specimen_column`, `sieve_column`, `mass_column`) birine eşitse girdi geçersizdir (çıkış sütunları birbirinden farklıdır). Sabit adların girdi tablosunun başka bir sütununda bulunması sorun değildir (o sütun çıkışa taşınmaz). Harf duyarlı: `Passing_pct` sabit adlarla çakışmaz.
- Satırsız tablo: yukarıdaki sütunlarla satırsız sonuç. Sütun adlarının varlığı ve farklılığı, ad çakışmaları, `fm_sieves`, `percent_decimals` ve `fm_decimals` yine denetlenir (`fm_sieves` öğelerinin numunelerde bulunma koşulu, numune olmadığından aranmaz).

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı; yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta yeni yazılan değerlerde `-0` yazılmaz); açıklık ve kütle hücreleri ile `fm_sieves` öğeleri buna uyar. Bu hücrelerde boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4.75"`), `+5`, `.5`, `5.`, `4,75`, `1e1`, `NaN`, `pan`, `tava`, `No. 4` gibi adlar desene uymaz ve geçersizdir; elek açıklık değeriyle, tava `0` ile verilir.
- Adı geçmeyen sütunların hücreleri denetlenmez ve çıkışa taşınmaz.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı INVALID_INPUT'tur.
- Kurala uymayan tek bir hücre, alan ya da numune bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Elek açıklıkları yalnız örnektir; beceri bir elek serisini tanımaz.

Örnek 1 (tek numune, `specimen_column` yok, tava var, satırlar sırasız; `percent_decimals` 1, `fm_decimals` 2):

Girdi: `{"table":{"columns":["elek","kalan"],"rows":[["1.18","100"],["9.5","0"],["4.75","20"],["0","20"],["2.36","80"],["0.6","120"],["0.3","100"],["0.15","60"]]},"sieve_column":"elek","mass_column":"kalan","fm_sieves":["9.5","4.75","2.36","1.18","0.6","0.3","0.15"],"percent_decimals":1,"fm_decimals":2}`

Hesap: M = 0 + 20 + 80 + 100 + 120 + 100 + 60 + 20 = 500. Azalan sırada kümülatif kütleler 0, 20, 100, 200, 320, 420, 480, 500 → kümülatif kalan % 0, 4, 20, 40, 64, 84, 96, 100; geçen % 100, 96, 80, 60, 36, 16, 4, 0; kalan % 0, 4, 16, 20, 24, 20, 12, 4. FM = (0 + 4 + 20 + 40 + 64 + 84 + 96) / 100 = 3.08 → `3.08`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["elek","kalan","retained_pct","cumulative_retained_pct","passing_pct","fineness_modulus"],"rows":[["9.5","0","0.0","0.0","100.0","3.08"],["4.75","20","4.0","4.0","96.0","3.08"],["2.36","80","16.0","20.0","80.0","3.08"],["1.18","100","20.0","40.0","60.0","3.08"],["0.6","120","24.0","64.0","36.0","3.08"],["0.3","100","20.0","84.0","16.0","3.08"],["0.15","60","12.0","96.0","4.0","3.08"],["0","20","4.0","100.0","0.0","3.08"]]}}}`, çıkış 0.

Örnek 2 (iki numune iç içe; S1 tavasız, S2 tavalı; `9.50` ile `9.5` sayısal eşleşmesi; adı geçmeyen `not` sütunu düşer; `percent_decimals` 1, `fm_decimals` 2):

Girdi: `{"table":{"columns":["numune","elek","kalan","not"],"rows":[["S1","4.75","99.3",""],["S2","2.36","7","x"],["S1","1.18","10",""],["S2","0","3",""],["S1","9.5","50.5",""],["S2","9.50","0",""],["S2","1.18","10",""],["S1","2.36","40.2",""],["S2","4.75","0",""]]},"specimen_column":"numune","sieve_column":"elek","mass_column":"kalan","fm_sieves":["1.18","2.36","4.75","9.5"],"percent_decimals":1,"fm_decimals":2}`

Hesap:
- S1 (tava yok): M = 50.5 + 99.3 + 40.2 + 10 = 200. 9.5: kalan 25.25 (tam yarı) → `25.3`, kümülatif 25.25 → `25.3`, geçen 74.75 → `74.8`. 4.75: kalan 49.65 → `49.7`, kümülatif 149.8/200 = 74.9 → `74.9`, geçen 25.1. 2.36: kalan 20.1, kümülatif 190/200 = 95 → `95.0`, geçen `5.0`. 1.18: kalan 5, kümülatif 100, geçen 0. FM = (25.25 + 74.9 + 95 + 100) / 100 = 2.9515 → `2.95`.
- S2 (tava var): M = 0 + 0 + 7 + 10 + 3 = 20. Kümülatif 0, 0, 35, 85, 100; geçen 100, 100, 65, 15, 0; kalan 0, 0, 35, 50, 15. FM = (0 + 0 + 35 + 85) / 100 = 1.2 → `1.20`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["numune","elek","kalan","retained_pct","cumulative_retained_pct","passing_pct","fineness_modulus"],"rows":[["S1","9.5","50.5","25.3","25.3","74.8","2.95"],["S1","4.75","99.3","49.7","74.9","25.1","2.95"],["S1","2.36","40.2","20.1","95.0","5.0","2.95"],["S1","1.18","10","5.0","100.0","0.0","2.95"],["S2","9.50","0","0.0","0.0","100.0","1.20"],["S2","4.75","0","0.0","0.0","100.0","1.20"],["S2","2.36","7","35.0","35.0","65.0","1.20"],["S2","1.18","10","50.0","85.0","15.0","1.20"],["S2","0","3","15.0","100.0","0.0","1.20"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 2'nin `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["numune","elek","kalan","retained_pct","cumulative_retained_pct","passing_pct","fineness_modulus"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `fm_sieves` `[]`, `["0"]`, `["4.75","4.750"]` ya da `[4.75]` (sayı tipi), `percent_decimals` `9` INVALID_INPUT verir.

Örnek 4 (geçersiz; her biri INVALID_INPUT, çıkış 2): bir numunenin bütün kütleleri `0` (M = 0); aynı numunede `9.5` ve `9.50` satırları ya da iki tava (`0` ve `0.0`); açıklık `"-1"`, `"pan"`, `""`; kütle `"-5"`, `" 20"`, `"4,5"`; `fm_sieves` içindeki `"0.15"` bir numunede yok; numune hücresi `""`; `specimen_column` `null`; `sieve_column` ile `mass_column` aynı ad; `mass_column` adı `passing_pct`; `fm_decimals` `1.0`; fazladan alan (ör. `"total_mass":"500"`).
