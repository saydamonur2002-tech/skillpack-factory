# row-spacing-shading 0.1.0 sözleşmesi

Görev: her satırda eğik panel sırasının eğimli boyu, eğim açısı ve tasarım güneş yüksekliğinden (isteğe bağlı azimut sapmasıyla) gölge boyunu, sıralar arası boşluğu ve toplam sıra adımını hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: düzlem geometri ve dik üçgen trigonometrisi (telif konusu olmayan genel tanım): eğik panelin üst kenarı alt kenarından Δh = L·sin β yüksektir; h yüksekliğindeki güneşte bu kenarın yatay düzlemdeki gölgesi Δh / tan h boyundadır; gölgenin sıra dikine (panelin baktığı yön) izdüşümü cos γ ile alınır. Kod alınmaz. Tasarım güneş yüksekliği girdidir (ör. solar-position çıktısından seçilir); beceri güneş konumu hesaplamaz.

Girdi: `{"table": ortak tablo, "length_column": ad, "tilt_column": ad, "sun_elevation_column": ad, "azimuth_offset_column": ad, "decimals": 0–8 tam sayı}`; `azimuth_offset_column` isteğe bağlıdır, diğerleri zorunludur; başka alan yok; verilen sütun adları birbirinden farklıdır.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `shadow_length`, `row_gap`, `row_pitch` sütunları (bu sırayla) eklenmiş olarak.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır, kırpma ve Unicode normalleştirmesi yoktur; yalnız boşluktan oluşan ad geçerli bir addır ve tabloda tam o adla varsa kullanılır. Adı geçen sütunlar tabloda olmalıdır.
- `shadow_length`, `row_gap` ya da `row_pitch` adlı bir sütun girdi tablosunda zaten varsa girdi geçersizdir (harf duyarlı).
- Adı geçen sütunların hücreleri ondalık metindir (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç, `-0` sıfırdır); boş hücre (`""`) ya da boşluklu hücre geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez ve değiştirilmeden aktarılır.
- L (panelin eğim doğrultusundaki boyu): L > 0. Birim serbesttir; üç çıkış L'nin biriminde yazılır, birim dönüşümü yoktur.
- β (eğim açısı, derece, yataydan): 0 ≤ β ≤ 90. β = 0 yatay paneldir: Δh = 0, gölge ve boşluk 0, adım = L. β = 90 dikey paneldir: cos β = 0, adım = boşluk.
- h (tasarım güneş yüksekliği, derece): 0 < h < 90; h ≤ 0 (güneş ufukta ya da altında, tan h ≤ 0) ve h ≥ 90 geçersizdir.
- γ (güneş azimutunun panelin baktığı yönden sapması, derece, işaret serbest): `azimuth_offset_column` verilmezse her satırda γ = 0. Verilirse her satırda ondalık metin olmalıdır (boş hücre 0 sayılmaz, geçersizdir) ve −90 < γ < 90. |γ| ≥ 90 geçersizdir: güneş panel düzleminin arkasında ya da sıralara paralel kalır, bu durumda öndeki sıra arkadakini bu formülle gölgelemez ve sonuç tanımlanmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Satırsız tablo: yalnız üç sütun adı eklenir, satır yoktur. Satır sırası korunur; yinelenen satırlar serbesttir (her satır bağımsız hesaplanır).

## Hesap

Her satır için (açılar dereceden radyana `x·π/180` ile çevrilir; π matematiksel sabittir, en az 60 doğru anlamlı basamakla hesaplanır ya da gömülür):

- Δh = L · sin β (ön sıranın üst kenar yükseklik farkı; yazılmaz).
- `shadow_length` = Δh / tan h: üst kenar gölgesinin güneş azimutu doğrultusundaki yatay boyu.
- `row_gap` = Δh · cos γ / tan h: gölgenin sıra dikine izdüşümü, yani bir sıranın arka (üst) kenarı ile sonraki sıranın ön (alt) kenarı arasındaki en küçük gölgesiz yatay boşluk (görev tanımındaki "gölge = Δh·cos γ / tan h" terimi budur). γ = 0 iken `row_gap` = `shadow_length`.
- `row_pitch` = L · cos β + `row_gap`: sıranın yatay izdüşümü ile boşluğun toplamı, ardışık sıraların aynı noktaları arasındaki adım. Toplama yuvarlanmamış değerlerle yapılır (yuvarlanmış `row_gap`'e L·cos β eklenmez).
- Kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.

Sayısal kesinlik ve yuvarlama:

- Tanım: her çıkış değeri, formüllerin matematiksel (sonsuz kesinlikli) değeri v*'ın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır.
- Hesap: Decimal aritmetiğiyle, en az 50 anlamlı basamakla, mutlak hatası |v − v*| < 1e-40 olan bir v yaklaşığı bulunur. Mutlak hata koşulu bağlayıcıdır: büyük L ya da küçük h ile değer 1e32'ye yaklaşabildiğinden 50'den çok basamak gerekebilir (ör. 100 basamaklı bağlam). Seri yöntemi serbesttir.
- Yazım: v önce 30 kesir basamağına `half_even` ile yuvarlanır (ara değer), ara değer `decimals` basamağına `half_up` ile yuvarlanır. Böylece tam değerli durumlar yaklaşığın hangi yanda kaldığından bağımsız doğru yuvarlanır (ör. sin 30° = 0.5, tan 45° = 1, cos 90° = 0: yaklaşık 0.4999…9 önce 0.5 olur, sonra `decimals` 0 ile `1`). Test vektörleri yalnız v*'ı 30 basamaklı ızgarada olan ya da hedef yarım noktalardan en az 1e-30 uzak olan girdiler kullanır.
- Her değer tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (`-0.00` → `0.00`). Geçerli girdide üç değer de ≥ 0'dır.
- Yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa (desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` dışı; ör. çok büyük L ile çok küçük h) bütün girdi geçersizdir.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış)

Örnek 1 (azimut sütunu yok, γ = 0; `decimals` 3):

Girdi: `{"table":{"columns":["sira","L","beta","h"],"rows":[["A","2","30","45"],["B","2","90","30"],["C","3.5","0","20"]]},"length_column":"L","tilt_column":"beta","sun_elevation_column":"h","decimals":3}`

- A: Δh = 2·sin 30° = 1; tan 45° = 1 → gölge = 1, boşluk = 1; adım = 2·cos 30° + 1 = √3 + 1 = 2.7320508075… → `1.000`, `1.000`, `2.732`.
- B: Δh = 2·sin 90° = 2; tan 30° = 1/√3 → gölge = boşluk = 2√3 = 3.4641016151…; adım = 0 + 3.4641016151… → `3.464`, `3.464`, `3.464`.
- C: β = 0 → Δh = 0 → `0.000`, `0.000`, adım = 3.5 → `3.500`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["sira","L","beta","h","shadow_length","row_gap","row_pitch"],"rows":[["A","2","30","45","1.000","1.000","2.732"],["B","2","90","30","3.464","3.464","3.464"],["C","3.5","0","20","0.000","0.000","3.500"]]}}}`

Örnek 2 (azimut sapması sütunlu; `decimals` 3):

Girdi: `{"table":{"columns":["L","b","h","g"],"rows":[["2","30","45","60"],["2.278","25","18.5","-20"]]},"length_column":"L","tilt_column":"b","sun_elevation_column":"h","azimuth_offset_column":"g","decimals":3}`

- Satır 1: Δh = 1; gölge = 1/tan 45° = 1; boşluk = 1·cos 60°/1 = 0.5; adım = √3 + 0.5 = 2.2320508075… → `1.000`, `0.500`, `2.232`.
- Satır 2: Δh = 2.278·sin 25° = 0.9627244002…; tan 18.5° = 0.3345953195…; gölge = 2.8772799382…; boşluk = gölge·cos(−20°) = 2.7037587259…; adım = 2.278·cos 25° + boşluk = 2.0645691388… + 2.7037587259… = 4.7683278648… → `2.877`, `2.704`, `4.768`.

Çıktı: `{"ok":true,"result":{"table":{"columns":["L","b","h","g","shadow_length","row_gap","row_pitch"],"rows":[["2","30","45","60","1.000","0.500","2.232"],["2.278","25","18.5","-20","2.877","2.704","4.768"]]}}}`

Örnek 3 (tam yarı, `decimals` 0): L = `1`, β = `30`, h = `45`, azimut sütunu yok → Δh = 0.5 kesin, gölge = boşluk = 0.5 → half_up `1`; adım = cos 30° + 0.5 = 1.3660254037… → `1`. Sonuç hücreleri `1`, `1`, `1`.

Örnek 4 (geçersiz): h = `90`, h = `0`, β = `90.5`, β = `-1`, L = `0`, γ = `90`, γ = `-90`, azimut sütununda `""`, tabloda zaten `row_gap` sütunu, `decimals` `-1` → her biri INVALID_INPUT, çıkış 2.
