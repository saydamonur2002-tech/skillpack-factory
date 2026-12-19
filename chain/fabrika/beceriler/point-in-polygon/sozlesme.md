# point-in-polygon 0.1.0 sözleşmesi

Görev: her satırdaki noktanın (x, y) verilen çokgen bölgelerden hangisinin içinde olduğunu bulur ve bölge adını (hiçbirinde değilse dışarı etiketini) tek yeni sütun olarak en sona ekler. Kaynak: hesaplamalı geometrinin genel bilgisi olan çift-tek (even-odd) kuralı ve ışın atma sınaması: Jordan eğri teoremi; yöntemin ilk yayımlanmış tarifi M. Shimrat, "Algorithm 112: Position of point relative to polygon", Communications of the ACM 5(8), 1962, s. 434; çift-tek kuralının kamuya açık tanımı W3C SVG 1.1 belirtimi, `fill-rule: evenodd`. Hiçbir kaynaktan kod, metin ya da tablo alınmamıştır; aşağıdaki tanım kendi sözlerimizle yazılmıştır. Ticari harita, rota ya da kurye yazılımlarından bir şey alınmamıştır.

Bu beceri yalnız düzlemde nokta-çokgen sınamasıdır: adres doğrulaması, geokodlama, gerçek posta/idari bölge sınırı doğrulaması ya da hukuki görüş vermez. Yazılan bölge adı yalnız girdide verilen köşelerle yapılan sayısal sınamanın sonucudur.

Girdi: `{"table": ortak tablo, "x_column": ad, "y_column": ad, "zones": [bölge, ...], "outside_label": metin, "zone_column": ad}`; altı alanın hepsi zorunludur (varsayılan yoktur), başka alan yok. Bölge: `{"name": metin, "vertices": [["x ondalık metin", "y ondalık metin"], ...]}`; tam olarak bu iki alan, başka alan yok.

Sonuç: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `zone_column` adlı sütun eklenmiş olarak.

## Koordinat modeli

- Koordinatlar DÜZLEM koordinatıdır (Kartezyen x, y). Enlem/boylam verilirse doğrudan x/y kabul edilir (ör. x = boylam, y = enlem); küre geometrisi, harita projeksiyonu, ±180 meridyen geçişi ve kutup işlenmez. Çokgen kenarları x-y düzleminde düz doğru parçalarıdır (büyük daire yayı değildir). Bu, küçük şehir içi bölgeler için yaklaşıktır; geniş bölgelerde, meridyen geçişinde ya da kutup yakınında sonuç gerçek yeryüzü sınamasından farklı olabilir.
- Köşenin birinci öğesi x (`x_column` ile aynı eksen), ikinci öğesi y'dir (`y_column` ile aynı eksen). Eksenlerin tutarlı verilmesi kullanıcının sorumluluğudur; beceri hangi sütunun enlem olduğunu bilmez ve denetlemez.
- Koordinatlara aralık denetimi uygulanmaz (enlem ±90, boylam ±180 sınırı aranmaz); yalnız ondalık metin deseni aranır.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre JSON metnidir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`X` ≠ `x`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır.
- `x_column` ve `y_column` metindir, tabloda bulunur ve birbirinden farklıdır.
- `zone_column` boş olmayan metindir ve girdi tablosunda bulunmamalıdır (harf duyarlı: `Bolge` varken `bolge` sorun değildir). Yalnız boşluktan oluşan ad geçerlidir.
- `x_column` ve `y_column` hücreleri ondalık metindir: desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç, yalnız ASCII rakam; `+`, üs gösterimi (`1e2`), virgül (`29,03`), `.5`, `5.`, baştaki/sondaki boşluk geçersizdir; baştaki sıfırlar kabul edilir (`007` = 7); `-0` sıfırdır. Boş hücre (`""`) ya da yalnız boşluklu hücre bu iki sütunda geçersizdir.
- Adı geçmeyen sütunların hücreleri denetlenmez (boş ya da sayı olmayan metin olabilir) ve değiştirilmeden aktarılır. `x_column` ve `y_column` hücreleri de çıkışa birebir aktarılır, normalleştirilmez (`-0`, `007`, `5.50` olduğu gibi kalır).
- `zones` JSON dizisidir, 1 ≤ öğe sayısı ≤ 20.
- `name` JSON metnidir; boş (`""`) ya da yalnız boşluk karakterlerinden oluşan (Python `str.strip()` sonucu boş olan, ör. `" "`) ad geçersizdir. Adlar birbirinden farklıdır; karşılaştırma birebir ve harf duyarlıdır, kırpma yoktur (`Merkez` ile `merkez` ya da `Merkez ` ayrı ve geçerli adlardır; iki kez `Merkez` geçersizdir).
- `vertices` JSON dizisidir, 3 ≤ köşe sayısı ≤ 50. Her köşe tam iki öğeli JSON dizisidir; iki öğe de yukarıdaki desene uyan ondalık metindir (JSON sayısı, ör. `[29.03, 40.97]`, geçersizdir).
- Çokgen kapalı kabul edilir: son köşeden ilk köşeye kenar kendiliğinden vardır; kapanış köşesi tekrar yazılmaz. Art arda iki köşe sayısal değerce aynıysa (`1` ile `1.0` ve `0` ile `-0` aynıdır) girdi geçersizdir; son köşe ile ilk köşe de art arda sayılır (kapanış köşesini tekrar yazmak bu yüzden geçersizdir). Art arda olmayan iki köşenin aynı olması serbesttir.
- Köşeler saat yönünde ya da saat yönünün tersine verilebilir; sonuç değişmez.
- Sıfır alanlı çokgen geçersizdir: bütün köşeler tek bir doğru üzerindeyse (doğrudaşsa) girdi INVALID_INPUT olur. Tanım: ilk iki köşe V0, V1 için her köşe Vi'de (V1 − V0) × (Vi − V0) = 0 ise (× iki boyutlu çapraz çarpım: (a, b) × (c, d) = a·d − b·c) çokgen doğrudaştır. Bu tanım işaretli alanla (ayakkabı bağı formülü) karıştırılmaz: kendini kesen bir çokgenin işaretli alanı 0 olabilir ama köşeleri doğrudaş değilse geçerlidir (Örnek 2'deki kelebek).
- `outside_label` JSON metnidir; boş (`""`) ya da yalnız boşluklu olabilir. Hiçbir bölge adıyla birebir aynı olamaz (aynıysa girdi geçersizdir).
- `zones` ve `outside_label` satır olmasa da doğrulanır. Satırsız tablo: yalnız `zone_column` adı eklenir, satır yoktur.
- Satırlar bağımsız sınanır; anahtar yoktur, aynı noktanın ya da satırın yinelenmesi serbesttir.
- Yinelenen JSON anahtarı çağrı katmanında `INVALID_JSON` olur (standart §5.2); bu beceri ayrıca bir şey yapmaz.

## Hesap

Bütün karşılaştırmalar kesin kesirle (Fraction; ondalık metin doğrudan kesre çevrilir) yapılır; kayan nokta (float, `math`) hiçbir adımda kullanılmaz. Çıkışta sayı yazılmaz, yalnız ad yazılır; bu yüzden yuvarlama (half_up vb.) ve kesir basamağı uygulanmaz ve 32 tam basamak sonuç sınırı söz konusu değildir (girdi deseni 32 tam basamağı zaten sınırlar; ara çarpımlar kesindir ve sınırlanmaz).

Bir P = (px, py) noktası ve n köşeli V0 … V(n−1) çokgeni için kenarlar Ei = (Vi, V((i+1) mod n)), i = 0 … n−1'dir.

1. Kenar üzerinde sınaması: P bir kenarın üzerindeyse (köşeler dahil) P bu bölgenin İÇİNDE sayılır. P, A–B kenarının üzerindedir ancak ve ancak (B − A) × (P − A) = 0 ve min(Ax, Bx) ≤ px ≤ max(Ax, Bx) ve min(Ay, By) ≤ py ≤ max(Ay, By). Kendini kesen çokgende kenarların kesişim noktası da kenar üzerindedir.
2. Çift-tek kuralı: P hiçbir kenarın üzerinde değilse, P'den +x yönüne giden yatay ışının çokgen sınırını kesme sayısının tekliğine bakılır: tekse içeride, çiftse dışarıdadır. Bağlayıcı sayım yöntemi (yarı açık kural): her kenar A–B için (Ay > py) ile (By > py) farklıysa kesişim apsisi xk = Ax + (py − Ay)·(Bx − Ax)/(By − Ay) kesin hesaplanır ve xk > px ise sayaç 1 artar. Yatay kenarlar (Ay = By) hiç sayılmaz. Bu kural ışının bir köşeden geçtiği durumu da doğru sayar: köşeye bir alttan bir üstten gelen kenarlar bir kez, iki kenarı da aynı yanda olan (değip dönen) köşe iki kez ya da hiç sayılır. P kenar üzerinde olmadığından ayrışan kenarda xk = px olamaz. Aynı sonucu her girdide veren başka bir yöntem (ör. sarım sayısının tek/çift olması) kullanılabilir; sonuç bu tanımla belirlenir.
3. Kendini kesen çokgen kapsam içindedir ve çift-tek kuralının sonucu kullanılır. Bu kural sıfırdan farklı sarım sayısı (nonzero) kuralından farklı sonuç verebilir: beş köşeli yıldızın (pentagram) ortadaki beşgeni sarım sayısı 2 olduğundan çift-tek kuralıyla DIŞARIDADIR (Örnek 2).
4. Bölge seçimi: bölgeler `zones` dizisindeki sırayla sınanır; P'yi içeren (kenar üzerinde dahil) ilk bölgenin `name` değeri hücreye birebir yazılır. Nokta birden çok bölgenin içindeyse ilk bölge kazanır; sonraki bölgelere bakılmaz. Hiçbir bölge içermiyorsa `outside_label` birebir yazılır.

Kapsam dışı: delikli çokgen (iç halka), çoklu çokgen (bir ada birden çok parça; bunun yerine aynı adla iki bölge de yazılamaz, adlar farklı olmalıdır), daire/tampon bölgesi, mesafe hesabı (bkz. great-circle-distance), adres/geokodlama, gerçek posta kodu ya da idari bölge sınırları, küresel geometri ve projeksiyon.

## Hata

- Kurala uymayan tek bir hücre, köşe ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; hesap kesin kesirle yapılır, kayan nokta kullanılmaz; çıkış sırası yalnız girdi sırasına bağlıdır.

## Örnekler (elle hesaplanmış)

Örnek 1 (iki örtüşen kare; ilk bölge önceliği, kenar ve köşe içeride, hemen dışarıdaki nokta, `-0`):

Girdi:
```json
{"table":{"columns":["siparis","x","y","not"],"rows":[["S1","2","3","kapı kodu yok"],["S2","7.5","5",""],["S3","12","5","x"],["S4","10","5",""],["S5","15","5.5",""],["S6","15","10",""],["S7","-0.00000001","5",""],["S8","-0","0",""],["S9","20","5",""]]},"x_column":"x","y_column":"y","zones":[{"name":"Merkez","vertices":[["0","0"],["10","0"],["10","10"],["0","10"]]},{"name":"Doğu","vertices":[["5","0"],["5","10"],["15","10"],["15","0"]]}],"outside_label":"bölge dışı","zone_column":"bolge"}
```

Merkez (saat tersi) kenarları: E0 (0,0)–(10,0), E1 (10,0)–(10,10), E2 (10,10)–(0,10), E3 (0,10)–(0,0). Doğu (saat yönü) kenarları: (5,0)–(5,10), (5,10)–(15,10), (15,10)–(15,0), (15,0)–(5,0).

- S1 (2, 3): Merkez'de kenarda değil; ışın E1'i xk = 10 > 2'de keser, E3'ün xk = 0 < 2; sayı 1, tek → `Merkez`.
- S2 (7.5, 5): Merkez'de E1 (xk = 10) sayılır, E3 (xk = 0) sayılmaz; 1 → içeride. Doğu'nun da içindedir ama Merkez önce gelir → `Merkez`.
- S3 (12, 5): Merkez'de E1 xk = 10 < 12, E3 xk = 0; 0 → dışarıda. Doğu'da (15,10)–(15,0) kenarı xk = 15 > 12 sayılır, (5,0)–(5,10) xk = 5 sayılmaz; 1 → `Doğu`.
- S4 (10, 5): Merkez'in E1 kenarı üzerinde: (0, 10) × (0, 5) = 0·5 − 10·0 = 0, x = 10, 0 ≤ 5 ≤ 10 → içeride → `Merkez` (Doğu'nun da içindedir; ilk bölge kazanır).
- S5 (15, 5.5): Merkez'de 0 kesim → dışarıda. Doğu'nun (15,10)–(15,0) kenarı üzerinde: (0, −10) × (0, −4.5) = 0 → `Doğu`.
- S6 (15, 10): Merkez'de E2 üzerinde değil (x = 15 > 10), y = 10'da hiçbir kenar ayrışmıyor (Ay > 10 ile By > 10 hep ikisi de yanlış); 0 → dışarıda. Doğu'nun köşesi → `Doğu`.
- S7 (−0.00000001, 5): E3 üzerinde değil: (0, −10) × (−0.00000001, −5) = 0·(−5) − (−10)·(−0.00000001) = −0.0000001 ≠ 0. Merkez'de E1 (xk = 10) ve E3 (xk = 0 > −0.00000001) sayılır; 2, çift → dışarıda. Doğu'da 5 ve 15 sayılır; 2 → dışarıda → `bölge dışı`.
- S8 (−0, 0) = (0, 0): Merkez'in köşesi → `Merkez`; hücre `-0` olarak aktarılır.
- S9 (20, 5): iki bölgede de 0 kesim → `bölge dışı`.
- `not` sütunu denetlenmez, birebir aktarılır.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["siparis","x","y","not","bolge"],"rows":[["S1","2","3","kapı kodu yok","Merkez"],["S2","7.5","5","","Merkez"],["S3","12","5","x","Doğu"],["S4","10","5","","Merkez"],["S5","15","5.5","","Doğu"],["S6","15","10","","Doğu"],["S7","-0.00000001","5","","bölge dışı"],["S8","-0","0","","Merkez"],["S9","20","5","","bölge dışı"]]}}}
```

Aynı girdide `zones` sırası ters verilirse (önce Doğu) S2 ve S4 `Doğu` olur, diğer satırlar değişmez.

Örnek 2 (kendini kesen çokgenler, boş `outside_label`, ışının köşeden geçmesi):

Girdi:
```json
{"table":{"columns":["id","x","y"],"rows":[["k1","1","2"],["k2","2","1"],["k3","2","2"],["k4","3","2"],["k5","2","0"],["k6","4","0"],["y1","20","0"],["y2","20","7"]]},"x_column":"x","y_column":"y","zones":[{"name":"Kelebek","vertices":[["0","0"],["4","4"],["4","0"],["0","4"]]},{"name":"Yıldız","vertices":[["20","10"],["26","-8"],["10","4"],["30","4"],["14","-8"]]}],"outside_label":"","zone_column":"bolge"}
```

Kelebek kenarları: E0 (0,0)–(4,4), E1 (4,4)–(4,0), E2 (4,0)–(0,4), E3 (0,4)–(0,0). İki çaprazı (0,0)–(4,4) ve (4,0)–(0,4) (2,2)'de kesişir; sol üçgen (0,0)-(0,4)-(2,2) ve sağ üçgen (4,0)-(4,4)-(2,2) içeride, alt ve üst üçgen dışarıdadır. İşaretli alanı 0'dır (ayakkabı bağı terimleri 0, −16, 16, 0) ama köşeler doğrudaş değildir: (4, 4) × (4, 0) = 4·0 − 4·4 = −16 ≠ 0 → geçerli.

- k1 (1, 2): E0 xk = 2 > 1, E1 xk = 4, E2 xk = 4 + (2 − 0)(0 − 4)/4 = 2 > 1, E3 xk = 0; sayı 3, tek → `Kelebek`.
- k2 (2, 1): E0 xk = 1 < 2, E1 xk = 4, E2 xk = 4 + 1·(−4)/4 = 3, E3 xk = 0; sayı 2, çift → dışarıda (alt üçgen).
- k3 (2, 2): çaprazların kesişim noktası; E0 üzerinde: (4, 4) × (2, 2) = 8 − 8 = 0 → `Kelebek`.
- k4 (3, 2): E0 xk = 2, E1 xk = 4 > 3, E2 xk = 2, E3 xk = 0; sayı 1 → `Kelebek`.
- k5 (2, 0): kenar üzerinde değil (E0: (4, 4) × (2, 0) = −8; E2: (−4, 4) × (−2, 0) = 8). Işın (4, 0) köşesinden geçer: E1 (Ay = 4 > 0, By = 0 > 0 değil) xk = 4 > 2 sayılır; E2 (0 > 0 değil, 4 > 0) xk = 4 > 2 sayılır; E0 xk = 0, E3 xk = 0 sayılmaz; sayı 2, çift → dışarıda (köşeye değip dönen ışın).
- k6 (4, 0): köşe → `Kelebek`.
- Yıldız (pentagram) kenarları: (20,10)–(26,−8), (26,−8)–(10,4), (10,4)–(30,4), (30,4)–(14,−8), (14,−8)–(20,10).
- y1 (20, 0), yıldızın ortadaki beşgeni (sarım sayısı 2): Kelebek'te y = 0'da E1 ve E2 xk = 4 < 20 → 0, dışarıda. Yıldız'da xk değerleri: 20 + (0 − 10)·6/(−18) = 23⅓ (sayılır), 26 + 8·(−16)/12 = 15⅓, (10,4)–(30,4) yatay (sayılmaz), 30 + (−4)·(−16)/(−12) = 24⅔ (sayılır), 14 + 8·6/18 = 16⅔; sayı 2, çift → dışarıda. Çift-tek kuralı sonucu: `""`.
- y2 (20, 7), yıldızın üst kolu: Yıldız'da yalnız (20,10)–(26,−8) xk = 20 + (−3)·6/(−18) = 21 > 20 ve (14,−8)–(20,10) xk = 14 + 15·6/18 = 19 < 20 ayrışır; sayı 1 → `Yıldız`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["id","x","y","bolge"],"rows":[["k1","1","2","Kelebek"],["k2","2","1",""],["k3","2","2","Kelebek"],["k4","3","2","Kelebek"],["k5","2","0",""],["k6","4","0","Kelebek"],["y1","20","0",""],["y2","20","7","Yıldız"]]}}}
```

Örnek 3 (boylam/enlem düzlemde x/y olarak; kesin aritmetik; kenarın hemen dışı):

Girdi:
```json
{"table":{"columns":["adres","boylam","enlem"],"rows":[["A1","29.02","40.99"],["A2","29.04","41.00"],["A3","29.04","41.0000001"],["A4","29.03","40.99"],["A5","29.06","40.99"]]},"x_column":"boylam","y_column":"enlem","zones":[{"name":"Elmas","vertices":[["29.03","40.97"],["29.05","40.99"],["29.03","41.01"],["29.01","40.99"]]}],"outside_label":"dışarıda","zone_column":"bolge"}
```

Kenarlar: E0 (29.03,40.97)–(29.05,40.99), E1 (29.05,40.99)–(29.03,41.01), E2 (29.03,41.01)–(29.01,40.99), E3 (29.01,40.99)–(29.03,40.97).

- A1 (29.02, 40.99): ışın (29.05, 40.99) köşesinden geçer. E0 ayrışmaz (40.97 ve 40.99, ikisi de > 40.99 değil); E1 ayrışır, xk = 29.05 > 29.02 sayılır; E2 ayrışır, xk = 29.03 + (40.99 − 41.01)(29.01 − 29.03)/(40.99 − 41.01) = 29.01 < 29.02; E3 ayrışmaz; sayı 1 → `Elmas`.
- A2 (29.04, 41.00): E1 üzerinde: (−0.02, 0.02) × (−0.01, 0.01) = (−0.02)(0.01) − (0.02)(−0.01) = 0, kutu içinde → `Elmas`.
- A3 (29.04, 41.0000001): E1 üzerinde değil: (−0.02)(0.0100001) − (0.02)(−0.01) = −0.000000002 ≠ 0. E1 xk = 29.05 + (0.0100001)(−0.02)/0.02 = 29.0399999 < 29.04; E2 xk = 29.03 + (−0.0099999)(−0.02)/(−0.02) = 29.0200001 < 29.04; sayı 0 → `dışarıda` (kenardan 0.0000001 dışarı; kayan nokta yuvarlaması sonucu değiştiremez).
- A4 (29.03, 40.99): merkez; E1 xk = 29.05 sayılır, E2 xk = 29.01 sayılmaz; 1 → `Elmas`.
- A5 (29.06, 40.99): E1 xk = 29.05 < 29.06, E2 xk = 29.01; 0 → `dışarıda`.

Çıktı:
```json
{"ok":true,"result":{"table":{"columns":["adres","boylam","enlem","bolge"],"rows":[["A1","29.02","40.99","Elmas"],["A2","29.04","41.00","Elmas"],["A3","29.04","41.0000001","dışarıda"],["A4","29.03","40.99","Elmas"],["A5","29.06","40.99","dışarıda"]]}}}
```

Örnek 4 (satırsız tablo): Örnek 3'ün istek alanlarıyla `"table":{"columns":["adres","boylam","enlem"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["adres","boylam","enlem","bolge"],"rows":[]}}}`. Aynı istekte `"outside_label":"Elmas"` verilirse satır olmasa da INVALID_INPUT.

## Geçersiz girdi (her biri INVALID_INPUT, çıkış 2)

- Eksik ya da fazladan alan (istek ya da bölge nesnesinde); ad, `outside_label` ya da `name` alanında metin olmayan değer; `zones` dizi değil.
- `x_column` ya da `y_column` tabloda yok (ör. tabloda `x` varken `X`); `x_column` = `y_column`; `zone_column` boş (`""`) ya da tabloda zaten var.
- `x_column` ya da `y_column` hücresi ondalık metin değil: `""`, `" 2"`, `"2 "`, `"+2"`, `".5"`, `"5."`, `"1e3"`, `"29,03"`, 9 kesir basamağı, 33 tam basamak.
- `zones` boş dizi ya da 21 öğe; `name` boş ya da yalnız boşluklu; iki bölgenin adı birebir aynı; `outside_label` bir bölge adıyla aynı.
- `vertices` 2 ya da 51 köşe; köşe iki öğeli dizi değil (ör. `["1"]`, `["1","2","3"]`); köşe öğesi JSON sayısı ya da desene uymayan metin.
- Art arda iki aynı köşe (ör. `[["0","0"],["1","0"],["1.0","0"],["0","1"]]`) ya da son köşenin ilk köşeyle aynı olması (ör. `[["0","0"],["1","0"],["0","1"],["0","0"]]`, kapanış köşesi yazılmış).
- Bütün köşeler doğrudaş (ör. `[["0","0"],["1","1"],["2","2"]]` ya da `[["0","0"],["2","0"],["1","0"]]`).
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem tablo hücreleri hem köşe öğeleri buna uyar.
- Her satır başlık genişliğindedir; sütun adları boş değil ve benzersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
