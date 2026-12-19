# epef-calc 0.1.0 sözleşmesi

Görev: her satırda (bir sürü/kümes partisi) konulan civciv sayısı, kesimde canlı hayvan sayısı, ortalama canlı ağırlık, kesim yaşı ve toplam tüketilen yemden yaşama gücünü (%), yem dönüşüm oranını (FCR) ve Avrupa verim faktörünü (EPEF) hesaplar ve üç sabit adlı yeni sütun olarak tablonun sonuna ekler. Kaynak: etlik piliç yetiştiriciliğinde yaygın yayımlanmış genel tanımlar (EPEF, "European Production Efficiency Factor"; aynı formül "European Broiler Index" ya da "Production Efficiency Factor" adıyla da anılır): yaşama gücü % = canlı / konulan × 100; FCR = tüketilen yem / üretilen canlı ağırlık; EPEF = yaşama gücü % × ortalama canlı ağırlık (kg) × 100 / (kesim yaşı (gün) × FCR). Bunlar yalnız tanım ve formüldür; ırk performans tabloları, hedef değerler ve üretici kılavuzlarının tabloları kopyalanmamış, uygulama bağlamındaki depolardan (ör. abdelhamidhassan2030-stack/poultry-performance) kod alınmamıştır. Bu oturumda ağ olmadığı için tanımın belirli bir kamu malı belgedeki (ör. bir ABD hükümeti tarım yayını) yeri doğrulanamadı; bağlayıcı olan bu sözleşmedeki tanımlardır.

Girdi: `{"table": ortak tablo, "placed_column": ad, "alive_column": ad, "weight_column": ad, "age_column": ad, "feed_column": ad, "decimals": 0–8 tam sayı}`; yedi alanın hepsi zorunludur; başka alan yok; beş sütun adı birbirinden farklıdır. Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` biçimindedir. Başarı yanıtı `{"ok":true,"result":{"table": ortak tablo}}`.

## Kapsam

- Tek işlev: bir satırın beş değerinden o partinin yaşama gücü, FCR ve EPEF'i. Birden çok kümesin toplanması (önce table-group-sum), hedef/ırk değeriyle kıyas ve işaretleme (table-join, table-column-subtract, table-threshold-flag), sınıflama (table-bucketize) bu becerinin işi değildir. Hedef ya da ırk değeri gömülü değildir.
- Ölen hayvanların ağırlığıyla düzeltilmiş FCR (corrected FCR), sabit ağırlığa göre ayarlanmış FCR (adjusted FCR), Avrupa Verim Endeksi'nin (EPI) ya da başka verim indekslerinin türevleri kapsam dışıdır. FCR'nin paydası yalnız kesimde canlı hayvanların toplam ağırlığıdır (canlı × ortalama ağırlık).
- Konulan ve canlı sayılarından ölüm sayısı ya da ölüm oranı ayrı sütun olarak yazılmaz (034-02 kümülatif ölüm oranı ayrı zincirdir).

## Birimler (bağlayıcı)

- Konulan ve canlı: adet. Ortalama canlı ağırlık: kg/hayvan. Kesim yaşı: gün. Toplam tüketilen yem: kg (partinin dönem boyunca tükettiği toplam yem).
- Ağırlık ile yem aynı kütle birimindedir ve bu birim kg olmalıdır: FCR birimsizdir (kg yem / kg canlı ağırlık), EPEF formülü ağırlığı kg varsayar. Ağırlık gram verilirse sonuç yanlış çıkar; beceri birim dönüşümü yapmaz ve birimi sezemez.
- `livability` yüzdedir (`96.00` = %96). `fcr` birimsizdir. `epef` birimsiz indekstir.

## Girdi değerleri

- Konulan (`placed_column`): ondalık metin, tam sayı değerli (`20000.0` tam sayıdır ve 20000 sayılır, `20000.5` geçersiz) ve ≥ 1.
- Canlı (`alive_column`): ondalık metin, tam sayı değerli ve 1 ≤ canlı ≤ konulan (canlı = konulan geçerlidir, yaşama gücü 100 olur).
- Canlı = 0 için seçilen kural: girdi geçersizdir (INVALID_INPUT). Gerekçe: kesimde canlı hayvan yoksa üretilen canlı ağırlık 0'dır, FCR'nin paydası sıfırdır ve FCR ile EPEF tanımsızdır; boş ya da işaretli bir hücre yazmak zincirdeki sayısal becerileri bozacağından sonuç uydurulmaz. Böyle satırlar zincirde önce table-filter-rows ile ayıklanmalıdır. `-0` sıfırdır ve aynı biçimde geçersizdir. Canlı > konulan da geçersizdir.
- Ortalama canlı ağırlık (`weight_column`): ondalık metin ve > 0. Üst sınır yoktur (yalnız 32 tam basamak kuralı).
- Kesim yaşı (`age_column`): ondalık metin, tam sayı değerli (`42.0` = 42, `42.5` geçersiz) ve ≥ 1. Üst sınır yoktur.
- Toplam yem (`feed_column`): ondalık metin ve > 0.
- `-0` sıfırdır; > 0 ve ≥ 1 koşullarını sağlamaz.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `null` geçersiz); satır olmasa da doğrulanır. Üç çıkış sütununa birlikte uygulanır; sütun başına ayrı basamak yoktur.

## Hesap yolu (bağlayıcıdır)

Kayan nokta YASAKTIR. Girdi metinleri kesin kesre (Python `fractions.Fraction` ya da eşdeğeri; çevirme yuvarlamaz) çevrilir ve her satırda:

1. L = canlı / konulan × 100 (kesin yaşama gücü, %)
2. FCR = yem / (canlı × ağırlık) (kesin)
3. EPEF = L × ağırlık × 100 / (yaş × FCR) (kesin; L ve FCR'nin yuvarlanmamış kesin değerleriyle)

Kesin hesap olduğundan işlem sırası sonucu değiştirmez (EPEF kesin olarak canlı² × ağırlık² × 10000 / (konulan × yaş × yem) değerine eşittir). Üç değerin her biri kendi kesin kesrinden doğrudan, tek adımda `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `87.5`, `decimals` 0 → `88`; `2.125`, `decimals` 2 → `2.13`) yuvarlanır. EPEF, yuvarlanmış L ya da yuvarlanmış FCR'den hesaplanmaz (Örnek 2'de fark görülür).

Yazım ve sınır:
- Her değer her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `96` → `decimals` 2 ile `96.00`). Sonuçlar > 0'dır, eksi işaret çıkmaz; yuvarlanınca sıfır kalan değer (ör. çok küçük FCR) `0`, `0.00` gibi yazılır ve geçerlidir; `-0` yazılmaz.
- 32 tam basamak sınırı: yuvarlanmış `livability`, `fcr` ya da `epef` değerlerinden birinin tam kısmı 32 basamağı aşarsa (≥ 10^32; yuvarlamayla 10^32'ye ulaşma dahil) girdi geçersizdir. `livability` ≤ 100 olduğundan aşmaz; çok büyük yem/çok küçük ağırlık (FCR) ya da çok büyük ağırlık (EPEF) aşabilir.

## Çıkış

- Çıkış tablosu: girdi sütunları kendi sırasıyla ve hücreleri değiştirilmeden (`20000.0` yine `20000.0`), ardından sırasıyla 3 sabit adlı sütun: `livability`, `fcr`, `epef`. Satır sayısı ve sırası değişmez.
- Bu 3 addan biri girdi tablosunda zaten varsa girdi geçersizdir (birebir dizgi eşitliği; `EPEF` ya da `Livability` farklı addır ve sorun değildir).
- Satırlar bağımsızdır: aynı kümes/parti adı ya da birebir aynı satır birden çok kez gelirse her biri ayrı hesaplanır; anahtar sütunu ve teklik denetimi yoktur.
- Satırsız tablo: yalnız 3 sütun adı eklenir, `rows` boş kalır. `decimals`, adı geçen sütunların varlığı ve ad çakışmaları yine denetlenir.

## Adlar, hücreler ve ortak kurallar

- Ortak tablo: en az bir sütun; sütun adları boş olmayan ve birbirinden farklı metinlerdir; her hücre JSON metnidir; her satır başlık genişliğindedir.
- Ad eşleşmesi birebir dizgi eşitliğidir: kırpma yok, Unicode normalleştirmesi yok, harf duyarlı (`Canli` ile `canli` farklı sütundur); yalnız boşluktan oluşan ad (`" "`) geçerli bir addır ve olduğu gibi eşlenir. Boş ad (`""`) geçersizdir.
- Adı geçen beş sütun tabloda vardır ve birbirinden farklıdır (aynı sütun iki parametreye verilemez).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; baştaki sıfırlar geçerlidir; `-0` sıfırdır ve çıkışta `-0` yazılmaz). Adı geçen sütunlarda boş hücre (`""`), yalnız boşluklu ya da başı/sonu boşluklu hücre (`" 42"`), `+42`, `.5`, `42.`, `2,45`, `1e3`, `NaN` desene uymaz ve geçersizdir; eksik veriye varsayılan değer verilmez.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan olabilir) ve aynen taşınır.
- Girdi JSON'unda yinelenen anahtar standart §5.2 gereği `INVALID_JSON`'dur (bu becerinin kuralı değildir); yinelenen sütun adı geçersizdir.
- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: kesin kesir hesabı; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Örnek 1 (`decimals` 2; sonsuz ondalıklı EPEF; yaşama gücü 100):

Girdi: `{"table":{"columns":["kumes","konulan","canli","agirlik","yas","yem"],"rows":[["K1","20000","19200","2.45","42","77616"],["K2","10000","9500","2.8","40","43890"],["K3","5000","5000","2.1","35","7350"]]},"placed_column":"konulan","alive_column":"canli","weight_column":"agirlik","age_column":"yas","feed_column":"yem","decimals":2}`

Hesap:
- K1: L = 19200/20000 × 100 = 96 → `96.00`; FCR = 77616 / (19200 × 2.45) = 77616/47040 = 1.65 → `1.65`; EPEF = 96 × 2.45 × 100 / (42 × 1.65) = 23520/69.3 = 11200/33 = 339.3939… → `339.39`.
- K2: L = 95 → `95.00`; FCR = 43890/26600 = 1.65 → `1.65`; EPEF = 95 × 2.8 × 100 / (40 × 1.65) = 26600/66 = 13300/33 = 403.0303… → `403.03`.
- K3: L = 100 → `100.00`; FCR = 7350/10500 = 0.7 → `0.70`; EPEF = 100 × 2.1 × 100 / (35 × 0.7) = 21000/24.5 = 6000/7 = 857.142857… → `857.14`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["kumes","konulan","canli","agirlik","yas","yem","livability","fcr","epef"],"rows":[["K1","20000","19200","2.45","42","77616","96.00","1.65","339.39"],["K2","10000","9500","2.8","40","43890","95.00","1.65","403.03"],["K3","5000","5000","2.1","35","7350","100.00","0.70","857.14"]]}}}`, çıkış 0.

Örnek 2 (`decimals` 0; tam yarıda yuvarlama; `1000.0` ve `38.0` tam sayı sayılır; EPEF kesin değerlerden):

Girdi: `{"table":{"columns":["parti","P","A","W","G","Y","not"],"rows":[["T1","8","7","2.5","40","31.5",""],["T2","1000.0","970","2.4","38.0","3841.2","x"]]},"placed_column":"P","alive_column":"A","weight_column":"W","age_column":"G","feed_column":"Y","decimals":0}`

Hesap:
- T1: L = 7/8 × 100 = 87.5 → `88` (tam yarı, sıfırdan uzağa); FCR = 31.5 / (7 × 2.5) = 31.5/17.5 = 1.8 → `2`; EPEF = 87.5 × 2.5 × 100 / (40 × 1.8) = 21875/72 = 303.8194… → `304`. (Yuvarlanmış değerlerden hesaplansaydı 88 × 2.5 × 100 / (40 × 2) = 275 çıkardı; bu sözleşmeye aykırıdır.)
- T2: L = 970/1000 × 100 = 97 → `97`; FCR = 3841.2 / (970 × 2.4) = 3841.2/2328 = 1.65 → `2`; EPEF = 97 × 2.4 × 100 / (38 × 1.65) = 23280/62.7 = 77600/209 = 371.2918… → `371`.
- `not` sütunu adı geçmediği için denetlenmez; boş hücre aynen taşınır.

Çıktı: `{"ok":true,"result":{"table":{"columns":["parti","P","A","W","G","Y","not","livability","fcr","epef"],"rows":[["T1","8","7","2.5","40","31.5","","88","2","304"],["T2","1000.0","970","2.4","38.0","3841.2","x","97","2","371"]]}}}`, çıkış 0.

Örnek 3 (`decimals` 3):

Girdi: `{"table":{"columns":["k","p","a","w","g","y"],"rows":[["S1","1000","985","2.35","39","4166.55"]]},"placed_column":"p","alive_column":"a","weight_column":"w","age_column":"g","feed_column":"y","decimals":3}`

Hesap: L = 98.5 → `98.500`; FCR = 4166.55 / (985 × 2.35) = 4166.55/2314.75 = 1.8 → `1.800`; EPEF = 98.5 × 2.35 × 100 / (39 × 1.8) = 23147.5/70.2 = 231475/702 = 329.736467… → `329.736`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["k","p","a","w","g","y","livability","fcr","epef"],"rows":[["S1","1000","985","2.35","39","4166.55","98.500","1.800","329.736"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'in `rows` alanı `[]` → `{"ok":true,"result":{"table":{"columns":["kumes","konulan","canli","agirlik","yas","yem","livability","fcr","epef"],"rows":[]}}}`, çıkış 0. Satırsız olsa da `decimals` `9` ya da tabloda `epef` adlı sütun bulunması INVALID_INPUT verir.

Örnek 5 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): canlı `"0"` ya da `"-0"` (FCR tanımsız; seçilen kural); canlı `"20001"`, konulan `"20000"` (canlı > konulan); konulan `"0"` ya da `"100.5"`; canlı `"96.5"`; yaş `"0"` ya da `"42.5"`; ağırlık `"0"` ya da `"-2.4"`; yem `"0"`; adı geçen sütunda `""`, `" 42"`, `"2,45"`, `"1e3"`; iki parametreye aynı sütun adı (ör. `placed_column` ile `alive_column` aynı); adı geçen sütun tabloda yok; tabloda `livability`, `fcr` ya da `epef` adlı sütun var; `decimals` `9`, `-1`, `2.0` ya da `"2"`; `decimals` eksik; fazladan alan (ör. `"output_column":"x"`); konulan `"1"`, canlı `"1"`, ağırlık `"0.00000001"`, yaş `"1"`, yem `"10000000000000000000000000000000"` (FCR = 10^39, 32 tam basamağı aşar).
