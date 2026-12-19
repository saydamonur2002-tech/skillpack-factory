# pet-rer-calc 0.1.0 sözleşmesi

Görev: her satırda hayvanın kilosundan dinlenme enerji ihtiyacını (RER = 70 × kilo^0.75, kcal/gün) ve bunu satırın yaşam evresi katsayısıyla çarparak günlük enerjiyi hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: veteriner beslenmesinde yaygın kullanılan RER = 70 × BW^0.75 tanımı (BW kilogram cinsinden vücut ağırlığı; Kleiber'in metabolik vücut ağırlığı yaklaşımı); atıf bellekten yapıldı, doğrulanmadı. Formül ve 70 ile 0.75 sayısal olgu olarak verilir; hiçbir kılavuz, ders kitabı ya da üretici belgesinden metin veya tablo alınmamıştır.

Bu beceri veteriner tanısı, tedavi, diyet reçetesi ya da klinik karar değildir; yalnız verilen sayılara formülü uygular. Katsayının seçimi ve sonucun yorumu kullanıcıya aittir.

Kapsam: uygulamanın (070-04 Evcil hayvan kalori hesabı) yalnız hesap adımıdır. Okuma `csv-table-read`, katsayının yaşam evresine göre bulunması zincirdeki veri ya da `table-join`, yazma `table-xlsx-write` işidir.

- Katsayı tablosu becerinin içinde yoktur. Katsayı her satırda `factor_column` hücresinden gelir (veride hazır ya da zincirde bir katsayı tablosuyla `table-join` ile eklenmiş). Beceri yaşam evresi, tür, kısırlaştırma ya da etkinlik bilgisi okumaz, katsayı önermez.
- Türe göre ayrım yoktur: kedi, köpek ya da başka tür için aynı formül uygulanır; türe özgü fark yalnız katsayıyla girer. Tür sütunu varsa beceri onu okumaz.
- Doğrusal yaklaşım (30 × kilo + 70) kapsam dışıdır; beceri yalnız üstel formülü uygular, kip ya da formül seçme alanı yoktur.
- Birim: kilo kilogramdır, sonuç kcal/gündür; birim dönüşümü yoktur (pound verilirse önce `unit-convert` ya da benzeri adım gerekir).

## Girdi

`{"table": ortak tablo, "weight_column": ad, "factor_column": ad, "rer_column": ad, "energy_column": ad, "decimals": 0–8 tam sayı}`; beş alan da zorunludur, başka alan yok.

- `table`: ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; başka alan yok. Sütun adları boş olmayan, birbirinden farklı JSON dizgileridir; her satır başlık genişliğindedir; her hücre JSON dizgisidir (sayı, `null`, dizi ya da nesne olan hücre, hangi sütunda olursa olsun, geçersizdir).
- `weight_column`, `factor_column`: tabloda bulunan sütun adları; birbirinden farklıdır.
- `rer_column`, `energy_column`: eklenecek yeni sütunların adları; birbirinden farklıdır ve ikisi de tabloda yoktur.
- Dört ad da JSON dizgisidir, boş değildir ve yalnız boşluk karakterlerinden (U+0020, U+0009, U+000A, U+000D) oluşamaz; bu kural adın tabloda bulunup bulunmamasından bağımsız uygulanır. Ad eşleşmesi birebir dizgi eşitliğidir: harf duyarlıdır (`kilo` ile `Kilo` farklıdır), kırpma ya da Unicode normalleştirmesi yapılmaz.
- `decimals`: JSON tam sayısı, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `-1`, `9` geçersiz); iki yeni sütunun ikisine de uygulanır; satır olmasa da doğrulanır.

Hücre kuralları (yalnız `weight_column` ve `factor_column` hücreleri denetlenir):

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; işaret `+`, üs, binlik ayracı, virgül, baştaki ya da sondaki boşluk yoktur). Boş hücre (`""`) ve yalnız boşluklu hücre desene uymaz, geçersizdir. Baştaki sıfırlar desene uyar ve değeri değiştirmez (`007` = 7); `4.0` = 4.
- Kilo: 0 < kilo ≤ 1000. `0`, `-0`, `0.00` ve negatif değer geçersizdir. Üst sınır sayısal bir aralık sınırıdır, herhangi bir tür için formülün geçerli olduğu anlamına gelmez.
- Katsayı: 0 < katsayı ≤ 10. `0`, `-0` ve negatif değer geçersizdir.
- Diğer sütunların hücreleri içerikçe denetlenmez (boş, boşluklu ya da sayı olmayan metin olabilir) ve olduğu gibi kopyalanır.
- Satırlar arasında anahtar yoktur: aynı hayvan kodunun birden çok satırda geçmesi denetlenmez, her satır kendi başına hesaplanır. JSON nesnesinde yinelenen anahtar (ör. iki kez `decimals`) beceriye ulaşmadan `INVALID_JSON` hatasıdır (standart §5.2).

## Hesap

Kilo w ve katsayı f ondalık metinden kesin kesir olarak okunur (Fraction ya da tam sayı pay/payda). Kayan nokta ve Decimal kuvvet ya da karekök işlemi kullanılmaz: kilo^0.75 genelde irrasyoneldir ve bu işlemlerin sonucu her zaman doğru yuvarlanmaz. Sonuç, matematiksel kesin değerin `decimals` = d kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmış hâlidir ve aşağıdaki tam sayı yöntemiyle bulunur.

- Kesin değerler: RER = 70 × w^(3/4); günlük enerji E = 70 × f × w^(3/4) = kesin RER × f. E yuvarlanmış RER'den değil, kesin RER'den yuvarlanır.
- Ölçek: S = 70 × 10^d (RER için) ya da S = 70 × f × 10^d (E için). Aranan değerin 10^d katı Y = S × w^(3/4) > 0 ve Y^4 = X = S^4 × w^3 kesin bir kesirdir (X = A/B, A ve B pozitif tam sayı).
- Adım 1: k = k^4 ≤ X koşulunu sağlayan en büyük tam sayı (≥ 0); yani k^4 × B ≤ A < (k + 1)^4 × B. k = ⌊Y⌋'dir.
- Adım 2: (2k + 1)^4 ≤ 16 × X ise (yani (2k + 1)^4 × B ≤ 16 × A) N = k + 1, değilse N = k. Bu, k + 1/2 ≤ Y sınamasıdır; eşitlik (tam yarı) yukarı gider.
- Sonuç N / 10^d'dir; her zaman tam d kesir basamağıyla yazılır (d = 0 ise nokta yazılmaz; 70 ve d = 2 → `70.00`).
- Aynı karar aday değer q için q ≤ 70 × w^0.75 ⇔ (q / 70)^4 ≤ w^3 (E için (q / (70 × f))^4 ≤ w^3) biçiminde de yazılabilir; yukarıdaki iki adım bunun q = k ve q = k + 1/2 adayları için tam sayıya çevrilmiş hâlidir. Başka bir tam sayı ya da kesir yöntemi de kullanılabilir, yeter ki her girdide bu tanımla aynı N'yi versin.
- Sonuç 0 olabilir (çok küçük kilo ve küçük d: kilo `0.0001`, d = 0 → RER `0`); geçersiz sayılmaz. Negatif sıfır oluşmaz.
- Sınırlar içinde en büyük sonuç kilo 1000, katsayı 10 için E ≈ 124480'dir; sonuç her zaman 32 tam ve 8 kesir basamağı sınırının içindedir.

## Çıkış

`{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`

- Sütunlar: girdi sütunları aynı sırayla, ardından `rer_column`, ardından `energy_column`.
- Satırlar girdi sırasıyla; girdi hücreleri değişmeden kopyalanır, her satırın sonuna RER ve günlük enerji metni eklenir.
- Satırsız tablo: satırsız sonuç, sütunlara yalnız iki yeni ad eklenir (`decimals` ve ad kuralları yine doğrulanır).

## Hata

Şemaya ya da bu sözleşmedeki herhangi bir koşula uymayan girdi (eksik ya da fazla alan, yanlış tür, aralık dışı `decimals`, bulunmayan ya da çakışan sütun adı, yalnız boşluklu ad, kurala uymayan tek bir kilo ya da katsayı hücresi, dizgi olmayan herhangi bir hücre, başlık genişliğinde olmayan satır) bütün girdiyi geçersiz yapar; kısmi sonuç yazılmaz:
`{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Değerler tam sayı karşılaştırmasıyla doğrulanmıştır (k ve N yukarıdaki adımlarla). Katsayılar yalnız sayısal örnektir, öneri değildir.

1. Kilo 1, katsayı 1.6, d = 2 (tam kuvvet). RER: S = 7000, X = 7000^4 × 1 → k = 7000; 14001^4 > 16 × 7000^4 = 14000^4 → N = 7000 → `70.00`. E: S = 11200, X = 11200^4 → k = 11200; 22401^4 > 22400^4 → N = 11200 → `112.00`.
2. Kilo 16, katsayı 1.8, d = 2 (16 = 2^4, w^(3/4) = 8). RER: X = 7000^4 × 4096 = 56000^4 → k = 56000; 112001^4 > 112000^4 → `560.00`. E: X = 12600^4 × 4096 = 100800^4 → k = 100800, yarı sınaması yanlış → `1008.00`.
3. Kilo 10, katsayı 1.6, d = 2 (irrasyonel; kesin RER = 393.6389…, E = 629.8222…). RER: 39363^4 ≤ 7000^4 × 1000 < 39364^4 → k = 39363; 78727^4 ≤ 14000^4 × 1000 → N = 39364 → `393.64`. E: 62982^4 ≤ 11200^4 × 1000 < 62983^4 → k = 62982; 125965^4 > 22400^4 × 1000 → N = 62982 → `629.82`.
4. Kilo 2, katsayı 1.6, d = 0 (irrasyonel; kesin RER = 117.7254…, E = 188.3607…). RER: X = 70^4 × 8 = 192080000; 117^4 = 187388721 ≤ X < 118^4 = 193877776 → k = 117; 235^4 = 3049800625 ≤ 16 × X = 3073280000 → N = 118 → `118`. E: X = 112^4 × 8 = 1258815488; 188^4 = 1249198336 ≤ X < 189^4 = 1275989841 → k = 188; 377^4 > 16 × X = 224^4 × 8 → N = 188 → `188`.
5. Kilo 5.0625, katsayı 2, d = 0 (5.0625 = 1.5^4, w^(3/4) = 3.375; tam yarı). RER: Y = 70 × 3.375 = 236.25 → k = 236; 473^4 > (2 × 236.25)^4 = 472.5^4 → N = 236 → `236`. E: Y = 140 × 3.375 = 472.5 → k = 472; 945^4 = (2 × 472.5)^4 = 16 × X → eşit, yukarı → N = 473 → `473`. Yuvarlanmış RER'den hesap 236 × 2 = `472` verirdi ve yanlıştır; çift basamağa yuvarlama (`half_even`) da `472` verirdi ve yanlıştır.
6. Kilo 16.43, katsayı 1.4, d = 1 (yarıya çok yakın irrasyonel; kesin RER = 571.24999935…). w = 1643/100, w^3 = 1643^3 / 10^6. RER: S = 700; 5712^4 × 10^6 ≤ 700^4 × 1643^3 < 5713^4 × 10^6 → k = 5712; 11425^4 × 10^6 > 1400^4 × 1643^3 → N = 5712 → `571.2` (6 anlamlı basamakla yaklaşık hesap 571.250 → `571.3` verirdi ve yanlıştır). E: S = 980; 7997^4 × 10^6 ≤ 980^4 × 1643^3 < 7998^4 × 10^6 → k = 7997; 15995^4 × 10^6 > 1960^4 × 1643^3 → N = 7997 → `799.7`.

Tam istek örnekleri:

Girdi:

```json
{"table":{"columns":["hayvan","tur","kilo","katsayi"],"rows":[["P-012","kedi","4","1.2"],["P-031","kopek","10","1.6"],["P-047","kopek","16","1.8"]]},"weight_column":"kilo","factor_column":"katsayi","rer_column":"rer_kcal","energy_column":"gunluk_kcal","decimals":2}
```

Çıktı (4 kg: kesin RER = 197.9898…, E = 237.5878…):

```json
{"ok":true,"result":{"table":{"columns":["hayvan","tur","kilo","katsayi","rer_kcal","gunluk_kcal"],"rows":[["P-012","kedi","4","1.2","197.99","237.59"],["P-031","kopek","10","1.6","393.64","629.82"],["P-047","kopek","16","1.8","560.00","1008.00"]]}}}
```

Girdi (tam yarı ve d = 0):

```json
{"table":{"columns":["hayvan","kilo","katsayi"],"rows":[["P-063","5.0625","2"],["P-078","2","1.6"]]},"weight_column":"kilo","factor_column":"katsayi","rer_column":"rer","energy_column":"enerji","decimals":0}
```

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["hayvan","kilo","katsayi","rer","enerji"],"rows":[["P-063","5.0625","2","236","473"],["P-078","2","1.6","118","188"]]}}}
```

Satırsız tablo: `{"table":{"columns":["hayvan","kilo","katsayi"],"rows":[]},"weight_column":"kilo","factor_column":"katsayi","rer_column":"rer","energy_column":"enerji","decimals":1}` → `{"ok":true,"result":{"table":{"columns":["hayvan","kilo","katsayi","rer","enerji"],"rows":[]}}}`.

Geçersiz örnekler (her biri `INVALID_INPUT`, çıkış 2): kilo hücresi `"0"`, `"-3"`, `""`, `" 4"`, `"4,2"`, `"1000.01"`; katsayı hücresi `"0"` ya da `"10.1"`; `decimals` `9` ya da `2.0`; `rer_column` ile `energy_column` aynı; `rer_column` tabloda zaten var; `weight_column` ile `factor_column` aynı; `weight_column` `"Kilo"` iken tablodaki ad `kilo`; ad `" "`; fazladan `mode` alanı.

## Belirlenimlilik

Aynı girdi her işletim sisteminde ve sürümde bayt bayt aynı çıktıyı verir: hesap yalnız tam sayı ve kesirle yapılır, kayan nokta, yerel ayar, saat ya da ortam değişkeni kullanılmaz; sütun ve satır sırası yukarıda sabittir.
