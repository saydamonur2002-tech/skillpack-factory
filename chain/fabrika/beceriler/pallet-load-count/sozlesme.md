# pallet-load-count 0.1.0 sözleşmesi

Görev: her satırda palet ve koli ölçüleriyle yükseklik ve ağırlık sınırlarından, tek yönlü ızgara yerleşimiyle palete sığan koli sayısını hesaplar ve sonucu yedi yeni sütun olarak en sona ekler. Kaynak: dikdörtgen taban üzerine eş dikdörtgen kutuların ızgara yerleşiminin geometrik tanımı (kat başına koli = iki yöndeki ⌊L/l⌋·⌊W/w⌋ değerinin büyüğü; kat sayısı = ⌊kullanılabilir yükseklik / koli yüksekliği⌋). Bu sözleşme için doğrulanmış bir kamu malı belge (ör. paletli birim yük üzerine bir ABD askerî standardı) gösterilmemiştir; formül yalnız bu geometrik tanıma dayanır.

Girdi: `{"table": ortak tablo, "pallet_length_column": ad, "pallet_width_column": ad, "pallet_height_column": ad, "max_height_column": ad, "max_weight_column": ad, "carton_length_column": ad, "carton_width_column": ad, "carton_height_column": ad, "carton_weight_column": ad}`; dokuz alan da zorunlu, başka alan yok; her alan JSON dizgisidir ve dokuz sütun adı birbirinden farklıdır.

- Bir satır = bir palet ve bir koli tipi. Birimler: uzunluk mm, ağırlık kg; birim dönüşümü yoktur. Anahtar ya da grup sütunu yoktur: aynı değerli satırlar ayrı ayrı hesaplanır, yinelenen satır hata değildir.
- Anlamlar: palet uzunluğu L ve genişliği W (taban), palet yüksekliği P (zeminden palet üst yüzüne), `max_height` Hmaks (zeminden yükün en üstüne izin verilen toplam yükseklik, palet dahil), `max_weight` Gmaks (yalnız kolilerin toplam ağırlık sınırı, palet ağırlığı hariç), koli uzunluğu l, genişliği w, yüksekliği h ve ağırlığı g.
- Değer koşulları: L, W, l, w, h, g, Gmaks > 0; P ≥ 0; Hmaks ≥ P (Hmaks < P geçersizdir, Hmaks = P geçerlidir ve kat sayısı 0 olur).
- Yön: koli yüksekliği her zaman düşeydir (koli yan yatırılmaz). İki aday: düz n₁ = ⌊L/l⌋·⌊W/w⌋ (koli uzunluğu palet uzunluğu boyunca), döndürülmüş n₂ = ⌊L/w⌋·⌊W/l⌋ (koli 90° döndürülmüş). Bütün koliler aynı yöndedir.
- `orientation`: n₁ ≥ n₂ ise `flat`, n₂ > n₁ ise `rotated` (eşitlikte `flat`; ikisi de 0 ise `flat`). `cartons_per_layer` = max(n₁, n₂).
- `layers` = ⌊(Hmaks − P)/h⌋. `count_by_height` = `cartons_per_layer` · `layers` (taban ızgarası ve yükseklikle bağlanan sayı). `count_by_weight` = ⌊Gmaks/g⌋. `carton_count` = min(`count_by_height`, `count_by_weight`).
- `binding_limit`: `count_by_height` < `count_by_weight` ise `height`, `count_by_weight` < `count_by_height` ise `weight`, eşitse `equal`. Ağırlık bağladığında son katın kısmi doluluğu ya da kolilerin hangi katta olduğu modellenmez; `carton_count` yalnız sayıdır.
- Optimum değildir: karışık yönlü desenler (aynı katta düz ve döndürülmüş kolilerin birlikte kullanıldığı blok, pinwheel vb.) ve katlar arası farklı desen hesaba katılmaz; gerçek en büyük sayı bu sonuçtan büyük olabilir. Palet taşması (overhang), koli basma dayanımı, istif kararlılığı ve ağırlık merkezi denetlenmez.
- Hesap kesindir (Fraction ya da kesin Decimal; kayan nokta yok). Bölümler negatif olmayan kesin değerlerin tabanıdır (⌊⌋, aşağı yuvarlama); başka yuvarlama yoktur.
- Çıkış biçimi: altı sayısal sütun ondalıksız tam sayı metnidir (`0`, `48`; nokta, işaret ya da baştaki sıfır yok). Yazılan herhangi bir sayı 32 tam basamağı aşarsa (ara sütunlar dahil, örneğin yalnız `count_by_weight` aşsa bile) bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri aynen, satır sırası aynen; sonuna sırasıyla `orientation`, `cartons_per_layer`, `layers`, `count_by_height`, `count_by_weight`, `carton_count`, `binding_limit` eklenir. Bu yedi addan biri girdi tablosunda varsa girdi geçersizdir.
- Satırsız tablo: yalnız yedi sütun adı eklenir, satırsız sonuç.
- Sütun adları birebir dizgi eşitliğiyle eşleşir: büyük/küçük harf duyarlı, kırpma yok (`" pl"` ile `"pl"` farklıdır; yalnız boşluktan oluşan ad tabloda varsa geçerli bir addır).
- Adı geçen dokuz sütunun her hücresi ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` ile eşleşir (nokta ayraç; `-0` sıfırdır; boş hücre, baştaki/sondaki boşluk, `+`, virgül, üs gösterimi geçersizdir; `0400` 400 sayılır). Adı geçmeyen sütunların hücreleri denetlenmez ve aynen kopyalanır.
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yok).
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Elle hesaplanmış örnekler

Alan eşlemesi iki örnekte aynıdır: `"pallet_length_column":"pl","pallet_width_column":"pw","pallet_height_column":"ph","max_height_column":"hmax","max_weight_column":"wmax","carton_length_column":"cl","carton_width_column":"cw","carton_height_column":"ch","carton_weight_column":"cwt"`.

Örnek 1 (yükseklik ve ağırlık bağlayan iki satır; `sku` denetlenmez):

Girdi tablosu `{"columns":["sku","pl","pw","ph","hmax","wmax","cl","cw","ch","cwt"],"rows":[["A","1200","800","144","1800","1000","400","300","250","12.5"],["B","1200","800","144","1800","1000","400","300","250","25"]]}`

- A: n₁ = ⌊1200/400⌋·⌊800/300⌋ = 3·2 = 6; n₂ = ⌊1200/300⌋·⌊800/400⌋ = 4·2 = 8 → `rotated`, 8. Kat = ⌊(1800 − 144)/250⌋ = ⌊6.624⌋ = 6. Yükseklikle 48; ağırlıkla ⌊1000/12.5⌋ = 80; sonuç 48, `height`.
- B: aynı ızgara, 48; ağırlıkla ⌊1000/25⌋ = 40; sonuç 40, `weight`.

Çıktı `{"ok":true,"result":{"table":{"columns":["sku","pl","pw","ph","hmax","wmax","cl","cw","ch","cwt","orientation","cartons_per_layer","layers","count_by_height","count_by_weight","carton_count","binding_limit"],"rows":[["A","1200","800","144","1800","1000","400","300","250","12.5","rotated","8","6","48","80","48","height"],["B","1200","800","144","1800","1000","400","300","250","25","rotated","8","6","48","40","40","weight"]]}}}`, çıkış 0.

Örnek 2 (eşitlik, sığmayan koli, Hmaks = P):

Girdi tablosu `{"columns":["sku","pl","pw","ph","hmax","wmax","cl","cw","ch","cwt"],"rows":[["C","1200","800","144","1800","1000","400","300","250","20.5"],["D","1200","800","144","1800","1000","1300","900","250","10"],["E","1200","1000","150","150","500","400","250","200","10"]]}`

- C: 8 · 6 = 48; ⌊1000/20.5⌋ = ⌊48.78…⌋ = 48; sonuç 48, `equal`.
- D: n₁ = ⌊1200/1300⌋·⌊800/900⌋ = 0; n₂ = ⌊1200/900⌋·⌊800/1300⌋ = 1·0 = 0 → eşit, `flat`, 0. Kat 6; yükseklikle 0; ağırlıkla 100; sonuç 0, `height`.
- E: n₁ = ⌊1200/400⌋·⌊1000/250⌋ = 3·4 = 12; n₂ = ⌊1200/250⌋·⌊1000/400⌋ = 4·2 = 8 → `flat`, 12. Kat ⌊0/200⌋ = 0; yükseklikle 0; ağırlıkla 50; sonuç 0, `height`.

Çıktı satırları (girdi hücrelerinden sonra eklenen yedi hücre): C `["rotated","8","6","48","48","48","equal"]`, D `["flat","0","6","0","100","0","height"]`, E `["flat","12","0","0","50","0","height"]`; çıkış 0.

Geçersiz örnekler (her biri çıkış 2, INVALID_INPUT): A satırında `hmax` `"100"` (Hmaks < P); `cwt` `"0"`; `cl` `""`; `pl` `"1,200"`; tabloda `carton_count` adlı sütun bulunması; iki alanın aynı sütunu göstermesi; fazladan `decimals` alanı.
