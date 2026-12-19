# rebar-weight 0.1.0 sözleşmesi

Görev: her satırda (bir donatı pozu) çubuk çapı, çubuk boyu, adet ve çelik yoğunluğundan donatı ağırlığını hesaplar ve tek yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki formül; dairesel kesitli çubuğun kütlesi = π·d²/4 × boy × adet × yoğunluk (silindir hacmi × yoğunluk). Nominal çap ve yoğunluk değeri herhangi bir standarttan alınmaz, tablo ya da kod kopyalanmaz.

Girdi: `{"table": ortak tablo, "diameter": kaynak, "length": kaynak, "count": kaynak, "density": kaynak, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok.

- Kaynak: `{"column": ad}` (değer satırın o sütunundaki hücredir) ya da `{"constant": ondalık metin}` (değer her satırda aynıdır); nesnede tam olarak bu iki anahtardan biri bulunur (`{}`, iki anahtar birden, başka anahtar ya da JSON sayısı `{"constant": 7850}` geçersiz). Aynı sütun birden çok alana verilebilir.
- Çelik yoğunluğu beceriye gömülmez (gömülü 7850 yoktur); her zaman `density` girdisiyle verilir. Varsayılan değer yoktur.
- Birimler: `diameter` d milimetre (mm); `length` L tek çubuğun boyu metre (m); `count` n adet; `density` ρ kg/m³; çıktı kilogram (kg). Birim dönüşümü yalnız aşağıdaki formüldeki sabit 4000000'dur (mm²→m²: 10⁶, ve /4); başka birim kabul edilmez ve birim denetlenemez.
- Aralıklar (satır başına; sabitler satır olmasa da kendi aralığına göre denetlenir): d > 0, L > 0, ρ > 0; n tam sayı değerli ve ≥ 1 (`10.0` tam sayıdır ve 10 sayılır, `2.5` geçersiz, `0` geçersiz).
- Hesap (kesin ondalık/kesir aritmetiği, kayan nokta yok): π yerine 50 kesir basamaklı sabit `3.14159265358979323846264338327950288419716939937510` kullanılır (blast-design-charge sözleşmesindeki sabitin aynısı).
  - `weight_kg` = π × d² × L × n × ρ / 4000000 (kg)
  - Hesap bu sabit π ile kesin yapılır; ara değer (birim ağırlık kg/m gibi) yuvarlanmaz.
- Yuvarlama: kesin değer `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa) bir kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `118.37521…` ve `decimals` 3 → `118.375`). Sonuç pozitif olduğundan negatif sıfır oluşmaz; çok küçük bir sonuç sıfıra yuvarlanabilir ve `0.000` biçiminde yazılır (hata değildir).
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: yuvarlanmış çıkış değerinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna `weight_kg` eklenir; satır sırası korunur. Bu ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir, tekilleştirme ya da toplama yapılmaz; çapa ya da elemana göre toplam için zincirde table-group-sum kullanılır).
- Satırsız tablo: sütunlara `weight_kg` eklenir, `rows` boş dizidir; `column` kaynaklarının sütunları yine tabloda bulunmalıdır, sabitler ve `decimals` yine doğrulanır.
- Kapsam dışı: bindirme (lap) ve kanca boyu ekleme, büküm payı, fire oranı, nominal çap listesi denetimi, kesim planı; bunlar bu adımın işi değildir (boy girdisi bunlar eklenmiş açınım boyu olarak verilir).
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`D` ile `d` farklı sütundur), kırpma yapılmaz (`" d"` ile `"d"` farklıdır); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. `column` değeri boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen (kaynak olarak verilen) sütunlarda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `constant` değerleri buna uyar. `.5`, `5.`, `1e3`, `Ø12` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap, yoğunluk sabit): girdi
`{"table":{"columns":["poz","d","L","n"],"rows":[["R1","12","6.5","10"],["R2","8","1.2","25"],["R3","20","12","4"]]},"diameter":{"column":"d"},"length":{"column":"L"},"count":{"column":"n"},"density":{"constant":"7850"},"decimals":3}`

- R1: 12² × 6.5 × 10 × 7850 / 4000000 = 144 × 65 × 7850 / 4000000 = 73476000 / 4000000 = 18.369; × π = 57.70791545… → `57.708`.
- R2: 8² × 1.2 × 25 × 7850 / 4000000 = 1920 × 7850 / 4000000 = 3.768; × π = 11.83752111… → `11.838`.
- R3: 20² × 12 × 4 × 7850 / 4000000 = 19200 × 7850 / 4000000 = 37.68; × π = 118.37521118… → `118.375`.

çıktı
`{"ok":true,"result":{"table":{"columns":["poz","d","L","n","weight_kg"],"rows":[["R1","12","6.5","10","57.708"],["R2","8","1.2","25","11.838"],["R3","20","12","4","118.375"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, yoğunluk sütundan, `3.0` adet, denetlenmeyen boş hücre): girdi
`{"table":{"columns":["eleman","cap","boy","adet","rho","not"],"rows":[["K101","16","3.25","3.0","7850",""],["S12","10","0.8","7","7800","etriye"]]},"diameter":{"column":"cap"},"length":{"column":"boy"},"count":{"column":"adet"},"density":{"column":"rho"},"decimals":2}`

- K101: 16² × 3.25 × 3 × 7850 / 4000000 = 256 × 3.25 × 3 = 2496; 2496 × 7850 / 4000000 = 4.8984; × π = 15.38877745… → `15.39`.
- S12: 10² × 0.8 × 7 × 7800 / 4000000 = 560 × 7800 / 4000000 = 1.092; × π = 3.43061917… → `3.43`.

çıktı
`{"ok":true,"result":{"table":{"columns":["eleman","cap","boy","adet","rho","not","weight_kg"],"rows":[["K101","16","3.25","3.0","7850","","15.39"],["S12","10","0.8","7","7800","etriye","3.43"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in parametreleriyle `{"columns":["poz","d","L","n"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["poz","d","L","n","weight_kg"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz): Örnek 1'de R1 satırı `["R1","12","6.5","2.5"]` (tam sayı olmayan adet), ya da `["R1","12","6.5","0"]` (adet 0), ya da `["R1","0","6.5","10"]` (çap 0), ya da `["R1","12","","10"]` (boş hücre), ya da `["R1","12","6,5","10"]` (virgül), ya da `"density":{"constant":"0"}`, ya da `"density":{"constant":7850}` (JSON sayısı), ya da `"decimals":9`, ya da tabloda zaten `weight_kg` sütunu varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
