# metallurgical-recovery 0.1.0 sözleşmesi

Görev: her satırda besleme, konsantre ve artık tenörlerinden iki ürün formülüyle konsantre kütle verimini ve metalurjik kazanımı yüzde olarak hesaplar ve iki yeni sütun olarak en sona ekler. Kaynak: tanım düzeyindeki iki ürün formülü; kütle korunumu F = C + T ve metal korunumu f·F = c·C + t·T'den C/F = (f − t)/(c − t) ve kazanım R = c·C/(f·F) = c(f − t) / (f(c − t)) türetilir (kamu malı tanım; telifli tablo ya da kod kullanılmaz).

Girdi: `{"table": ortak tablo, "feed_grade": kaynak, "concentrate_grade": kaynak, "tailing_grade": kaynak, "decimals": 0–8 tam sayı}`; bütün alanlar zorunlu; başka alan yok.

- Kaynak: `{"column": ad}` (değer satırın o sütunundaki hücredir) ya da `{"constant": ondalık metin}` (değer her satırda aynıdır); nesnede tam olarak bu iki anahtardan biri bulunur (`{}`, iki anahtar birden, başka anahtar ya da JSON sayısı `{"constant": 0.3}` geçersiz). Aynı sütun birden çok alana verilebilir (bu durumda iki tenör eşit olur ve aşağıdaki kurala göre satır geçersizdir).
- Tenörler f (besleme), c (konsantre), t (artık) aynı birimdedir (% ya da g/t); birim dönüşümü yoktur, birim denetlenemez, üst sınır denetlenmez (% için 100 üstü değer de denetlenmez). Çıkışlar birimden bağımsız olarak yüzdedir.
- Geçerlilik (satır başına; sabitler satır olmasa da yalnız t ≥ 0, f > 0, c > 0 kendi aralık kurallarıyla denetlenir): 0 ≤ t < f < c kesin olarak sağlanmalıdır. Tanımsız ve anlamsız durumlar açıkça geçersizdir:
  - c = t: payda (c − t) sıfırdır, formül tanımsızdır → geçersiz.
  - f = t: konsantre kütle oranı 0'dır, ayrım yoktur; formül sayısal olarak 0 verse de sonuç yazılmaz → geçersiz.
  - f = c: artık kütle oranı 0'dır, artık tenörü anlamsızdır; formül 100 verse de sonuç yazılmaz → geçersiz.
  - f < t ya da f > c: negatif kütle oranı çıkar → geçersiz.
  - Negatif tenör → geçersiz. f = 0 da (t ≥ 0 ve t < f gereği) geçersizdir.
  Alanlar arası bu kurallar yalnız satırlarda denetlenir; satırsız tabloda denetlenmez.
- Hesap (kesin kesir aritmetiği, kayan nokta yok, ara yuvarlama yok):
  - `concentrate_yield_pct` = (f − t) / (c − t) × 100
  - `recovery_pct` = c × (f − t) / (f × (c − t)) × 100
  - Geçerli girdide konsantre verimi 0'dan büyük, 100'den küçüktür; kazanım 0'dan büyüktür ve 100'ü geçmez (t = 0 iken kazanım tam 100'dür).
- Yuvarlama: her çıkış değeri kesin değerinden `decimals` kesir basamağına `half_up` ile (tam yarıda sıfırdan uzağa: `62.5` ve `decimals` 0 → `63`) bir kez yuvarlanır ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Değerler pozitif olduğundan `-0` oluşmaz; çok küçük bir değer yuvarlamayla `0.00` yazılabilir, bu geçerli bir sonuçtur.
- `decimals` JSON tam sayısıdır, 0 ≤ `decimals` ≤ 8 (`2.0`, `"2"`, `true` geçersiz) ve satır olmasa da doğrulanır.
- Sonuç sınırı: çıkışlar 100'ü geçmediğinden 32 tam basamak sınırı aşılmaz; yine de yuvarlanmış bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.
- Çıkış: girdi tablosunun sütunları ve hücreleri değişmeden, sonuna sırasıyla `concentrate_yield_pct`, `recovery_pct` eklenir; satır sırası korunur. Bu iki ad girdi tablosunda bulunursa girdi geçersizdir.
- Satırlar birbirinden bağımsızdır; anahtar sütunu yoktur, aynı değerli satırlar ayrı ayrı hesaplanır (yinelenen satır hata değildir, tekilleştirme yapılmaz).
- Satırsız tablo: sütunlara iki ad eklenir, `rows` boş dizidir; `column` kaynaklarının sütunları yine tabloda bulunmalıdır, sabitler ve `decimals` yine doğrulanır.
- Kapsam dışı: üç ürün (iki konsantre) dengesi, çok metalli uzlaştırma, kütle ölçümüyle doğrudan kazanım; her metal için beceri ayrı çağrılır ya da ayrı satır kullanılır.
- Ortak tablo: `{"columns": [ad, ...], "rows": [[metin, ...], ...]}`; `columns` en az bir öğeli, öğeleri boş olmayan ve birebir eşitlikle benzersiz JSON metinleri (yinelenen başlık geçersiz); her satır başlık genişliğinde; bütün hücreler JSON metnidir (JSON sayısı ya da `null` hücre geçersiz).
- Sütun adları birebir dizgi eşitliğiyle eşleşir: harf duyarlıdır (`Feed` ile `feed` farklı sütundur), kırpma yapılmaz (`" f"` ile `"f"` farklıdır); yalnız boşluktan oluşan ad (ör. `" "`) boş sayılmaz, yazıldığı gibi geçerli bir addır. `column` değeri boş metin olamaz ve tabloda bulunmalıdır.
- Adı geçen (kaynak olarak verilen) sütunlarda her hücre ondalık metin olmalıdır; boş hücre (`""`), yalnız boşluk, virgüllü, `%` işaretli ya da `+` işaretli sayı geçersizdir. Adı geçmeyen sütunların hücreleri denetlenmez (boş olabilir) ve olduğu gibi kopyalanır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); hem hücreler hem `constant` değerleri buna uyar. `.5`, `5.`, `1e3` geçersizdir.
- Yinelenen JSON anahtarı standart §5.2 gereği `INVALID_JSON`'dur, bu sözleşmenin INVALID_INPUT kuralına girmez.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar (kısmi sonuç yoktur).
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.

Örnek 1 (elle hesap): girdi
`{"table":{"columns":["metal","f","c","t"],"rows":[["Cu","2.5","25","0.3"],["Au","4.2","85","0.35"]]},"feed_grade":{"column":"f"},"concentrate_grade":{"column":"c"},"tailing_grade":{"column":"t"},"decimals":2}`

- Cu: verim (2.5 − 0.3) / (25 − 0.3) × 100 = 2.2 / 24.7 × 100 = 8.906882… → `8.91`; kazanım 25 × 2.2 / (2.5 × 24.7) × 100 = 55 / 61.75 × 100 = 89.068825… → `89.07`.
- Au: verim 3.85 / 84.65 × 100 = 4.548139… → `4.55`; kazanım 85 × 3.85 / (4.2 × 84.65) × 100 = 327.25 / 355.53 × 100 = 92.045678… → `92.05`.

çıktı
`{"ok":true,"result":{"table":{"columns":["metal","f","c","t","concentrate_yield_pct","recovery_pct"],"rows":[["Cu","2.5","25","0.3","8.91","89.07"],["Au","4.2","85","0.35","4.55","92.05"]]}}}`, çıkış 0.

Örnek 2 (elle hesap, sabitler, tam yarı yuvarlama, `decimals` 0): girdi
`{"table":{"columns":["shift"],"rows":[["A"],["B"]]},"feed_grade":{"constant":"4"},"concentrate_grade":{"constant":"10"},"tailing_grade":{"constant":"2"},"decimals":0}`

- Her satır: verim (4 − 2) / (10 − 2) × 100 = 25 → `25`; kazanım 10 × 2 / (4 × 8) × 100 = 62.5 → `63` (tam yarı, `half_up`).

çıktı
`{"ok":true,"result":{"table":{"columns":["shift","concentrate_yield_pct","recovery_pct"],"rows":[["A","25","63"],["B","25","63"]]}}}`, çıkış 0.

Örnek 3 (elle hesap, `decimals` 3): f = `1`, c = `20`, t = `0.5` (sabit), tablo `{"columns":["id"],"rows":[["1"]]}` → verim 0.5 / 19.5 × 100 = 2.564102… → `2.564`; kazanım 20 × 0.5 / (1 × 19.5) × 100 = 51.282051… → `51.282`; çıktı `{"ok":true,"result":{"table":{"columns":["id","concentrate_yield_pct","recovery_pct"],"rows":[["1","2.564","51.282"]]}}}`, çıkış 0.

Örnek 4 (satırsız): Örnek 1'in parametreleriyle `{"columns":["metal","f","c","t"],"rows":[]}` → `{"ok":true,"result":{"table":{"columns":["metal","f","c","t","concentrate_yield_pct","recovery_pct"],"rows":[]}}}`, çıkış 0.

Örnek 5 (geçersiz): Örnek 1'de Cu satırı `["Cu","0.3","25","0.3"]` (f = t), `["Cu","2.5","0.3","0.3"]` (c = t), `["Cu","25","25","0.3"]` (f = c), `["Cu","0.2","25","0.3"]` (f < t), `["Cu","2.5","25","-0.1"]` (negatif tenör) ya da `["Cu","2.5%","25","0.3"]` ise çıktı `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
