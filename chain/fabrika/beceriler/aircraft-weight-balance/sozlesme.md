# aircraft-weight-balance 0.1.0 sözleşmesi

Görev: yük kalemlerinin ağırlık ve kollarından, boş ağırlık ve boş momenti ekleyerek grup (uçuş ya da yükleme planı) başına toplam ağırlığı, toplam momenti ve ağırlık merkezini (CG) hesaplar ve sonucu verilen azami ağırlık ve CG aralığına göre işaretler. Kaynak: ABD Federal Havacılık İdaresi, Aircraft Weight and Balance Handbook (FAA-H-8083-1; ABD hükümeti eseri, kamu malı) genel yöntemi: moment = ağırlık × kol, CG = Σmoment / Σağırlık. Uçak üreticisi el kitaplarından, IATA yayınlarından ya da ticari yazılımlardan metin, tablo veya kod alınmamıştır.

Bu beceri yalnız aritmetik bir hesap adımıdır: uçuşa elverişlilik, yükleme onayı, yükleme talimatı ya da hukuki görüş vermez; `status` değeri yalnız girdide verilen sınırlarla sayısal karşılaştırmanın sonucudur.

Girdi: `{"table": ortak tablo, "group_column": ad, "weight_column": ad, "arm_column": ad, "empty_weight": ondalık metin, "empty_moment": ondalık metin, "max_weight": ondalık metin, "cg_min": ondalık metin, "cg_max": ondalık metin, "total_weight_column": ad, "total_moment_column": ad, "cg_column": ad, "status_column": ad, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu, başka alan yok.

- Bir satır = bir yük kalemi (istasyon ya da bölme). `group_column` satırın ait olduğu grubu, `weight_column` kalemin ağırlığını, `arm_column` referans noktasından kolunu (uzaklığını) verir. Üç girdi sütun adı birbirinden farklıdır ve üçü de tabloda bulunur.
- Birim belirtilmez ve dönüşüm yapılmaz: kullanıcı tutarlı birim verir (ağırlık ve kol hangi birimdeyse moment ağırlık×kol biriminde, CG kol birimindedir).
- Ağırlık hücresi ondalık metin ve ≥ 0 (`0` ve `-0` kabul edilir). Kol hücresi ondalık metindir; eksi olabilir (referans noktasının önü).
- Grup hücresi metin olarak birebir karşılaştırılır: harf duyarlı (`F1` ile `f1` ayrı gruptur), kırpma yok (`F1` ile `F1 ` ayrı gruptur). Boş (`""`) ya da yalnız boşluk karakterlerinden oluşan (Python `str.strip()` sonucu boş olan, ör. `" "`) grup hücresi girdiyi geçersiz yapar.
- İstek düzeyi değerler, satır olmasa da doğrulanır: `empty_weight` ondalık metin ve > 0; `empty_moment` ondalık metin, eksi olabilir; `max_weight` ondalık metin ve > 0; `cg_min` ve `cg_max` ondalık metin, eksi olabilir, `cg_min` < `cg_max` (sayısal değerce; eşitlik geçersiz). Bu değerler arasında başka tutarlılık denetimi yapılmaz (ör. boş CG'nin aralıkta olması aranmaz).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Yeni sütun adları (`total_weight_column`, `total_moment_column`, `cg_column`, `status_column`) boş olmayan metinlerdir, birbirinden ve `group_column` değerinden farklıdır. Çıkış yeni tablodur: bu adların girdi tablosunda bulunması sorun değildir. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır. Bütün sütun adı karşılaştırmaları birebir ve harf duyarlıdır, kırpma yoktur.

Hesap (kesin, Fraction; kayan nokta yok):

- Her grup g için: W = `empty_weight` + Σ ağırlık; M = `empty_moment` + Σ (ağırlık × kol); CG = M / W. Boş ağırlık ve boş moment her gruba bir kez eklenir. `empty_weight` > 0 olduğundan W > 0'dır, bölme her zaman tanımlıdır.
- `status`, yuvarlanmamış kesin W ve CG ile belirlenir (yazılmış değerle değil), bu öncelik sırasıyla: W > `max_weight` → `overweight`; değilse CG < `cg_min` → `forward`; değilse CG > `cg_max` → `aft`; değilse `ok`. Sınıra tam eşitlik `ok`'tur (W = `max_weight`, CG = `cg_min`, CG = `cg_max`). Durum metinleri küçük harfle tam olarak bu dört değerdir.
- Yazım: W, M ve CG kesin değerden `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `-1.05`→`-1.1`, `2.125`→`2.13`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Yuvarlanmış değer sıfırsa eksi işareti yazılmaz (`-0.01`, `decimals` 1 → `0.0`).
- Sonuç sınırı: yuvarlanmış W, M ya da CG'nin tam kısmı 32 basamağı aşarsa (mutlak değer ≥ 10^32) girdi INVALID_INPUT olur. Ara toplamlar kesindir ve sınırlanmaz.

Çıkış: `{"ok":true,"result":{"table":{"columns":[group_column, total_weight_column, total_moment_column, cg_column, status_column],"rows":[...]}}}`; grup başına bir satır, gruplar tabloda ilk görüldükleri sırayla. Girdinin diğer sütunları çıkışa taşınmaz. Satırsız tablo: beş sütunlu satırsız sonuç (istek düzeyi değerler yine doğrulanır; grup olmadığından boş uçak satırı yazılmaz).

Kapsam dışı: yakıt yakılması ve yakıt kullanımına göre CG kayması, ağırlığa bağlı değişen (çokgen) zarf, MAC yüzdesi, kalkış/iniş/sıfır yakıt ağırlığı gibi ayrı limitler, yanal denge, bölme/istasyon başına yük sınırları, yükleme talimatı ve onayı.

Örnek 1 (`decimals` 2):

Girdi:
```json
{"table":{"columns":["flight","position","weight","arm"],"rows":[["F2","C1","1000","-5"],["F1","C1","500","30"],["F3","C1","2500","40"],["F1","C2","500","20"],["F4","C1","1000","40"]]},"group_column":"flight","weight_column":"weight","arm_column":"arm","empty_weight":"1000","empty_moment":"25000","max_weight":"3000","cg_min":"20","cg_max":"30","total_weight_column":"total_weight","total_moment_column":"total_moment","cg_column":"cg","status_column":"status","decimals":2}
```

Elle hesap: F2: W = 1000 + 1000 = 2000, M = 25000 + 1000×(−5) = 20000, CG = 10 < 20 → `forward`. F1: W = 1000 + 500 + 500 = 2000, M = 25000 + 15000 + 10000 = 50000, CG = 25 → `ok`. F3: W = 3500 > 3000 → `overweight` (CG = 125000/3500 = 250/7 = 35.714285… aralık dışında olsa da ağırlık önceliklidir). F4: W = 2000, M = 25000 + 40000 = 65000, CG = 32.5 > 30 → `aft`. `position` sütunu denetlenmez ve çıkışa taşınmaz.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["flight","total_weight","total_moment","cg","status"],"rows":[["F2","2000.00","20000.00","10.00","forward"],["F1","2000.00","50000.00","25.00","ok"],["F3","3500.00","125000.00","35.71","overweight"],["F4","2000.00","65000.00","32.50","aft"]]}}}
```

Örnek 2 (`decimals` 1; sınıra eşitlik, kesin değerle karşılaştırma, half_up, negatif sıfır, harf duyarlılığı):

Girdi:
```json
{"table":{"columns":["plan","weight","arm"],"rows":[["X","100","2"],["Y","100","2.04"],["X","-0","-7"],["Z","100","-2.1"],["x","100","-0.02"]]},"group_column":"plan","weight_column":"weight","arm_column":"arm","empty_weight":"100","empty_moment":"0","max_weight":"200","cg_min":"-1","cg_max":"1","total_weight_column":"tw","total_moment_column":"tm","cg_column":"cg","status_column":"status","decimals":1}
```

Elle hesap: X: W = 100 + 100 + 0 = 200 = `max_weight` (aşmaz), M = 200 + 0 = 200, CG = 1 = `cg_max` → `ok`. Y: W = 200, M = 204, CG = 1.02 > 1 → `aft`; yazılan CG `1.0` sınıra eşit görünse de karşılaştırma kesin 1.02 ile yapılır. Z: W = 200, M = −210, CG = −1.05 < −1 → `forward`; −1.05 half_up ile `-1.1`. x (X'ten ayrı grup): W = 200, M = −2, CG = −0.01 → yuvarlanınca sıfır, `0.0` yazılır; −1 ≤ −0.01 ≤ 1 → `ok`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["plan","tw","tm","cg","status"],"rows":[["X","200.0","200.0","1.0","ok"],["Y","200.0","204.0","1.0","aft"],["Z","200.0","-210.0","-1.1","forward"],["x","200.0","-2.0","0.0","ok"]]}}}
```

Örnek 3 (satırsız tablo): Örnek 2'nin istek alanlarıyla `"table":{"columns":["plan","weight","arm"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["plan","tw","tm","cg","status"],"rows":[]}}}`. Aynı istekte `"cg_max":"-1"` (= `cg_min`) verilirse satır olmasa da INVALID_INPUT.

Geçersiz girdi (her biri INVALID_INPUT):

- Eksik ya da fazladan alan; ad ya da ondalık alanında metin olmayan değer; `decimals` kuralına uymayan değer.
- `group_column`, `weight_column` ya da `arm_column` tabloda yok; bu üçünden ikisi aynı ad.
- Yeni sütun adlarından biri boş (`""`), ikisi aynı ya da biri `group_column` ile aynı.
- Ağırlık ya da kol hücresi ondalık metin değil (ör. `""`, `" 5"`, `"5 "`, `"+5"`, `".5"`, `"5."`, `"1e3"`, `"1,5"`, 9 kesir basamağı) ya da ağırlık < 0 (ör. `"-0.5"`).
- Boş ya da yalnız boşluklu grup hücresi.
- `empty_weight` ≤ 0, `max_weight` ≤ 0, `cg_min` ≥ `cg_max`, ya da bu dört değerden veya `empty_moment`'tan biri ondalık metin değil.
- Yazılacak W, M ya da CG'nin 32 tam basamağı aşması.
- Adı geçmeyen sütunların hücre içeriği denetlenmez (boş ya da sayı olmayan metin olabilir); ama bütün hücreler ortak tablo kuralı gereği JSON metnidir.

- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç, yalnız ASCII rakam; baştaki sıfırlar kabul edilir, `007` = 7; `-0` sıfırdır ve çıkışta `-0` yazılmaz); hem hücreler hem istek düzeyi ondalık alanlar buna uyar.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; hesap kesin kesirle yapılır, kayan nokta kullanılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
