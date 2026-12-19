# blast-design-charge 0.1.0 sözleşmesi

Görev: her satırda (bir delik) delik çapı, delik boyu, sıkılama boyu ve patlayıcı yoğunluğundan doğrusal şarj yoğunluğunu ve delik şarjını, yük, aralık ve basamak yüksekliğinden de özgül şarjı hesaplar ve üç yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki formüller; silindirik kolon şarjının kütlesi = π·D²/4 × şarj boyu × yoğunluk, özgül şarj (powder factor) = delik şarjı / delik başına yerinde kaya hacmi (yük × aralık × basamak yüksekliği). Özgül şarj kamu malı ABD Bureau of Mines patlatma yayınlarında bu anlamla kullanılır; telifli el kitabı tablosu ya da kod kullanılmaz.

Girdi: `{"table": ortak tablo, "diameter": kaynak, "hole_length": kaynak, "stemming": kaynak, "density": kaynak, "burden": kaynak, "spacing": kaynak, "bench_height": kaynak, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok.

- Kaynak: `{"column": ad}` (değer satırın o sütunundaki hücredir) ya da `{"constant": ondalık metin}` (değer her satırda aynıdır); nesnede tam olarak bu iki anahtardan biri bulunur (`{}`, iki anahtar birden, başka anahtar ya da JSON sayısı `{"constant": 1.2}` geçersiz). Aynı sütun birden çok alana verilebilir (ör. kare düzende `burden` ve `spacing` aynı sütun).
- Patlayıcı yoğunluğu, yük, aralık gibi kuruma ve patlayıcıya göre değişen değerler beceriye gömülmez; her biri girdi alanıdır. Varsayılan değer yoktur.
- Birimler: `diameter` D mm; `hole_length` L, `stemming` T, `burden` B, `spacing` S, `bench_height` H metre; `density` ρ g/cm³ (= t/m³). Birim dönüşümü yalnız aşağıdaki formüldeki sabit 4000'dir (mm²→m² ve g/cm³→kg/m³ birlikte); başka birim kabul edilmez ve birim denetlenemez.
- Aralıklar (satır başına; sabitler satır olmasa da kendi aralığına göre denetlenir): D > 0, L > 0, T ≥ 0, ρ > 0, B > 0, S > 0, H > 0. Alanlar arası kural T < L (şarj boyu L − T > 0); T = L ya da T > L geçersizdir. Alanlar arası kural yalnız satırlarda denetlenir; satırsız tabloda denetlenmez. L ile H arasında ilişki denetlenmez (alt delme L > H olabilir).
- Hesap (kesin kesir aritmetiği, kayan nokta yok): π yerine 50 kesir basamaklı sabit `3.14159265358979323846264338327950288419716939937510` kullanılır.
  - `linear_charge_kg_m` = π × D² × ρ / 4000 (kg/m)
  - `hole_charge_kg` = `linear_charge_kg_m` × (L − T) (kg)
  - `specific_charge_kg_m3` = `hole_charge_kg` / (B × S × H) (kg/m³)
  - Ara değerler yuvarlanmaz: delik şarjı ve özgül şarj yuvarlanmamış kesin değerlerden hesaplanır.
- Yuvarlama: her çıkış değeri kesin değerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `0.4505`→`0.451`) bir kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz; `55.99` ve `decimals` 3 → `55.990`). Bütün çıkışlar pozitif olduğundan `-0` oluşmaz.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: yuvarlanmış bir çıkış değerinin tam kısmı 32 basamağı aşarsa bütün girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna sırasıyla `linear_charge_kg_m`, `hole_charge_kg`, `specific_charge_kg_m3` eklenir; satır sırası korunur. Bu üç ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir, tekilleştirme yapılmaz).
- Satırsız tablo: sütunlara üç ad eklenir, `rows` boş dizidir; `column` kaynaklarının sütunları yine tabloda bulunmalıdır, sabitler ve `decimals` yine doğrulanır.
- Kapsam dışı: ara tapa (deck) şarjı, yemleme ağırlığı, delik boyunca değişen yoğunluk, eğik delik geometrisi; bunlar bu adımın işi değildir.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`D` ile `d` farklı sütundur), kırpma yapılmaz (`" D"` ile `"D"` farklıdır); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. `column` değeri boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen (kaynak olarak verilen) sütunlarda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü ya da `+` işaretli sayı geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `constant` değerleri buna uyar. `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap): girdi
`{"table":{"columns":["hole","D","L","T"],"rows":[["H1","89","11","3"],["H2","89","10","2.5"]]},"diameter":{"column":"D"},"hole_length":{"column":"L"},"stemming":{"column":"T"},"density":{"constant":"1.2"},"burden":{"constant":"3"},"spacing":{"constant":"3.5"},"bench_height":{"constant":"10"},"decimals":3}`

- H1: π × 89² × 1.2 / 4000 = π × 7921 × 1.2 / 4000 = 7.46536662… kg/m → `7.465`; şarj boyu 11 − 3 = 8 m, delik şarjı 7.46536662… × 8 = 59.72293298… → `59.723`; kaya hacmi 3 × 3.5 × 10 = 105 m³, özgül şarj 59.72293298… / 105 = 0.56878983… → `0.569`.
- H2: doğrusal şarj aynı → `7.465`; şarj boyu 7.5 m, 7.46536662… × 7.5 = 55.99024967… → `55.990`; 55.99024967… / 105 = 0.53324047… → `0.533`.

çıktı
`{"ok":true,"result":{"table":{"columns":["hole","D","L","T","linear_charge_kg_m","hole_charge_kg","specific_charge_kg_m3"],"rows":[["H1","89","11","3","7.465","59.723","0.569"],["H2","89","10","2.5","7.465","55.990","0.533"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, yoğunluk sütundan): girdi
`{"table":{"columns":["hole","rho"],"rows":[["A","0.85"],["B","1.25"]]},"diameter":{"constant":"102"},"hole_length":{"constant":"12.5"},"stemming":{"constant":"2.5"},"density":{"column":"rho"},"burden":{"constant":"3.5"},"spacing":{"constant":"4"},"bench_height":{"constant":"11"},"decimals":2}`

- A: π × 102² × 0.85 / 4000 = π × 10404 × 0.85 / 4000 = 6.94559011… → `6.95`; şarj boyu 12.5 − 2.5 = 10 m, delik şarjı 69.45590118… → `69.46`; kaya hacmi 3.5 × 4 × 11 = 154 m³, 69.45590118… / 154 = 0.45101234… → `0.45`.
- B: π × 10404 × 1.25 / 4000 = 10.21410311… → `10.21`; şarj boyu 12.5 − 2.5 = 10 m, delik şarjı 102.14103114… → `102.14`; 102.14103114… / 154 = 0.66325344… → `0.66`.

çıktı
`{"ok":true,"result":{"table":{"columns":["hole","rho","linear_charge_kg_m","hole_charge_kg","specific_charge_kg_m3"],"rows":[["A","0.85","6.95","69.46","0.45"],["B","1.25","10.21","102.14","0.66"]]}}}`, çıkış 0.

Örnek 3 (satırsız): Örnek 1'in parametreleriyle `{"columns":["hole","D","L","T"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["hole","D","L","T","linear_charge_kg_m","hole_charge_kg","specific_charge_kg_m3"],"rows":[]}}}`, çıkış 0.

Örnek 4 (geçersiz): Örnek 1'de H1 satırı `["H1","89","11","11"]` (T = L), ya da `["H1","","11","3"]` (boş hücre), ya da `"decimals":9`, ya da `"density":{"constant":"0"}`, ya da tabloda zaten `hole_charge_kg` sütunu varsa çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
