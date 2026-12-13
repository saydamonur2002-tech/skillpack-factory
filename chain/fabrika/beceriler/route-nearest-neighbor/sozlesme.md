# route-nearest-neighbor 0.1.0 sözleşmesi

Görev: düzlem koordinatlı toplama noktalarını, verilen başlangıç noktasından en yakın komşu sezgiseliyle ziyaret sırasına dizer ve her satıra sıra numarası, bacak uzaklığı ve kümülatif uzaklık ekler. Kaynak: gezgin satıcı problemi için en yakın komşu sezgiseli (Rosenkrantz, Stearns ve Lewis, "An Analysis of Several Heuristics for the Traveling Salesman Problem", SIAM J. Computing 6(3), 1977; genel algoritma) ve Öklid uzaklığı √((x₂ − x₁)² + (y₂ − y₁)²). Kod alınmaz; yalnız aşağıdaki tanım uygulanır.

Bu sezgisel OPTİMAL (en kısa) rotayı vermez ve vermesi beklenmez: sonuç başlangıç noktasına ve eşitlik bozma kuralına bağlı, açgözlü bir sıralamadır. İyileştirme adımı (2-opt vb.), araç kapasitesi, zaman penceresi ve yol ağı uzaklığı kapsam dışıdır; uzaklık düz çizgidir.

Girdi: `{"table": ortak tablo, "id_column": ad, "x_column": ad, "y_column": ad, "start_id": metin, "return_to_start": bool, "decimals": 0–8 tam sayı}`; `return_to_start` isteğe bağlıdır (yoksa `false`), diğer altı alan zorunludur; başka alan yok; üç sütun adı birbirinden farklıdır.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları aynı sırayla, sonuna `sequence`, `leg_distance`, `cumulative_distance` sütunları (bu sırayla) eklenmiş; satırlar ziyaret sırasıyla.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir (JSON dizgisi).
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`X` ≠ `x`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır. Adı geçen üç sütun tabloda olmalıdır.
- `sequence`, `leg_distance` ya da `cumulative_distance` adlı bir sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı: `Sequence` sorun değildir).
- Bir satır = bir nokta. Tablo en az 1, en çok 500 satırdır; satırsız tablo (başlangıç noktası bulunamaz) ve 500'den çok satır geçersizdir. Üst sınır O(n²) aramanın 10 s içinde bitmesi içindir.
- Kimlik hücresi: boş metin `""` geçersizdir; başka her metin geçerlidir (yalnız boşluktan oluşan `" "` dahil). Kimlikler birebir dizgi eşitliğiyle karşılaştırılır: harf duyarlı (`A1` ile `a1` farklı iki kimliktir), kırpma ve Unicode normalleştirmesi yok (`"A1"` ile `"A1 "` farklıdır). Yinelenen kimlik (iki satırda aynı metin) bütün girdiyi geçersiz yapar.
- `start_id` JSON dizgisidir (sayı, `null` geçersiz) ve kimlik sütunundaki bir hücreye birebir eşit olmalıdır; kimlikler benzersiz olduğundan tam bir satırı gösterir. Başlangıç satırı tablonun herhangi bir satırı olabilir.
- x ve y hücreleri ondalık metindir (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır; boş ya da yalnız boşluklu hücre geçersiz). Düzlem (projeksiyon) koordinatıdır, birim metredir; beceri birim dönüşümü yapmaz, uzaklık koordinatlarla aynı birimde yazılır. Enlem/boylam kapsam dışıdır: derece verilirse beceri bunu ayırt etmez ve düzlem gibi işler (sonuç anlamsızdır). Değer aralığı: −1000000000 ≤ x ≤ 1000000000 ve −1000000000 ≤ y ≤ 1000000000 (uçlar dahil; `1000000000.00000001` geçersiz).
- Aynı koordinatlı iki ya da daha çok nokta geçerlidir (aralarındaki uzaklık 0). Başlangıçla aynı koordinatlı nokta da geçerlidir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve değiştirilmeden aktarılır.
- `return_to_start` verilmişse JSON `true` ya da `false` olmalıdır (`0`, `1`, `"true"`, `null` geçersiz).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz).

## Hesap

1. Noktalar girdi satır sırasıyla 0'dan numaralanır (satır sırası eşitlik bozmada kullanılır). Kare uzaklık `D(p, q) = (x_q − x_p)² + (y_q − y_p)²` kesin hesaplanır (Decimal yeterli bağlamda ya da Fraction; hücreler en çok 8 kesir basamaklı olduğundan D en çok 16 kesir basamaklı kesin bir ondalıktır).
2. Mevcut nokta = başlangıç noktası; ziyaret edilmiş kümesi = {başlangıç}. Ziyaret edilmemiş nokta kaldıkça: ziyaret edilmemiş noktalar arasından mevcut noktaya göre `D` değeri en küçük olan seçilir; birden çok nokta aynı en küçük `D` değerine sahipse girdi satır sırası en önce olan seçilir. Seçilen nokta ziyaret edilmiş sayılır ve mevcut nokta olur.
3. Karşılaştırma yalnız kesin `D` ile yapılır; yuvarlanmış ya da yaklaşık uzaklıkla karşılaştırma yapılmaz.
4. `return_to_start` `true` ise bütün noktalar ziyaret edildikten sonra son noktadan başlangıç noktasına dönüş bacağı eklenir (tek satırlı tabloda bu bacak başlangıçtan kendisinedir, uzaklığı 0'dır).
5. Bacak uzaklığı `d = √D(önceki nokta, bu nokta)`; ilk satırın (başlangıç) bacağı 0'dır. Kümülatif uzaklık `c_i` = 1'den i'ye kadar bütün bacakların KESİN (yuvarlanmamış) toplamıdır. Kümülatif sütun, yuvarlanmış bacakların toplamı DEĞİLDİR; ikisi farklı olabilir (Örnek 2 ve 3).

## Sayısal kesinlik ve yuvarlama

- Tanım: her `leg_distance` ve `cumulative_distance` değeri, yukarıdaki formüllerin matematiksel (sonsuz kesinlikli) değeri v*'ın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: `0.25`, `decimals` 1 → `0.3`) yuvarlanmışıdır.
- Hesap: Decimal aritmetiğiyle, en az 50 anlamlı basamakla, mutlak hatası |v − v*| < 1e-40 olan bir v yaklaşığı bulunur (mutlak hata koşulu bağlayıcıdır; gerekirse daha çok basamak kullanılır; kümülatif değerde hata koşulu toplamın kendisine uygulanır, bacak sayısı arttıkça bacak başına daha sıkı yaklaşık gerekir). Karekök yöntemi (Newton, bağlam `sqrt` vb.) serbesttir. Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.
- Yazım: v önce 30 kesir basamağına `half_even` ile yuvarlanır (ara değer), ara değer `decimals` basamağına `half_up` ile yuvarlanır. Bu iki adım, v* 30 basamaklı ızgarada bir değerse ya da `decimals` hedefindeki yarım noktalardan en az 1e-30 uzaktaysa half_up(v*)'ı verir.
- Bacak uzaklığında bu koşul her geçerli girdide sağlanır: d rasyonelse en çok 8 kesir basamaklı kesin ondalıktır (30 basamaklı ızgarada); irrasyonelse koordinat aralığı (|x|, |y| ≤ 10⁹) nedeniyle her yarım noktadan en az 1e-28 uzaktadır. Kümülatif değer, bütün bacaklar rasyonelse kesin rasyoneldir, en az bir bacak irrasyonelse irrasyoneldir; irrasyonel kümülatif değerin yarım noktaya 1e-30'dan yakın olduğu girdilerde bağlayıcı olan tanımdır (half_up(v*)); test vektörleri yalnız yarım noktadan en az 1e-30 uzak kümülatif değerler kullanır.
- Her değer tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz (`0`, `decimals` 2 → `0.00`). Uzaklıklar ≥ 0 olduğundan eksi işaret ve `-0` yazılmaz. Üs gösterimi yoktur.
- 32 tam basamak sınırı: bacak ≤ 2√2·10⁹, kümülatif ≤ 501 bacak × 2√2·10⁹ < 1.5·10¹² olduğundan aşılamaz.
- `sequence`: 1'den başlayan, baştaki sıfırsız ondalıksız tam sayı metni; dönüş bacağı satırının sırası n + 1'dir.

## Çıkış

- Sütunlar: girdi tablosunun bütün sütunları girdi sırasıyla, ardından `sequence`, `leg_distance`, `cumulative_distance`.
- Satırlar ziyaret sırasıyladır: 1. satır başlangıç noktası, sonra seçilme sırasıyla diğer noktalar (n satır). `return_to_start` `true` ise n + 1'inci satır başlangıç satırının kopyasıdır (aynı kimlik çıkışta iki kez görünür; bu beklenen davranıştır).
- Her çıkış satırında girdi hücreleri o noktanın girdi satırındaki metinlerin birebir kopyasıdır (x ve y dahil; `007.5`, `-0`, `-0.150` olduğu gibi kalır, normalleştirilmez).

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (eşitlikte satır sırası, `decimals` 2, dönüş yok):

Girdi: `{"table":{"columns":["nokta","x","y"],"rows":[["D","0","0"],["C","0","5"],["A","3","4"],["B","6","0"]]},"id_column":"nokta","x_column":"x","y_column":"y","start_id":"D","decimals":2}`

Hesap: D'den D(C) = 25, D(A) = 9 + 16 = 25, D(B) = 36; C ile A eşit, C girdide önce gelir → C (bacak 5). C'den D(A) = 9 + 1 = 10, D(B) = 36 + 25 = 61 → A (bacak √10 = 3.16227766016837933199…). A'dan B: 9 + 16 = 25 → bacak 5. Kümülatif: 0, 5, 8.16227766016…, 13.16227766016….

Çıktı: `{"ok":true,"result":{"table":{"columns":["nokta","x","y","sequence","leg_distance","cumulative_distance"],"rows":[["D","0","0","1","0.00","0.00"],["C","0","5","2","5.00","5.00"],["A","3","4","3","3.16","8.16"],["B","6","0","4","5.00","13.16"]]}}}`

Örnek 2 (başlangıç ilk satır değil, başlangıca dönüş, `decimals` 0, adı geçmeyen sütunda boş hücre):

Girdi: `{"table":{"columns":["id","x","y","not"],"rows":[["P2","2","2",""],["P0","0","0","depo"],["P1","1","1","a"]]},"id_column":"id","x_column":"x","y_column":"y","start_id":"P0","return_to_start":true,"decimals":0}`

Hesap: P0'dan D(P2) = 8, D(P1) = 2 → P1 (bacak √2 = 1.41421356237…). P1'den P2: 2 → bacak √2. Dönüş P2 → P0: 8 → bacak √8 = 2.82842712474…. Kümülatif kesin: 0, 1.41421356237…, 2.82842712474…, 5.65685424949…. Yuvarlanmış bacakların toplamı 0 + 1 + 1 + 3 = 5 olurdu; sözleşme kesin toplamı yuvarlar: `6`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["id","x","y","not","sequence","leg_distance","cumulative_distance"],"rows":[["P0","0","0","depo","1","0","0"],["P1","1","1","a","2","1","1"],["P2","2","2","","3","1","3"],["P0","0","0","depo","4","3","6"]]}}}`

Örnek 3 (aynı koordinatlı iki nokta, eksi koordinat, rasyonel uzaklıkta tam yarı `half_up`, hücreler birebir kopya, `decimals` 1):

Girdi: `{"table":{"columns":["k","x","y"],"rows":[["S","-0","0"],["T","-0.15","-0.20"],["U","-0.150","-0.2"],["V","0.6","0.8"]]},"id_column":"k","x_column":"x","y_column":"y","start_id":"S","decimals":1}`

Hesap: S'den D(T) = 0.0225 + 0.04 = 0.0625, D(U) = 0.0625, D(V) = 0.36 + 0.64 = 1; T ile U eşit, T önce → T (bacak 0.25 → `0.3`). T'den U: 0 → bacak 0. U'dan V: 0.75² + 1² = 1.5625 → bacak 1.25 → `1.3`. Kümülatif kesin: 0, 0.25, 0.25, 1.5 → `0.0`, `0.3`, `0.3`, `1.5` (yuvarlanmış bacakların toplamı 1.6 olurdu).

Çıktı: `{"ok":true,"result":{"table":{"columns":["k","x","y","sequence","leg_distance","cumulative_distance"],"rows":[["S","-0","0","1","0.0","0.0"],["T","-0.15","-0.20","2","0.3","0.3"],["U","-0.150","-0.2","3","0.0","0.3"],["V","0.6","0.8","4","1.3","1.5"]]}}}`

Örnek 4 (geçersiz; her biri tek başına INVALID_INPUT, çıkış 2): satırsız tablo; 501 satır; iki satırda kimlik `A1`; kimlik hücresi `""`; tabloda olmayan `start_id` (`a1` varken `A1`); `start_id` sayı `1`; x hücresi `""`, `" 3"`, `3,5` ya da `1000000000.5`; `return_to_start` `"true"`; `decimals` `9`; `x_column` = `y_column`; tabloda zaten `sequence` sütunu; tanımsız fazla alan (ör. `"metric"`).
