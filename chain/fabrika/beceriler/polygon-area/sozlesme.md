# polygon-area 0.1.0 sözleşmesi

Görev: köşe koordinatları tablosundan her çokgenin alanını Gauss (ayakkabı bağı) formülüyle hesaplar ve çokgen başına bir satırlık yeni tablo döndürür. Kaynak: Gauss alan formülü (ayakkabı bağı ya da ölçmeci formülü; Meister 1769, Gauss 1795; kamu malı genel matematik bilgisi): A = |Σ (xᵢ·yᵢ₊₁ − xᵢ₊₁·yᵢ)| / 2, toplam i = 1…k üzerinden ve son köşeden sonra birinci köşeye dönülerek (xₖ₊₁ = x₁, yₖ₊₁ = y₁).

Girdi: `{"table": ortak tablo, "polygon_column": ad, "x_column": ad, "y_column": ad, "decimals": 0–8 tam sayı}`; beş alanın hepsi zorunludur, başka alan yok; üç sütun adı birbirinden farklıdır.

- Bir satır = bir köşe. `polygon_column` çokgen kimliği, `x_column` ve `y_column` köşenin düzlem koordinatlarıdır.
- **Köşe sırası satır sırasıdır:** bir çokgenin köşeleri, o kimliği taşıyan satırların tablodaki sırasıyla alınır. Sıra no sütunu yoktur. Bir çokgenin satırlarının bitişik olması gerekmez; başka çokgenlerin satırlarıyla karışık sıralanabilir (araya giren satırlar o çokgenin sırasını değiştirmez). Satır sırasını değiştiren bir adım (ör. table-sort-rows) bu becerinin önüne konmamalıdır.
- Kimlik eşitliği birebir dizgi eşitliğidir: harf duyarlıdır (`A` ≠ `a`), kırpma yapılmaz (`A` ≠ `"A "`); yalnız boşluktan oluşan kimlik (ör. `" "`) geçerli bir kimliktir. Boş kimlik hücresi (`""`) geçersizdir.
- Koordinatlar ondalık metindir; negatif ve sıfır değerler geçerlidir. Birim: x ve y aynı uzunluk birimindedir; alan o birimin karesidir (m → m²). Birim dönüşümü yoktur, birim denetlenmez.
- Her çokgende en az 3 köşe (satır) bulunur; 1 ya da 2 köşeli bir çokgen bütün girdiyi geçersiz yapar.
- Kapanış: çokgen otomatik kapatılır. Kullanıcı ilk köşeyi sonda yineleyerek kapatmışsa o satır silinmez; yinelenen köşe toplama sıfır katkı verir, alan değişmez ve satır köşe sayısına (en az 3 kuralı dahil) sayılır. Ardışık aynı köşeler (yinelenen koordinat) ve aynı doğru üzerindeki köşeler de geçerlidir; alan sıfır çıkabilir (`0` geçerli sonuçtur).
- Yön: saat yönü ya da tersi alanı değiştirmez; toplamın mutlak değeri alınır.
- Kendini kesen çokgen denetimi yapılmaz: böyle bir girdide formül işaretli alt alanların farkının mutlak değerini verir; bu geometrik alan değildir ama geçerli sonuç olarak yazılır (bkz. örnek `K`). Delikli ya da çok parçalı çokgen desteklenmez; her kimlik tek bir kapalı çevrimdir.
- Hesap: toplam ve bölme kesindir (Fraction ya da Decimal; kayan nokta yok); yuvarlama yalnız en sonda, mutlak değer alındıktan sonra bir kez yapılır.
- Yazım: `area`, `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.0005`, `decimals` 3 → `0.001`) yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz: `50`; `decimals` 2 ise `50.00`). Alan hiçbir zaman negatif yazılmaz (`-0` yok).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true`, `9`, `-1` geçersiz) ve satır olmasa da doğrulanır.
- Çıkış yeni tablodur, sütunları sırasıyla: `polygon_column` (girdideki adıyla), `area`. Satır sırası: çokgenler kimliklerinin tabloda ilk görüldüğü sırayla, her kimlik bir kez. `x_column`, `y_column` ve adı geçmeyen sütunlar çıkışa girmez. `polygon_column` `area` adını taşıyorsa girdi geçersizdir (çıkış sütunları farklı olmalıdır); girdi tablosunda başka bir `area` sütunu bulunması sorun değildir.
- Satırsız tablo: `decimals` doğrulanır, sonuç `[polygon_column, "area"]` sütunlu satırsız tablodur.
- Sütun adları birebir dizgi eşitliğiyle eşlenir: harf duyarlıdır, kırpma yapılmaz; yalnız boşluktan oluşan ad tabloda birebir varsa geçerlidir. Boş ad (`""`) geçersizdir.
- Adı geçmeyen sütunlar denetlenmez (boş hücre, sayı olmayan metin dahil); yalnız ortak tablo şeması gereği her hücre JSON metnidir.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; baştaki sıfırlar geçerlidir). Boş hücre, baştaki/sondaki boşluk, `+`, virgül, binlik ayraç ve üslü gösterim geçersizdir.
- 32 tam basamak sınırı: yuvarlanmış alan 32'den fazla tam basamak taşıyorsa (ör. 10¹⁷ mertebesinde koordinatlar) bütün girdi geçersizdir.
- Her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır.
- Kurala uymayan tek bir hücre ya da tek bir çokgen bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; kayan nokta, yerel ayar ve saat kullanılmaz.

## Elle hesaplanmış örnekler

Örnek 1 — iki çokgen, satırları karışık sıralı; birim m, `decimals` 2:

```json
{"table":{"columns":["blok","x","y","not"],
 "rows":[["A","0","0",""],
         ["A","10","0",""],
         ["B","0","0","ucgen"],
         ["A","10","5",""],
         ["B","0","3",""],
         ["A","0","5",""],
         ["B","4","0",""]]},
 "polygon_column":"blok","x_column":"x","y_column":"y","decimals":2}
```

Hesap:
- `A` köşeleri (satır sırasıyla, saat yönü tersi): (0,0), (10,0), (10,5), (0,5). Terimler: 0·0 − 10·0 = 0; 10·5 − 10·0 = 50; 10·5 − 0·5 = 50; 0·0 − 0·5 = 0. Toplam 100 → |100| / 2 = 50 → `50.00`.
- `B` köşeleri (saat yönü): (0,0), (0,3), (4,0). Terimler: 0·3 − 0·0 = 0; 0·0 − 4·3 = −12; 4·0 − 0·0 = 0. Toplam −12 → |−12| / 2 = 6 → `6.00`.
- `not` sütunu denetlenmez ve çıkışa girmez.

Çıktı (çıkış 0):

```json
{"ok":true,"result":{"table":{"columns":["blok","area"],"rows":[["A","50.00"],["B","6.00"]]}}}
```

Örnek 2 — tam yarı yuvarlama, kapanış köşesi yinelenmiş çokgen ve kendini kesen çokgen; `decimals` 3. Tablo `{"columns":["id","x","y"],"rows":[...]}`, satırlar:
`["T","0","0"]`, `["T","1","0"]`, `["T","0","0.001"]`,
`["R","0","0"]`, `["R","2","0"]`, `["R","2","1"]`, `["R","0","1"]`, `["R","0","0"]`,
`["K","0","0"]`, `["K","2","2"]`, `["K","2","0"]`, `["K","0","2"]`; `polygon_column` `id`, `x_column` `x`, `y_column` `y`.

- `T`: terimler 0·0 − 1·0 = 0; 1·0.001 − 0·0 = 0.001; 0·0 − 0·0.001 = 0. Alan 0.001 / 2 = 0.0005 → `half_up` → `0.001`.
- `R`: 5 satır, son satır ilk köşenin yinelemesi. Terimler 0; 2·1 − 2·0 = 2; 2·1 − 0·1 = 2; 0·0 − 0·1 = 0; 0·0 − 0·0 = 0 (kapanış). Toplam 4 → 2 → `2.000`.
- `K` (kelebek, kendini keser): terimler 0·2 − 2·0 = 0; 2·0 − 2·2 = −4; 2·2 − 0·0 = 4; 0·0 − 0·2 = 0. Toplam 0 → `0.000` (geometrik alan 2 olsa da denetim yoktur).

Çıktı:

```json
{"ok":true,"result":{"table":{"columns":["id","area"],"rows":[["T","0.001"],["R","2.000"],["K","0.000"]]}}}
```

Örnek 3 — `decimals` 0 ve satırsız tablo: Örnek 1 girdisi `decimals` 0 ile → `{"ok":true,"result":{"table":{"columns":["blok","area"],"rows":[["A","50"],["B","6"]]}}}`. Tablo `{"columns":["p","x","y"],"rows":[]}` (`decimals` 2) → `{"ok":true,"result":{"table":{"columns":["p","area"],"rows":[]}}}`.

Geçersiz örnekler (her biri ortak hata, çıkış 2): yalnız 2 satırı olan bir kimlik; kimlik hücresi `""`; koordinat `""`, `"1,5"` ya da `" 3"`; `decimals` `9`, `-1`, `2.0` ya da `"2"` (satırsız tabloda da); `polygon_column` adı `area`; `x_column` ile `y_column` aynı ad; fazladan alan (ör. `"order_column"`).
