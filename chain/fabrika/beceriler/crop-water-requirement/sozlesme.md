# crop-water-requirement 0.1.0 sözleşmesi

Görev: her satırda referans evapotranspirasyon ET0, bitki katsayısı Kc ve etkili yağış Pe'den bitki su tüketimini ETc = ET0 × Kc ve net sulama ihtiyacını max(0, ETc − Pe) hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: tek bitki katsayısı yaklaşımı (ETc = Kc × ET0), FAO Irrigation and Drainage Paper No. 56 (Allen, Pereira, Raes, Smith, 1998), Bölüm 6; net sulama ihtiyacının bitki su tüketiminden etkili yağışın düşülmesiyle bulunması, USDA NRCS National Engineering Handbook Part 623 (Irrigation), Chapter 2 "Irrigation Water Requirements" (1993; ABD hükümeti belgesi, kamu malı). Yalnız denklemler kendi sözlerimizle alınmıştır; hiçbir Kc tablosu kopyalanmamış, uygulama bağlamındaki depolardan kod alınmamıştır.

Girdi: `{"table": ortak tablo, "et0_column": ad, "kc_column": ad, "effective_rainfall_column": ad, "decimals": 0–8 tam sayı}`; hepsi zorunludur; başka alan yok; üç sütun adı birbirinden farklıdır. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın ET0, Kc ve Pe değerlerinden o satırın ETc ve net sulama ihtiyacı. Satırlar arası toplama (dönem, parsel ya da bitki toplamı) table-group-sum'ın, sulama randımanıyla brüt ihtiyaç (net / randıman) table-column-divide'ın, ET0'ın iklim verisinden hesabı et0-penman-monteith'in, aylık yağıştan Pe hesabı effective-rainfall'ın işidir.
- Kc değeri gömülü değildir: hiçbir bitki, gelişme dönemi ya da iklim düzeltmesi tablosu yoktur. Kc satırdaki sütundan okunur; gerekirse önce table-join ile satıra eklenir. Kc'nin iklim düzeltmesi (FAO-56 rüzgâr/nem düzeltmesi), çift katsayı (Kcb + Ke) ve su stresi katsayısı Ks kapsam dışıdır.
- Sulama randımanı, yıkama (tuzluluk) ihtiyacı ve toprak nem deposundan karşılanan pay hesaba katılmaz.

## Birimler (bağlayıcı)

- Beceri birim dönüşümü yapmaz ve birimi denetleyemez. ET0 ve Pe aynı derinlik biriminde (genelde mm) ve aynı süre için verilir: ikisi de günlük ya da ikisi de aynı dönemin (ör. on gün, ay) toplamıdır. ETc ve net sulama ihtiyacı aynı birimde ve aynı süre içindir. Günlük ET0 ile aylık Pe karıştırılırsa sonuç yanlış çıkar; beceri bunu sezmez.
- Kc birimsizdir.

## Girdi değerleri

- ET0 (`et0_column`): ondalık metin, ET0 ≥ 0.
- Kc (`kc_column`): ondalık metin, Kc ≥ 0; üst sınır yoktur (fiziksel olasılık denetimi yapılmaz; `1.4` de `5` de kabul edilir).
- Pe (`effective_rainfall_column`): ondalık metin, Pe ≥ 0. Yağış yoksa hücreye `0` yazılmalıdır; boş hücre geçersizdir.
- `-0` sıfırdır ve ≥ 0 koşulunu sağlar.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. İki çıktı sütunu aynı `decimals` ile yazılır.

## Hesap

Her satır için, kesin kesir (Fraction) aritmetiğiyle; kayan nokta, `math` modülü ve ara yuvarlama yoktur:

1. ETc = ET0 × Kc (kesin).
2. N = ETc − Pe (kesin; 1. adımın kesin ETc değeriyle, yuvarlanmış `etc` metniyle değil).
3. net = N > 0 ise N, değilse 0 (N = 0 ise 0).

Yazım:
- `etc` kesin ETc'den, `net_irrigation` kesin net'ten ayrı ayrı bir kez `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `127.925`→`127.93`) ile yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz).
- Yuvarlama ayrı yapıldığından yazılan `etc` − yazılan Pe ile yazılan `net_irrigation` son basamakta farklı olabilir (Örnek 2, satır S1); bu sözleşmeye uygundur.
- Sonuçlar ≥ 0 olduğundan eksi değer çıkmaz; `-0` yazılmaz (`0.00`).
- 32 tam basamak sınırı: yuvarlanmış `etc` ya da `net_irrigation` değerinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`0.40` yine `0.40`), ardından sabit adlı `etc`, sonra `net_irrigation`. Satır sayısı ve sırası değişmez.
- `etc` ya da `net_irrigation` adlı sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `ETc` adlı girdi sütunu sorun değildir ve aynen taşınır).
- Satırlar bağımsızdır: aynı tarih, parsel ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar teklik denetimi, birleştirme ya da toplama yoktur.
- Satırsız tablo: yalnız `etc` ve `net_irrigation` adları eklenir, `rows` boş kalır. Adı geçen sütunların varlığı, birbirinden farklılığı, sabit ad çakışması ve `decimals` yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Kc` ile `kc` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Sütun olarak verilen üç ad tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen üç sütunda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 4"`), `+4`, `.5`, `4.`, `4,5`, `1e2`, `NaN` desene uymaz ve geçersizdir; boş hücreye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin rasyonel aritmetik; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (aylık toplamlar, `decimals` 2; tam yarı ve sıfıra kırpma):

Girdi: `{"table":{"columns":["ay","et0","kc","pe"],"rows":[["Nisan","90","0.4","20"],["Mayis","150.5","0.85","30.25"],["Haziran","180","1.15","250"]]},"et0_column":"et0","kc_column":"kc","effective_rainfall_column":"pe","decimals":2}`

Hesap:
- Nisan: ETc = 90 × 0.4 = 36 → `36.00`; N = 36 − 20 = 16 → `16.00`.
- Mayis: ETc = 150.5 × 0.85 = 127.925 → `127.93` (tam yarı, sıfırdan uzağa); N = 127.925 − 30.25 = 97.675 → `97.68` (tam yarı).
- Haziran: ETc = 180 × 1.15 = 207 → `207.00`; N = 207 − 250 = −43 < 0 → net 0 → `0.00`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["ay","et0","kc","pe","etc","net_irrigation"],"rows":[["Nisan","90","0.4","20","36.00","16.00"],["Mayis","150.5","0.85","30.25","127.93","97.68"],["Haziran","180","1.15","250","207.00","0.00"]]}}}`, çıkış 0.

Örnek 2 (günlük değerler; ayrı yuvarlama, sıfır değerler, adı geçmeyen boş hücre):

Girdi: `{"table":{"columns":["gun","ET0","Kc","Pe","not"],"rows":[["S1","4.1","0.4","0.09",""],["S2","0","0.7","0","x"],["S3","5.2","0","1",""],["S4","3.3","0.5","1.15",""]]},"et0_column":"ET0","kc_column":"Kc","effective_rainfall_column":"Pe","decimals":1}`

Hesap:
- S1: ETc = 4.1 × 0.4 = 1.64 → `1.6`; N = 1.64 − 0.09 = 1.55 → `1.6` (tam yarı). (Yazılan `1.6` − 0.09 = 1.51 → `1.5` olurdu; bu yol yanlıştır.)
- S2: ETc = 0 → `0.0`; N = 0 → `0.0`.
- S3: Kc = 0 → ETc = 0 → `0.0`; N = −1 → net 0 → `0.0`.
- S4: ETc = 1.65 → `1.7` (tam yarı); N = 0.5 → `0.5`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","ET0","Kc","Pe","not","etc","net_irrigation"],"rows":[["S1","4.1","0.4","0.09","","1.6","1.6"],["S2","0","0.7","0","x","0.0","0.0"],["S3","5.2","0","1","","0.0","0.0"],["S4","3.3","0.5","1.15","","1.7","0.5"]]}}}`, çıkış 0.

Örnek 3 (`decimals` 0): Örnek 2'nin girdisi `"decimals":0` ile → S1 `2`, `2`; S2 `0`, `0`; S3 `0`, `0`; S4 ETc 1.65 → `2`, N 0.5 → `1` (tam yarı). Çıktı: `{"ok":true,"result":{"table":{"columns":["gun","ET0","Kc","Pe","not","etc","net_irrigation"],"rows":[["S1","4.1","0.4","0.09","","2","2"],["S2","0","0.7","0","x","0","0"],["S3","5.2","0","1","","0","0"],["S4","3.3","0.5","1.15","","2","1"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["ay","et0","kc","pe","etc","net_irrigation"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da `kc_column` `"yok"` INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri INVALID_INPUT, çıkış 2): ET0, Kc ya da Pe hücresi `"-0.1"`, `""`, `" 2"`, `"2,5"`, `"1e2"`; `et0_column` ile `kc_column` aynı ad; adı geçen sütun tabloda yok; girdi tablosunda `etc` ya da `net_irrigation` sütunu zaten var; `decimals` `9`, `-1`, `2.0` ya da `"2"`; fazladan alan (ör. `"efficiency":"0.8"`); eksik alan; ET0 `"10000000000000000000000000000000"` (10^31) ve Kc `"10"` (ETc = 10^32, 32 tam basamağı aşar).
