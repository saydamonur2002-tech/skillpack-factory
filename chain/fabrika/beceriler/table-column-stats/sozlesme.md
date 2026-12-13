# table-column-stats 0.1.0 sözleşmesi

Görev: ortak tablonun verilen sayı sütunları için, isteğe bağlı bir gruplama sütununa göre grup başına sayı, en küçük, en büyük, ortalama ve örneklem standart sapması (n − 1) değerlerini yeni bir tablo olarak yazar. Kaynak: NIST/SEMATECH e-Handbook of Statistical Methods (ABD Ticaret Bakanlığı NIST; ABD hükümeti eseri, kamu malı), bölüm 1.3.5.1 (konum ölçüleri: aritmetik ortalama) ve 1.3.5.6 (yayılım ölçüleri: örneklem standart sapması, payda N − 1). Kod alınmamıştır; yalnız tanım ve formül.

Kapsam: yalnız betimleyici özet. Medyan, yüzdelikler, toplam, aykırı değer ayıklama, eşik karşılaştırması (ayrı adım: `table-threshold-flag`), güven aralığı ve normallik sınaması kapsam dışıdır. Birim dönüşümü yoktur; çıktı girdinin birimindedir.

Zincirdeki yeri: uygulama 016-07 (`csv-table-read` → `date-to-period` → `table-group-sum` → `table-column-stats` → `table-xlsx-write`) ve 016-10 (`csv-table-read` → `table-column-stats` → `table-threshold-flag` → `table-xlsx-write`). Çıkış ortak tablodur; sabit sütun adları sonraki adımlarda doğrudan kullanılabilir.

Girdi: `{"table": ortak tablo, "value_columns": [ad, ...], "group_column": ad, "decimals": 0–8 tam sayı}`; `table`, `value_columns` ve `decimals` zorunludur, `group_column` isteğe bağlıdır (yoksa bütün tablo tek gruptur); başka alan yok.

## Parametreler

- `value_columns`: en az 1 öğeli JSON dizisi; her öğe boş olmayan JSON metni; aynı ad iki kez geçemez; her ad tabloda vardır.
- `group_column` (verilmişse): boş olmayan JSON metni, tabloda vardır, `value_columns` içinde geçmez ve sabit çıkış adlarından (`column`, `count`, `min`, `max`, `mean`, `stdev`) biri değildir. `null` değeri geçersizdir (alan ya hiç yazılmaz ya ad taşır).
- `decimals`: JSON tam sayısı, 0 ≤ değer ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz). `mean` ve `stdev` için kesir basamağıdır.
- Bütün parametreler satır olmasa da doğrulanır (adlar tabloda olmalıdır).

## Geçerlilik kuralları (hücre başına)

- `value_columns` sütunlarındaki her hücre ondalık metin desenine uyar. Boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre, `+1`, `.5`, `1.`, `1,5`, `1e3`, `NaN` geçersizdir; eksik veri atlanmaz, tek bir geçersiz hücre bütün girdiyi INVALID_INPUT yapar.
- `group_column` hücreleri metin olarak alınır ve denetlenmez: boş hücre (`""`) ve yalnız boşluklu hücre de geçerli bir grup değeridir. Grup eşitliği birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`T1`, `t1`, `T1 ` üç ayrı gruptur), sayısal yorum yok (`1` ile `1.0` iki ayrı gruptur).

## Hesap (grup başına, her değer sütunu için ayrı)

Bir grubun bir sütundaki değerleri x1 … xn (n ≥ 1, grubun satır sayısı).

1. `count` = n, ondalıksız tam sayı metni (`3`).
2. `min`, `max`: sayısal değerce en küçük ve en büyük hücre. Değer olduğu gibi (yuvarlamasız) en kısa biçimde yazılır: sondaki kesir sıfırları ve boş kalan nokta atılır, `-0` yazılmaz (`4.50`→`4.5`, `4.0`→`4`, `-0.40`→`-0.4`, `-0`→`0`). Eşit değerli farklı yazımlar (`4` ve `4.0`) aynı sonucu verir.
3. `mean`: μ = (x1 + … + xn) / n kesin kesir (Fraction) olarak hesaplanır; 50 basamaklı ya da kayan noktalı ara değer kullanılmaz. Kesin μ, `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `2.5`→`3`, `-0.125`→`-0.13`) ile bir kez yuvarlanır.
4. `stdev` (n ≥ 2): V = Σ(xi − μ)² / (n − 1) kesin kesirdir (p/q). Python `decimal` bağlamı `B = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999)`:
   a. Vd = `B.divide(Decimal(p), Decimal(q))` (p ve q tam sayıları Decimal'e kesin çevrilir; bölüm 50 anlamlı basamağa yarımda çifte yuvarlanır; kesrin sadeleştirilmiş olup olmaması sonucu değiştirmez).
   b. s = `B.sqrt(Vd)` (50 anlamlı basamak; Vd = 0 ise s = 0).
   c. s, `decimals` kesir basamağına `half_up` ile bir kez yuvarlanır (`s.quantize(10^-decimals, rounding=ROUND_HALF_UP)`). Başka yuvarlama yoktur.
5. n = 1 ise `stdev` boş hücredir (`""`); bu hata değildir. Bütün değerler eşitse (n ≥ 2) `stdev` sıfırdır (`0.00`) ve geçerlidir.

- Yazım: `mean` ve `stdev` her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz); negatif sıfır yazılmaz (`-0.004`, `decimals` 2 → `0.00`; `-0.1`, `decimals` 0 → `0`).
- 32 basamak sınırı: yazılacak herhangi bir değerin (`mean`, `stdev`) tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir (ör. 32 basamaklı zıt işaretli değerlerin standart sapması 10^32'yi aşar; `99999999999999999999999999999999.5` ortalaması `decimals` 0 ile 10^32 olur).

## Çıkış

- Başarı: `{"ok":true,"result":{"table": çıkış tablosu}}`, çıkış 0.
- Çıkış yeni tablodur. Sütunlar: `group_column` (verilmişse, verilen adıyla), ardından sabit adlı `column`, `count`, `min`, `max`, `mean`, `stdev`. Girdi tablosunun diğer sütunları düşer; adı geçmeyen sütunların hücreleri denetlenmez. Sabit adların girdi tablosunda bulunması sorun değildir (yalnız `group_column` bunlardan biri olamaz).
- `column` hücresi değer sütununun adıdır (birebir).
- Satır sırası: gruplar ilk görüldükleri satır sırasıyla; her grubun içinde değer sütunları `value_columns` sırasıyla (grup × sütun başına bir satır). `group_column` yoksa tek grup vardır ve satır sayısı `value_columns` uzunluğudur.
- Satırsız tablo: sütun başlıkları yukarıdaki gibi, `rows` boş (`group_column` yoksa da satır üretilmez). Parametreler yine doğrulanır.
- Zincir notu: n = 1 olan grubun boş `stdev` hücresi ondalık metin değildir; `stdev` sütununu ondalık bekleyen bir adıma (ör. `table-threshold-flag`) vermek o adımda INVALID_INPUT verir. `mean`, `min`, `max`, `count` her zaman ondalık metindir.

## Ortak kurallar

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve çıkışta `-0` yazılmaz).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı JSON metinleridir; her hücre JSON metnidir (sayı, `null` geçersiz); her satır başlık genişliğindedir. Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, harf duyarlı (`yuk` ile `Yuk` farklıdır); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir.
- Yinelenen JSON anahtarı §5.2 gereği `INVALID_JSON`'dur; yinelenen sütun adı INVALID_INPUT'tur.
- Adı geçen değer sütunlarında kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gömülü veri ve kayan nokta yoktur; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (gruplu, iki değer sütunu, `decimals` 2; n = 1 grubu; denetlenmeyen sütun):

Girdi:
`{"table":{"columns":["trafo","sicaklik","yuk","not"],"rows":[["T1","60","0.5",""],["T2","55.5","0.75","x"],["T1","64","0.62",""],["T1","62","0.58",""],["T3","70","1.05",""],["T2","57.5","0.81",""]]},"value_columns":["sicaklik","yuk"],"group_column":"trafo","decimals":2}`

Hesap (gruplar ilk görülme sırasıyla T1, T2, T3):
- T1 `sicaklik`: 60, 64, 62; μ = 62; V = (4 + 4 + 0)/2 = 4; s = 2 → `62.00`, `2.00`.
- T1 `yuk`: 0.5, 0.62, 0.58; μ = 1.7/3 = 0.5666… → `0.57`; V = (0.0044… + 0.0028444… + 0.0001777…)/2 = 0.0037333…; s = 0.0611010092… → `0.06`. `min` `0.5`, `max` `0.62`.
- T2 `sicaklik`: 55.5, 57.5; μ = 56.5; V = 2; s = 1.4142135623… → `56.50`, `1.41`.
- T2 `yuk`: 0.75, 0.81; μ = 0.78; V = 0.0018; s = 0.0424264068… → `0.78`, `0.04`.
- T3: n = 1 → `stdev` `""`; `sicaklik` μ = 70 → `70.00`; `yuk` μ = 1.05 → `1.05`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["trafo","column","count","min","max","mean","stdev"],"rows":[["T1","sicaklik","3","60","64","62.00","2.00"],["T1","yuk","3","0.5","0.62","0.57","0.06"],["T2","sicaklik","2","55.5","57.5","56.50","1.41"],["T2","yuk","2","0.75","0.81","0.78","0.04"],["T3","sicaklik","1","70","70","70.00",""],["T3","yuk","1","1.05","1.05","1.05",""]]}}}`, çıkış 0.

Örnek 2 (grupsuz, `decimals` 0; tam yarı, negatif sıfır, en kısa biçim):

Girdi:
`{"table":{"columns":["a","b","c"],"rows":[["1","-0.40","x"],["2","0.2",""],["3","-0","y"],["4.0","-0.2",""]]},"value_columns":["a","b"],"decimals":0}`

Hesap:
- `a`: 1, 2, 3, 4; μ = 2.5, tam yarı → `half_up` ile `3` (yarımda çift kuralı `2` verirdi; bu yanlıştır); V = (2.25 + 0.25 + 0.25 + 2.25)/3 = 5/3; s = 1.2909944487… → `1`. `max` `4.0` → `4`.
- `b`: −0.4, 0.2, 0, −0.2; μ = −0.1 → `decimals` 0 ile −0 → `0`; V = (0.09 + 0.09 + 0.01 + 0.01)/3 = 0.0666…; s = 0.2581988897… → `0`. `min` `-0.40` → `-0.4`, `max` `0.2`.

Çıktı:
`{"ok":true,"result":{"table":{"columns":["column","count","min","max","mean","stdev"],"rows":[["a","4","1","4","3","1"],["b","4","-0.4","0.2","0","0"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["trafo","column","count","min","max","mean","stdev"],"rows":[]}}}`, çıkış 0. Örnek 2'de `"rows":[]` → `{"ok":true,"result":{"table":{"columns":["column","count","min","max","mean","stdev"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz; her biri `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2). Örnek 1'den tek değişiklikle:
- Bir `sicaklik` hücresi `""`, `" 60"`, `"60,5"` ya da `"abc"`.
- `"value_columns":[]`, `"value_columns":["sicaklik","sicaklik"]`, `"value_columns":["Sicaklik"]` (tabloda yok; harf duyarlı), `"value_columns":["trafo","yuk"]` (`group_column` değer sütunu olamaz).
- `"group_column":"yok"` (tabloda yok), `"group_column":null`; tablonun `not` sütunu `count` adıyla yeniden adlandırılıp `"group_column":"count"` verilirse de geçersizdir (sabit ad).
- `"decimals":9`, `"decimals":"2"`, `decimals` alanı yok; fazladan bir alan (`"rounding":"half_up"`).
