# great-circle-distance 0.1.0 sözleşmesi

Görev: her satırda iki noktanın enlem ve boylamından büyük daire uzaklığını haversine formülüyle hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: haversine formülü (R. W. Sinnott, "Virtues of the Haversine", Sky and Telescope 68(2), 1984, s. 159; küresel trigonometrinin genel matematik bilgisi). Kod alınmaz; yalnız aşağıdaki tanım ve formül uygulanır. Bu bir KÜRESEL yaklaşımdır: Dünya R yarıçaplı tam küre sayılır; elipsoid üzerinde jeodezik uzaklık (Vincenty vb.) kapsam dışıdır ve sonuç ondan %0.5'e varan ölçüde farklı olabilir. Uzaklığa çarpan (ör. iş seyahatinde rota düzeltmesi) uygulanmaz; o adım emisyon hesabında ya da kullanıcıdadır.

Girdi: `{"table": ortak tablo, "lat1_column": ad, "lon1_column": ad, "lat2_column": ad, "lon2_column": ad, "radius": ondalık metin, "output_column": ad, "decimals": 0–8 tam sayı}`; başka alan yok; yedi alanın hepsi zorunludur (varsayılan yoktur, `radius` dahil); dört girdi sütun adı birbirinden farklıdır.

Sonuç: `{"table": ortak tablo}`; girdi tablosunun bütün sütunları ve satırları aynı sırayla, sonuna `output_column` adlı sütun eklenmiş olarak.

## Girdi kuralları

- Ortak tablo `{"columns": [ad, ...], "rows": [[metin, ...], ...]}` (tablo.py): sütun adları boş olmayan, birbirinden farklı metinlerdir; her satır başlık genişliğindedir; her hücre metindir.
- Sütun adları birebir dizgi eşitliğiyle bulunur: harf duyarlıdır (`Lat1` ≠ `lat1`), kırpma ve Unicode normalleştirmesi yoktur. Yalnız boşluktan oluşan ad (ör. `" "`) geçerli bir addır ve tabloda tam o adla varsa kullanılır. Adı geçen dört girdi sütunu tabloda olmalıdır.
- `output_column` boş olmayan metindir ve girdi tablosunda bulunmamalıdır (harf duyarlı: `Distance` varken `distance` sorun değildir). Dört girdi sütunundan biriyle aynı olamaz (zaten tabloda olduğundan geçersizdir).
- Enlem ve boylam hücreleri ondalık metindir: desen `^-?[0-9]{1,32}(\.[0-9]{1,8})?$`, nokta ayraç; `+`, üs gösterimi (`1e2`), virgül, baştaki/sondaki boşluk geçersizdir; `-0` sıfırdır. Birim ondalık derecedir (derece-dakika-saniye kabul edilmez).
- Enlem −90 ≤ φ ≤ 90 (kuzey artı), boylam −180 ≤ λ ≤ 180 (doğu artı); uçlar dahildir. Boylam −180 ile 180 aynı meridyendir ve aynı sonucu verir.
- Boş hücre (`""`) ya da yalnız boşluklu hücre, adı geçen dört sütunda geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez ve değiştirilmeden aktarılır.
- `radius` (R) ondalık metindir (aynı desen), 0 < R ≤ 1000000. Uzaklık R ile aynı uzunluk birimindedir: R km verilirse sonuç km'dir (ör. IUGG ortalama yarıçapı `"6371.0088"`); birim dönüşümü yoktur. R satır olmasa da doğrulanır. JSON sayısı (`6371.0088` tırnaksız) geçersizdir.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Satırsız tablo: yalnız `output_column` adı eklenir, satır yoktur. Satır sırası korunur; aynı nokta çiftinin ya da satırın yinelenmesi serbesttir (her satır bağımsız hesaplanır; anahtar yoktur). Nokta sırası önemsizdir (uzaklık simetriktir).

## Hesap

Her satır için (açılar radyan; π matematiksel sabittir):

1. φ1, φ2 enlemlerin, λ1, λ2 boylamların radyanıdır (derece → radyan `x·π/180`). Δφ = φ2 − φ1, Δλ = λ2 − λ1; Δλ 2π'ye indirgenmez (sin² periyodiktir).
2. `a = sin²(Δφ/2) + cos φ1 · cos φ2 · sin²(Δλ/2)`. Matematiksel olarak 0 ≤ a ≤ 1'dir; yaklaşık hesapta 0'ın altına ya da 1'in üstüne çıkan a sırasıyla 0'a ve 1'e çekilir.
3. Merkez açı `c = 2 · asin(√a)`; uzaklık `d = R · c`. Eşdeğer biçim `c = 2 · atan2(√a, √(1 − a))` serbestçe kullanılabilir. asin(√a), a → 1 (karşıt noktalara yakın) iken kötü koşulludur; yöntem ve ara kesinlik seçimi serbesttir ama aşağıdaki doğruluk koşulu her girdide sağlanır.
4. π kaynağı: π = 3.14159265358979323846264338327950288419716939937510582097494459…; uygulama π'yi en az 60 doğru anlamlı basamakla kendisi hesaplar (ör. Machin: π = 16·arctan(1/5) − 4·arctan(1/239)) ya da en az 60 basamaklı değişmez olarak gömer. sin, cos, asin, atan ve karekök Decimal ile yüksek kesinlikte hesaplanır; kayan nokta (float, `math` modülü) hiçbir adımda kullanılmaz.

Sınır davranışı:

- Aynı nokta (φ1 = φ2 ve λ1 ≡ λ2): a = 0, d = 0; tam `decimals` basamakla sıfır yazılır (`0.000`).
- Kutup: φ = ±90 iken boylam ne olursa olsun aynı noktadır; formül bunu kendiliğinden verir (cos φ = 0). (90, 0) ile (90, 123) uzaklığı 0'dır.
- Karşıt noktalar (ör. (0, 0)–(0, 180), (90, 0)–(−90, 0)): a = 1, d = π·R (yarım çevre; en büyük değer).

Sayısal kesinlik ve yuvarlama:

- Tanım: çıkış değeri, bu sözleşmedeki formülün matematiksel (sonsuz kesinlikli) değeri d*'ın `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanmışıdır.
- Hesap: Decimal aritmetiğiyle, en az 50 anlamlı basamakla, mutlak hatası |d − d*| < 1e-40 olan bir d yaklaşığı bulunur (mutlak hata koşulu bağlayıcıdır; karşıt noktalara yakın girdilerde gerekirse daha çok basamak kullanılır). Seri yöntemi (Taylor, argüman indirgeme, atan serisi vb.) serbesttir.
- Yazım: d önce 30 kesir basamağına `half_even` ile yuvarlanır (ara değer), ara değer `decimals` basamağına `half_up` ile yuvarlanır. Bu iki adım, d* 30 basamaklı ızgarada bir değerse (tam yarı ve 0 dahil) ya da hedef yarım noktalardan en az 1e-30 uzaktaysa half_up(d*)'ı verir; test vektörleri yalnız bu iki türden girdi kullanır.
- Değer her zaman tam `decimals` kesir basamağıyla yazılır; `decimals` 0 ise nokta yazılmaz. Negatif sıfır yazılmaz (d ≥ 0'dır). d ≤ π·10⁶ olduğundan 32 tam basamak sınırı aşılmaz.

## Hata

- Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.
- Şemaya ya da bu koşullara uymayan girdi: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

## Örnekler (elle hesaplanmış; ara değerler 12 kesir basamağına kısaltılmıştır)

Örnek 1 (Ankara → İstanbul ve JFK → Heathrow, R = 6371.0088 km, `decimals` 3):

Girdi: `{"table":{"columns":["sefer","e1","b1","e2","b2"],"rows":[["ESB-IST","39.93","32.86","41.01","28.98"],["JFK-LHR","40.6413","-73.7781","51.47","-0.4543"]]},"lat1_column":"e1","lon1_column":"b1","lat2_column":"e2","lon2_column":"b2","radius":"6371.0088","output_column":"km","decimals":3}`

Satır 1: Δφ = 0.018849555922, Δλ = −0.067718774977, sin²(Δφ/2) = 0.000088823810, cos φ1·cos φ2 = 0.578645518134, sin²(Δλ/2) = 0.001146020066, a = 0.000751963184, c = 0.054850770021, d = 349.454738492653.
Satır 2: Δφ = 0.188996468711, Δλ = 1.279741730074, sin²(Δφ/2) = 0.008903366790, cos φ1·cos φ2 = 0.472676234339, sin²(Δλ/2) = 0.356518686624, a = 0.177421277055, c = 0.869566993875, d = 5540.018970166088.

Çıktı: `{"ok":true,"result":{"table":{"columns":["sefer","e1","b1","e2","b2","km"],"rows":[["ESB-IST","39.93","32.86","41.01","28.98","349.455"],["JFK-LHR","40.6413","-73.7781","51.47","-0.4543","5540.019"]]}}}`

Örnek 2 (sınırlar: aynı nokta, ±180 meridyeni, kutupta farklı boylam, karşıt noktalar, çeyrek çevre; R = 6371.0088, `decimals` 3):

Girdi: `{"table":{"columns":["e1","b1","e2","b2"],"rows":[["10","20","10","20"],["51.5","-180","51.5","180"],["90","0","90","123"],["0","0","0","180"],["90","0","-90","0"],["0","0","0","90"]]},"lat1_column":"e1","lon1_column":"b1","lat2_column":"e2","lon2_column":"b2","radius":"6371.0088","output_column":"d","decimals":3}`

Satır 1–3: a = 0, d = 0. Satır 4–5: a = 1, c = π, d = π·6371.0088 = 20015.114442035924…. Satır 6: a = sin²(π/4) = 0.5, c = π/2, d = 10007.557221017962….

Çıktı: `{"ok":true,"result":{"table":{"columns":["e1","b1","e2","b2","d"],"rows":[["10","20","10","20","0.000"],["51.5","-180","51.5","180","0.000"],["90","0","90","123","0.000"],["0","0","0","180","20015.114"],["90","0","-90","0","20015.114"],["0","0","0","90","10007.557"]]}}}`

Örnek 3 (`decimals` 0 ve farklı yarıçap): Örnek 1'in ikinci satırı `radius` `"6371"`, `decimals` 0 ile: d = 0.869566993875… × 6371 = 5540.011317976542… → `5540`. Birim küre (`radius` `"1"`), (0, 0)–(90, 0), `decimals` 8: d = π/2 = 1.570796326794… → `1.57079633`.

Örnek 4 (geçersiz): enlem `"90.5"`, boylam `"-180.00000001"`, enlem `""`, enlem `" 39.93"`, enlem `"39,93"`, `radius` `"0"`, `radius` `"1000000.1"`, `radius` alanı yok, `decimals` `9`, `output_column` tabloda zaten var, `lat1_column` ile `lat2_column` aynı ad, tabloda olmayan sütun adı (`E1` verilip tabloda `e1` varken) → her biri INVALID_INPUT, çıkış 2.
